# api-1

A very small Python program that calls an OpenAI-compatible chat API (via OpenRouter) using the `openai` SDK.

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

   Then edit `.env` and set `OPENAI_API_KEY=sk-or-...`.

## Run

### With uv

```bash
uv run main.py
```

### Without uv

```bash
source .venv/bin/activate
python main.py
```

Both print a simple two-turn conversation:

```
Question: How many r's are in the word 'strawberry'?
Answer: There are 3 r's in the word "strawberry". ...

Question: Are you sure? Think carefully.
Answer: Yes, I'm sure. There are 3 r's in "strawberry". ...
```

Each answer is appended to the message history, so the model has the full conversation when it answers the follow-up.

## Environment variables

`.env` contains your key and, optionally, the model:

```
OPENAI_API_KEY=sk-or-your-key-here
OPENAI_MODEL=nvidia/nemotron-3.5-lightning:free
OPENAI_BASE_URL=https://openrouter.ai/api/v1
```

| Variable          | Required | Default                              | Description                     |
| ----------------- | -------- | ------------------------------------ | ------------------------------- |
| `OPENAI_API_KEY`  | yes      | —                                    | Your API key                    |
| `OPENAI_MODEL`    | no       | `nvidia/nemotron-3.5-lightning:free` | Model used for the chat requests |
| `OPENAI_BASE_URL` | no       | `https://openrouter.ai/api/v1`       | OpenAI-compatible API endpoint  |

The default model is served by OpenRouter, so by default the API key must be an OpenRouter key. Change `OPENAI_BASE_URL` (and the key) to point at a different OpenAI-compatible endpoint.

Settings in the shell take precedence over `.env`. `.env` is gitignored. Only `.env.sample` is committed.
