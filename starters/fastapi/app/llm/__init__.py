"""Pick the LLM adapter from LLM_PROVIDER. Default is mock, so nothing spends usage by accident."""

from functools import lru_cache

from app.config import env

from .base import LLM, LLMError, LLMResponse, ToolCall

__all__ = ["LLM", "LLMError", "LLMResponse", "ToolCall", "get_llm", "provider_name"]


def provider_name() -> str:
    return env("LLM_PROVIDER", "mock") or "mock"


@lru_cache
def get_llm() -> LLM:
    provider = provider_name()
    if provider == "mock":
        from .mock import MockLLM

        return MockLLM()
    if provider == "anthropic":
        from .anthropic_provider import AnthropicLLM

        return AnthropicLLM()
    from .openai_provider import PRESETS, OpenAICompatibleLLM

    if provider in PRESETS:
        return OpenAICompatibleLLM(provider)
    raise LLMError(f"Unknown LLM_PROVIDER '{provider}'. Use mock, anthropic, openai, gemini, ollama or openai_compatible.")
