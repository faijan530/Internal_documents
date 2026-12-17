
import asyncio
import os

from pathlib import Path
from dotenv import load_dotenv
from google import genai

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agents.planner import create_plan
from agents.executor import execute_plan
from agents.critic import review_answer


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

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

            question = input("\nAsk your question: ")

            print("\n--- PLANNER AGENT ---")

            plan = create_plan(
                gemini,
                MODEL,
                question
            )

            print(plan)

            print("\n--- EXECUTOR AGENT ---")

            results = await execute_plan(
                session,
                plan
            )

            print("\n--- CRITIC AGENT ---")

            answer = review_answer(
                gemini,
                MODEL,
                question,
                results
            )

            print("\n--- FINAL ANSWER ---")
            print(answer)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        gemini.close()
