"""Math specialist: local MCP tools only."""
from .base import run_agent, use_tool

async def math_agent(state, clients, llm=None):
    people, cost = state["people"], state["cost_per_person"]
    if llm is not None:
        return await run_agent(llm, clients["local"],
            {"add", "subtract", "multiply", "divide"},
            "You are the budget specialist. Use MCP tools for arithmetic. Report the total and units.",
            f"Calculate the total budget for {people} people at {cost} currency units per person.")
    result = await use_tool(clients["local"], "multiply", {"a": people, "b": cost})
    return {"summary": f"Total budget: {result} currency units.",
            "evidence": [{"tool": "multiply", "result": result}]}
