import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

# 引入环境变量
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)

messages: list[ChatCompletionMessageParam] = [{"role": "system", "content": "你是助手"}]
print("开始对话 (输入 quit/exit/q 退出)\n")

while True:
    user_input = input("你: ")
    assistant_output = ""
    if user_input.strip().lower() in ("quit", "exit", "q"):
        break

    print("ds:", end="")
    messages.append({"role": "user", "content": user_input})

    stream = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=messages,
        stream=True,
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content or ""
        print(chunk.choices[0].delta.content or "", end="", flush=True)
        assistant_output = assistant_output + content

    print("\n")

    messages.append({"role": "assistant", "content": assistant_output})
