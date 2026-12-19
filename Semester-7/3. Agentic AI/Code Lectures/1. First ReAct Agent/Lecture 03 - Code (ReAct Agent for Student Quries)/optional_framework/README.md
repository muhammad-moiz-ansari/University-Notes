# Optional framework extension

Complete the manual lab first. This extension expresses the same read-only cycle with LangGraph so students can identify what the framework is managing.

| Manual implementation | LangGraph equivalent |
|---|---|
| State dictionary | `GraphState` |
| `for` loop | Graph edges and cycle |
| Model invocation | `model_decision` node |
| Tool dispatcher | `tool_execution` node |
| `if decision == final` | Conditional edge to `END` |
| Maximum steps | `route()` boundary |

Install the optional dependency and run from the main lab directory:

```powershell
python -m pip install -r optional_framework/requirements.txt
python optional_framework/langgraph_agent.py
```

The extension intentionally permits only read-only tools. Approval workflows remain in the manual implementation so the policy boundary stays visible.
