"""Weather specialist: HTTP MCP weather tools only."""
from .base import run_agent, use_tool

async def weather_agent(state, clients, llm=None):
    city = state["city"]
    if llm is not None:
        return await run_agent(llm, clients["http"],
            {"get_current_weather", "get_weather_forecast"},
            "You are the weather specialist. Obtain current weather using MCP. Label all data simulated.",
            f"Get simulated current weather for {city} for an event briefing.")
    result = await use_tool(clients["http"], "get_current_weather", {"city": city})
    return {"summary": result, "evidence": [{"tool": "get_current_weather", "result": result}]}
