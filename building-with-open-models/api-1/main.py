"""Very small generic OpenAI API example.

Usage:
    uv run main.py
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    sys.exit("OPENAI_API_KEY is missing. Copy .env.sample to .env and add your key.")

model = os.getenv("OPENAI_MODEL", "nvidia/nemotron-3.5-lightning:free")
base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")

client = OpenAI(api_key=api_key, base_url=base_url)

messages = []


def ask(question):
    """Send one message in the conversation and print the answer."""
    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    answer = response.choices[0].message.content

    messages.append({"role": "assistant", "content": answer})

    print("Question:", question)
    print("Answer:", answer)
    print()


ask("How many r's are in the word 'strawberry'?")
ask("Are you sure? Think carefully.")
