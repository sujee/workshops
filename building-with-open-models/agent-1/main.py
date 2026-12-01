"""A very small Deep Agent, using the LangChain Deep Agents SDK.

Usage:
    uv run main.py
    uv run main.py "What is 21 + 21? Use the add tool."
"""

import os
import sys

from deepagents import create_deep_agent
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    sys.exit("OPENAI_API_KEY is missing. Copy .env.sample to .env and add your key.")

# The workshop uses OpenRouter, which speaks the OpenAI API.
model = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "nvidia/nemotron-3.5-lightning:free"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1"),
    api_key=api_key,
    temperature=0,
)


def add(a: float, b: float) -> float:
    """Add two numbers and return the sum."""
    return a + b


agent = create_deep_agent(
    model=model,
    tools=[add],
    system_prompt=(
        "You are a helpful assistant. "
        "Use the tools when they are useful, then answer briefly."
    ),
)

def main():
    question = " ".join(sys.argv[1:]) or "What is 21 + 21? Use the add tool."

    result = agent.invoke({"messages": [{"role": "user", "content": question}]})

    print("Question:", question)
    print("Answer:", result["messages"][-1].content)


if __name__ == "__main__":
    main()
