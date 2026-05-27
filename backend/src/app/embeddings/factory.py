"""Factory for creating embedding providers."""

from app.config import settings
from app.embeddings.base import AbstractEmbeddingProvider


def create_embedding_provider() -> AbstractEmbeddingProvider:
    """Create an embedding provider based on application settings."""
    provider = settings.embedding_provider.lower()

    if provider == "openai":
        from app.embeddings.openai_embeddings import OpenAIEmbeddingProvider

        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI embeddings")
        return OpenAIEmbeddingProvider(
            api_key=settings.openai_api_key,
            model=settings.embedding_model,
        )
    elif provider in ("sentence-transformers", "sentence_transformers", "st"):
        from app.embeddings.sentence_transformer import SentenceTransformerEmbeddingProvider

        return SentenceTransformerEmbeddingProvider(model_name=settings.embedding_model)
    else:
        raise ValueError(f"Unknown embedding provider: {provider}")
