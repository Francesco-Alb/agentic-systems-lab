import os

from dotenv import load_dotenv
from smolagents import OpenAIModel

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY was not found. Check your .env file.")

model = OpenAIModel(
    model_id="openai/gpt-oss-20b",
    api_base="https://api.groq.com/openai/v1",
    api_key=api_key,
)

messages = [
    {
        "role": "user",
        "content": "In one sentence, explain what an AI agent is.",
    }
]

response = model.generate(messages=messages)

print(response.content)
