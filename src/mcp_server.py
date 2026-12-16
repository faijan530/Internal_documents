
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from retriever import search_documents


server = FastMCP("Enterprise Knowledge Assistant")


@server.tool()
def search_knowledge(query: str) -> list:
    """
    Search the knowledge base using keywords.

    Args:
        query: Search query provided by the user.
    """
    results = search_documents(query)

    return results


@server.tool()
def get_document(filename: str) -> str:
    """
    Retrieve the complete content of a specific document.
    """
    knowledge_base = (
        Path(__file__).resolve().parent.parent / "knowledge_base"
    )

    if Path(filename).name != filename or not filename.endswith(".md"):
        return "Invalid document filename."

    file_path = knowledge_base / filename

    if not file_path.is_file():
        return f"Document not found: {filename}"

    return file_path.read_text(encoding="utf-8")


@server.tool()
def list_documents() -> list:
    """
    Return the names of all available knowledge base documents.
    """
    knowledge_base = (
        Path(__file__).resolve().parent.parent / "knowledge_base"
    )

    documents = list(knowledge_base.glob("*.md"))

    return [document.name for document in documents]


if __name__ == "__main__":
    server.run(transport="stdio")
