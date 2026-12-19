"""Academic specialist: attendance, assignment deadline, date, and policy evidence."""
import json
from .campus_base import scripted_calls, run_campus_agent

SCOPE = {"get_attendance": "student", "get_current_date": "student",
         "get_assignment_deadline": "student", "search_policy": "knowledge"}

async def academic_agent(state, clients, llm=None):
    prompt = await clients["knowledge"].get_prompt(
        "grounded_policy_answer", arguments={"question": state["request"]})
    instruction = "\n".join(m.content.text for m in prompt.messages)
    instruction += " You are the Academic specialist. Check attendance, date, assignment deadline, and policy before replying."
    if llm is not None:
        task = json.dumps({k: state[k] for k in ("request", "student_id", "course_code", "assignment_id", "profile")})
        return await run_campus_agent(llm, clients, SCOPE, instruction, task, required=set(SCOPE))
    evidence = await scripted_calls(clients, [
        ("student", "get_current_date", {}),
        ("student", "get_assignment_deadline", {"assignment_id": state["assignment_id"]}),
        ("student", "get_attendance", {"student_id": state["student_id"], "course_code": state["course_code"]}),
        ("knowledge", "search_policy", {"query": "attendance final exam late assignment"}),
    ])
    today, deadline, attendance, policy = [e["result"] for e in evidence]
    rule = next(p for p in policy["results"] if p["id"] == "attendance")
    eligible = attendance["percentage"] >= rule["minimum_percentage"]
    late = today["date"] > deadline["deadline"]
    summary = (f"Demo attendance {attendance['percentage']}%; sample threshold {rule['minimum_percentage']}%. "
               f"Meets sample attendance rule: {eligible}. Assignment due {deadline['deadline']}; "
               f"server date {today['date']}; deadline passed: {late}. These are fictional rules; contact the instructor.")
    return {"summary": summary, "evidence": evidence}
