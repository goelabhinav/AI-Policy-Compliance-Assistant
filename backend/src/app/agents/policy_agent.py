"""Policy Retrieval Agent: finds relevant policies and regulations."""

from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.llm.base import AbstractLLMProvider
from app.rag.chain import RAGChain

POLICY_SYSTEM_ADDENDUM = """
You are the Policy Retrieval Agent. Your specific role is to:
1. Find and present relevant policy sections that apply to the user's question.
2. Provide exact quotes from policy documents when possible.
3. Organize your response by policy area if multiple policies apply.
4. Always include the policy name, section number, and effective date when available.
5. If no relevant policies are found, clearly state that.
"""


class PolicyRetrievalAgent(AbstractAgent):
    """Finds relevant policies and regulations."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    @property
    def name(self) -> str:
        return "policy_retrieval"

    @property
    def description(self) -> str:
        return "Finds and retrieves relevant policies, regulations, and standards"

    async def run(self, context: AgentContext) -> AgentResult:
        rag_response = await self.rag_chain.query(
            question=context.query,
            filters=context.metadata_filters,
        )

        return AgentResult(
            response=rag_response.answer,
            citations=rag_response.citations,
            confidence=self._estimate_confidence(rag_response.chunks_after_rerank),
            agent_name=self.name,
            token_usage={
                "prompt_tokens": rag_response.usage.prompt_tokens,
                "completion_tokens": rag_response.usage.completion_tokens,
            },
        )

    def _estimate_confidence(self, chunk_count: int) -> float:
        if chunk_count >= 3:
            return 0.9
        elif chunk_count >= 1:
            return 0.7
        return 0.3
