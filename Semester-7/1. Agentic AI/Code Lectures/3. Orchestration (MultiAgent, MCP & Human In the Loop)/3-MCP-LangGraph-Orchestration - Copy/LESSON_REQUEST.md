# Clear specification for this lesson

Expand the existing Orchestrator notebook into a lecturer-friendly progression from MCP to LangGraph and CampusOps. Keep the existing folder and preserve its calculator, weather, and report agents. Keep all compulsory MCP demonstrations before introducing LangGraph.

## Required teaching order

1. Tools, function calling, and MCP: both original transports, capability discovery, tool calls, resources, prompts, errors, optional Claude function calling, and concurrent server calls.
2. Why MCP alone does not orchestrate an application: workflow, routing, and shared state.
3. LangGraph basics in small code cells: imports, state definition, one node, edges, compile, invoke, print graph source, and display a graph image using LangGraph's graph representation.
4. A simple two-node graph; inspect streamed updates.
5. A conditional-routing graph; demonstrate both decisions.
6. MCP-backed graph nodes using the original calculator and weather servers; preserve the earlier specialist example.
7. CampusOps multi-agent orchestration with Academic, Finance, and IT specialists. Agents communicate through shared findings and handoff records, and access scoped MCP tools.
8. Lecture 7's date, assignment deadline, policy search, email draft, and approval-gated send tools. Include the existing CampusOps profile, attendance, fee, ticket, policy-source, and refund tools.
9. A complete end-to-end CampusOps run, alternate routes, missing data, and a human approval pause/resume demonstration.

## Presentation and runtime

Use short, plain Markdown before every code cell. Render actual graph images at each major graph example. Keep server files under server/ and specialist code under agents/. Use the existing Python/Jupyter installation; do not introduce PS1 scripts, containers, or a new environment. Use no-key scripted mode for predictable teaching and optional Claude for actual AI specialists. Label fictional data, scripted decisions, and simulated side effects clearly. Do not save credentials or runtime log files. Verify both MCP transports, branch behavior, handoffs, approval rejection/cancellation, and simulated approved effects.

## Source interpretation

The supplied Lecture 7 PDF pages 51–56 explain MCP and page 62 specifies the controlled student-assistant tools. That PDF does not contain a CampusOps slide. Academic/Finance/IT roles and additional tool names come from the existing campusops_ai_final_simple project. This version uses fictional policy fixtures rather than claiming to retrieve official FAST rules.
