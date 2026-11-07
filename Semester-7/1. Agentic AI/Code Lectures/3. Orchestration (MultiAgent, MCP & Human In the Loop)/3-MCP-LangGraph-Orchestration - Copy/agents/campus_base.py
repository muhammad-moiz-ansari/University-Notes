"""Multi-server variant of the familiar function-calling loop, with specialist scopes."""
import asyncio
import json
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from .base import text

async def campus_tool(clients, server, name, arguments):
    result = await asyncio.wait_for(clients[server].call_tool(name, arguments), timeout=30)
    if result.is_error:
        raise RuntimeError(f"{name}: {text(result)}")
    payload = text(result)
    try:
        payload = json.loads(payload)
    except json.JSONDecodeError:
        pass
    return payload

async def scripted_calls(clients, calls):
    evidence = []
    for server, name, arguments in calls:
        result = await campus_tool(clients, server, name, arguments)
        evidence.append({"server": server, "tool": name, "arguments": arguments, "result": result})
    return evidence

async def run_campus_agent(llm, clients, scope, instruction, task, required):
    if {"send_email", "request_fee_refund"} & set(scope):
        raise RuntimeError("Approval-gated tools must stay outside autonomous agent scope")
    schemas = []
    for server in set(scope.values()):
        for tool in (await clients[server].list_tools()).tools:
            if scope.get(tool.name) == server:
                schemas.append({"type": "function", "function": {
                    "name": tool.name, "description": tool.description or "",
                    "parameters": tool.input_schema}})
    if {s["function"]["name"] for s in schemas} != set(scope):
        raise RuntimeError("Required specialist tools are missing")
    model = llm.bind_tools(schemas)
    messages = [SystemMessage(content=instruction), HumanMessage(content=task)]
    evidence = []
    for _ in range(8):
        answer = await asyncio.wait_for(model.ainvoke(messages), timeout=75)
        messages.append(answer)
        if not answer.tool_calls:
            if not set(required) <= {e["tool"] for e in evidence}:
                raise RuntimeError("Specialist finished without the required MCP evidence")
            return {"summary": answer.content, "evidence": evidence}
        for call in answer.tool_calls:
            status = "success"
            try:
                server = scope.get(call["name"])
                if server is None:
                    raise RuntimeError("Tool is outside this specialist's scope")
                result = await campus_tool(clients, server, call["name"], call["args"])
                evidence.append({"server": server, "tool": call["name"], "arguments": call["args"], "result": result})
                content = json.dumps(result)
            except Exception as exc:
                status, content = "error", str(exc)
            messages.append(ToolMessage(content=content, tool_call_id=call["id"], status=status))
    raise RuntimeError("CampusOps specialist reached the eight-round limit")
