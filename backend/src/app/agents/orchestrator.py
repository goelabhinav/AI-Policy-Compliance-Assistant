"""Agent orchestrator: routes queries to appropriate agents based on intent."""

import re

import structlog

from app.agents.audit_agent import AuditReportAgent
from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.agents.compliance_agent import ComplianceValidationAgent
from app.agents.explanation_agent import ExplanationAgent
from app.agents.policy_agent import PolicyRetrievalAgent
from app.agents.risk_agent import RiskAssessmentAgent
from app.rag.chain import RAGChain

logger = structlog.get_logger(__name__)

# Intent patterns for keyword-based routing
INTENT_PATTERNS = {
    "compliance_validation": [
        r"\b(violat|comply|compliance|compliant|non-compliant)\b",
        r"\b(check|validate|verify)\b.*\b(policy|requirement|standard)\b",
        r"\b(does this|is this|would this)\b.*\b(violat|comply|meet|satisfy)\b",
        r"\b(gap|violation|breach)\b",
    ],
    "risk_assessment": [
        r"\b(risk|risks)\b",
        r"\b(assess|assessment|evaluate|severity)\b",
        r"\b(impact|likelihood|mitigation)\b",
        r"\b(what.*risk|risk.*score)\b",
    ],
    "audit_report": [
        r"\b(audit|report|summary|executive)\b",
        r"\b(generate|create|produce)\b.*\b(report|summary|audit)\b",
        r"\b(evidence|checklist|documentation)\b.*\b(need|requir|missing)\b",
    ],
    "explanation": [
        r"\b(why|explain|reason|because)\b",
        r"\b(how come|what makes)\b",
        r"\b(trace|traceab|source of)\b",
    ],
    "policy_retrieval": [
        r"\b(what|which|where|how|when)\b.*\b(policy|policies|requirement|standard)\b",
        r"\b(show|find|search|retrieve|look up)\b.*\b(policy|policies)\b",
        r"\b(what.*apply|what.*required|what.*needed)\b",
    ],
}


class AgentOrchestrator:
    """Routes queries to the appropriate specialized agent."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain
        self.agents: dict[str, AbstractAgent] = {
            "policy_retrieval": PolicyRetrievalAgent(rag_chain),
            "compliance_validation": ComplianceValidationAgent(rag_chain),
            "risk_assessment": RiskAssessmentAgent(rag_chain),
            "audit_report": AuditReportAgent(rag_chain),
            "explanation": ExplanationAgent(rag_chain),
        }

    async def route(self, context: AgentContext) -> AgentResult:
        """Route a query to the appropriate agent.

        Args:
            context: AgentContext with the query and metadata.

        Returns:
            AgentResult from the selected agent.
        """
        intent = self.classify_intent(context.query)
        agent = self.agents[intent]

        logger.info(
            "orchestrator.route",
            query=context.query[:100],
            intent=intent,
            agent=agent.name,
        )

        result = await agent.run(context)
        return result

    def classify_intent(self, query: str) -> str:
        """Classify the query intent using keyword pattern matching.

        Falls back to 'policy_retrieval' for general questions.
        """
        query_lower = query.lower()
        scores: dict[str, int] = {}

        for intent, patterns in INTENT_PATTERNS.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    score += 1
            if score > 0:
                scores[intent] = score

        if not scores:
            return "policy_retrieval"

        # Return the highest-scoring intent
        return max(scores, key=scores.get)  # type: ignore[arg-type]
