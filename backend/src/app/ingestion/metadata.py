"""Metadata extraction and enrichment for documents."""

import json
from pathlib import Path


def load_knowledge_base_metadata(metadata_path: str | Path) -> dict[str, dict]:
    """Load metadata.json for the knowledge base.

    Returns a dict keyed by document filename -> metadata dict.
    """
    path = Path(metadata_path)
    if not path.exists():
        return {}

    with open(path) as f:
        data = json.load(f)

    # Support both list and dict formats
    if isinstance(data, list):
        return {item["filename"]: item for item in data if "filename" in item}
    return data


def enrich_chunk_metadata(
    base_metadata: dict,
    document_metadata: dict | None = None,
) -> dict:
    """Merge document-level metadata into chunk metadata.

    Args:
        base_metadata: Metadata from the parser (title, format, etc.)
        document_metadata: Additional metadata from metadata.json
    """
    enriched = {**base_metadata}
    if document_metadata:
        enriched.update(document_metadata)
    return enriched
