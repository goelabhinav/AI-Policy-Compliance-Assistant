"""Assistant service: orchestrates the RAG pipeline and manages chat sessions."""

import json
import uuid

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.embeddings.factory import create_embedding_provider
from app.llm.factory import create_llm_provider
from app.rag.chain import RAGChain, RAGResponse
from app.rag.reranker import CrossEncoderReranker
from app.rag.retriever import Retriever
from app.repositories.audit_repo import AuditRepository
from app.repositories.chat_repo import ChatRepository
from app.schemas.assistant import AssistantResponse, CitationSchema
from app.vectorstore.base import AbstractVectorStore

logger = structlog.get_logger(__name__)


class AssistantService:
    def __init__(self, session: AsyncSession, vector_store: AbstractVectorStore):
        self.session = session
        self.chat_repo = ChatRepository(session)
        self.audit_repo = AuditRepository(session)
        self.vector_store = vector_store

    async def ask(
        self,
        question: str,
        user_id: uuid.UUID,
        session_id: uuid.UUID | None = None,
        filters: dict | None = None,
    ) -> AssistantResponse:
        """Process a user question through the RAG pipeline.

        Args:
            question: The user's question.
            user_id: The authenticated user's ID.
            session_id: Optional existing chat session ID.
            filters: Optional metadata filters for retrieval.

        Returns:
            AssistantResponse with answer, citations, and metrics.
        """
        # Get or create chat session
        if session_id:
            chat_session = await self.chat_repo.get_session(session_id)
            if not chat_session:
                chat_session = await self.chat_repo.create_session(
                    user_id=user_id, title=question[:100]
                )
        else:
            chat_session = await self.chat_repo.create_session(
                user_id=user_id, title=question[:100]
            )

        # Save user message
        await self.chat_repo.add_message(
            session_id=chat_session.id,
            role="user",
            content=question,
        )

        # Build and execute RAG chain
        rag_response = await self._run_rag_chain(question, filters)

        # Format citations
        citations = [
            CitationSchema(
                index=c.index,
                source_file=c.source_file,
                document_id=c.document_id,
                section=c.section,
                score=c.score,
            )
            for c in rag_response.citations
        ]

        # Save assistant message
        assistant_message = await self.chat_repo.add_message(
            session_id=chat_session.id,
            role="assistant",
            content=rag_response.answer,
            citations_json=json.dumps([c.model_dump() for c in citations]),
            token_usage_prompt=rag_response.usage.prompt_tokens,
            token_usage_completion=rag_response.usage.completion_tokens,
            retrieval_latency_ms=int(rag_response.retrieval_latency_ms),
            generation_latency_ms=int(rag_response.generation_latency_ms),
        )

        # Audit log
        await self.audit_repo.log(
            action="assistant.query",
            user_id=user_id,
            resource_type="chat_session",
            resource_id=str(chat_session.id),
            details=f"Query: {question[:200]}",
        )

        await self.session.commit()

        return AssistantResponse(
            answer=rag_response.answer,
            citations=citations,
            session_id=chat_session.id,
            message_id=assistant_message.id,
            model=rag_response.model,
            metrics={
                "retrieval_latency_ms": rag_response.retrieval_latency_ms,
                "reranking_latency_ms": rag_response.reranking_latency_ms,
                "generation_latency_ms": rag_response.generation_latency_ms,
                "total_latency_ms": rag_response.total_latency_ms,
                "chunks_retrieved": rag_response.chunks_retrieved,
                "chunks_after_rerank": rag_response.chunks_after_rerank,
                "tokens_prompt": rag_response.usage.prompt_tokens,
                "tokens_completion": rag_response.usage.completion_tokens,
            },
        )

    async def _run_rag_chain(
        self, question: str, filters: dict | None
    ) -> RAGResponse:
        """Build and run the RAG chain."""
        embedding_provider = create_embedding_provider()
        llm_provider = create_llm_provider()

        retriever = Retriever(
            embedding_provider=embedding_provider,
            vector_store=self.vector_store,
        )

        reranker = CrossEncoderReranker()

        chain = RAGChain(
            retriever=retriever,
            llm_provider=llm_provider,
            reranker=reranker,
        )

        return await chain.query(question=question, filters=filters)
