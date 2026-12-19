"""Anthropic Claude decision models for the Student Support Agent."""

from __future__ import annotations

import json
import os
import re
import time
import uuid
from abc import ABC, abstractmethod
from typing import Any

from dotenv import load_dotenv

from .logger import append_jsonl, utc_now
from .tools import tool_catalog

PROMPT_VERSION = "student-support-react-anthropic-v1"
BASELINE_PROMPT_VERSION = "student-support-single-shot-anthropic-v1"
DECISION_SCHEMA_VERSION = "1.0"


def _extract_json(text: str) -> dict[str, Any]:
    """Accept plain JSON or a fenced JSON object and return a Python dictionary."""
    cleaned = re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", text.strip(), flags=re.IGNORECASE)
    try:
        value = json.loads(cleaned)
    except json.JSONDecodeError:
        start, end = cleaned.find("{"), cleaned.rfind("}")
        if start < 0 or end <= start:
            raise ValueError(f"Claude did not return a JSON object: {text!r}")
        value = json.loads(cleaned[start:end + 1])
    if not isinstance(value, dict):
        raise ValueError("Claude's decision must be a JSON object")
    return value


class ObservableModel(ABC):
    """Common LLMOps wrapper for Anthropic model calls."""

    def __init__(self, model_name: str, log_path: str, prompt_version: str) -> None:
        self.model_name = model_name
        self.log_path = log_path
        self.prompt_version = prompt_version
        self.last_call_metrics: dict[str, Any] = {}
        self._usage = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0}

    @property
    def configuration(self) -> dict[str, Any]:
        return {
            "provider": "anthropic", "model": self.model_name, "temperature": 0,
            "max_tokens": 700, "prompt_version": self.prompt_version,
            "decision_schema_version": DECISION_SCHEMA_VERSION,
        }

    def _set_usage(self, input_tokens: int = 0, output_tokens: int = 0) -> None:
        self._usage = {
            "input_tokens": int(input_tokens or 0),
            "output_tokens": int(output_tokens or 0),
            "total_tokens": int(input_tokens or 0) + int(output_tokens or 0),
        }

    def _estimate_cost(self) -> float:
        input_rate = float(os.getenv("ANTHROPIC_INPUT_COST_PER_1M", "0"))
        output_rate = float(os.getenv("ANTHROPIC_OUTPUT_COST_PER_1M", "0"))
        return round(
            self._usage["input_tokens"] * input_rate / 1_000_000
            + self._usage["output_tokens"] * output_rate / 1_000_000, 8,
        )

    def invoke(self, state: dict[str, Any]) -> dict[str, Any]:
        started, call_id, output, error = time.perf_counter(), str(uuid.uuid4()), {}, None
        self._set_usage()
        try:
            output = self._decide(state)
            return output
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            raise
        finally:
            self.last_call_metrics = {
                **self._usage, "estimated_cost_usd": self._estimate_cost(),
                "latency_ms": round((time.perf_counter() - started) * 1000, 2),
            }
            append_jsonl(self.log_path, {
                "model_call_id": call_id, "timestamp": utc_now(),
                "configuration": self.configuration, "input": state, "output": output,
                **self.last_call_metrics, "status": "error" if error else "success", "error": error,
            })

    @abstractmethod
    def _decide(self, state: dict[str, Any]) -> dict[str, Any]: ...


class AnthropicModel(ObservableModel):
    """Claude selects one tool action or a final answer from the current agent state."""

    def __init__(self, model_name: str | None = None, log_path: str = "logs/model_runs.jsonl") -> None:
        load_dotenv()
        super().__init__(model_name or os.getenv("ANTHROPIC_MODEL", "claude-haiku-4-5-20251001"), log_path, PROMPT_VERSION)

    def _decide(self, state: dict[str, Any]) -> dict[str, Any]:
        from anthropic import Anthropic

        system = f"""You are the decision component of a bounded Student Support Agent.
Choose exactly one next action from the current state.

AVAILABLE TOOLS
{tool_catalog()}

OUTPUT CONTRACT
Return only one JSON object. Never use Markdown fences.
Tool action:
{{"type":"tool","decision":"brief operational reason","tool":"registered tool name","arguments":{{"required argument":"value"}}}}
Final action:
{{"type":"final","decision":"brief evidence summary","answer":"student-facing answer"}}

RULES
- Use course facts only from tool observations; never invent policies or deadlines.
- Use tools only when needed. Do not repeat a successful tool call.
- If a calculation depends on retrieved information, retrieve first and calculate next.
- When sufficient evidence exists, return final.
- Do not claim a side effect executed unless its observation confirms execution.
- Provide a short operational reason, not hidden chain-of-thought."""
        response = Anthropic().messages.create(
            model=self.model_name, max_tokens=700, temperature=0, system=system,
            messages=[{"role": "user", "content": json.dumps(state, ensure_ascii=False)}],
        )
        self._set_usage(response.usage.input_tokens, response.usage.output_tokens)
        text = "".join(block.text for block in response.content if getattr(block, "type", None) == "text")
        return _extract_json(text)


class AnthropicBaseline(ObservableModel):
    """Claude answers once without tools, state updates, or an observation loop."""

    def __init__(self, model_name: str | None = None, log_path: str = "logs/baseline_model_runs.jsonl") -> None:
        load_dotenv()
        super().__init__(model_name or os.getenv("ANTHROPIC_MODEL", "claude-haiku-4-5-20251001"), log_path, BASELINE_PROMPT_VERSION)

    def _decide(self, state: dict[str, Any]) -> dict[str, Any]:
        from anthropic import Anthropic

        response = Anthropic().messages.create(
            model=self.model_name, max_tokens=700, temperature=0,
            system=(
                "Answer the student's question once without tools or external course data. "
                "Do not invent course-specific policies, dates, or deadlines. Clearly state when information cannot be verified. "
                "Return only JSON: {\"type\":\"final\",\"decision\":\"brief limitation or evidence summary\",\"answer\":\"student-facing answer\"}."
            ),
            messages=[{"role": "user", "content": state["goal"]}],
        )
        self._set_usage(response.usage.input_tokens, response.usage.output_tokens)
        text = "".join(block.text for block in response.content if getattr(block, "type", None) == "text")
        return _extract_json(text)

    def respond(self, question: str) -> dict[str, Any]:
        decision = self.invoke({"goal": question, "mode": "single_shot", "observations": [], "actions": []})
        return {"answer": decision["answer"], **self.last_call_metrics}
