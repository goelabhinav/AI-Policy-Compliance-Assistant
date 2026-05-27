import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class DocumentMetadata(BaseModel):
    """Optional metadata for a document upload."""

    title: str | None = None
    description: str | None = None
    department: str | None = None
    policy_owner: str | None = None
    policy_category: str | None = None
    version: str | None = None


class DocumentResponse(BaseModel):
    """Schema for document in API responses."""

    id: uuid.UUID
    filename: str
    original_filename: str
    file_type: str
    file_size: int
    status: str
    chunk_count: int
    title: str | None = None
    description: str | None = None
    department: str | None = None
    policy_owner: str | None = None
    policy_category: str | None = None
    version: str | None = None
    uploaded_by: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DocumentListResponse(BaseModel):
    """Paginated list of documents."""

    documents: list[DocumentResponse]
    total: int
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
