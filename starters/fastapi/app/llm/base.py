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
    provider_content: Any = None
    stop_reason: str | None = None

    def as_message(self) -> dict:
        return {"role": "assistant", "content": self.text, "tool_calls": self.tool_calls, "provider_content": self.provider_content}


class LLM(Protocol):
    name: str

    def chat(
        self, messages: list[dict], system: str | None = None, tools: list[dict] | None = None
    ) -> LLMResponse: ...

    def stream(self, messages: list[dict], system: str | None = None) -> Iterator[str]: ...


class LLMError(RuntimeError):
    pass
