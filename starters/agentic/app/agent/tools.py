"""Built-in tools: web search, HTTP GET and read-only SQL on the starter's database.

Mock mode (TOOLS_MOCK=1, on by default with LLM_PROVIDER=mock) replays recorded results from
recordings.json, or a canned answer, so the loop can be built without network or keys.
Set TOOLS_RECORD=1 with real tools to save results for later replay in the demo.
"""

import json
import sqlite3
from pathlib import Path
from typing import Any, Awaitable, Callable

import httpx

from app import config
from app.config import env

RECORDINGS = Path(__file__).with_name("recordings.json")


def mock_on() -> bool:
    flag = env("TOOLS_MOCK")
    return flag == "1" if flag else (env("LLM_PROVIDER", "mock") or "mock") == "mock"


def _key(name: str, args: dict) -> str:
    return f"{name}:{json.dumps(args, sort_keys=True)}"


def _recordings() -> dict:
    return json.loads(RECORDINGS.read_text()) if RECORDINGS.exists() else {}


def _record(name: str, args: dict, result: Any) -> None:
    if env("TOOLS_RECORD") == "1":
        data = _recordings()
        data[_key(name, args)] = result
        RECORDINGS.write_text(json.dumps(data, indent=2))


async def web_search(query: str, max_results: int = 3) -> Any:
    key = env("TAVILY_API_KEY")
    if not key:
        return {"error": "Set TAVILY_API_KEY or TOOLS_MOCK=1"}
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(
            "https://api.tavily.com/search",
            headers={"Authorization": f"Bearer {key}"},
            json={"query": query, "max_results": max_results},
        )
        r.raise_for_status()
        return [{"title": x.get("title"), "url": x.get("url"), "content": x.get("content", "")[:500]} for x in r.json().get("results", [])]


async def http_get(url: str) -> Any:
    async with httpx.AsyncClient(timeout=20, follow_redirects=True) as client:
        r = await client.get(url)
        return {"status": r.status_code, "body": r.text[:4000]}


async def query_db(sql: str) -> Any:
    if not sql.strip().lower().startswith("select"):
        return {"error": "Only SELECT queries are allowed."}
    conn = sqlite3.connect(f"file:{config.DATABASE_PATH}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql).fetchmany(50)]
    except sqlite3.Error as exc:
        return {"error": str(exc)}
    finally:
        conn.close()


CANNED = {
    "web_search": lambda a: [{"title": "Mock result", "url": "https://example.com", "content": f"Canned result for '{a.get('query')}'"}],
    "http_get": lambda a: {"status": 200, "body": f"Canned page for {a.get('url')}"},
}

Tool = tuple[dict, Callable[..., Awaitable[Any]]]

BUILTIN: dict[str, Tool] = {
    "web_search": (
        {
            "name": "web_search",
            "description": "Search the web. Returns titles, URLs and snippets.",
            "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]},
        },
        web_search,
    ),
    "http_get": (
        {
            "name": "http_get",
            "description": "Fetch a URL with HTTP GET and return status and the first 4000 characters.",
            "parameters": {"type": "object", "properties": {"url": {"type": "string"}}, "required": ["url"]},
        },
        http_get,
    ),
    "query_db": (
        {
            "name": "query_db",
            "description": "Run a read-only SQL SELECT on the app's SQLite database. Tables: items(id, title, description, created_at), documents(id, title, body).",
            "parameters": {"type": "object", "properties": {"sql": {"type": "string"}}, "required": ["sql"]},
        },
        query_db,
    ),
}


async def run_builtin(name: str, args: dict) -> Any:
    if mock_on() and name in CANNED:
        recorded = _recordings().get(_key(name, args))
        return recorded if recorded is not None else CANNED[name](args)
    if name == "query_db" and mock_on() and not str(args.get("sql", "")).lower().startswith("select"):
        args = {"sql": "SELECT id, title FROM items LIMIT 5"}
    result = await BUILTIN[name][1](**args)
    _record(name, args, result)
    return result
