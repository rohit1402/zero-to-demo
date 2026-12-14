"""Provider-agnostic LLM interface.

Messages use one neutral shape for every provider:
  {"role": "user", "content": "..."}
  {"role": "assistant", "content": "...", "tool_calls": [ToolCall...], "raw": <provider message>}
  {"role": "tool", "tool_call_id": "...", "name": "...", "content": "..."}
Tools use {"name", "description", "parameters": <JSON schema>}.
Each adapter translates to and from its provider. "raw" lets an adapter replay its own
assistant turns unchanged (Claude needs its thinking blocks passed back as they came).
"""

from dataclasses import dataclass, field
from typing import Any, Iterator, Protocol


@dataclass
class ToolCall:
    id: str
    name: str
    args: dict[str, Any]


@dataclass
class LLMResponse:
    text: str
    tool_calls: list[ToolCall] = field(default_factory=list)
    raw: Any = None
    stop_reason: str | None = None

    def as_message(self) -> dict:
        return {"role": "assistant", "content": self.text, "tool_calls": self.tool_calls, "raw": self.raw}


class LLM(Protocol):
    name: str

    def chat(
        self, messages: list[dict], system: str | None = None, tools: list[dict] | None = None
    ) -> LLMResponse: ...

    def stream(self, messages: list[dict], system: str | None = None) -> Iterator[str]: ...


class LLMError(RuntimeError):
    pass
