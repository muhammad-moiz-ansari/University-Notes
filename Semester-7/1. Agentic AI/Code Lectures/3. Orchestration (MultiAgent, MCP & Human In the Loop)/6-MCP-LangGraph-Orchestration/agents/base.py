"""A bounded AI tool loop. Each specialist sees only its permitted MCP tools."""
import asyncio
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

def text(result):
    blocks = result.content if hasattr(result, "content") else result.contents
    return "\n".join(block.text for block in blocks if hasattr(block, "text"))

async def use_tool(client, name, arguments):
    result = await asyncio.wait_for(client.call_tool(name, arguments), timeout=30)
    if result.is_error:
        raise RuntimeError(f"{name}: {text(result)}")
    return text(result)

async def run_agent(llm, client, allowed, instruction, task):
    schemas = []
    for tool in (await client.list_tools()).tools:
        if tool.name in allowed:
            schemas.append({"type": "function", "function": {
                "name": tool.name, "description": tool.description or "",
                "parameters": tool.input_schema}})
    if {s["function"]["name"] for s in schemas} != set(allowed):
        raise RuntimeError("A specialist's required tools are missing from its server.")
    model = llm.bind_tools(schemas)
    messages = [SystemMessage(content=instruction), HumanMessage(content=task)]
    evidence = []
    for _ in range(6):
        answer = await asyncio.wait_for(model.ainvoke(messages), timeout=75)
        messages.append(answer)
        if not answer.tool_calls:
            if not evidence:
                raise RuntimeError("Agent answered without obtaining MCP evidence.")
            return {"summary": answer.content, "evidence": evidence}
        for call in answer.tool_calls:
            status = "success"
            try:
                if call["name"] not in allowed:
                    raise RuntimeError("Tool not permitted for this specialist")
                content = await use_tool(client, call["name"], call["args"])
                evidence.append({"tool": call["name"], "arguments": call["args"],
                                 "result": content})
            except Exception as exc:
                content, status = str(exc), "error"
            messages.append(ToolMessage(content=content, tool_call_id=call["id"], status=status))
    raise RuntimeError("Agent reached the six-round limit.")
