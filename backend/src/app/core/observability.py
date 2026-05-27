"""Observability utilities: metrics tracking, latency, token usage."""

import time
from contextlib import contextmanager
from dataclasses import dataclass, field

import structlog

logger = structlog.get_logger(__name__)


@dataclass
class RequestMetrics:
    """Tracks metrics for a single request."""

    total_latency_ms: float = 0.0
    retrieval_latency_ms: float = 0.0
    reranking_latency_ms: float = 0.0
    generation_latency_ms: float = 0.0
    tokens_prompt: int = 0
    tokens_completion: int = 0
    chunks_retrieved: int = 0
    chunks_after_rerank: int = 0
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        result = {
            "total_latency_ms": self.total_latency_ms,
            "retrieval_latency_ms": self.retrieval_latency_ms,
            "reranking_latency_ms": self.reranking_latency_ms,
            "generation_latency_ms": self.generation_latency_ms,
            "tokens_prompt": self.tokens_prompt,
            "tokens_completion": self.tokens_completion,
            "tokens_total": self.tokens_prompt + self.tokens_completion,
            "chunks_retrieved": self.chunks_retrieved,
            "chunks_after_rerank": self.chunks_after_rerank,
        }
        result.update(self.extra)
        return result


@contextmanager
def track_latency(label: str):
    """Context manager to track latency of a code block.

    Usage:
        with track_latency("retrieval") as timer:
            results = await retriever.retrieve(query)
        print(timer.elapsed_ms)
    """
    timer = _Timer()
    try:
        yield timer
    finally:
        timer.stop()
        logger.info(
            f"latency.{label}",
            latency_ms=timer.elapsed_ms,
        )


class _Timer:
    def __init__(self) -> None:
        self._start = time.perf_counter()
        self.elapsed_ms = 0.0

    def stop(self) -> float:
        self.elapsed_ms = round((time.perf_counter() - self._start) * 1000, 2)
        return self.elapsed_ms
