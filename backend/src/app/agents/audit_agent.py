"""Audit Report Agent: creates executive summaries and audit-ready reports."""

from app.agents.base import AbstractAgent, AgentContext, AgentResult
from app.rag.chain import RAGChain

AUDIT_SYSTEM_PROMPT = """You are the Audit Report Agent. Your role is to generate structured,
audit-ready compliance reports.

INSTRUCTIONS:
1. Generate a professional audit report based on the query and available policy context.
2. Structure the report with clear sections.
3. Include specific policy references for all findings.
4. Provide actionable recommendations.

Output your response in this format:

# Audit Report

## Executive Summary
[2-3 paragraph overview of the audit scope, key findings, and overall assessment]

## Scope
[What was audited, which policies were evaluated]

## Findings

### Finding 1: [Title]
- **Severity**: [Critical/High/Medium/Low]
- **Policy Reference**: [Source]
- **Observation**: [What was found]
- **Impact**: [Business impact]
- **Recommendation**: [What should be done]

[Continue for all findings...]

## Evidence Requirements
- [ ] [Evidence item 1]
- [ ] [Evidence item 2]
[Checklist of required evidence for compliance]

## Recommendations
1. [Priority recommendation 1]
2. [Priority recommendation 2]
[...]

## Conclusion
[Summary and next steps]

CONTEXT:
{context}
"""


class AuditReportAgent(AbstractAgent):
    """Generates executive summaries and audit-ready reports."""

    def __init__(self, rag_chain: RAGChain):
        self.rag_chain = rag_chain

    @property
    def name(self) -> str:
        return "audit_report"

    @property
    def description(self) -> str:
        return "Creates executive summaries, audit-ready reports, and evidence checklists"

    async def run(self, context: AgentContext) -> AgentResult:
        rag_response = await self.rag_chain.query(
            question=context.query,
            filters=context.metadata_filters,
        )

        return AgentResult(
            response=rag_response.answer,
            citations=rag_response.citations,
            confidence=0.85,
            agent_name=self.name,
            structured_data={
                "report_type": "audit",
                "sections": self._extract_sections(rag_response.answer),
            },
            token_usage={
                "prompt_tokens": rag_response.usage.prompt_tokens,
                "completion_tokens": rag_response.usage.completion_tokens,
            },
        )

    def _extract_sections(self, response: str) -> list[str]:
        """Extract section headings from the report."""
        sections = []
        for line in response.split("\n"):
            line = line.strip()
            if line.startswith("## "):
                sections.append(line.lstrip("# ").strip())
            elif line.startswith("### "):
                sections.append(line.lstrip("# ").strip())
        return sections
