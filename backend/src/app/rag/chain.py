"""RAG chain: retrieval + reranking + context building + LLM generation."""

import time
from dataclasses import dataclass, field

import structlog

from app.llm.base import AbstractLLMProvider, TokenUsage
from app.rag.context_builder import Citation, build_context
from app.rag.reranker import CrossEncoderReranker
from app.rag.retriever import Retriever

logger = structlog.get_logger(__name__)

RAG_SYSTEM_PROMPT = """You are an AI Policy & Compliance Assistant for an enterprise organization.
Your role is to answer questions about organizational policies, compliance requirements, and governance standards.

INSTRUCTIONS:
1. Answer ONLY based on the provided context below. Do not use external knowledge.
2. If the context does not contain enough information to answer the question, say "I don't have enough information in the available policies to answer this question."
3. ALWAYS cite your sources using the [Source N] markers from the context.
4. Be precise and specific. Quote relevant policy sections when appropriate.
5. If multiple policies are relevant, reference all of them.
6. Structure your response clearly with key points.
7. Never fabricate or assume policy requirements that aren't in the context.

CONTEXT:
{context}
"""


@dataclass
class RAGResponse:
    """Complete response from the RAG pipeline."""

    answer: str
    citations: list[Citation] = field(default_factory=list)
    usage: TokenUsage = field(default_factory=TokenUsage)
    retrieval_latency_ms: float = 0.0
    reranking_latency_ms: float = 0.0
    generation_latency_ms: float = 0.0
    total_latency_ms: float = 0.0
    model: str = ""
    chunks_retrieved: int = 0
    chunks_after_rerank: int = 0


class RAGChain:
    """Complete RAG pipeline combining retrieval, reranking, and generation."""

    def __init__(
        self,
        retriever: Retriever,
        llm_provider: AbstractLLMProvider,
        reranker: CrossEncoderReranker | None = None,
        top_k: int = 10,
        top_n_rerank: int = 5,
    ):
        self.retriever = retriever
        self.llm_provider = llm_provider
        self.reranker = reranker
        self.top_k = top_k
        self.top_n_rerank = top_n_rerank

    async def query(
        self,
        question: str,
        filters: dict | None = None,
        temperature: float = 0.1,
    ) -> RAGResponse:
        """Run the full RAG pipeline for a question.

        Args:
            question: The user's compliance/policy question.
            filters: Optional metadata filters for retrieval.
            temperature: LLM temperature for generation.

        Returns:
            RAGResponse with answer, citations, and metrics.
        """
        total_start = time.perf_counter()

        # 1. Retrieve
        retrieval_start = time.perf_counter()
        results = await self.retriever.retrieve(
            query=question,
            top_k=self.top_k,
            filters=filters,
        )
        retrieval_latency = (time.perf_counter() - retrieval_start) * 1000
        chunks_retrieved = len(results)

        logger.info(
            "rag.retrieval",
            question=question[:100],
            chunks_retrieved=chunks_retrieved,
            latency_ms=round(retrieval_latency, 2),
        )

        # 2. Rerank (if reranker is available)
        reranking_latency = 0.0
        if self.reranker and results:
            rerank_start = time.perf_counter()
            results = await self.reranker.rerank(
                query=question,
                results=results,
                top_n=self.top_n_rerank,
            )
            reranking_latency = (time.perf_counter() - rerank_start) * 1000

            logger.info(
                "rag.reranking",
                chunks_after_rerank=len(results),
                latency_ms=round(reranking_latency, 2),
            )

        chunks_after_rerank = len(results)

        # 3. Build context
        built_context = build_context(results)

        # 4. Generate response
        system_prompt = RAG_SYSTEM_PROMPT.format(context=built_context.context_text)

        generation_start = time.perf_counter()
        llm_response = await self.llm_provider.generate(
            prompt=question,
            system=system_prompt,
            temperature=temperature,
        )
        generation_latency = (time.perf_counter() - generation_start) * 1000

        total_latency = (time.perf_counter() - total_start) * 1000

        logger.info(
            "rag.generation",
            model=llm_response.model,
            tokens=llm_response.usage.total_tokens,
            latency_ms=round(generation_latency, 2),
        )

        return RAGResponse(
            answer=llm_response.content,
            citations=built_context.citations,
            usage=llm_response.usage,
            retrieval_latency_ms=round(retrieval_latency, 2),
            reranking_latency_ms=round(reranking_latency, 2),
            generation_latency_ms=round(generation_latency, 2),
            total_latency_ms=round(total_latency, 2),
            model=llm_response.model,
            chunks_retrieved=chunks_retrieved,
            chunks_after_rerank=chunks_after_rerank,
        )
