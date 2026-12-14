"""Claude through the official Anthropic SDK."""

from typing import Iterator

import anthropic

from app.config import env

from .base import LLMError, LLMResponse, ToolCall

DEFAULT_MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"


def _to_anthropic(messages: list[dict]) -> list[dict]:
    out: list[dict] = []
    for m in messages:
        if m["role"] == "tool":
            block = {"type": "tool_result", "tool_use_id": m["tool_call_id"], "content": str(m["content"])}
            if m.get("is_error"):
                block["is_error"] = True
            # All results for one assistant turn go back in a single user message.
            if out and out[-1]["role"] == "user" and isinstance(out[-1]["content"], list) and out[-1].get("_results"):
                out[-1]["content"].append(block)
            else:
                out.append({"role": "user", "content": [block], "_results": True})
        elif m["role"] == "assistant" and m.get("raw") is not None:
            out.append({"role": "assistant", "content": m["raw"]})
        elif m["role"] == "assistant" and m.get("tool_calls"):
            content = [{"type": "text", "text": m["content"]}] if m.get("content") else []
            content += [{"type": "tool_use", "id": c.id, "name": c.name, "input": c.args} for c in m["tool_calls"]]
            out.append({"role": "assistant", "content": content})
        else:
            out.append({"role": m["role"], "content": m["content"]})
    for m in out:
        m.pop("_results", None)
    return out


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
        raw = [b.model_dump(exclude_none=True) for b in resp.content]
        return LLMResponse(text=text, tool_calls=calls, raw=raw, stop_reason=resp.stop_reason)

    def stream(self, messages, system=None) -> Iterator[str]:
        with self.client.messages.stream(**self._params(messages, system, None, 64000)) as stream:
            yield from stream.text_stream
