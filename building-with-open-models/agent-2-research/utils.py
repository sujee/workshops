"""Research tools for the agents: two web search tools and a page reader.

duck_search needs no API key. tavily_search reads TAVILY_API_KEY from the environment.
"""

import re
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import httpx
import trafilatura
from ddgs import DDGS
from tavily import TavilyClient

MAX_SOURCES = 5  # How many sources one search returns. Change this number to use more or fewer.
SOURCE_CHARS = 3000  # How much text is kept from each source page

USER_AGENT = "Mozilla/5.0 (compatible; research-agent/1.0)"


# --- Search with DuckDuckGo (no API key) ------------------------------------
# DuckDuckGo is tried first. The others are fallbacks for when it rate-limits us.

ENGINES = ("duckduckgo", "yahoo", "brave", "mojeek")
WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"


def duck_search(query: str) -> str:
    """Search the web with DuckDuckGo. Returns the top sources, each with its title, URL and text."""
    results = _engine_search(query, MAX_SOURCES) or _wikipedia_search(query, MAX_SOURCES)
    if not results:
        return f"No results found for: {query}"
    return _format_sources(query, results)


def _engine_search(query: str, max_results: int) -> list[dict]:
    """Search with the ddgs package. Tries each engine until one returns results."""
    for engine in ENGINES:
        try:
            results = DDGS().text(query, backend=engine, max_results=max_results)
        except Exception:  # noqa: BLE001 - an engine that fails or rate-limits is skipped
            results = []
        if results:
            return [{"title": r["title"], "url": r["href"], "snippet": r["body"]} for r in results]
    return []


def _wikipedia_search(query: str, max_results: int) -> list[dict]:
    """Search Wikipedia with its public API, which needs no key."""
    try:
        response = httpx.get(
            WIKIPEDIA_API,
            params={
                "action": "query",
                "list": "search",
                "srsearch": query,
                "srlimit": max_results,
                "format": "json",
            },
            headers={"User-Agent": USER_AGENT},  # Wikipedia rejects requests without one
            timeout=15,
        )
        response.raise_for_status()
        hits = response.json()["query"]["search"]
    except (httpx.HTTPError, KeyError, ValueError):
        return []

    return [
        {
            "title": hit["title"],
            "url": "https://en.wikipedia.org/wiki/" + quote(hit["title"].replace(" ", "_")),
            "snippet": re.sub(r"<[^>]+>", "", hit["snippet"]),
        }
        for hit in hits
    ]


# --- Search with Tavily (needs TAVILY_API_KEY) ------------------------------


def tavily_search(query: str) -> str:
    """Search the web with Tavily. Returns the top sources, each with its title, URL and text."""
    try:
        response = TavilyClient().search(query, max_results=MAX_SOURCES)  # reads TAVILY_API_KEY
    except Exception as e:  # noqa: BLE001 - the agent should see the error and move on
        return f"Search failed for '{query}': {e}"

    results = [
        {"title": r["title"], "url": r["url"], "snippet": r["content"]}
        for r in response.get("results", [])
    ]
    if not results:
        return f"No results found for: {query}"
    return _format_sources(query, results)


def _format_sources(query: str, results: list[dict]) -> str:
    """Number the sources and add the text of each page. The pages are read in parallel."""
    with ThreadPoolExecutor(max_workers=len(results)) as pool:
        texts = list(pool.map(lambda result: page_text(result["url"]), results))

    blocks = [
        f"[{n}] {result['title']}\nURL: {result['url']}\n{result['snippet'][:300]}\n\n{text}"
        for n, (result, text) in enumerate(zip(results, texts), start=1)
    ]
    return f"Found {len(results)} sources for '{query}':\n\n" + "\n\n".join(blocks)


# --- Read a page ------------------------------------------------------------


def page_text(url: str, max_chars: int = SOURCE_CHARS) -> str:
    """Return the main text of a web page as Markdown, cut to max_chars, or an error message."""
    if not url.startswith(("http://", "https://")):
        return f"Only http and https URLs are supported: {url}"
    try:
        response = httpx.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=10,
            follow_redirects=True,
        )
        response.raise_for_status()
    except httpx.HTTPError as e:
        return f"Could not fetch this page: {e}"

    content_type = response.headers.get("content-type", "")
    if "text/html" not in content_type:
        return f"Could not read this page (content type: {content_type})."

    # trafilatura keeps the article text and tables. It drops menus, ads and scripts.
    text = trafilatura.extract(
        response.text,
        output_format="markdown",
        include_tables=True,
        include_images=False,
    )
    if not text:
        return "No readable text found on this page."
    if len(text) > max_chars:
        text = text[:max_chars] + "\n\n[page truncated]"
    return text
