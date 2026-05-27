"""Document ingestion pipeline: parse -> chunk -> embed -> store."""

import uuid

import structlog

from app.embeddings.base import AbstractEmbeddingProvider
from app.ingestion.chunker import DocumentChunk, chunk_document
from app.ingestion.metadata import enrich_chunk_metadata
from app.ingestion.parser import parse_document
from app.vectorstore.base import AbstractVectorStore

logger = structlog.get_logger(__name__)


class IngestionPipeline:
    """Orchestrates the full document ingestion flow."""

    def __init__(
        self,
        embedding_provider: AbstractEmbeddingProvider,
        vector_store: AbstractVectorStore,
        chunk_size: int = 512,
        chunk_overlap: int = 50,
    ):
        self.embedding_provider = embedding_provider
        self.vector_store = vector_store
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    async def ingest_file(
        self,
        file_path: str,
        document_id: str | None = None,
        extra_metadata: dict | None = None,
    ) -> int:
        """Ingest a single file into the vector store.

        Args:
            file_path: Path to the file to ingest.
            document_id: Optional document ID for tracking.
            extra_metadata: Additional metadata to attach to chunks.

        Returns:
            Number of chunks created.
        """
        doc_id = document_id or str(uuid.uuid4())

        # 1. Parse
        logger.info("ingestion.parse", file_path=file_path, document_id=doc_id)
        parsed = parse_document(file_path)

        # 2. Build base metadata
        base_metadata = {
            "document_id": doc_id,
            "source_file": str(file_path),
            "format": parsed.format,
            **parsed.metadata,
        }
        if extra_metadata:
            base_metadata = enrich_chunk_metadata(base_metadata, extra_metadata)

        # 3. Chunk
        logger.info("ingestion.chunk", document_id=doc_id)
        chunks = chunk_document(
            text=parsed.text,
            document_metadata=base_metadata,
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )

        if not chunks:
            logger.warning("ingestion.no_chunks", document_id=doc_id)
            return 0

        # 4. Ensure collection exists
        dimension = self.embedding_provider.get_dimension()
        await self.vector_store.ensure_collection(dimension)

        # 5. Embed in batches
        logger.info("ingestion.embed", document_id=doc_id, chunk_count=len(chunks))
        batch_size = 32
        all_ids: list[str] = []
        all_texts: list[str] = []
        all_embeddings: list[list[float]] = []
        all_metadatas: list[dict] = []

        for i in range(0, len(chunks), batch_size):
            batch = chunks[i : i + batch_size]
            texts = [c.text for c in batch]
            embeddings = await self.embedding_provider.embed_texts(texts)

            for j, chunk in enumerate(batch):
                chunk_id = f"{doc_id}_chunk_{i + j}"
                all_ids.append(chunk_id)
                all_texts.append(chunk.text)
                all_embeddings.append(embeddings[j])
                all_metadatas.append(chunk.metadata)

        # 6. Store in vector DB
        logger.info("ingestion.store", document_id=doc_id, chunk_count=len(all_ids))
        await self.vector_store.add_documents(
            ids=all_ids,
            texts=all_texts,
            embeddings=all_embeddings,
            metadatas=all_metadatas,
        )

        logger.info(
            "ingestion.complete",
            document_id=doc_id,
            chunk_count=len(all_ids),
        )
        return len(all_ids)
