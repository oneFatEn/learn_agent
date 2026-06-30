import json

from ..tools import TOOL_FUNCS, TOOLS
from .llm_client import chat


def run(user_input: str) -> str:
    messages = [
        {"role": "system", "content": "你是一个助手"},
        {"role": "user", "content": user_input},
    ]
    while True:
        response = chat(messages, tools=TOOLS)

        messages.append(
            {
                "role": "assistant",
                "content": response.content or "",
                "tool_calls": response.tool_calls,
            }
        )
        if not response.tool_calls:
            return response.content
        for tool_call in response.tool_calls:
            args = json.loads(tool_call.function.arguments)
            result = TOOL_FUNCS[tool_call.function.name](**args)
            print(f"[tool] {tool_call.function.name}({args}) -> {result[:60]}...")
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )
    return ""


if __name__ == "__main__":
    print(run("读一下 src/tools/readFile.py 这个代码文件干什么了"))
