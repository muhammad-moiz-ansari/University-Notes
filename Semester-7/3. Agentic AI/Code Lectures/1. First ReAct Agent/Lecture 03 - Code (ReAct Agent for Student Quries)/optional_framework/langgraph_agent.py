"""Optional extension: the same read-only agent cycle expressed as a LangGraph graph."""

from __future__ import annotations

from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from agent import AnthropicModel
from agent.tools import TOOLS


class GraphState(TypedDict):
    goal: str
    step: int
    actions: list[dict[str, Any]]
    observations: list[dict[str, str]]
    decision: dict[str, Any]
    final_answer: str | None


MODEL = AnthropicModel(log_path="logs/framework_model_runs.jsonl")
READ_ONLY_TOOLS = {name: tool for name, tool in TOOLS.items() if not tool.requires_approval}


def decide(state: GraphState) -> dict[str, Any]:
    decision = MODEL.invoke({
        "goal": state["goal"], "step": state["step"] + 1,
        "actions": state["actions"], "observations": state["observations"], "status": "running",
    })
    return {
        "step": state["step"] + 1,
        "decision": decision,
        "final_answer": decision.get("answer"),
    }


def route(state: GraphState) -> str:
    if state["step"] >= 5 or state["decision"].get("type") == "final":
        return "end"
    return "tool"


def execute_tool(state: GraphState) -> dict[str, Any]:
    decision = state["decision"]
    name = decision["tool"]
    if name not in READ_ONLY_TOOLS:
        observation = f"TOOL_ERROR: {name!r} is unavailable in this read-only extension"
    else:
        observation = READ_ONLY_TOOLS[name].invoke(decision.get("arguments", {}))
    return {
        "actions": [*state["actions"], {"tool": name, "arguments": decision.get("arguments", {})}],
        "observations": [*state["observations"], {"tool": name, "observation": observation}],
    }


builder = StateGraph(GraphState)
builder.add_node("model_decision", decide)
builder.add_node("tool_execution", execute_tool)
builder.add_edge(START, "model_decision")
builder.add_conditional_edges("model_decision", route, {"tool": "tool_execution", "end": END})
builder.add_edge("tool_execution", "model_decision")
GRAPH = builder.compile()


def run(question: str) -> GraphState:
    return GRAPH.invoke({
        "goal": question, "step": 0, "actions": [], "observations": [],
        "decision": {}, "final_answer": None,
    })


if __name__ == "__main__":
    result = run("The deadline was Friday. If I submit Sunday, what penalty applies?")
    print(result["final_answer"])
    print(result["actions"])
