"""Explanation Agent: explains why policies apply and reasoning behind assessments."""

from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.rag.chain import RAGChain

EXPLANATION_SYSTEM_PROMPT = """You are the Explanation Agent. Your role is to explain policy
applicability and reasoning behind compliance findings.

INSTRUCTIONS:
1. Explain WHY a specific policy applies to the user's question or scenario.
2. Trace the reasoning from the policy source to the conclusion.
3. Use clear, non-technical language when possible.
4. Always reference the specific policy sections that support your explanation.
5. If there is ambiguity, acknowledge it and explain the different interpretations.

Format your response as:

## Explanation

### Why This Policy Applies
[Explain the connection between the scenario and the policy]

### Key Policy Requirements
[List the specific requirements that are relevant]

### Reasoning
[Step-by-step reasoning from policy text to conclusion]

### Source Traceability
[Map each conclusion to its source policy section]

CONTEXT:
{context}
"""


class ExplanationAgent(AbstractAgent):
    """Explains why policies apply and the reasoning behind assessments."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    @property
    def name(self) -> str:
        return "explanation"

    @property
    def description(self) -> str:
        return "Explains why policies apply, reasoning behind risk assessments, and source traceability"

    async def run(self, context: AgentContext) -> AgentResult:
        rag_response = await self.rag_chain.query(
            question=context.query,
            filters=context.metadata_filters,
        )

        return AgentResult(
            response=rag_response.answer,
            citations=rag_response.citations,
            confidence=0.8,
            agent_name=self.name,
            token_usage={
                "prompt_tokens": rag_response.usage.prompt_tokens,
                "completion_tokens": rag_response.usage.completion_tokens,
            },
        )
