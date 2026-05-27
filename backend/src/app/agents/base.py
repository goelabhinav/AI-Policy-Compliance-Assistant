"""Base agent interface for all specialized agents."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from app.rag.context_builder import Citation


@dataclass
class AgentContext:
    """Context passed to an agent during execution."""

    query: str
    chat_history: list[dict] = field(default_factory=list)
    retrieved_chunks: list[dict] = field(default_factory=list)
    metadata_filters: dict | None = None
    user_id: str = ""


@dataclass
class AgentResult:
    """Result returned by an agent."""

    response: str
    citations: list[Citation] = field(default_factory=list)
    confidence: float = 0.0
    agent_name: str = ""
    structured_data: dict = field(default_factory=dict)
    token_usage: dict = field(default_factory=dict)


class AbstractAgent(ABC):
    """Base interface for all AI agents."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Agent name identifier."""
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        """Description of what this agent does (used for routing)."""
        ...

    @abstractmethod
    async def run(self, context: AgentContext) -> AgentResult:
        """Execute the agent with the given context.

        Args:
            context: AgentContext with query, history, and retrieved data.

        Returns:
            AgentResult with response, citations, and structured data.
        """
        ...
