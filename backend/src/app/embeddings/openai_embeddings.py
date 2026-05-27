"""OpenAI embedding provider."""

from openai import AsyncOpenAI

from app.embeddings.base import AbstractEmbeddingProvider

# Model -> dimension mapping
OPENAI_DIMENSIONS = {
    "text-embedding-3-small": 1536,
    "text-embedding-3-large": 3072,
    "text-embedding-ada-002": 1536,
}


class OpenAIEmbeddingProvider(AbstractEmbeddingProvider):
    """Embedding provider using OpenAI's API."""

    def __init__(self, api_key: str, model: str = "text-embedding-3-small"):
        self.client = AsyncOpenAI(api_key=api_key)
        self.model = model

    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        response = await self.client.embeddings.create(input=texts, model=self.model)
        return [item.embedding for item in response.data]

    async def embed_query(self, text: str) -> list[float]:
        result = await self.embed_texts([text])
        return result[0]

    def get_dimension(self) -> int:
        return OPENAI_DIMENSIONS.get(self.model, 1536)
