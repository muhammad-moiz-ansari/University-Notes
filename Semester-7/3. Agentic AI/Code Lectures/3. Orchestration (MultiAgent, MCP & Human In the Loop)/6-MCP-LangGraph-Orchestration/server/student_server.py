"""CampusOps student MCP: synthetic in-memory records; started over stdio."""
import json
from datetime import date
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError, ResourceError

mcp = MCPServer("campus_student")
STUDENTS = {
    "S001": {"student_id": "S001", "name": "Ali", "account_status": "locked", "fee_status": "unpaid", "balance": 12000},
    "S002": {"student_id": "S002", "name": "Sara", "account_status": "active", "fee_status": "paid", "balance": 0},
}
ATTENDANCE = {("S001", "AI4015"): 72, ("S002", "AI4015"): 92}
DEADLINES = {"MCP-LAB": {"assignment_id": "MCP-LAB", "deadline": "2026-10-07", "course": "AI4015", "sample": True}}

def student(student_id):
    if student_id not in STUDENTS:
        raise ToolError(f"Unknown synthetic student: {student_id}")
    return STUDENTS[student_id]

@mcp.tool()
def get_current_date() -> dict:
    """Read the server computer's current date; useful before checking a deadline."""
    return {"date": date.today().isoformat(), "source": "server computer date"}

@mcp.tool()
def get_assignment_deadline(assignment_id: str) -> dict:
    """Read the fixed classroom deadline for an assignment, not a real LMS."""
    if assignment_id not in DEADLINES:
        raise ToolError(f"Unknown demo assignment: {assignment_id}")
    return DEADLINES[assignment_id]

@mcp.tool()
def get_student_profile(student_id: str) -> dict:
    """Look up a synthetic student's identity and account status."""
    row = student(student_id)
    return {k: row[k] for k in ("student_id", "name", "account_status")}

@mcp.tool()
def get_attendance(student_id: str, course_code: str) -> dict:
    """Read a synthetic attendance percentage for a course."""
    student(student_id)
    key = (student_id, course_code)
    if key not in ATTENDANCE:
        raise ToolError(f"No demo attendance for {student_id}/{course_code}")
    return {"student_id": student_id, "course_code": course_code, "percentage": ATTENDANCE[key], "sample": True}

@mcp.tool()
def get_fee_status(student_id: str) -> dict:
    """Read a synthetic fee balance without changing it."""
    row = student(student_id)
    return {k: row[k] for k in ("student_id", "fee_status", "balance")}

@mcp.resource("campus://student/{student_id}")
def student_record(student_id: str) -> str:
    """Read the synthetic student profile as an MCP resource."""
    if student_id not in STUDENTS:
        raise ResourceError(f"Unknown synthetic student: {student_id}")
    return json.dumps(STUDENTS[student_id])

if __name__ == "__main__":
    mcp.run(transport="stdio")
