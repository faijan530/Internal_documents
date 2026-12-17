
import os
import sys
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agents.planner import create_plan
from agents.executor import execute_plan
from agents.critic import review_answer


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"

SERVER_SCRIPT = BASE_DIR / "src" / "mcp_server.py"


async def _run_assistant(question):

    if not API_KEY:
        raise ValueError("GEMINI_API_KEY not found in .env")

    gemini = genai.Client(api_key=API_KEY)

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_SCRIPT)]
    )

    try:
        async with stdio_client(server_params) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                plan = create_plan(
                    gemini,
                    MODEL,
                    question
                )

                allowed_tools = {
                    "search_knowledge",
                    "get_document",
                    "list_documents"
                }

                tasks = plan.get("tasks")

                if not isinstance(tasks, list) or not tasks:
                    raise ValueError("Planner generated an empty or invalid plan.")

                if len(tasks) > 5:
                    raise ValueError("Planner generated too many tasks.")

                for task in tasks:
                    if task.get("tool") not in allowed_tools:
                        raise ValueError(
                            f"Unsupported MCP tool: {task.get('tool')}"
                        )

                results = await execute_plan(
                    session,
                    plan
                )

                answer = review_answer(
                    gemini,
                    MODEL,
                    question,
                    results
                )

                return {
                    "plan": plan,
                    "results": results,
                    "answer": answer
                }

    finally:
        gemini.close()


def ask_question(question):
    return asyncio.run(_run_assistant(question))
