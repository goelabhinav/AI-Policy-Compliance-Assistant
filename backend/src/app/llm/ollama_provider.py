"""Ollama LLM provider for local models."""

import time

from ollama import AsyncClient

from app.llm.base import AbstractLLMProvider, LLMResponse, TokenUsage


class OllamaLLMProvider(AbstractLLMProvider):
    """LLM provider using Ollama for local models."""

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2"):
        self.client = AsyncClient(host=base_url)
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
        response = await self.client.chat(
            model=self.model,
            messages=messages,
            options={
                "temperature": temperature,
                "num_predict": max_tokens,
            },
        )
        latency_ms = (time.perf_counter() - start) * 1000

        content = response.get("message", {}).get("content", "")

        # Ollama provides token counts in some responses
        usage = TokenUsage(
            prompt_tokens=response.get("prompt_eval_count", 0),
            completion_tokens=response.get("eval_count", 0),
            total_tokens=response.get("prompt_eval_count", 0)
            + response.get("eval_count", 0),
        )

        return LLMResponse(
            content=content,
            model=self.model,
            usage=usage,
            latency_ms=round(latency_ms, 2),
        )

    def get_model_name(self) -> str:
        return self.model
