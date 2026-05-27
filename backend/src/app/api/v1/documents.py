import uuid

from fastapi import APIRouter, Depends, Query, Request, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.user import User
from app.dependencies import get_current_user, get_db_session
from app.schemas.common import MessageResponse
from app.schemas.document import DocumentListResponse, DocumentMetadata, DocumentResponse
from app.services.document_service import DocumentService

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/upload", response_model=DocumentResponse, status_code=201)
async def upload_document(
    file: UploadFile,
    request: Request,
    title: str | None = None,
    description: str | None = None,
    department: str | None = None,
    policy_owner: str | None = None,
    policy_category: str | None = None,
    version: str | None = None,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> DocumentResponse:
    """Upload a policy document."""
    metadata = DocumentMetadata(
        title=title,
        description=description,
        department=department,
        policy_owner=policy_owner,
        policy_category=policy_category,
        version=version,
    )
    service = DocumentService(session)
    doc = await service.upload_document(
        file=file,
        user_id=current_user.id,
        metadata=metadata,
        ip_address=request.client.host if request.client else None,
    )
    return DocumentResponse.model_validate(doc)


@router.get("/", response_model=DocumentListResponse)
async def list_documents(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> DocumentListResponse:
    """List all uploaded documents."""
    service = DocumentService(session)
    documents, total = await service.list_documents(page=page, page_size=page_size)
    return DocumentListResponse(
        documents=[DocumentResponse.model_validate(d) for d in documents],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> DocumentResponse:
    """Get a specific document by ID."""
    service = DocumentService(session)
    doc = await service.get_document(document_id)
    return DocumentResponse.model_validate(doc)


@router.delete("/{document_id}", response_model=MessageResponse)
async def delete_document(
    document_id: uuid.UUID,
    request: Request,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> MessageResponse:
    """Delete a document."""
    service = DocumentService(session)
    await service.delete_document(
        doc_id=document_id,
        user_id=current_user.id,
        ip_address=request.client.host if request.client else None,
    )
    return MessageResponse(message="Document deleted successfully")
