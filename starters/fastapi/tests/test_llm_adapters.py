"""Adapter request shapes, checked offline with a fake HTTP transport. No keys or usage."""

import json

import httpx
import httpx2

from app.llm.base import ToolCall

TOOLS = [{"name": "get_time", "description": "Time", "parameters": {"type": "object", "properties": {}}}]
HISTORY = [
    {"role": "user", "content": "what time is it"},
    {"role": "assistant", "content": "", "tool_calls": [ToolCall("t1", "get_time", {})], "raw": None},
    {"role": "tool", "tool_call_id": "t1", "name": "get_time", "content": "noon"},
]


def _client(lib, seen: list, reply: dict):
    """The Anthropic SDK uses httpx2; the OpenAI SDK uses httpx. Same API for a fake transport."""

    def handler(request):
        seen.append(request)
        return lib.Response(200, json=reply)

    return lib.Client(transport=lib.MockTransport(handler))


def test_anthropic_adapter(monkeypatch):
    import anthropic

    from app.llm.anthropic_provider import AnthropicLLM

    seen: list = []
    reply = {
        "id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
        "content": [{"type": "text", "text": "It is noon."}],
        "stop_reason": "end_turn", "stop_sequence": None,
        "usage": {"input_tokens": 1, "output_tokens": 1},
    }
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test")
    llm = AnthropicLLM()
    llm.client = anthropic.Anthropic(http_client=_client(httpx2, seen, reply))
    out = llm.chat(HISTORY, system="be brief", tools=TOOLS)
    body = json.loads(seen[0].content)
    assert out.text == "It is noon."
    assert body["system"] == "be brief"
    assert body["tools"][0]["input_schema"] == {"type": "object", "properties": {}}
    assert body["messages"][1]["content"][0]["type"] == "tool_use"
    assert body["messages"][2]["content"][0] == {"type": "tool_result", "tool_use_id": "t1", "content": "noon"}
    assert body["fallbacks"] == "default"
    assert "server-side-fallback" in seen[0].headers["anthropic-beta"]


def test_openai_compatible_adapter(monkeypatch):
    import openai

    from app.llm.openai_provider import OpenAICompatibleLLM

    seen: list = []
    reply = {
        "id": "c1", "object": "chat.completion", "created": 0, "model": "m",
        "choices": [{"index": 0, "finish_reason": "tool_calls", "message": {
            "role": "assistant", "content": None,
            "tool_calls": [{"id": "t2", "type": "function", "function": {"name": "get_time", "arguments": "{}"}}],
        }}],
    }
    monkeypatch.setenv("LLM_MODEL", "some-model")
    llm = OpenAICompatibleLLM("ollama")
    llm.client = openai.OpenAI(base_url="http://x/v1", api_key="k", http_client=_client(httpx, seen, reply))
    out = llm.chat(HISTORY, system="be brief", tools=TOOLS)
    body = json.loads(seen[0].content)
    assert out.tool_calls[0].name == "get_time"
    assert body["messages"][0] == {"role": "system", "content": "be brief"}
    assert body["messages"][2]["tool_calls"][0]["function"]["name"] == "get_time"
    assert body["messages"][3] == {"role": "tool", "tool_call_id": "t1", "content": "noon"}
