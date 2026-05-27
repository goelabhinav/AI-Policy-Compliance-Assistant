"""Abstract base class for embedding providers."""

from abc import ABC, abstractmethod


class AbstractEmbeddingProvider(ABC):
    """Interface for embedding providers."""

    @abstractmethod
    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Embed a batch of texts.

        Args:
            texts: List of text strings to embed.

        Returns:
            List of embedding vectors.
        """
        ...

    @abstractmethod
    async def embed_query(self, text: str) -> list[float]:
        """Embed a single query text.

        Args:
            text: Query string to embed.

        Returns:
            Embedding vector.
        """
        ...

    @abstractmethod
    def get_dimension(self) -> int:
        """Return the embedding dimension for this provider."""
        ...
