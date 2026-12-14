"""Deterministic mock: no keys, no usage. Default during build."""

import re
import uuid
from typing import Iterator

from .base import LLMResponse, ToolCall


def _last(messages: list[dict], role: str) -> dict | None:
    return next((m for m in reversed(messages) if m["role"] == role), None)


def _pick_tool(text: str, tools: list[dict]) -> dict | None:
    words = set(re.findall(r"[a-z0-9]+", text.lower()))
    for tool in tools:
        parts = set(re.split(r"[_\-]+", tool["name"].lower())) - {"get", "run", "to"}
        if parts & words:
            return tool
    return None


def _fill_args(tool: dict, text: str) -> dict:
    props = tool.get("parameters", {}).get("properties", {})
    required = tool.get("parameters", {}).get("required", list(props))
    args = {}
    for name in required:
        kind = props.get(name, {}).get("type", "string")
        args[name] = text if kind == "string" else (3 if kind == "integer" else None)
    return args


class MockLLM:
    name = "mock"

    def chat(self, messages, system=None, tools=None) -> LLMResponse:
        last = messages[-1] if messages else {"role": "user", "content": ""}
        if last["role"] == "tool":
            results = []
            for m in reversed(messages):
                if m["role"] != "tool":
                    break
                results.append(f"{m.get('name')}: {str(m['content'])[:200]}")
            text = "[mock] Based on " + "; ".join(reversed(results))
            return LLMResponse(text=text, stop_reason="end_turn")

        user = (_last(messages, "user") or {}).get("content", "")
        tool = _pick_tool(user, tools or [])
        if tool:
            call = ToolCall(id=f"mock_{uuid.uuid4().hex[:8]}", name=tool["name"], args=_fill_args(tool, user))
            return LLMResponse(text="", tool_calls=[call], stop_reason="tool_use")
        return LLMResponse(text=f"[mock] You said: {user}", stop_reason="end_turn")

    def stream(self, messages, system=None) -> Iterator[str]:
        for word in self.chat(messages, system).text.split(" "):
            yield word + " "
