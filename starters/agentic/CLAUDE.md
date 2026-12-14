# Agentic overlay

- Setup: `uv pip install -r requirements-agentic.txt`
- Edit `app/agent/agents.py` for the idea first. Add tools to `BUILTIN` in `app/agent/tools.py`.
- MCP: copy `mcp.json.example` to `mcp.json`. Tools appear as `server__tool`.
- LangGraph: install `requirements-langgraph.txt`, set `AGENT_ENGINE=langgraph`.
- `TOOLS_MOCK` replays `app/agent/recordings.json`; `TOOLS_RECORD=1` records real results for the demo.
