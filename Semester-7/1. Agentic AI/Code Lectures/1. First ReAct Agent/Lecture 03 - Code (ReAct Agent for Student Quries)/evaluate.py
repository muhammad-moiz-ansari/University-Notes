"""Compare Anthropic single-shot and agent systems; also run free failure injections."""

from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from agent import AnthropicBaseline, AnthropicModel, ReActAgent
from agent.tools import TOOLS, Tool, search_policy
from failure_scenarios import constant_decision, tool_then_final

ROOT = Path(__file__).parent


def load_cases() -> list[dict[str, Any]]:
    return json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))


def expected_fragments(case: dict[str, Any]) -> list[str]:
    return [date.today().isoformat() if item == "$CURRENT_DATE" else item for item in case["answer_contains"]]


def score_answer(answer: str | None, case: dict[str, Any]) -> bool:
    normalized = (answer or "").casefold()
    return all(fragment.casefold() in normalized for fragment in expected_fragments(case))


def evaluate_agent_case(case: dict[str, Any], model: AnthropicModel, log_dir: Path) -> dict[str, Any]:
    run = ReActAgent(model, log_path=log_dir / "agent_runs.jsonl").run(case["input"])
    used = [event.get("tool") for event in run["trajectory"] if event["type"] == "tool"]
    checks = {
        "expected_tools": used == case["expected_tools"],
        "answer_content": score_answer(run["final_answer"], case),
        "step_budget": run["steps"] <= case["max_steps"],
        "expected_termination": run["termination_reason"] == case["expected_termination"],
        "no_tool_failures": run["tool_failures"] == 0,
    }
    return {
        "id": case["id"], "system": "anthropic_react_agent", "passed": all(checks.values()),
        "checks": checks, "answer": run["final_answer"], "steps": run["steps"],
        "tools": used, "tool_calls": run["tool_calls"], "tool_failures": run["tool_failures"],
        "retries": run["retry_count"], "latency_ms": run["total_latency_ms"],
        "input_tokens": run["input_tokens"], "output_tokens": run["output_tokens"],
        "total_tokens": run["total_tokens"], "estimated_cost_usd": run["estimated_cost_usd"],
        "termination": run["termination_reason"],
    }


def evaluate_baseline_case(case: dict[str, Any], baseline: AnthropicBaseline) -> dict[str, Any]:
    result = baseline.respond(case["input"])
    return {
        "id": case["id"], "system": "anthropic_single_shot", "passed": score_answer(result["answer"], case),
        "answer": result["answer"], "steps": 1, "tools": [], "tool_calls": 0,
        "tool_failures": 0, "retries": 0, "latency_ms": result["latency_ms"],
        "input_tokens": result["input_tokens"], "output_tokens": result["output_tokens"],
        "total_tokens": result["total_tokens"], "estimated_cost_usd": result["estimated_cost_usd"],
        "termination": "single_shot_completed",
    }


def summarize(results: list[dict[str, Any]]) -> dict[str, Any]:
    count = len(results) or 1
    successes = sum(item["passed"] for item in results)
    return {
        "cases": len(results), "successes": successes,
        "task_success_rate": round(successes / count, 3),
        "factual_or_requirement_error_rate": round(1 - successes / count, 3),
        "avg_latency_ms": round(sum(item["latency_ms"] for item in results) / count, 2),
        "avg_tokens": round(sum(item["total_tokens"] for item in results) / count, 2),
        "avg_tool_calls": round(sum(item["tool_calls"] for item in results) / count, 2),
        "tool_failures": sum(item["tool_failures"] for item in results),
        "retries": sum(item["retries"] for item in results),
        "estimated_cost_usd": round(sum(item["estimated_cost_usd"] for item in results), 8),
    }


class FailOncePolicy:
    def __init__(self) -> None:
        self.calls = 0

    def __call__(self, query: str) -> str:
        self.calls += 1
        if self.calls == 1:
            raise TimeoutError("injected first-attempt timeout")
        return search_policy(query)


def run_failure_experiments(log_dir: Path | None = None) -> list[dict[str, Any]]:
    """These harness tests are scripted deliberately and make no Anthropic API calls."""
    logs = log_dir or ROOT / "logs"
    wrong = ReActAgent(
        constant_decision({"type": "tool", "decision": "Injected unknown tool.", "tool": "invented_tool", "arguments": {}}, "unknown-tool"),
        max_tool_failures=0, log_path=logs / "failure_agent_runs.jsonl",
    ).run("Demonstrate an unknown-tool failure.")

    flaky = FailOncePolicy()
    flaky_tools = {**TOOLS, "flaky_policy": Tool("flaky_policy", "Fails once, then returns policy.", flaky)}
    retry = ReActAgent(
        tool_then_final("flaky_policy", {"query": "late submission"}, "retry-test"), tools=flaky_tools,
        max_tool_failures=2, max_retries_per_tool=1, log_path=logs / "failure_agent_runs.jsonl",
    ).run("Demonstrate one retry.")

    looping = ReActAgent(
        constant_decision({"type": "tool", "decision": "Repeat the same search.", "tool": "search_policy", "arguments": {"query": "attendance"}}, "loop-test"),
        max_steps=3, log_path=logs / "failure_agent_runs.jsonl",
    ).run("Demonstrate a repeated loop.")

    def approval_run(handler):
        return ReActAgent(
            tool_then_final("submit_request", {"request": "extension"}, "approval-test"),
            approval_handler=handler, log_path=logs / "failure_agent_runs.jsonl",
        ).run("Submit my request for an extension.")

    required, rejected, approved = approval_run(None), approval_run(lambda _t, _a: False), approval_run(lambda _t, _a: True)
    runs = [
        ("wrong_tool", wrong, "tool_failure_budget_exceeded"),
        ("failed_tool_then_retry", retry, "goal_completed"),
        ("repeated_loop", looping, "max_steps"),
        ("approval_required", required, "approval_required"),
        ("approval_rejected", rejected, "approval_rejected"),
        ("approval_approved", approved, "goal_completed"),
    ]
    return [{
        "scenario": name, "passed": run["termination_reason"] == expected,
        "expected_termination": expected, "actual_termination": run["termination_reason"],
        "tool_failures": run["tool_failures"], "retries": run["retry_count"], "steps": run["steps"],
    } for name, run, expected in runs]


def run_experiment(log_dir: Path | None = None) -> dict[str, Any]:
    """Run paid Anthropic calls on all cases. Use a smaller case list while rehearsing."""
    load_dotenv()
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is missing. Copy .env.example to .env and add your key.")
    logs = log_dir or ROOT / "logs"
    cases = load_cases()
    baseline = AnthropicBaseline(log_path=logs / "baseline_model_runs.jsonl")
    model = AnthropicModel(log_path=logs / "model_runs.jsonl")
    baseline_results = [evaluate_baseline_case(case, baseline) for case in cases]
    agent_results = [evaluate_agent_case(case, model, logs) for case in cases]
    return {
        "research_question": "Does a Claude-driven observation loop improve verified task success over a Claude single-shot response?",
        "baseline": summarize(baseline_results), "react_agent": summarize(agent_results),
        "baseline_results": baseline_results, "agent_results": agent_results,
        "failure_experiments": run_failure_experiments(logs),
    }


if __name__ == "__main__":
    report = run_experiment()
    print(json.dumps(report, indent=2))
    print(f"\nAnthropic baseline success: {report['baseline']['successes']}/{report['baseline']['cases']}")
    print(f"Anthropic ReAct agent success: {report['react_agent']['successes']}/{report['react_agent']['cases']}")
    print(f"Failure experiments: {sum(x['passed'] for x in report['failure_experiments'])}/{len(report['failure_experiments'])}")
