"""Report specialist: reads shared findings and an MCP resource/prompt."""
import asyncio
from langchain_core.messages import HumanMessage, SystemMessage
from .base import text

async def report_agent(state, clients, llm=None):
    schedule = text(await clients["http"].read_resource("resource://class-schedule"))
    prompt = await clients["http"].get_prompt(
        "event_briefing", arguments={"request": state["request"]})
    instructions = "\n".join(message.content.text for message in prompt.messages)
    facts = {"specialist_results": state["results"], "errors": state["errors"], "schedule": schedule}
    if llm is not None:
        answer = await asyncio.wait_for(llm.ainvoke([
            SystemMessage(content=instructions), HumanMessage(content=str(facts))]), timeout=75)
        return answer.content
    lines = ["Event briefing (scripted demo)"]
    lines.extend(f"{name}: {result['summary']}" for name, result in state["results"].items())
    lines.extend(f"Unavailable: {error}" for error in state["errors"])
    lines.append("Sample class schedule: " + schedule)
    return "\n".join(lines)
