"""Retrieval layer: embed query, search vector store, return ranked results."""

from dataclasses import dataclass, field

from app.embeddings.base import AbstractEmbeddingProvider
from app.vectorstore.base import AbstractVectorStore, VectorSearchResult


@dataclass
class RetrievalResult:
    """A single retrieval result with source info."""

    text: str
    score: float
    source_file: str = ""
    document_id: str = ""
    section: str = ""
    metadata: dict = field(default_factory=dict)


class Retriever:
    """Retrieves relevant document chunks for a query."""

    def __init__(
        self,
        embedding_provider: AbstractEmbeddingProvider,
        vector_store: AbstractVectorStore,
        top_k: int = 10,
    ):
        self.embedding_provider = embedding_provider
        self.vector_store = vector_store
        self.top_k = top_k

    async def retrieve(
        self,
        query: str,
        top_k: int | None = None,
        filters: dict | None = None,
    ) -> list[RetrievalResult]:
        """Retrieve relevant chunks for a query.

        Args:
            query: The user query string.
            top_k: Override the default number of results.
            filters: Optional metadata filters (e.g., department, policy_category).

        Returns:
            List of RetrievalResult objects sorted by relevance.
        """
        k = top_k or self.top_k

        # Embed the query
        query_embedding = await self.embedding_provider.embed_query(query)

        # Search vector store
        results = await self.vector_store.search(
            query_embedding=query_embedding,
            top_k=k,
            filters=filters,
        )

        return [self._to_retrieval_result(r) for r in results]

    def _to_retrieval_result(self, result: VectorSearchResult) -> RetrievalResult:
        return RetrievalResult(
            text=result.text,
            score=result.score,
            source_file=result.metadata.get("source_file", ""),
            document_id=result.metadata.get("document_id", ""),
            section=result.metadata.get("section", ""),
            metadata=result.metadata,
        )
