"""Sentence-transformers embedding provider (local, free)."""

import asyncio
from functools import partial

from app.embeddings.base import AbstractEmbeddingProvider

# Model -> dimension mapping
ST_DIMENSIONS = {
    "all-MiniLM-L6-v2": 384,
    "all-mpnet-base-v2": 768,
    "paraphrase-MiniLM-L6-v2": 384,
}


class SentenceTransformerEmbeddingProvider(AbstractEmbeddingProvider):
    """Embedding provider using sentence-transformers (runs locally)."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model_name = model_name
        self._model = None

    def _get_model(self):  # type: ignore[no-untyped-def]
        if self._model is None:
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(self.model_name)
        return self._model

    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        loop = asyncio.get_event_loop()
        model = self._get_model()
        embeddings = await loop.run_in_executor(
            None, partial(model.encode, texts, normalize_embeddings=True)
        )
        return [emb.tolist() for emb in embeddings]

    async def embed_query(self, text: str) -> list[float]:
        result = await self.embed_texts([text])
        return result[0]

    def get_dimension(self) -> int:
        return ST_DIMENSIONS.get(self.model_name, 384)
