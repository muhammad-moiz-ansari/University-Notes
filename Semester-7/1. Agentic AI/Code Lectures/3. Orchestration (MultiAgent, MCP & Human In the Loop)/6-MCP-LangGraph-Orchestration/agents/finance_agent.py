"""Finance specialist: fee status and policy; receives Academic's earlier findings."""
import json
from .campus_base import scripted_calls, run_campus_agent

SCOPE = {"get_fee_status": "student", "search_fast_policy": "knowledge"}

async def finance_agent(state, clients, llm=None):
    academic = state["results"].get("academic", {}).get("summary", "Academic specialist was not requested.")
    if llm is not None:
        task = json.dumps({"request": state["request"], "student_id": state["student_id"],
                           "profile": state["profile"], "academic_handoff": academic})
        return await run_campus_agent(llm, clients, SCOPE,
            "You are the Finance specialist. Check fee status and retrieve fictional fee policy. "
            "Use the Academic handoff for context. Do not grant clearance or request a refund.",
            task, required=set(SCOPE))
    evidence = await scripted_calls(clients, [
        ("student", "get_fee_status", {"student_id": state["student_id"]}),
        ("knowledge", "search_fast_policy", {"query": "fee balance refund", "top_k": 2}),
    ])
    fee = evidence[0]["result"]
    return {"summary": f"Demo fee status: {fee['fee_status']}; balance {fee['balance']} currency units. Finance review is separate from academic eligibility.",
            "received_from_academic": academic, "evidence": evidence}
