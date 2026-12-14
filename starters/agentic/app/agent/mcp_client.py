"""MCP client: connects to the servers in mcp.json and exposes their tools as `server__tool`.

Supports stdio servers ({"command", "args", "env"}) and streamable HTTP servers ({"url", "headers"}).
${VAR} in strings is replaced from the environment. A server that fails to start is skipped and logged.
"""

import asyncio
import json
import logging
import os
import re
from contextlib import AsyncExitStack
from typing import Any

from app.config import ROOT, env

log = logging.getLogger("mcp")


def _expand(value: Any) -> Any:
    if isinstance(value, str):
        return re.sub(r"\$\{(\w+)\}", lambda m: os.getenv(m.group(1), ""), value)
    if isinstance(value, list):
        return [_expand(v) for v in value]
    if isinstance(value, dict):
        return {k: _expand(v) for k, v in value.items()}
    return value


class MCPManager:
    def __init__(self) -> None:
        self.sessions: dict[str, Any] = {}
        self.tools: dict[str, tuple[str, str, dict]] = {}  # public name -> (server, tool, spec)
        self._task: asyncio.Task | None = None
        self._ready = asyncio.Event()
        self._stop = asyncio.Event()

    @property
    def config_path(self):
        return ROOT / (env("MCP_CONFIG") or "mcp.json")

    async def start(self) -> None:
        if self._task is None:
            if not self.config_path.exists():
                self._ready.set()
                self._task = asyncio.create_task(asyncio.sleep(0))
                return
            self._task = asyncio.create_task(self._run())
        await self._ready.wait()

    async def _run(self) -> None:
        try:
            from mcp import Client, StdioServerParameters
        except ImportError:
            log.warning("mcp.json found but the mcp package is missing: pip install -r requirements-agentic.txt")
            self._ready.set()
            return
        servers = _expand(json.loads(self.config_path.read_text())).get("servers", {})
        async with AsyncExitStack() as stack:
            for name, cfg in servers.items():
                try:
                    if "url" in cfg and cfg.get("headers"):
                        import httpx2
                        from mcp.client.streamable_http import streamable_http_client

                        http = await stack.enter_async_context(httpx2.AsyncClient(headers=cfg["headers"]))
                        target = streamable_http_client(cfg["url"], http_client=http)
                    elif "url" in cfg:
                        target = cfg["url"]
                    else:
                        target = StdioServerParameters(
                            command=cfg["command"], args=cfg.get("args", []), env={**os.environ, **cfg.get("env", {})}
                        )
                    client = await stack.enter_async_context(Client(target))
                    for tool in (await client.list_tools()).tools:
                        public = f"{name}__{tool.name}"
                        spec = {
                            "name": public,
                            "description": tool.description or "",
                            "parameters": tool.input_schema or {"type": "object", "properties": {}},
                        }
                        self.tools[public] = (name, tool.name, spec)
                    self.sessions[name] = client
                except Exception as exc:  # one bad server must not stop the demo
                    log.warning("MCP server %s skipped: %s", name, exc)
            self._ready.set()
            await self._stop.wait()

    def specs(self) -> list[dict]:
        return [spec for _, _, spec in self.tools.values()]

    async def call(self, public_name: str, args: dict) -> Any:
        server, tool, _ = self.tools[public_name]
        result = await self.sessions[server].call_tool(tool, args)
        parts = [getattr(c, "text", str(c)) for c in result.content]
        return {"error": "\n".join(parts)} if result.is_error else "\n".join(parts)


mcp_manager = MCPManager()
