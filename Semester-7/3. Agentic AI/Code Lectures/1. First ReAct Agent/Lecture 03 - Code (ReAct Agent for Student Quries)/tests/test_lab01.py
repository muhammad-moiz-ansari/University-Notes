from pathlib import Path
from typing import Any

from agent import ReActAgent
from agent.model import _extract_json
from agent.tools import calculator, search_policy, submit_request
from evaluate import run_failure_experiments


class DeterministicTestDouble:
    """Used only in unit tests; classroom execution uses AnthropicModel."""

    configuration = {"provider": "test-double", "model": "unit-test"}
    last_call_metrics = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "estimated_cost_usd": 0.0, "latency_ms": 0.0}

    def invoke(self, state: dict[str, Any]) -> dict[str, Any]:
        used = [action["tool"] for action in state["actions"]]
        if "search_policy" not in used:
            return {"type": "tool", "decision": "test policy lookup", "tool": "search_policy", "arguments": {"query": "late submission"}}
        if "calculator" not in used:
            return {"type": "tool", "decision": "test calculation", "tool": "calculator", "arguments": {"expression": "2 * 10"}}
        return {"type": "final", "decision": "test complete", "answer": "20% deduction"}


def test_json_extraction():
    assert _extract_json('{"type":"final","answer":"ok"}')["answer"] == "ok"
    assert _extract_json('```json\n{"type":"final","answer":"ok"}\n```')["answer"] == "ok"


def test_calculator_is_safe():
    assert calculator("2 * 10") == "20"
    try:
        calculator("__import__('os').getcwd()")
        assert False, "unsafe expression was accepted"
    except ValueError:
        pass


def test_policy_search():
    assert "10%" in search_policy("late submission")
    assert "80%" in search_policy("attendance")


def test_agent_harness_with_test_double(tmp_path: Path):
    run = ReActAgent(DeterministicTestDouble(), log_path=tmp_path / "agents.jsonl").run(
        "The deadline was Friday. If I submit Sunday, what penalty applies?"
    )
    assert run["termination_reason"] == "goal_completed"
    assert [step.get("tool") for step in run["trajectory"] if step["type"] == "tool"] == ["search_policy", "calculator"]
    assert "20%" in run["final_answer"]


def test_side_effect_rejects_unapproved_direct_call():
    try:
        submit_request("extension")
        assert False, "unapproved side effect executed"
    except PermissionError:
        pass


def test_all_scripted_failure_scenarios(tmp_path: Path):
    results = run_failure_experiments(tmp_path)
    assert len(results) == 6
    assert all(result["passed"] for result in results)
