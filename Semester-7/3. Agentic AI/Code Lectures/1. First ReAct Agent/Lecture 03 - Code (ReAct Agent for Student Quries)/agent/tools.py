"""Deterministic tools and their contracts for the Student Support Agent."""

from __future__ import annotations

import ast
import operator
from dataclasses import dataclass
from datetime import date
from typing import Any, Callable


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    function: Callable[..., Any]
    side_effect: str = "none"

    @property
    def requires_approval(self) -> bool:
        return self.side_effect != "none"

    def invoke(self, arguments: dict[str, Any]) -> str:
        return str(self.function(**arguments))


POLICIES = {
    "late submission": "Late work loses 10% of earned marks per calendar day. Submissions more than 5 days late are not accepted.",
    "attendance": "Students need at least 80% attendance to be eligible for the final examination.",
    "collaboration": "Discussion is encouraged, but submitted code and written answers must be the student's own work.",
    "academic integrity": "Uncredited external work is an academic-integrity violation and must be reported.",
}

DEADLINES = {
    "assignment 1": "2026-09-04",
    "assignment 2": "2026-10-02",
    "project proposal": "2026-10-16",
}

_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod, ast.Pow: operator.pow,
    ast.USub: operator.neg, ast.UAdd: operator.pos,
}


def _evaluate(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_evaluate(node.left), _evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Only numbers and arithmetic operators are allowed")


def calculator(expression: str) -> str:
    if len(expression) > 100:
        raise ValueError("Expression is too long")
    result = _evaluate(ast.parse(expression, mode="eval"))
    return str(int(result) if isinstance(result, float) and result.is_integer() else result)


def search_policy(query: str) -> str:
    normalized = query.casefold().strip()
    matches = [text for topic, text in POLICIES.items() if normalized in topic or topic in normalized]
    return "\n".join(matches) if matches else "No matching policy was found."


def get_deadline(assignment: str) -> str:
    return DEADLINES.get(assignment.casefold().strip(), "Deadline not found.")


def current_date() -> str:
    return date.today().isoformat()


def submit_request(request: str, approved: bool = False) -> str:
    if not approved:
        raise PermissionError("submit_request can execute only after explicit human approval")
    return f"Request submitted: {request}"


TOOLS = {
    tool.name: tool
    for tool in (
        Tool("calculator", "Evaluate basic arithmetic. Input: expression (string).", calculator),
        Tool("search_policy", "Retrieve an official course policy. Input: query (string).", search_policy),
        Tool("get_deadline", "Get a stored assignment deadline. Input: assignment (string).", get_deadline),
        Tool("current_date", "Read today's date from the computer environment. Input: none.", current_date),
        Tool("submit_request", "Submit a student request only after human approval. Input: request (string).", submit_request, "external_write"),
    )
}


def tool_catalog(tools: dict[str, Tool] | None = None) -> str:
    registry = tools or TOOLS
    return "\n".join(
        f"- {tool.name}: {tool.description}; side effect: {tool.side_effect}"
        for tool in registry.values()
    )
