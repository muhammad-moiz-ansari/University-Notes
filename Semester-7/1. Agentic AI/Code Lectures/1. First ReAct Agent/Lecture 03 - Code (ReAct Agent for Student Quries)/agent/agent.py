"""Manual agent loop: model + state + tools + policy + environment + boundaries."""

from __future__ import annotations

import time
import uuid
from typing import Any, Callable

from .logger import append_jsonl, utc_now
from .tools import TOOLS, Tool

ApprovalHandler = Callable[[str, dict[str, Any]], bool]


class ReActAgent:
    def __init__(
        self,
        model,
        max_steps: int = 5,
        max_tool_failures: int = 1,
        max_retries_per_tool: int = 1,
        log_path: str = "logs/agent_runs.jsonl",
        tool_timeout_s: float = 5.0,
        tools: dict[str, Tool] | None = None,
        approval_handler: ApprovalHandler | None = None,
    ) -> None:
        self.model = model
        self.max_steps = max_steps
        self.max_tool_failures = max_tool_failures
        self.max_retries_per_tool = max_retries_per_tool
        self.log_path = log_path
        self.tool_timeout_s = tool_timeout_s
        self.tools = tools or TOOLS
        self.approval_handler = approval_handler

    def run(self, goal: str, allowed_tools: set[str] | None = None) -> dict[str, Any]:
        run_id, started_at, started = str(uuid.uuid4()), utc_now(), time.perf_counter()
        allowed = set(self.tools) if allowed_tools is None else allowed_tools
        state: dict[str, Any] = {"goal": goal, "step": 0, "observations": [], "actions": [], "status": "running"}
        trajectory: list[dict[str, Any]] = []
        failures = retries = model_calls = 0
        input_tokens = output_tokens = total_tokens = 0
        estimated_cost = 0.0
        final_answer = None
        termination = "max_steps"

        for step in range(1, self.max_steps + 1):
            state["step"] = step
            decision = self.model.invoke(state)
            model_calls += 1
            metrics = getattr(self.model, "last_call_metrics", {})
            input_tokens += metrics.get("input_tokens", 0)
            output_tokens += metrics.get("output_tokens", 0)
            total_tokens += metrics.get("total_tokens", 0)
            estimated_cost += metrics.get("estimated_cost_usd", 0.0)
            event: dict[str, Any] = {"step": step, "decision": decision.get("decision"), "type": decision.get("type")}

            if decision.get("type") == "final":
                final_answer, termination, state["status"] = decision.get("answer", ""), "goal_completed", "completed"
                trajectory.append(event)
                break
            if decision.get("type") != "tool":
                failures += 1
                event["observation"] = "MODEL_ERROR: decision type must be 'tool' or 'final'"
                trajectory.append(event)
                termination, state["status"] = "invalid_model_decision", "stopped"
                break

            tool_name, arguments = decision.get("tool"), dict(decision.get("arguments", {}))
            event.update({"tool": tool_name, "arguments": arguments, "attempts": []})
            if tool_name not in allowed or tool_name not in self.tools:
                failures += 1
                event["observation"] = f"TOOL_ERROR: {tool_name!r} is unknown or not allowed"
                trajectory.append(event)
                state["actions"].append({"tool": tool_name, "arguments": arguments})
                state["observations"].append({"tool": tool_name, "observation": event["observation"]})
                if failures > self.max_tool_failures:
                    termination, state["status"] = "tool_failure_budget_exceeded", "stopped"
                    final_answer = "The agent stopped because its tool-failure budget was exceeded."
                    break
                continue

            tool = self.tools[tool_name]
            if tool.requires_approval:
                proposal = {"tool": tool_name, "arguments": arguments, "side_effect": tool.side_effect}
                event["approval"] = proposal
                if self.approval_handler is None:
                    event["observation"] = f"APPROVAL_REQUIRED: {proposal}"
                    trajectory.append(event)
                    termination, state["status"] = "approval_required", "waiting_for_approval"
                    final_answer = "Human approval is required before this action can execute."
                    break
                if not self.approval_handler(tool_name, arguments):
                    event["observation"] = "APPROVAL_REJECTED"
                    trajectory.append(event)
                    termination, state["status"] = "approval_rejected", "stopped"
                    final_answer = "The proposed action was rejected by the human reviewer."
                    break
                event["approval_status"] = "approved"
                arguments["approved"] = True

            observation = ""
            for attempt in range(1, self.max_retries_per_tool + 2):
                tool_started = time.perf_counter()
                try:
                    observation = tool.invoke(arguments)
                    elapsed = round((time.perf_counter() - tool_started) * 1000, 2)
                    if elapsed > self.tool_timeout_s * 1000:
                        raise TimeoutError("tool exceeded its time budget")
                    event["attempts"].append({"attempt": attempt, "status": "success", "latency_ms": elapsed})
                    break
                except Exception as exc:
                    failures += 1
                    elapsed = round((time.perf_counter() - tool_started) * 1000, 2)
                    observation = f"TOOL_ERROR: {type(exc).__name__}: {exc}"
                    event["attempts"].append({"attempt": attempt, "status": "error", "latency_ms": elapsed, "error": observation})
                    if attempt <= self.max_retries_per_tool and failures <= self.max_tool_failures:
                        retries += 1
                        continue
                    break

            event["observation"] = observation
            event["retry_count"] = max(0, len(event["attempts"]) - 1)
            trajectory.append(event)
            state["actions"].append({"tool": tool_name, "arguments": decision.get("arguments", {})})
            state["observations"].append({"tool": tool_name, "observation": observation})
            if observation.startswith("TOOL_ERROR") and failures > self.max_tool_failures:
                termination, state["status"] = "tool_failure_budget_exceeded", "stopped"
                final_answer = "The agent stopped because its tool-failure budget was exceeded."
                break

        record = {
            "agent_run_id": run_id,
            "goal": goal,
            "start_time": started_at,
            "end_time": utc_now(),
            "model_configuration": getattr(self.model, "configuration", {}),
            "model_calls": model_calls,
            "total_latency_ms": round((time.perf_counter() - started) * 1000, 2),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "estimated_cost_usd": round(estimated_cost, 8),
            "steps": len(trajectory),
            "tool_calls": sum(event["type"] == "tool" for event in trajectory),
            "tool_failures": failures,
            "retry_count": retries,
            "trajectory": trajectory,
            "termination_reason": termination,
            "final_answer": final_answer,
            "agent_reported_completion": termination == "goal_completed",
            "evaluated_success": None,
        }
        append_jsonl(self.log_path, record)
        return record
