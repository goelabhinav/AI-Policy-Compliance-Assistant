"""Anthropic Claude LLM provider."""

import time

from anthropic import AsyncAnthropic

from app.llm.base import AbstractLLMProvider, LLMResponse, TokenUsage


class ClaudeLLMProvider(AbstractLLMProvider):
    """LLM provider using Anthropic's Claude API."""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-20250514"):
        self.client = AsyncAnthropic(api_key=api_key)
        self.model = model

    async def generate(
        self,
        prompt: str,
        system: str | None = None,
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        kwargs: dict = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system

        start = time.perf_counter()
        response = await self.client.messages.create(**kwargs)
        latency_ms = (time.perf_counter() - start) * 1000

        content = ""
        for block in response.content:
            if block.type == "text":
                content += block.text

        usage = TokenUsage(
            prompt_tokens=response.usage.input_tokens,
            completion_tokens=response.usage.output_tokens,
            total_tokens=response.usage.input_tokens + response.usage.output_tokens,
        )

        return LLMResponse(
            content=content,
            model=self.model,
            usage=usage,
            latency_ms=round(latency_ms, 2),
        )

    def get_model_name(self) -> str:
        return self.model
