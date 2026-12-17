
import json


def create_plan(gemini, model, question):

    prompt = f"""
    You are a Planner Agent.

    Analyse the user's question and create a plan.

    Available MCP tools:

    1. search_knowledge(query)
    2. get_document(filename)
    3. list_documents()

    User question:
    {question}

    Return ONLY valid JSON:

    {{
        "tasks": [
            {{
                "tool": "search_knowledge",
                "arguments": {{
                    "query": "backend standards"
                }},
                "purpose": "Find backend development standards"
            }}
        ]
    }}

    Use only available tools.
    Do not invent filenames.
    """

    response = gemini.interactions.create(
        model=model,
        input=prompt
    )

    raw_output = response.output_text.strip()

    if raw_output.startswith("```"):
        raw_output = raw_output.split("\n", 1)[1]
        raw_output = raw_output.rsplit("```", 1)[0]

    return json.loads(raw_output)
