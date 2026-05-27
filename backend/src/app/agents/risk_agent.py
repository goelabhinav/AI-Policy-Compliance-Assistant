"""Risk Assessment Agent: generates compliance risk scores and mitigation suggestions."""

from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.rag.chain import RAGChain

RISK_SYSTEM_PROMPT = """You are the Risk Assessment Agent. Your role is to analyze scenarios
for compliance risks and generate a structured risk assessment.

INSTRUCTIONS:
1. Identify all compliance risks in the described scenario.
2. For each risk, provide: severity (Critical/High/Medium/Low), likelihood, impact, affected policies, and mitigation suggestions.
3. Calculate an overall risk score.

Output your response in this exact format:

## Risk Assessment

### Overall Risk Score: [Critical/High/Medium/Low]

### Identified Risks

**Risk 1: [Risk Name]**
- Severity: [Critical/High/Medium/Low]
- Likelihood: [High/Medium/Low]
- Impact: [High/Medium/Low]
- Affected Policy: [Source reference]
- Description: [What the risk is]
- Mitigation: [Suggested action to reduce risk]

[Continue for all identified risks...]

### Risk Summary
- Total risks identified: [N]
- Critical: [N], High: [N], Medium: [N], Low: [N]

### Recommended Actions
1. [Action 1]
2. [Action 2]
[...]

CONTEXT:
{context}
"""


class RiskAssessmentAgent(AbstractAgent):
    """Generates compliance risk scores and mitigation suggestions."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    @property
    def name(self) -> str:
        return "risk_assessment"

    @property
    def description(self) -> str:
        return "Analyzes scenarios for compliance risks with severity scores and mitigation suggestions"

    async def run(self, context: AgentContext) -> AgentResult:
        rag_response = await self.rag_chain.query(
            question=context.query,
            filters=context.metadata_filters,
        )

        risks = self._parse_risks(rag_response.answer)
        overall_score = self._calculate_overall_score(risks)

        return AgentResult(
            response=rag_response.answer,
            citations=rag_response.citations,
            confidence=0.8,
            agent_name=self.name,
            structured_data={
                "risks": risks,
                "overall_risk_score": overall_score,
                "risk_count": len(risks),
            },
            token_usage={
                "prompt_tokens": rag_response.usage.prompt_tokens,
                "completion_tokens": rag_response.usage.completion_tokens,
            },
        )

    def _parse_risks(self, response: str) -> list[dict]:
        """Extract risk items from the response."""
        risks = []
        lines = response.split("\n")
        current_risk: dict = {}

        for line in lines:
            line = line.strip()
            if line.startswith("**Risk") and ":" in line:
                if current_risk:
                    risks.append(current_risk)
                name = line.split(":", 1)[-1].strip().rstrip("*")
                current_risk = {"name": name}
            elif line.startswith("- Severity:"):
                current_risk["severity"] = line.replace("- Severity:", "").strip()
            elif line.startswith("- Likelihood:"):
                current_risk["likelihood"] = line.replace("- Likelihood:", "").strip()
            elif line.startswith("- Impact:"):
                current_risk["impact"] = line.replace("- Impact:", "").strip()
            elif line.startswith("- Mitigation:"):
                current_risk["mitigation"] = line.replace("- Mitigation:", "").strip()

        if current_risk:
            risks.append(current_risk)

        return risks

    def _calculate_overall_score(self, risks: list[dict]) -> str:
        severity_scores = {"critical": 4, "high": 3, "medium": 2, "low": 1}
        if not risks:
            return "Low"

        max_severity = max(
            severity_scores.get(r.get("severity", "low").lower(), 1) for r in risks
        )
        score_map = {4: "Critical", 3: "High", 2: "Medium", 1: "Low"}
        return score_map.get(max_severity, "Low")
