import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.document import Document


class DocumentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, document: Document) -> Document:
        self.session.add(document)
        await self.session.flush()
        await self.session.refresh(document)
        return document

    async def get_by_id(self, doc_id: uuid.UUID) -> Document | None:
        result = await self.session.execute(select(Document).where(Document.id == doc_id))
        return result.scalar_one_or_none()

    async def list_documents(
        self,
        page: int = 1,
        page_size: int = 20,
        uploaded_by: uuid.UUID | None = None,
    ) -> tuple[list[Document], int]:
        query = select(Document).order_by(Document.created_at.desc())
        count_query = select(func.count()).select_from(Document)

        if uploaded_by:
            query = query.where(Document.uploaded_by == uploaded_by)
            count_query = count_query.where(Document.uploaded_by == uploaded_by)

        total_result = await self.session.execute(count_query)
        total = total_result.scalar_one()

        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)
        result = await self.session.execute(query)
        documents = list(result.scalars().all())

        return documents, total

    async def delete(self, doc_id: uuid.UUID) -> bool:
        document = await self.get_by_id(doc_id)
        if not document:
            return False
        await self.session.delete(document)
        await self.session.flush()
        return True

    async def update_status(self, doc_id: uuid.UUID, status: str, chunk_count: int = 0) -> None:
        document = await self.get_by_id(doc_id)
        if document:
            document.status = status  # type: ignore[assignment]
            document.chunk_count = chunk_count
            await self.session.flush()
