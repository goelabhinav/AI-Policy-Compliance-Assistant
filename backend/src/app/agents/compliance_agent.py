"""Compliance Validation Agent: checks processes against policy requirements."""

import json

from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.llm.base import AbstractLLMProvider
from app.rag.chain import RAGChain

COMPLIANCE_SYSTEM_PROMPT = """You are the Compliance Validation Agent. Your role is to analyze a described
process, deployment, or workflow and check it against organizational policies.

Given the policy context and the user's description, you MUST output a structured compliance assessment.

INSTRUCTIONS:
1. Identify each relevant policy requirement from the context.
2. For each requirement, determine if the described process is: COMPLIANT, NON-COMPLIANT, or NEEDS REVIEW.
3. Provide a brief explanation for each finding with the specific policy citation.
4. Summarize the overall compliance status.

Output your response in this exact format:

## Compliance Assessment

### Overall Status: [COMPLIANT / NON-COMPLIANT / PARTIAL]

### Findings

**1. [Requirement Name]**
- Status: [COMPLIANT/NON-COMPLIANT/NEEDS REVIEW]
- Policy: [Source reference]
- Finding: [Brief explanation]

**2. [Requirement Name]**
- Status: [COMPLIANT/NON-COMPLIANT/NEEDS REVIEW]
- Policy: [Source reference]
- Finding: [Brief explanation]

[Continue for all relevant requirements...]

### Summary
[Brief summary of compliance gaps and recommended actions]

CONTEXT:
{context}
"""


class ComplianceValidationAgent(AbstractAgent):
    """Validates workflows and processes against policy requirements."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    @property
    def name(self) -> str:
        return "compliance_validation"

    @property
    def description(self) -> str:
        return "Checks whether workflows, deployments, or processes violate policy requirements"

    async def run(self, context: AgentContext) -> AgentResult:
        rag_response = await self.rag_chain.query(
            question=context.query,
            filters=context.metadata_filters,
        )

        # Parse structured findings from the response
        findings = self._parse_findings(rag_response.answer)

        return AgentResult(
            response=rag_response.answer,
            citations=rag_response.citations,
            confidence=0.85 if rag_response.chunks_after_rerank >= 2 else 0.6,
            agent_name=self.name,
            structured_data={
                "findings": findings,
                "overall_status": self._determine_overall_status(findings),
            },
            token_usage={
                "prompt_tokens": rag_response.usage.prompt_tokens,
                "completion_tokens": rag_response.usage.completion_tokens,
            },
        )

    def _parse_findings(self, response: str) -> list[dict]:
        """Extract structured findings from the response text."""
        findings = []
        lines = response.split("\n")
        current_finding: dict = {}

        for line in lines:
            line = line.strip()
            if line.startswith("**") and line.endswith("**"):
                if current_finding:
                    findings.append(current_finding)
                current_finding = {"name": line.strip("*").strip()}
            elif line.startswith("- Status:"):
                current_finding["status"] = line.replace("- Status:", "").strip()
            elif line.startswith("- Policy:"):
                current_finding["policy"] = line.replace("- Policy:", "").strip()
            elif line.startswith("- Finding:"):
                current_finding["finding"] = line.replace("- Finding:", "").strip()

        if current_finding:
            findings.append(current_finding)

        return findings

    def _determine_overall_status(self, findings: list[dict]) -> str:
        statuses = [f.get("status", "").upper() for f in findings]
        if any("NON-COMPLIANT" in s for s in statuses):
            return "NON-COMPLIANT"
        elif any("NEEDS REVIEW" in s for s in statuses):
            return "PARTIAL"
        elif findings:
            return "COMPLIANT"
        return "UNKNOWN"
