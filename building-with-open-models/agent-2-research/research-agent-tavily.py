"""A research Deep Agent that searches the web with Tavily and writes a report.

The agent searches once. It gets up to MAX_SOURCES sources (set in utils.py),
each with its text, and writes a Markdown report with the built-in write_file tool.

Usage:
    uv run research-agent-tavily.py
    uv run research-agent-tavily.py "Research solar power adoption in the US and create a report."
"""

import os
import sys
from datetime import date
from pathlib import Path

from deepagents import create_deep_agent
from dotenv import load_dotenv
from langchain.agents.middleware import AgentMiddleware
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.messages import ToolMessage
from langchain_openai import ChatOpenAI
from langchain_openai.chat_models.base import OpenAIRateLimitError

from utils import MAX_SOURCES, tavily_search

load_dotenv()

for name in ("OPENAI_API_KEY", "TAVILY_API_KEY"):
    if not os.getenv(name):
        sys.exit(f"{name} is missing. Copy .env.sample to .env and add your key.")

# The workshop uses OpenRouter, which speaks the OpenAI API.
model = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "nvidia/nemotron-3.5-lightning:free"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1"),
    api_key=os.environ["OPENAI_API_KEY"],
    temperature=0,
)

REPORT_PATH = "/report.md"  # Where the agent saves the report in its virtual filesystem
OUTPUT_DIR = "output"  # Where the report is copied to on disk


# --- Prompt ----------------------------------------------------------------

AGENT_PROMPT = """You are a research assistant. You write a report from web sources. Today's date is {date}.

## Workflow

1. Search: call the search tool once, with a query that describes the question. It returns up to {max_sources} sources, each with its URL and text.
2. Report: call write_file to save the full report as Markdown to {report_path}.
3. Finish: reply with a short summary of the findings, the sources you used, and the path of the saved report.

## Report rules

- Start with a title and a short summary.
- Use sections with headings, and short paragraphs or bullets.
- Include key numbers with their units and years. Note dates, and keep final results separate from older forecasts.
- End with a "Sources" section with one line per source, in the form "[1] Page title: https://example.com/page".
- Use only facts from the sources. When something is unknown or uncertain, say so. Never invent numbers or URLs.
"""


# --- Agent -----------------------------------------------------------------


class SearchOnlyOnce(AgentMiddleware):
    """Take the search tool away from the model after its first search, so the run stays short."""

    def __init__(self, tool_name):
        self.tool_name = tool_name

    def wrap_model_call(self, request, handler):
        has_searched = any(
            isinstance(message, ToolMessage) and message.name == self.tool_name
            for message in request.messages
        )
        if has_searched:
            request = request.override(tools=[tool for tool in request.tools if tool.name != self.tool_name])
        return handler(request)


class PrintToolCalls(BaseCallbackHandler):
    """Print every tool call the agent makes."""

    def on_tool_start(self, serialized, input_str, **kwargs):
        detail = input_str.replace("\n", " ")[:100]
        print(f"  -> {serialized['name']}: {detail}", flush=True)


agent = create_deep_agent(
    model=model,
    tools=[tavily_search],
    system_prompt=AGENT_PROMPT.format(date=date.today(), report_path=REPORT_PATH, max_sources=MAX_SOURCES),
    middleware=[SearchOnlyOnce(tavily_search.__name__)],
)


# --- Run -------------------------------------------------------------------


def save_files(files, output_dir):
    """Save the report to the output folder, and the agent's other files to output/tmp."""
    output_dir = output_dir.resolve()
    for path, data in files.items():
        if data.get("encoding", "utf-8") != "utf-8":
            continue
        if path == REPORT_PATH:
            target = output_dir / "report.md"
        else:
            target = output_dir / "tmp" / path.lstrip("/").removeprefix("tmp/")
        target = target.resolve()
        if not target.is_relative_to(output_dir):
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(data["content"], encoding="utf-8")
        print("Saved:", target)


def main():
    question = " ".join(sys.argv[1:]) or "Summarize the November 2026 US elections and create a report."

    print("Question:", question, flush=True)

    try:
        result = agent.invoke(
            {"messages": [{"role": "user", "content": question}]},
            config={"recursion_limit": 20, "callbacks": [PrintToolCalls()]},
        )
    except OpenAIRateLimitError as e:
        # Free models limit the number of requests per minute and per day.
        sys.exit(f"The model provider stopped the run because a rate limit was reached:\n{e}")

    files = result.get("files", {})
    if REPORT_PATH not in files:
        sys.exit("The agent stopped before it wrote a report. Run it again.")

    print("\nAnswer:", result["messages"][-1].content)
    save_files(files, Path(OUTPUT_DIR))


if __name__ == "__main__":
    main()
