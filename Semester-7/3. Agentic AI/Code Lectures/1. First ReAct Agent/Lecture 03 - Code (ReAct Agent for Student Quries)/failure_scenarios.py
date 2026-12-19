"""Scripted test doubles used only to demonstrate harness failures without API charges."""

from __future__ import annotations

from typing import Any, Callable


class FailureScenarioModel:
    """Not an agent model: a deterministic fault injector for harness testing."""

    def __init__(self, decide: Callable[[dict[str, Any]], dict[str, Any]], name: str) -> None:
        self._decide = decide
        self.configuration = {"provider": "test-double", "model": name, "prompt_version": "failure-injection-v1"}
        self.last_call_metrics = {
            "input_tokens": 0, "output_tokens": 0, "total_tokens": 0,
            "estimated_cost_usd": 0.0, "latency_ms": 0.0,
        }

    def invoke(self, state: dict[str, Any]) -> dict[str, Any]:
        return self._decide(state)


def constant_decision(decision: dict[str, Any], name: str) -> FailureScenarioModel:
    return FailureScenarioModel(lambda _state: dict(decision), name)


def tool_then_final(tool: str, arguments: dict[str, Any], name: str) -> FailureScenarioModel:
    def decide(state: dict[str, Any]) -> dict[str, Any]:
        if not state["observations"]:
            return {"type": "tool", "decision": f"Execute injected {tool} scenario.", "tool": tool, "arguments": arguments}
        return {"type": "final", "decision": "Injected scenario has an observation.", "answer": state["observations"][-1]["observation"]}
    return FailureScenarioModel(decide, name)
