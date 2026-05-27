"""Semantic document chunking with metadata preservation."""

from dataclasses import dataclass, field

from langchain_text_splitters import RecursiveCharacterTextSplitter


@dataclass
class DocumentChunk:
    """A chunk of a document with metadata."""

    text: str
    chunk_index: int
    metadata: dict = field(default_factory=dict)


def chunk_document(
    text: str,
    document_metadata: dict | None = None,
    chunk_size: int = 512,
    chunk_overlap: int = 50,
) -> list[DocumentChunk]:
    """Split document text into chunks with metadata.

    Args:
        text: The full document text.
        document_metadata: Metadata to attach to each chunk (source doc info).
        chunk_size: Target size per chunk in characters.
        chunk_overlap: Number of overlapping characters between chunks.

    Returns:
        List of DocumentChunk objects.
    """
    if not text.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    texts = splitter.split_text(text)
    base_metadata = document_metadata or {}

    chunks = []
    for i, chunk_text in enumerate(texts):
        # Try to detect section heading from chunk content
        section = _detect_section_heading(chunk_text)

        chunk_meta = {
            **base_metadata,
            "chunk_index": i,
            "total_chunks": len(texts),
        }
        if section:
            chunk_meta["section"] = section

        chunks.append(
            DocumentChunk(
                text=chunk_text,
                chunk_index=i,
                metadata=chunk_meta,
            )
        )

    return chunks


def _detect_section_heading(text: str) -> str | None:
    """Try to extract a section heading from the beginning of a chunk."""
    lines = text.strip().split("\n")
    for line in lines[:3]:
        line = line.strip()
        # Markdown headings
        if line.startswith("#"):
            return line.lstrip("#").strip()
        # Numbered sections like "1.2 Section Name"
        if len(line) < 100 and line and line[0].isdigit() and "." in line[:5]:
            return line
    return None
