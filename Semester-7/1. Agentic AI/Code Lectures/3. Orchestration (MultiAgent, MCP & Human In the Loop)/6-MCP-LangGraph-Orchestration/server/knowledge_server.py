"""CampusOps knowledge MCP: searchable classroom policy fixtures, not official FAST rules."""
import json
import re
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("campus_knowledge")
POLICIES = [
    {"id": "attendance", "title": "Demo attendance rule", "text": "In this fictional course, attendance of at least 75 percent is required for the final exam.", "minimum_percentage": 75},
    {"id": "late", "title": "Demo late assignment rule", "text": "For a late assignment, contact the instructor. An email draft does not grant an extension."},
    {"id": "fees", "title": "Demo fee rule", "text": "An unpaid fee balance requires Finance review. Refund requests need explicit approval."},
    {"id": "account", "title": "Demo IT rule", "text": "A locked LMS account should be referred to IT through a support ticket."},
]
for item in POLICIES:
    item.update({"source": "Bundled fictional classroom policy", "official": False})

def search(query, top_k):
    words = set(re.findall(r"[a-z]+", query.casefold()))
    ranked = []
    for policy in POLICIES:
        tokens = set(re.findall(r"[a-z]+", (policy["id"] + " " + policy["title"] + " " + policy["text"]).casefold()))
        score = len(words & tokens)
        if score:
            ranked.append((score, policy))
    ranked.sort(key=lambda row: row[0], reverse=True)
    return {"query": query, "results": [dict(policy, score=score) for score, policy in ranked[:top_k]], "retrieval": "keyword matching of demo fixtures"}

@mcp.tool()
def search_policy(query: str) -> dict:
    """Search fictional policy snippets by keyword. This is not semantic RAG."""
    return search(query, 4)

@mcp.tool()
def search_fast_policy(query: str, top_k: int = 4) -> dict:
    """CampusOps-compatible tool name; returns explicitly fictional fixtures, NOT official FAST policy."""
    if not 1 <= top_k <= 4:
        raise ToolError("top_k must be between 1 and 4")
    return search(query, top_k)

@mcp.tool()
def list_knowledge_sources() -> dict:
    """List the single bundled classroom policy source and its status."""
    return {"sources": [{"title": "CampusOps demo policy fixtures", "official": False}]}

@mcp.resource("campus://policies")
def policies() -> str:
    """Read all fictional classroom policy snippets."""
    return json.dumps(POLICIES)

@mcp.prompt()
def grounded_policy_answer(question: str) -> str:
    """Prepare instructions to ground a reply in retrieved policy evidence."""
    return (
        f"Answer this question using only supplied tool evidence: {question}. "
        "Identify the source as a fictional classroom fixture. Do not call it an official FAST rule. "
        "Say when evidence is missing. Never infer that an email grants permission."
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")
