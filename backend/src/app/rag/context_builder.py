"""Assemble retrieved chunks into context with citation markers."""

from dataclasses import dataclass

from app.rag.retriever import RetrievalResult


@dataclass
class Citation:
    """A citation reference for a source document."""

    index: int
    source_file: str
    document_id: str
    section: str
    score: float


@dataclass
class BuiltContext:
    """Context assembled from retrieval results."""

    context_text: str
    citations: list[Citation]


def build_context(results: list[RetrievalResult]) -> BuiltContext:
    """Build an LLM context string from retrieval results.

    Each chunk is labeled with a source marker [Source N] so the LLM
    can reference sources in its response.

    Args:
        results: Ranked retrieval results.

    Returns:
        BuiltContext with formatted text and citation metadata.
    """
    if not results:
        return BuiltContext(context_text="", citations=[])

    context_parts = []
    citations = []

    for i, result in enumerate(results, start=1):
        # Build a readable source label
        source_label = _format_source_label(result)

        context_parts.append(
            f"[Source {i}: {source_label}]\n{result.text}\n"
        )

        citations.append(
            Citation(
                index=i,
                source_file=result.source_file,
                document_id=result.document_id,
                section=result.section,
                score=result.score,
            )
        )

    context_text = "\n".join(context_parts)
    return BuiltContext(context_text=context_text, citations=citations)


def _format_source_label(result: RetrievalResult) -> str:
    """Create a human-readable source label."""
    parts = []

    # Use title from metadata, or fallback to document_id
    title = result.metadata.get("title", "")
    if not title:
        # Try to make a readable name from the document_id or source_file
        doc_id = result.document_id or result.source_file
        if doc_id:
            title = doc_id.split("/")[-1].replace("_", " ").replace(".md", "").title()

    if title:
        parts.append(title)

    if result.section:
        parts.append(f"Section: {result.section}")

    return ", ".join(parts) if parts else "Unknown Source"
