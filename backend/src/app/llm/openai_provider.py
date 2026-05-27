"""OpenAI LLM provider."""

import time

from openai import AsyncOpenAI

from app.llm.base import AbstractLLMProvider, LLMResponse, TokenUsage


class OpenAILLMProvider(AbstractLLMProvider):
    """LLM provider using OpenAI's API."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = AsyncOpenAI(api_key=api_key)
        self.model = model

    async def generate(
        self,
        prompt: str,
        system: str | None = None,
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        start = time.perf_counter()
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        latency_ms = (time.perf_counter() - start) * 1000

        usage = TokenUsage()
        if response.usage:
            usage = TokenUsage(
                prompt_tokens=response.usage.prompt_tokens,
                completion_tokens=response.usage.completion_tokens,
                total_tokens=response.usage.total_tokens,
            )

        content = response.choices[0].message.content or ""

        return LLMResponse(
            content=content,
            model=self.model,
            usage=usage,
            latency_ms=round(latency_ms, 2),
        )

    def get_model_name(self) -> str:
        return self.model
