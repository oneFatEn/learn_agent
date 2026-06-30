import os

from dotenv import load_dotenv
from openai import Omit, OpenAI, omit

load_dotenv()

_client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_BASE_URL"),
)


def chat(messages, tools: list | Omit = omit):
    resp = _client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=messages,
        tools=tools,
    )
    return resp.choices[0].message
