import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class CitationSchema(BaseModel):
    """Citation reference in an assistant response."""

    index: int
    source_file: str
    document_id: str
    section: str = ""
    score: float


class AssistantQuery(BaseModel):
    """Schema for a query to the assistant."""

    question: str = Field(min_length=1, max_length=5000)
    session_id: uuid.UUID | None = None
    filters: dict | None = None


class AssistantResponse(BaseModel):
    """Schema for an assistant response."""

    answer: str
    citations: list[CitationSchema]
    session_id: uuid.UUID
    message_id: uuid.UUID
    model: str
    metrics: dict = Field(default_factory=dict)


class ChatSessionResponse(BaseModel):
    """Schema for a chat session."""

    id: uuid.UUID
    title: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ChatMessageResponse(BaseModel):
    """Schema for a chat message."""

    id: uuid.UUID
    role: str
    content: str
    citations_json: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}
