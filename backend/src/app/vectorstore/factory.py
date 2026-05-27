"""Factory for creating vector store instances."""

from qdrant_client import AsyncQdrantClient

from app.config import settings
from app.vectorstore.base import AbstractVectorStore
from app.vectorstore.qdrant_store import QdrantVectorStore


def create_vector_store(client: AsyncQdrantClient | None = None) -> AbstractVectorStore:
    """Create a vector store instance.

    Args:
        client: Optional pre-existing Qdrant client (e.g., from app.state).
                If None, a new client is created from settings.
    """
    if client is None:
        client = AsyncQdrantClient(url=settings.qdrant_url)

    return QdrantVectorStore(
        client=client,
        collection_name=settings.qdrant_collection,
    )
