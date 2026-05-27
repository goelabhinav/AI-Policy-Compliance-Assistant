from pydantic import BaseModel


class MessageResponse(BaseModel):
    """Generic message response."""

    message: str


class PaginatedResponse(BaseModel):
    """Base for paginated responses."""

    total: int
    page: int
    page_size: int
    has_next: bool
