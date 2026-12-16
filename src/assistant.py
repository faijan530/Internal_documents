
import asyncio
import json
import os

from dotenv import load_dotenv
from google import genai

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from pathlib import Path


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

gemini = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

BASE_DIR = Path(__file__).resolve().parent.parent
SERVER_SCRIPT = BASE_DIR / "src" / "mcp_server.py"

server_params = StdioServerParameters(
    command=str(BASE_DIR / "venv" / "Scripts" / "python.exe"),
    args=[str(SERVER_SCRIPT)]
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("Connected to MCP Server!")

            mcp_tools = await session.list_tools()

            gemini_tools = []

            for tool in mcp_tools.tools:
                gemini_tools.append({
                    "type": "function",
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema
                })

            print("\nAvailable Tools:")

            for tool in mcp_tools.tools:
                print("-", tool.name)

            question = input("\nAsk your question: ")

            interaction = gemini.interactions.create(
                model=MODEL,
                input=question,
                tools=gemini_tools,
                system_instruction=(
                    "You are an Enterprise Knowledge Assistant. "
                    "Use the available MCP tools to answer questions "
                    "about the knowledge base. Do not invent document "
                    "information. If no relevant information is found, "
                    "say so clearly."
                )
            )

            for attempt in range(5):

                function_results = []

                for step in interaction.steps:

                    if step.type == "function_call":

                        tool_name = step.name
                        arguments = step.arguments or {}

                        print(f"\nGemini requested tool: {tool_name}")
                        print("Arguments:", arguments)

                        result = await session.call_tool(
                            tool_name,
                            arguments=arguments
                        )

                        result_text = "\n".join(
                            item.text
                            for item in result.content
                            if hasattr(item, "text")
                        )

                        if result.isError:
                            result_text = "Tool error: " + result_text

                        function_results.append({
                            "type": "function_result",
                            "call_id": step.id,
                            "name": tool_name,
                            "result": {
                                "content": result_text
                            }
                        })

                if not function_results:
                    print("\nAssistant Answer:\n")
                    print(interaction.output_text)
                    break

                interaction = gemini.interactions.create(
                    model=MODEL,
                    previous_interaction_id=interaction.id,
                    tools=gemini_tools,
                    input=function_results
                )

            else:
                print("Maximum tool-call attempts reached.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        gemini.close()
