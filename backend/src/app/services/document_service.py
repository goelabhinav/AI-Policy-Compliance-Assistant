import os
import uuid
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.core.errors import (
    FileTooLargeError,
    NotFoundError,
    UnsupportedFileTypeError,
)
from app.db.models.document import Document
from app.repositories.audit_repo import AuditRepository
from app.repositories.document_repo import DocumentRepository
from app.schemas.document import DocumentMetadata


class DocumentService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.doc_repo = DocumentRepository(session)
        self.audit_repo = AuditRepository(session)

    async def upload_document(
        self,
        file: UploadFile,
        user_id: uuid.UUID,
        metadata: DocumentMetadata | None = None,
        ip_address: str | None = None,
    ) -> Document:
        """Upload and store a document."""
        # Validate file type
        if not file.filename:
            raise UnsupportedFileTypeError(message="Filename is required")

        file_ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
        if file_ext not in settings.allowed_file_types_list:
            raise UnsupportedFileTypeError(
                message=f"File type '.{file_ext}' is not supported",
                detail={"allowed_types": settings.allowed_file_types_list},
            )

        # Read file content and validate size
        content = await file.read()
        if len(content) > settings.max_upload_size_bytes:
            raise FileTooLargeError(
                message=f"File exceeds maximum size of {settings.max_upload_size_mb}MB",
                detail={"max_size_mb": settings.max_upload_size_mb},
            )

        # Store file on disk
        upload_dir = Path(settings.upload_dir)
        upload_dir.mkdir(parents=True, exist_ok=True)

        stored_filename = f"{uuid.uuid4().hex}_{file.filename}"
        file_path = upload_dir / stored_filename

        with open(file_path, "wb") as f:
            f.write(content)

        # Create document record
        doc = Document(
            filename=stored_filename,
            original_filename=file.filename,
            file_type=file_ext,
            file_size=len(content),
            file_path=str(file_path),
            uploaded_by=user_id,
            title=metadata.title if metadata else None,
            description=metadata.description if metadata else None,
            department=metadata.department if metadata else None,
            policy_owner=metadata.policy_owner if metadata else None,
            policy_category=metadata.policy_category if metadata else None,
            version=metadata.version if metadata else None,
        )
        doc = await self.doc_repo.create(doc)

        await self.audit_repo.log(
            action="document.upload",
            user_id=user_id,
            resource_type="document",
            resource_id=str(doc.id),
            details=f"Uploaded {file.filename} ({file_ext}, {len(content)} bytes)",
            ip_address=ip_address,
        )
        await self.session.commit()
        return doc

    async def get_document(self, doc_id: uuid.UUID) -> Document:
        """Get a document by ID."""
        doc = await self.doc_repo.get_by_id(doc_id)
        if not doc:
            raise NotFoundError(message="Document not found")
        return doc

    async def list_documents(
        self,
        page: int = 1,
        page_size: int = 20,
        uploaded_by: uuid.UUID | None = None,
    ) -> tuple[list[Document], int]:
        """List documents with pagination."""
        return await self.doc_repo.list_documents(
            page=page, page_size=page_size, uploaded_by=uploaded_by
        )

    async def delete_document(
        self,
        doc_id: uuid.UUID,
        user_id: uuid.UUID,
        ip_address: str | None = None,
    ) -> None:
        """Delete a document and its file."""
        doc = await self.doc_repo.get_by_id(doc_id)
        if not doc:
            raise NotFoundError(message="Document not found")

        # Delete file from disk
        if os.path.exists(doc.file_path):
            os.remove(doc.file_path)

        await self.doc_repo.delete(doc_id)

        await self.audit_repo.log(
            action="document.delete",
            user_id=user_id,
            resource_type="document",
            resource_id=str(doc_id),
            details=f"Deleted {doc.original_filename}",
            ip_address=ip_address,
        )
        await self.session.commit()
