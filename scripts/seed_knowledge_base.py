#!/usr/bin/env python3
"""Seed the vector database with the sample knowledge base documents.

Usage:
    python scripts/seed_knowledge_base.py

This script reads all documents from sample_knowledge_base/, loads metadata
from metadata.json, and ingests them into the vector store.
"""

import asyncio
import json
import sys
from pathlib import Path

# Add backend/src to path so we can import the app modules
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend" / "src"))

from app.config import settings  # noqa: E402
from app.embeddings.factory import create_embedding_provider  # noqa: E402
from app.ingestion.pipeline import IngestionPipeline  # noqa: E402
from app.vectorstore.factory import create_vector_store  # noqa: E402

KNOWLEDGE_BASE_DIR = Path(__file__).resolve().parent.parent / "sample_knowledge_base"
SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf", ".docx", ".csv", ".json"}


def load_metadata() -> dict[str, dict]:
    """Load metadata.json from the knowledge base directory."""
    metadata_path = KNOWLEDGE_BASE_DIR / "metadata.json"
    if not metadata_path.exists():
        print(f"Warning: {metadata_path} not found. Proceeding without metadata.")
        return {}
    with open(metadata_path) as f:
        data = json.load(f)
    if isinstance(data, list):
        return {item.get("filename", ""): item for item in data}
    return data


def discover_documents() -> list[Path]:
    """Find all policy documents in the knowledge base directory."""
    docs = []
    for path in sorted(KNOWLEDGE_BASE_DIR.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            # Skip metadata.json itself
            if path.name == "metadata.json":
                continue
            docs.append(path)
    return docs


async def main() -> None:
    print("=" * 60)
    print("Knowledge Base Seeding")
    print("=" * 60)

    # Discover documents
    documents = discover_documents()
    if not documents:
        print(f"No documents found in {KNOWLEDGE_BASE_DIR}")
        return

    print(f"Found {len(documents)} documents to ingest")

    # Load metadata
    metadata_map = load_metadata()

    # Create providers
    print(f"Embedding provider: {settings.embedding_provider}")
    embedding_provider = create_embedding_provider()
    vector_store = create_vector_store()

    # Create pipeline
    pipeline = IngestionPipeline(
        embedding_provider=embedding_provider,
        vector_store=vector_store,
    )

    # Ingest each document
    total_chunks = 0
    for doc_path in documents:
        relative = doc_path.relative_to(KNOWLEDGE_BASE_DIR)
        print(f"\nIngesting: {relative}")

        # Look up metadata by filename
        extra_metadata = metadata_map.get(doc_path.name, {})
        # Also try relative path as key
        if not extra_metadata:
            extra_metadata = metadata_map.get(str(relative), {})

        try:
            chunk_count = await pipeline.ingest_file(
                file_path=str(doc_path),
                document_id=str(relative),
                extra_metadata=extra_metadata,
            )
            total_chunks += chunk_count
            print(f"  -> {chunk_count} chunks created")
        except Exception as e:
            print(f"  -> ERROR: {e}")

    print(f"\n{'=' * 60}")
    print(f"Seeding complete: {len(documents)} documents, {total_chunks} total chunks")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
