
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent.parent
SERVER_SCRIPT = BASE_DIR / "src" / "mcp_server.py"

server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(SERVER_SCRIPT)]
)

async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\nConnected to MCP Server!")

            tools_result = await session.list_tools()

            print("\nAvailable MCP Tools:\n")

            for tool in tools_result.tools:
                print(f"- {tool.name}")
                print(f"  Description: {tool.description}")

            query = input("\nEnter your search query: ")

            result = await session.call_tool(
                "search_knowledge",
                arguments={"query": query}
            )

            print("\nSearch Results:\n")

            if result.isError:
                print("Tool execution failed.")
            else:
                for item in result.content:
                    if hasattr(item, "text"):
                        print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
