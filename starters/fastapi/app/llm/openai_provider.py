"""Any OpenAI-compatible chat API: OpenAI, Gemini, Ollama, OpenRouter, Groq, LM Studio."""

import json
from typing import Iterator

import openai

from app.config import env

from .base import LLMError, LLMResponse, ToolCall

PRESETS = {
    "openai": {"base_url": None, "key": "OPENAI_API_KEY"},
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/", "key": "GEMINI_API_KEY"},
    "ollama": {"base_url": "http://localhost:11434/v1", "key": None},
    "openai_compatible": {"base_url": None, "key": "OPENAI_API_KEY"},
}


def _to_openai(messages: list[dict], system: str | None) -> list[dict]:
    out: list[dict] = [{"role": "system", "content": system}] if system else []
    for m in messages:
        if m["role"] == "tool":
            out.append({"role": "tool", "tool_call_id": m["tool_call_id"], "content": str(m["content"])})
        elif m["role"] == "assistant" and m.get("tool_calls"):
            out.append(
                {
                    "role": "assistant",
                    "content": m.get("content") or None,
                    "tool_calls": [
                        {"id": c.id, "type": "function", "function": {"name": c.name, "arguments": json.dumps(c.args)}}
                        for c in m["tool_calls"]
                    ],
                }
            )
        else:
            out.append({"role": m["role"], "content": m["content"]})
    return out


class OpenAICompatibleLLM:
    def __init__(self, preset: str) -> None:
        cfg = PRESETS[preset]
        self.name = preset
        self.model = env("LLM_MODEL")
        if not self.model:
            raise LLMError(f"Set LLM_MODEL for provider '{preset}'.")
        base_url = env("OPENAI_BASE_URL") or cfg["base_url"]
        api_key = env(cfg["key"]) if cfg["key"] else "ollama"
        self.client = openai.OpenAI(base_url=base_url, api_key=api_key or None)

    def chat(self, messages, system=None, tools=None) -> LLMResponse:
        params = {"model": self.model, "messages": _to_openai(messages, system)}
        if tools:
            params["tools"] = [
                {"type": "function", "function": {"name": t["name"], "description": t.get("description", ""), "parameters": t["parameters"]}}
                for t in tools
            ]
        try:
            resp = self.client.chat.completions.create(**params)
        except openai.OpenAIError as exc:
            raise LLMError(f"{self.name} call failed: {exc}") from exc
        choice = resp.choices[0]
        calls = []
        for c in choice.message.tool_calls or []:
            try:
                args = json.loads(c.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            calls.append(ToolCall(id=c.id, name=c.function.name, args=args))
        return LLMResponse(text=choice.message.content or "", tool_calls=calls, stop_reason=choice.finish_reason)

    def stream(self, messages, system=None) -> Iterator[str]:
        stream = self.client.chat.completions.create(
            model=self.model, messages=_to_openai(messages, system), stream=True
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
