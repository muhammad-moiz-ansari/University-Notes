"""HTTP school and simulated weather server. Run: python -B http_server.py"""
import argparse
import json
from typing import Annotated
from pydantic import Field
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError, ResourceError

mcp = MCPServer("http_school_weather")

STUDENTS = {
    "ali": {"grade": "A+", "age": 20, "course": "AI"},
    "sara": {"grade": "B+", "age": 22, "course": "Python"},
    "ahmed": {"grade": "A", "age": 21, "course": "Data Science"},
    "zara": {"grade": "B", "age": 20, "course": "AI"},
}

WEATHER = {
    "karachi": "34 C, warm and sunny",
    "lahore": "32 C, sunny",
    "london": "12 C, cloudy with light rain",
    "tokyo": "26 C, humid and warm",
    "dubai": "38 C, hot and sunny",
}

def clean_name(value: str) -> str:
    name = value.strip().casefold()
    if not name:
        raise ToolError("Name must not be empty")
    return name

@mcp.tool()
def get_student_grade(student_name: str) -> dict:
    """Look up a fictional student's recorded grade; unknown students cause an error."""
    key = clean_name(student_name)
    if key not in STUDENTS:
        raise ToolError(f"Student {student_name!r} not found")
    return {"student": key.title(), "grade": STUDENTS[key]["grade"]}

@mcp.tool()
def get_current_weather(city: str) -> dict:
    """Return simulated classroom weather data, never live observations."""
    key = clean_name(city)
    if key not in WEATHER:
        raise ToolError(f"No simulated weather for {city!r}")
    return {"city": key.title(), "conditions": WEATHER[key], "simulated": True}

@mcp.tool()
def get_weather_forecast(
    city: str, days: Annotated[int, Field(ge=1, le=7)]
) -> dict:
    """Return a simulated forecast for a supported city and 1 through 7 days."""
    key = clean_name(city)
    if key not in WEATHER:
        raise ToolError(f"No simulated weather for {city!r}")
    return {
        "city": key.title(), "days": days, "simulated": True,
        "forecast": "Mostly sunny with some clouds; 15 C to 25 C (sample only).",
    }

@mcp.resource("resource://school-info")
def school_info() -> str:
    """Fictional school information used as model context."""
    return "Punjab AI Academy (fictional). Location: Lahore. Courses: Python, AI, MCP."

@mcp.resource("resource://class-schedule")
def class_schedule() -> str:
    """Fictional weekly class schedule."""
    return "Monday: Python 09:00. Wednesday: AI 11:00. Thursday: MCP 09:00."

@mcp.resource("resource://student/{name}")
def student_record(name: str) -> str:
    """Read a fictional student record by a concrete student URI."""
    key = name.strip().casefold()
    if not key or key not in STUDENTS:
        raise ResourceError(f"Student {name!r} not found")
    return json.dumps({"name": key.title(), **STUDENTS[key]})

@mcp.prompt()
def explain_concept(concept: str) -> str:
    """Prepare beginner-friendly instructions for explaining a concept."""
    return (
        f"Explain {concept!r} to a beginner using one everyday analogy. "
        "Use at most five sentences and distinguish the model from its tools."
    )

@mcp.prompt()
def grade_report(student_name: str, grade: str) -> str:
    """Prepare a supportive report using a grade already obtained from records."""
    return (
        f"Write a short supportive report for {student_name!r}, recorded grade {grade!r}. "
        "Use only that grade. Include one study suggestion without inventing weaknesses."
    )

@mcp.prompt()
def debug_code(code: str, error: str) -> str:
    """Prepare instructions to explain and repair a Python error."""
    return (
        f"Explain the error, provide corrected Python, and explain the change.\n"
        f"Code:\n```python\n{code}\n```\nError:\n{error}"
    )

@mcp.prompt()
def event_briefing(request: str) -> str:
    """Instructions for composing an event report from specialist evidence."""
    return (
        f"Write a short event briefing for: {request}. "
        "Use only supplied specialist evidence and the sample schedule. "
        "State missing results and errors. Weather and schedule are fictional classroom data. "
        "Do not claim the weather is live or that the event is booked."
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", help="Use 0.0.0.0 to share on your local network")
    parser.add_argument("--port", type=int, default=8001)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535")
    mcp.run(transport="streamable-http", host=args.host, port=args.port)
