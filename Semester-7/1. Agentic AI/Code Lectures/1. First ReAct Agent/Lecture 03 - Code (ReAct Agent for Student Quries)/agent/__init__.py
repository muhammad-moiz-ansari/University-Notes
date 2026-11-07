"""Public components for the Anthropic-powered Lab 01 agent.

Imports are lazy so students can inspect ``agent.tools`` without first
installing the optional model-client dependencies in the active kernel.
"""

from typing import Any

__all__ = ["ReActAgent", "AnthropicModel", "AnthropicBaseline"]


def __getattr__(name: str) -> Any:
    if name == "ReActAgent":
        from .agent import ReActAgent
        return ReActAgent
    if name in {"AnthropicModel", "AnthropicBaseline"}:
        from .model import AnthropicBaseline, AnthropicModel
        return {"AnthropicModel": AnthropicModel, "AnthropicBaseline": AnthropicBaseline}[name]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
