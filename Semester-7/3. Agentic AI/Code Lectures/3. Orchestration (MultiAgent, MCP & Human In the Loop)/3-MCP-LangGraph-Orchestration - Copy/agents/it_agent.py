"""IT specialist: profile and simulated support ticket; receives preceding findings."""
import json
from .campus_base import scripted_calls, run_campus_agent

SCOPE = {"get_student_profile": "student", "create_support_ticket": "operations"}

async def it_agent(state, clients, llm=None):
    preceding = {name: r["summary"] for name, r in state["results"].items()}
    if llm is not None:
        task = json.dumps({"request": state["request"], "student_id": state["student_id"], "handoffs": preceding})
        return await run_campus_agent(llm, clients, SCOPE,
            "You are the IT specialist. Inspect the synthetic account and create one simulated ticket for this help request. "
            "Include relevant Academic/Finance findings as context, but do not change fees, grades, or accounts.",
            task, required=set(SCOPE))
    evidence = await scripted_calls(clients, [
        ("student", "get_student_profile", {"student_id": state["student_id"]}),
        ("operations", "create_support_ticket", {"student_id": state["student_id"],
            "issue": state["request"] + "\nPrevious specialist findings: " + json.dumps(preceding)}),
    ])
    profile, ticket = [e["result"] for e in evidence]
    return {"summary": f"Demo account: {profile['account_status']}. Created simulated IT ticket #{ticket['ticket_id']}; account was not modified.",
            "received_handoffs": preceding, "evidence": evidence}
