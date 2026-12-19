# Curated trace outcomes

Run `python evaluate.py` to generate complete JSONL evidence. The deliberate scenarios should end as follows:

| Scenario | Expected termination | Key evidence |
|---|---|---|
| Normal late-policy task | `goal_completed` | `search_policy → calculator → final` |
| Unknown tool | `tool_failure_budget_exceeded` | Unknown/unauthorized tool rejected |
| Fail-once tool | `goal_completed` | One failed attempt and one retry |
| Repeated loop | `max_steps` | Same tool repeated until the step budget |
| No approval handler | `approval_required` | Side effect not executed |
| Human rejects | `approval_rejected` | Side effect not executed |
| Human approves | `goal_completed` | Approved request executed |

The runtime log directory is intentionally distributed empty so each student sees only their own evidence.
