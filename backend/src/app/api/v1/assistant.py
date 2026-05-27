import uuid

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.user import User
from app.dependencies import get_current_user, get_db_session
from app.schemas.assistant import (
    AssistantQuery,
    AssistantResponse,
    ChatMessageResponse,
    ChatSessionResponse,
)
from app.services.assistant_service import AssistantService
from app.vectorstore.factory import create_vector_store

router = APIRouter(prefix="/assistant", tags=["assistant"])


def _get_assistant_service(request: Request, session: AsyncSession) -> AssistantService:
    """Create an AssistantService with the app's Qdrant client."""
    qdrant_client = getattr(request.app.state, "qdrant_client", None)
    vector_store = create_vector_store(client=qdrant_client)
    return AssistantService(session=session, vector_store=vector_store)


@router.post("/ask", response_model=AssistantResponse)
async def ask_assistant(
    data: AssistantQuery,
    request: Request,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> AssistantResponse:
    """Ask the compliance assistant a question."""
    service = _get_assistant_service(request, session)
    return await service.ask(
        question=data.question,
        user_id=current_user.id,
        session_id=data.session_id,
        filters=data.filters,
    )


@router.get("/sessions", response_model=list[ChatSessionResponse])
async def list_chat_sessions(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> list[ChatSessionResponse]:
    """List the current user's chat sessions."""
    from app.repositories.chat_repo import ChatRepository

    chat_repo = ChatRepository(session)
    sessions = await chat_repo.list_sessions(current_user.id)
    return [ChatSessionResponse.model_validate(s) for s in sessions]


@router.get("/sessions/{session_id}/messages", response_model=list[ChatMessageResponse])
async def get_session_messages(
    session_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> list[ChatMessageResponse]:
    """Get messages for a specific chat session."""
    from app.repositories.chat_repo import ChatRepository

    chat_repo = ChatRepository(session)
    messages = await chat_repo.get_messages(session_id)
    return [ChatMessageResponse.model_validate(m) for m in messages]
