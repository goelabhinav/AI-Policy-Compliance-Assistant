"""Abstract base class for vector store providers."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class VectorSearchResult:
    """A single search result from the vector store."""

    id: str
    text: str
    score: float
    metadata: dict = field(default_factory=dict)


class AbstractVectorStore(ABC):
    """Interface for vector store providers."""

    @abstractmethod
    async def add_documents(
        self,
        ids: list[str],
        texts: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict] | None = None,
    ) -> None:
        """Add documents to the vector store.

        Args:
            ids: Unique identifiers for each document.
            texts: Text content for each document.
            embeddings: Embedding vectors for each document.
            metadatas: Optional metadata dicts for each document.
        """
        ...

    @abstractmethod
    async def search(
        self,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict | None = None,
    ) -> list[VectorSearchResult]:
        """Search for similar documents.

        Args:
            query_embedding: The query vector.
            top_k: Number of results to return.
            filters: Optional metadata filters.

        Returns:
            List of search results ordered by relevance.
        """
        ...

    @abstractmethod
    async def delete(self, ids: list[str]) -> None:
        """Delete documents by their IDs."""
        ...

    @abstractmethod
    async def ensure_collection(self, dimension: int) -> None:
        """Ensure the collection exists with the correct configuration."""
        ...
