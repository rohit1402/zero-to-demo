# Agentic overlay (on top of the FastAPI starter)

Provider-agnostic agent loop with tool calling, a trace for the React trace viewer, MCP tools and handoffs.

- Agents: `app/agent/agents.py` (system prompt, tools, handoffs). Edit these for the idea first.
- Tools: `app/agent/tools.py` (web_search, http_get, read-only query_db). Add a tool by adding an entry to `BUILTIN`.
- MCP: copy `mcp.json.example` to `mcp.json`; every server's tools appear as `server__tool`.
- Handoffs: an agent calls `handoff_to_<name>`; the loop switches agent and logs a `handoff` step.
- LangGraph (optional): `uv pip install -r requirements-langgraph.txt`, set `AGENT_ENGINE=langgraph`, edit `app/agent/langgraph_flow.py`.
- Mock mode: tools replay `app/agent/recordings.json` or canned results; record real results with `TOOLS_RECORD=1`.
- Environment: `TOOLS_MOCK` (on by default with `LLM_PROVIDER=mock`), `TOOLS_RECORD=1` to record real results,
  `TAVILY_API_KEY` for web search, `MCP_CONFIG` (default `mcp.json`), `AGENT_ENGINE` (empty or `langgraph`).
- Setup: `uv pip install -r requirements-agentic.txt`. Pins live in the `.in` files, compiled with `-c requirements-dev.txt` so versions match the base.
- Test: `pytest -q tests/test_agent.py`
