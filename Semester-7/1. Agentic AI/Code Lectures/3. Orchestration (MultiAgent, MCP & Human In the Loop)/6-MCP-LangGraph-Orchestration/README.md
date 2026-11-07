# MCP → LangGraph → CampusOps

Open `Orchestrator.ipynb` and teach from top to bottom. The complete MCP lesson comes first, followed by a gradual LangGraph tutorial, preserved calculator/weather specialists, and CampusOps Academic/Finance/IT orchestration.

## Open Jupyter here

```powershell
cd "C:\Users\Owais\Courses\Agentic-AI\6-MCP-LangGraph-Orchestration"
& "$env:LOCALAPPDATA\Python\pythoncore-3.14-64\python.exe" -m notebook --notebook-dir="$PWD"
```

Choose Python 3.14 (MCP Lab). Run the first cell, start its printed ONE-LINE HTTP command in a second PowerShell terminal, then continue. Change MCP_HTTP_PORT in that cell if needed. This HTTP server accepts --port, not --mode. All stdio servers start automatically. No PS1, container, or new environment is needed.

Set RUN_AI=True only when you want paid Claude calls. Enter the key privately; never paste it into a saved cell. Default mode uses actual MCP operations with scripted specialist decisions. Both modes use a rule-based orchestrator. Separate instructions, conversations, and tool scopes define the optional AI specialists.

## Files and responsibilities

| File | Purpose |
|---|---|
| Orchestrator.ipynb | Main lecture and executable demonstrations; short Markdown before every code cell |
| server/local_server.py | Original stdio calculator server |
| server/http_server.py | Original HTTP school/weather server and event report prompt |
| server/student_server.py | Synthetic profiles, attendance, fees, current date, and deadline tools |
| server/knowledge_server.py | Fictional policy search, source listing, policy resource, and grounding prompt |
| server/operations_server.py | In-memory draft/email/ticket/refund simulations with approval checks |
| agents/base.py | Original math/weather scoped AI tool loop |
| agents/math_agent.py, weather_agent.py, report_agent.py | Preserved event briefing specialists |
| agents/campus_base.py | Scoped multi-server AI tool loop and MCP result decoding |
| agents/academic_agent.py | Attendance/date/deadline/policy specialist |
| agents/finance_agent.py | Fee/policy specialist that receives Academic findings |
| agents/it_agent.py | Profile/ticket specialist that receives earlier findings |
| assets/ | Verified graph diagrams generated from the actual compiled graphs; offline display fallbacks |
| LESSON_REQUEST.md | Clear written specification and source interpretation |
| backups/Orchestrator_before_CampusOps.ipynb | Prior lesson preserved with outputs and exposed credentials removed |
| requirements.txt | Packages for the existing Python installation |

## Graphs and memory

The notebook uses get_graph().draw_mermaid() and get_graph().draw_mermaid_png(), displayed with IPython Image. PNG rendering uses the online Mermaid renderer; verified bundled images provide an offline fallback. Changed graph topology should be regenerated while online. Diagrams contain node names/edges, not student request contents.

CampusOps graph state carries results and handoffs between specialists. InMemorySaver demonstrates approval pause/resume within the same kernel; it is not durable production storage. Client objects are held outside state. Each operations server process has its own temporary tickets/outbox/refunds, discarded on exit. No DB, runtime logs, network email, payments, or real student records are used.

## Sources and limitations

Lecture 7 pages 51–56 support MCP teaching; page 62 provides date/deadline/policy/draft/send tools. The attached PDF does not include CampusOps. The existing CampusOps project supplies the Academic, Finance, and IT roles and remaining tool names. Policy fixtures here are explicitly fictional and search is keyword based. The compatibility name search_fast_policy does not mean official FAST policy retrieval. Approval is enforced by the teaching orchestrator and local server check; production would need authenticated authorization and durable/idempotent execution.

Official LangGraph documentation: https://docs.langchain.com/oss/python/langgraph/graph-api and https://docs.langchain.com/oss/python/langgraph/interrupts

See the final notebook cell for the full teaching order. Stop the HTTP terminal with Ctrl+C. Python cache creation is disabled in the notebook; Jupyter can still create its own ignored checkpoints.

## Verified behavior

The final 53-code-cell notebook passed end to end in the existing Python 3.14 MCP Lab Jupyter kernel. All 11 original MCP sections remain. Both original transports and all three CampusOps servers were exercised. Seven graph PNGs were rendered with the official graph representation and visually checked. Verified full CampusOps handoffs, fee-only and unsupported routes, unknown students, continued work after a specialist error, required tool evidence, autonomous tool scopes, approval pause/cancellation, simulated approved email and refund, and invalid/unapproved tool rejection. Optional AI loops were tested with an offline model double and real MCP calls; no paid Claude calls were made. Dependency check reports no broken requirements.

## Share HTTP MCP on Wi-Fi

The HTTP server defaults to 127.0.0.1 (this computer only). For a classroom LAN demo, launch it with --host 0.0.0.0 --port 8001. Other devices use http://YOUR_WIFI_IPV4:8001/mcp in an MCP client; use ipconfig to find the current address. Windows Firewall and Wi-Fi client isolation can prevent access. This demo has no authentication, so reachable users can call its exposed capabilities. The stdio servers remain local. No firewall settings are changed by this project.
