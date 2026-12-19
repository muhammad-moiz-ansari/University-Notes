"""RAG MCP server: exposes the Pakistani criminal-laws vector store as one search tool.
The notebook starts this file automatically over stdio (same pattern as the other MCP servers).
Works with MCP SDK v1 (FastMCP) and v2 (MCPServer)."""
import os
import sys
import contextlib
from pathlib import Path

try:                                             # MCP SDK v2
    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError
    mcp = MCPServer("rag_laws")
except ImportError:                              # MCP SDK v1
    from mcp.server.fastmcp import FastMCP
    from mcp.server.fastmcp.exceptions import ToolError
    mcp = FastMCP("rag_laws")

BASE = Path(__file__).resolve().parent
# the notebook passes its own PERSIST_DIR / COLLECTION, so both always use the same index
PERSIST_DIR = os.environ.get("RAG_PERSIST_DIR", str(BASE / "VectorDB" / "chroma_db"))
COLLECTION = os.environ.get("RAG_COLLECTION", "rag_notebook")
_store = None


def store():
    """Load the saved Chroma index once. Anything printed while loading goes to stderr,
    because stdout carries the MCP protocol."""
    global _store
    if _store is None:
        with contextlib.redirect_stdout(sys.stderr):
            from langchain_huggingface import HuggingFaceEmbeddings
            from langchain_chroma import Chroma
            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2",
                show_progress=False,
            )
            _store = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings,
                            collection_name=COLLECTION)
    return _store


@mcp.tool()
def search_laws(query: str, k: int = 4) -> dict:
    """Search the vector database of Pakistani criminal laws (Acts and Ordinances).
    Use a short, specific query with legal terms. Returns the closest chunks with Act name and page.
    Call it again with a different query for each part of a multi-part question."""
    if not query.strip():
        raise ToolError("query must not be empty")
    if not 1 <= k <= 8:
        raise ToolError("k must be between 1 and 8")
    with contextlib.redirect_stdout(sys.stderr):
        hits = store().similarity_search_with_score(query, k=k)
    results = []
    for doc, score in hits:
        source = str(doc.metadata.get("source", "")).replace("\\", "/")
        page = doc.metadata.get("page")
        results.append({
            "act": Path(source).name,
            "page": page + 1 if isinstance(page, int) else None,
            "distance": round(float(score), 3),
            "text": " ".join(doc.page_content.split())[:900],
        })
    return {"query": query, "results": results}


if __name__ == "__main__":
    mcp.run(transport="stdio")
