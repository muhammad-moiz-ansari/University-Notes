"""CampusOps operations MCP: in-memory simulations; no email, payment, DB, or log files."""
import json
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("campus_operations")
TICKETS, OUTBOX, REFUNDS = [], [], []

def email_fields(to, subject, body):
    if "@" not in to or not subject.strip() or not body.strip():
        raise ToolError("Provide a recipient containing @ and a nonempty subject/body")

@mcp.tool()
def draft_email(to: str, subject: str, body: str) -> dict:
    """Return an email draft without sending it or saving a file."""
    email_fields(to, subject, body)
    return {"to": to, "subject": subject, "body": body, "status": "draft", "simulated": True}

@mcp.tool()
def send_email(to: str, subject: str, body: str, approved: bool = False) -> dict:
    """Simulate sending into this process's memory only; software must supply human approval."""
    email_fields(to, subject, body)
    if approved is not True:
        raise ToolError("Human approval is required before send_email")
    message = {"email_id": len(OUTBOX)+1, "to": to, "subject": subject, "body": body,
               "status": "sent_simulated", "simulated": True}
    OUTBOX.append(message)
    return message

@mcp.tool()
def create_support_ticket(student_id: str, issue: str) -> dict:
    """Create a simulated IT ticket in memory; this is a classroom side effect, not a real helpdesk call."""
    if not student_id.strip() or not issue.strip():
        raise ToolError("student_id and issue must not be empty")
    ticket = {"ticket_id": len(TICKETS)+1, "student_id": student_id, "issue": issue,
              "status": "open_simulated", "simulated": True}
    TICKETS.append(ticket)
    return ticket

@mcp.tool()
def request_fee_refund(student_id: str, amount: float, approved: bool = False) -> dict:
    """Simulate an approval-gated refund request in memory; no money is transferred."""
    import math
    if not student_id.strip() or not math.isfinite(amount) or amount <= 0:
        raise ToolError("Provide a student ID and a positive finite amount")
    if approved is not True:
        raise ToolError("Human approval is required before request_fee_refund")
    request = {"student_id": student_id, "amount": amount, "status": "submitted_simulated", "simulated": True}
    REFUNDS.append(request)
    return request

@mcp.resource("campus://operations")
def operations() -> str:
    """Read this server process's simulated tickets, email outbox, and refund requests."""
    return json.dumps({"tickets": TICKETS, "outbox": OUTBOX, "refunds": REFUNDS})

if __name__ == "__main__":
    mcp.run(transport="stdio")
