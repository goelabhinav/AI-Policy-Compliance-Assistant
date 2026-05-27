"""Multi-format document parser supporting PDF, DOCX, TXT, Markdown, CSV, and JSON."""

import csv
import json
from dataclasses import dataclass, field
from io import StringIO
from pathlib import Path


@dataclass
class ParsedDocument:
    """Result of parsing a document."""

    text: str
    format: str
    metadata: dict = field(default_factory=dict)
    pages: list[str] = field(default_factory=list)


def parse_document(file_path: str | Path) -> ParsedDocument:
    """Parse a document file and extract text content.

    Supports: PDF, DOCX, TXT, MD, CSV, JSON
    """
    path = Path(file_path)
    suffix = path.suffix.lower().lstrip(".")

    parsers = {
        "pdf": _parse_pdf,
        "docx": _parse_docx,
        "txt": _parse_text,
        "md": _parse_text,
        "csv": _parse_csv,
        "json": _parse_json,
    }

    parser = parsers.get(suffix)
    if not parser:
        raise ValueError(f"Unsupported file format: .{suffix}")

    return parser(path)


def _parse_pdf(path: Path) -> ParsedDocument:
    """Parse a PDF file using pypdf."""
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)

    full_text = "\n\n".join(pages)

    metadata = {}
    if reader.metadata:
        if reader.metadata.title:
            metadata["title"] = reader.metadata.title
        if reader.metadata.author:
            metadata["author"] = reader.metadata.author

    return ParsedDocument(
        text=full_text,
        format="pdf",
        metadata=metadata,
        pages=pages,
    )


def _parse_docx(path: Path) -> ParsedDocument:
    """Parse a DOCX file using python-docx."""
    from docx import Document

    doc = Document(str(path))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    full_text = "\n\n".join(paragraphs)

    metadata = {}
    if doc.core_properties.title:
        metadata["title"] = doc.core_properties.title
    if doc.core_properties.author:
        metadata["author"] = doc.core_properties.author

    return ParsedDocument(
        text=full_text,
        format="docx",
        metadata=metadata,
    )


def _parse_text(path: Path) -> ParsedDocument:
    """Parse a plain text or Markdown file."""
    text = path.read_text(encoding="utf-8")
    fmt = "md" if path.suffix.lower() == ".md" else "txt"

    # Try to extract title from first heading in Markdown
    metadata = {}
    if fmt == "md":
        for line in text.split("\n"):
            line = line.strip()
            if line.startswith("# "):
                metadata["title"] = line[2:].strip()
                break

    return ParsedDocument(
        text=text,
        format=fmt,
        metadata=metadata,
    )


def _parse_csv(path: Path) -> ParsedDocument:
    """Parse a CSV file into readable text."""
    text = path.read_text(encoding="utf-8")
    reader = csv.DictReader(StringIO(text))

    rows = []
    headers = reader.fieldnames or []
    for row in reader:
        row_text = "; ".join(f"{k}: {v}" for k, v in row.items() if v)
        rows.append(row_text)

    full_text = f"Columns: {', '.join(headers)}\n\n" + "\n".join(rows)

    return ParsedDocument(
        text=full_text,
        format="csv",
        metadata={"columns": headers, "row_count": len(rows)},
    )


def _parse_json(path: Path) -> ParsedDocument:
    """Parse a JSON file into readable text."""
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)

    # Pretty-print for readability
    formatted = json.dumps(data, indent=2)

    return ParsedDocument(
        text=formatted,
        format="json",
        metadata={"type": type(data).__name__},
    )
