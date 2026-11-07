"""Local math MCP server. The notebook launches this automatically over stdio."""
import math
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("local_math")

def finite_result(value: float) -> float:
    if not math.isfinite(value):
        raise ToolError("Inputs and result must be finite numbers")
    return value

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two finite numbers. Use this for the addition step of a calculation."""
    finite_result(a)
    finite_result(b)
    return finite_result(a + b)

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a; argument order matters."""
    finite_result(a)
    finite_result(b)
    return finite_result(a - b)

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two finite numbers and return their product."""
    finite_result(a)
    finite_result(b)
    return finite_result(a * b)

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by nonzero b. Zero denominators produce a tool error."""
    finite_result(a)
    finite_result(b)
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return finite_result(a / b)

if __name__ == "__main__":
    mcp.run(transport="stdio")
