from typing import Iterator

import anthropic

from app.config import env

from .base import LLMError, LLMResponse, ToolCall

DEFAULT_MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"


def _tool_result_block(message: dict) -> dict:
    block = {"type": "tool_result", "tool_use_id": message["tool_call_id"], "content": str(message["content"])}
    if message.get("is_error"):
        block["is_error"] = True
    return block


def _assistant_content(message: dict) -> list[dict] | str:
    if message.get("provider_content") is not None:
        return message["provider_content"]
    if not message.get("tool_calls"):
        return message["content"]
    text = [{"type": "text", "text": message["content"]}] if message.get("content") else []
    calls = [{"type": "tool_use", "id": c.id, "name": c.name, "input": c.args} for c in message["tool_calls"]]
    return text + calls


def _to_anthropic(messages: list[dict]) -> list[dict]:
    converted: list[dict] = []
    previous_was_tool_result = False
    for message in messages:
        is_tool_result = message["role"] == "tool"
        if is_tool_result and previous_was_tool_result:
            converted[-1]["content"].append(_tool_result_block(message))
        elif is_tool_result:
            converted.append({"role": "user", "content": [_tool_result_block(message)]})
        elif message["role"] == "assistant":
            converted.append({"role": "assistant", "content": _assistant_content(message)})
        else:
            converted.append({"role": message["role"], "content": message["content"]})
        previous_was_tool_result = is_tool_result
    return converted


class AnthropicLLM:
    name = "anthropic"

    def __init__(self) -> None:
        self.client = anthropic.Anthropic()
        self.model = env("LLM_MODEL") or DEFAULT_MODEL
        fallbacks = env("ANTHROPIC_FALLBACKS", "default")
        self.extra = (
            {"extra_headers": {"anthropic-beta": FALLBACK_BETA}, "extra_body": {"fallbacks": fallbacks}}
            if fallbacks
            else {}
        )

    def _params(self, messages, system, tools, max_tokens):
        params = {"model": self.model, "max_tokens": max_tokens, "messages": _to_anthropic(messages), **self.extra}
        if system:
            params["system"] = system
        if tools:
            params["tools"] = [
                {"name": t["name"], "description": t.get("description", ""), "input_schema": t["parameters"]}
                for t in tools
            ]
        return params

    def chat(self, messages, system=None, tools=None) -> LLMResponse:
        try:
            resp = self.client.messages.create(**self._params(messages, system, tools, 16000))
        except anthropic.APIError as exc:
            raise LLMError(f"Anthropic call failed: {exc}") from exc
        if resp.stop_reason == "refusal":
            return LLMResponse(text="The model declined this request.", stop_reason="refusal")
        text = "".join(b.text for b in resp.content if b.type == "text")
        calls = [ToolCall(id=b.id, name=b.name, args=dict(b.input)) for b in resp.content if b.type == "tool_use"]
        provider_content = [b.model_dump(exclude_none=True) for b in resp.content]
        return LLMResponse(text=text, tool_calls=calls, provider_content=provider_content, stop_reason=resp.stop_reason)

    def stream(self, messages, system=None) -> Iterator[str]:
        with self.client.messages.stream(**self._params(messages, system, None, 64000)) as stream:
            yield from stream.text_stream
