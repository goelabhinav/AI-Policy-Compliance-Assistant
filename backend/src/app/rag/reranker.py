"""Cross-encoder reranking for improved retrieval precision."""

import asyncio
from functools import partial

from app.rag.retriever import RetrievalResult


class CrossEncoderReranker:
    """Reranks retrieval results using a cross-encoder model."""

    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"):
        self.model_name = model_name
        self._model = None

    def _get_model(self):  # type: ignore[no-untyped-def]
        if self._model is None:
            from sentence_transformers import CrossEncoder

            self._model = CrossEncoder(self.model_name)
        return self._model

    async def rerank(
        self,
        query: str,
        results: list[RetrievalResult],
        top_n: int = 5,
    ) -> list[RetrievalResult]:
        """Rerank retrieval results using a cross-encoder.

        Args:
            query: The original query.
            results: List of retrieval results to rerank.
            top_n: Number of top results to return after reranking.

        Returns:
            Top-n results reranked by cross-encoder score.
        """
        if not results:
            return []

        if len(results) <= 1:
            return results[:top_n]

        model = self._get_model()
        pairs = [(query, r.text) for r in results]

        loop = asyncio.get_event_loop()
        scores = await loop.run_in_executor(
            None, partial(model.predict, pairs)
        )

        # Pair results with their reranking scores
        scored = list(zip(results, scores))
        scored.sort(key=lambda x: x[1], reverse=True)

        reranked = []
        for result, score in scored[:top_n]:
            result.score = float(score)
            reranked.append(result)

        return reranked
