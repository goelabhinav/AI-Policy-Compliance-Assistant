"""Factory for creating LLM providers."""

from app.config import settings
from app.llm.base import AbstractLLMProvider


def create_llm_provider(
    provider: str | None = None,
    model: str | None = None,
) -> AbstractLLMProvider:
    """Create an LLM provider based on settings or explicit parameters.

    Args:
        provider: Override the provider (openai, anthropic, ollama).
        model: Override the model name.
    """
    provider_name = (provider or settings.llm_provider).lower()
    model_name = model or settings.llm_model

    if provider_name == "openai":
        from app.llm.openai_provider import OpenAILLMProvider

        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI LLM provider")
        return OpenAILLMProvider(api_key=settings.openai_api_key, model=model_name)

    elif provider_name in ("anthropic", "claude"):
        from app.llm.claude_provider import ClaudeLLMProvider

        if not settings.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY is required for Claude LLM provider")
        return ClaudeLLMProvider(api_key=settings.anthropic_api_key, model=model_name)

    elif provider_name == "ollama":
        from app.llm.ollama_provider import OllamaLLMProvider

        return OllamaLLMProvider(base_url=settings.ollama_base_url, model=model_name)

    else:
        raise ValueError(f"Unknown LLM provider: {provider_name}")
