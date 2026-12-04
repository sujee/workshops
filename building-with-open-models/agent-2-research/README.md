# agent-2-research

A research agent built with the [LangChain Deep Agents SDK](https://docs.langchain.com/oss/python/deepagents/quickstart).
It searches the web, writes a report from what it finds, and saves the report to `output/report.md`.

Default question: `Summarize the November 2026 US elections and create a report.`

Two scripts run the same agent with a different web search. Start with DuckDuckGo, which needs no search API key.

| Script                     | Web search | Search API key                    |
| -------------------------- | ---------- | --------------------------------- |
| `research-agent-duck.py`   | DuckDuckGo | None                              |
| `research-agent-tavily.py` | Tavily     | Free key, see [tavily.md](tavily.md) |

## Setup

```bash
uv sync
cp .env.sample .env   # then add your OpenRouter key
```

Without uv, create a virtualenv and run `pip install -r requirements.txt`.

## Run with DuckDuckGo

```bash
uv run research-agent-duck.py
uv run research-agent-duck.py "Research solar power adoption in the US and create a report."
```

## What the default run does

With no arguments, the agent answers the default question in three steps:

1. **Search once.** The agent calls the search tool one time. The search returns up to 5 sources,
   each with its URL and the text of its page. After that first search, the search tool is taken
   away from the agent, so the run cannot grow longer.
2. **Write the report.** The agent saves a Markdown report with a title, a short summary, sections
   with the key facts, and a list of sources.
3. **Reply.** The agent prints a short summary of the findings and the sources, and the program
   saves the files. The report goes to `output/report.md`. Any other files the agent saved, such
   as its search results, go to `output/tmp/`.

You see each step in the terminal:

```
Question: Summarize the November 2026 US elections and create a report.
  -> duck_search: {'query': 'November 2026 US elections results Senate House governorships'}
  -> write_file: {'file_path': '/report.md', 'content': '# November 2026 United States Midterm Elections: Summary and ...
```

To use more or fewer sources, change `MAX_SOURCES` in `utils.py`.

## Run with Tavily

Tavily is more reliable than DuckDuckGo, but it needs a free API key. See [tavily.md](tavily.md).

## Prompt to re-create this example

Paste this into a coding agent:

```text
Create a Python research agent with the LangChain Deep Agents SDK.
It searches the web once with DuckDuckGo (no API key) and uses at most 5 sources (MAX_SOURCES in utils.py).
Then it writes a Markdown report to output/report.md and prints a short summary.
Put the search tool in utils.py and the agent in research-agent-duck.py, using the model and .env settings from the agent-1 example.
Default question: "Summarize the November 2026 US elections and create a report."
```

## Files

- `research-agent-duck.py` - the agent with DuckDuckGo search
- `research-agent-tavily.py` - the same agent with Tavily search
- `utils.py` - the search tools, the number of sources, and the page reader

## Notes

- DuckDuckGo limits automated searches. When it does not answer, the search falls back to Wikipedia.
- Free models have a daily request limit, and one run uses several requests.
- The model writes the report, and it can make mistakes. Each report ends with its sources, so you can check the facts.
