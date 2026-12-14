import asyncio
import json
import sys
from pathlib import Path

import pytest


def test_agent_web_search_trace(client):
    body = client.post("/api/agent/run", json={"input": "search the web for hackathon tips"}).json()
    types = [s["type"] for s in body["trace"]]
    assert types == ["model", "tool_call", "tool_result", "model", "final"]
    assert body["trace"][1]["name"] == "web_search"
    assert body["output"].startswith("[mock] Based on web_search")


def test_agent_handoff(client):
    body = client.post("/api/agent/run", json={"input": "handoff please"}).json()
    assert any(s["type"] == "handoff" and s["name"] == "researcher" for s in body["trace"])


def test_query_db_is_read_only():
    from app.agent.tools import query_db

    assert "error" in asyncio.run(query_db("DELETE FROM items"))


def test_mcp_tools(tmp_path, monkeypatch):
    pytest.importorskip("mcp")
    server = Path(__file__).with_name("mcp_echo_server.py")
    cfg = tmp_path / "mcp.json"
    cfg.write_text(json.dumps({"servers": {"echo": {"command": sys.executable, "args": [str(server)]}}}))
    monkeypatch.setenv("MCP_CONFIG", str(cfg))
    from app.agent.mcp_client import MCPManager

    async def go():
        m = MCPManager()
        await m.start()
        assert "echo__shout" in m.tools
        return await m.call("echo__shout", {"text": "hi"})

    assert asyncio.run(go()) == "HI"


def test_langgraph_engine(client, monkeypatch):
    pytest.importorskip("langgraph")
    monkeypatch.setenv("AGENT_ENGINE", "langgraph")
    body = client.post("/api/agent/run", json={"input": "find the latest news"}).json()
    assert body["trace"][0] == {"type": "handoff", "agent": "router", "name": "researcher", "input": {}}
