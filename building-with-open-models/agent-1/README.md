# agent-1

A very small agent built with the [LangChain Deep Agents SDK](https://docs.langchain.com/oss/python/deepagents/quickstart).

The agent has one tool (`add`) and uses an open model served by OpenRouter.

## Requirements

- Python 3.13+
- An OpenRouter API key (this is the default endpoint)
- [uv](https://docs.astral.sh/uv/) (optional; the plain venv steps are below too)

## Setup

### With uv

1. Install dependencies (creates `.venv` automatically):

   ```bash
   uv sync
   ```

2. Copy the sample env file and add your key:

   ```bash
   cp .env.sample .env
   ```

   Then edit `.env` and set `OPENAI_API_KEY=sk-or-...`.

### Without uv

1. Create and activate a virtualenv, then install dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Copy the sample env file and add your key:

   ```bash
   cp .env.sample .env
   ```

## Run

```bash
uv run main.py
uv run main.py "What is 21 + 21? Use the add tool."
```

Without uv, use `python main.py` with the virtualenv activated.

Sample output:

```
Question: Add 10 and 32 using the tool.
Answer: The sum of 10 and 32 is 42.
```

## What's inside

- `main.py` - creates the model, the `add` tool, and the deep agent, then asks one question.
- `.env.sample` - the environment variables the program reads.
- `pyproject.toml` - project dependencies (managed with uv).

To change models, edit `OPENAI_MODEL` in `.env`. Any OpenRouter model that
supports tool calling will work.
