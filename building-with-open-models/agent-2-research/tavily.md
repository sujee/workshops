# Research agent with Tavily

`research-agent-tavily.py` runs the same agent as `research-agent-duck.py`, but it searches the web with [Tavily](https://www.tavily.com/).
Tavily is more reliable than DuckDuckGo, and it needs an API key.

## Setup

1. Create a free [Tavily](https://www.tavily.com/) account and copy your API key.
2. Add the key to `.env`:

   ```
   TAVILY_API_KEY=tvly-your-key-here
   ```

## Run

```bash
uv run research-agent-tavily.py
uv run research-agent-tavily.py "Research solar power adoption in the US and create a report."
```

The agent prints its steps, then saves the report to `output/report.md`.

## What is different

- The search tool is `tavily_search` in `utils.py` instead of `duck_search`.
- The script stops with a message when `TAVILY_API_KEY` is missing.

To re-create this version with a coding agent, add this line to the prompt in the [README](README.md):

```text
Also create research-agent-tavily.py, the same agent with Tavily search (tavily-python). Read the key from TAVILY_API_KEY.
```
