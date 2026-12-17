
def review_answer(gemini, model, question, execution_results):

    prompt = f"""
    You are a Critic Agent for an Enterprise Knowledge Assistant.

    Original user question:
    {question}

    Retrieved information:
    {execution_results}

    Your responsibilities:

    1. Check whether the retrieved information answers the question.
    2. Identify missing information.
    3. Do not invent facts.
    4. Do not claim unsupported information as true.
    5. Provide a clear final answer based only on retrieved information.

    If information is insufficient, clearly mention it.

    Return the final answer directly.
    """

    response = gemini.interactions.create(
        model=model,
        input=prompt
    )

    return response.output_text
