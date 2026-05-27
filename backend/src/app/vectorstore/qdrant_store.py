"""Qdrant vector store implementation."""

import uuid

from qdrant_client import AsyncQdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams,
)

from app.vectorstore.base import AbstractVectorStore, VectorSearchResult


class QdrantVectorStore(AbstractVectorStore):
    """Vector store implementation using Qdrant."""

    def __init__(self, client: AsyncQdrantClient, collection_name: str):
        self.client = client
        self.collection_name = collection_name

    async def ensure_collection(self, dimension: int) -> None:
        """Create the collection if it doesn't exist."""
        collections = await self.client.get_collections()
        existing = [c.name for c in collections.collections]

        if self.collection_name not in existing:
            await self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=dimension,
                    distance=Distance.COSINE,
                ),
            )

    async def add_documents(
        self,
        ids: list[str],
        texts: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict] | None = None,
    ) -> None:
        """Add documents to Qdrant."""
        points = []
        for i, (doc_id, text, embedding) in enumerate(zip(ids, texts, embeddings)):
            payload = {"text": text}
            if metadatas and i < len(metadatas):
                payload.update(metadatas[i])

            points.append(
                PointStruct(
                    id=doc_id,
                    vector=embedding,
                    payload=payload,
                )
            )

        # Batch upsert in groups of 100
        batch_size = 100
        for i in range(0, len(points), batch_size):
            batch = points[i : i + batch_size]
            await self.client.upsert(
                collection_name=self.collection_name,
                points=batch,
            )

    async def search(
        self,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict | None = None,
    ) -> list[VectorSearchResult]:
        """Search Qdrant for similar documents."""
        qdrant_filter = None
        if filters:
            conditions = []
            for key, value in filters.items():
                conditions.append(
                    FieldCondition(key=key, match=MatchValue(value=value))
                )
            qdrant_filter = Filter(must=conditions)

        results = await self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=top_k,
            query_filter=qdrant_filter,
        )

        return [
            VectorSearchResult(
                id=str(hit.id),
                text=hit.payload.get("text", "") if hit.payload else "",
                score=hit.score,
                metadata={
                    k: v
                    for k, v in (hit.payload or {}).items()
                    if k != "text"
                },
            )
            for hit in results
        ]

    async def delete(self, ids: list[str]) -> None:
        """Delete documents from Qdrant by ID."""
        await self.client.delete(
            collection_name=self.collection_name,
            points_selector=ids,
        )
