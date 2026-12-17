
async def execute_plan(session, plan):

    results = []

    for task in plan["tasks"]:

        tool_name = task["tool"]
        arguments = task.get("arguments", {})

        print(f"\nExecuting: {tool_name}")
        print("Purpose:", task["purpose"])

        result = await session.call_tool(
            tool_name,
            arguments=arguments
        )

        if result.isError:
            output = "Tool execution failed."
        else:
            output = "\n".join(
                item.text
                for item in result.content
                if hasattr(item, "text")
            )

        results.append({
            "tool": tool_name,
            "purpose": task["purpose"],
            "output": output
        })

    return results
