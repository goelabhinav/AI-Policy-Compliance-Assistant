# Artificial Intelligence Governance Policy

| Field              | Value                                              |
|--------------------|----------------------------------------------------|
| **Policy ID**      | MFG-AIG-001                                        |
| **Version**        | 2.1                                                |
| **Effective Date** | March 1, 2026                                      |
| **Review Date**    | March 1, 2027                                      |
| **Policy Owner**   | Dr. Priya Anand, VP of Data Science & AI            |
| **Department**     | Enterprise Data & Artificial Intelligence           |
| **Approved By**    | Sandra Morales, Chief Information Officer; James Whitfield, Chief Risk Officer |
| **Classification** | Internal Use Only                                  |
| **Last Reviewed**  | February 12, 2026                                  |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Responsible AI Principles](#4-responsible-ai-principles)
5. [AI Risk Classification Framework](#5-ai-risk-classification-framework)
6. [Approved AI Usage](#6-approved-ai-usage)
7. [Prohibited AI Usage](#7-prohibited-ai-usage)
8. [Human Oversight Requirements](#8-human-oversight-requirements)
9. [Model Evaluation and Validation](#9-model-evaluation-and-validation)
10. [Hallucination Mitigation and Output Reliability](#10-hallucination-mitigation-and-output-reliability)
11. [Data Governance for AI Systems](#11-data-governance-for-ai-systems)
12. [AI System Inventory and Lifecycle Management](#12-ai-system-inventory-and-lifecycle-management)
13. [Compliance and Enforcement](#13-compliance-and-enforcement)
14. [Related Documents](#14-related-documents)
15. [Version History](#15-version-history)

---

## 1. Purpose

This policy establishes the governance framework for the responsible development, deployment, and use of Artificial Intelligence ("AI") and Machine Learning ("ML") technologies at Meridian Financial Group ("Meridian" or "the Company"). As AI capabilities are increasingly integrated into business operations, risk management, customer engagement, and decision support, it is essential that these technologies are governed with the same rigor applied to other critical enterprise systems.

This policy defines the principles, risk classifications, permitted and prohibited use cases, human oversight requirements, and validation standards that apply to all AI and ML systems used within Meridian. It reflects our commitment to deploying AI technologies in a manner that is transparent, fair, accountable, and aligned with applicable laws and regulations, including but not limited to the Equal Credit Opportunity Act (ECOA), the Fair Credit Reporting Act (FCRA), OCC guidance on model risk management (SR 11-7), and emerging federal and state AI regulation.

## 2. Scope

### 2.1 In Scope

This policy applies to:

- All employees, contractors, consultants, and third-party personnel who develop, deploy, operate, or use AI/ML systems on behalf of Meridian.
- All AI and ML technologies, including but not limited to: large language models (LLMs), generative AI systems, predictive analytics models, natural language processing (NLP) systems, computer vision systems, robotic process automation (RPA) with AI components, and recommendation engines.
- AI systems developed internally, procured from third-party vendors, accessed via APIs, or consumed as Software-as-a-Service (SaaS) platforms.
- AI systems used in production, pre-production testing, research and development, and proof-of-concept initiatives.

### 2.2 Out of Scope

- Traditional rule-based automation and deterministic business logic that does not incorporate statistical learning or generative capabilities.
- Standard business intelligence and reporting tools that rely solely on predefined queries and aggregations.

## 3. Definitions

| Term                           | Definition                                                                                          |
|--------------------------------|------------------------------------------------------------------------------------------------------|
| **Artificial Intelligence (AI)** | Systems that use computational techniques to perform tasks that typically require human intelligence, including learning, reasoning, and generating content. |
| **Machine Learning (ML)**       | A subset of AI in which algorithms improve their performance on a task through exposure to data without being explicitly programmed for each scenario. |
| **Generative AI**              | AI systems capable of producing new content (text, images, code, audio) based on patterns learned from training data. |
| **Large Language Model (LLM)** | A generative AI model trained on large text corpora that can generate, summarize, translate, and reason about natural language. |
| **Model Risk**                 | The potential for adverse consequences from decisions based on incorrect or misused model outputs.    |
| **Hallucination**              | An AI system output that is factually incorrect, fabricated, or unsupported by the input data or knowledge base. |
| **Retrieval-Augmented Generation (RAG)** | A technique that augments AI generation by retrieving relevant information from a curated knowledge base before producing a response. |
| **Human-in-the-Loop (HITL)**   | A system design in which a qualified human must review and approve AI-generated outputs before they are acted upon or delivered. |
| **Bias**                       | Systematic and repeatable errors in an AI system that create unfair outcomes for specific groups of people. |

## 4. Responsible AI Principles

All AI activities at Meridian must align with the following foundational principles. These principles guide decision-making throughout the AI lifecycle, from ideation through retirement.

### 4.1 Transparency

AI systems must be explainable to the degree appropriate for their risk level and use case. Stakeholders affected by AI-driven decisions have a right to understand the basis for those decisions. Meridian will:

- Maintain documentation of all AI system architectures, training data sources, and decision logic.
- Provide plain-language explanations of AI-driven outcomes to customers when those outcomes affect their financial products, services, or applications.
- Disclose to customers when they are interacting with an AI system rather than a human representative, in compliance with applicable consumer protection regulations.

### 4.2 Fairness

AI systems must not produce outcomes that unlawfully discriminate against individuals on the basis of race, color, religion, national origin, sex, marital status, age, or other characteristics protected under applicable federal and state law. Meridian will:

- Conduct bias testing and disparate impact analysis on all AI models that influence decisions affecting customers (e.g., credit decisions, pricing, fraud scoring).
- Establish thresholds for acceptable disparate impact and require remediation when thresholds are exceeded.
- Engage the Fair Lending and Compliance teams in the review of any AI system used in lending or underwriting decisions.

### 4.3 Accountability

Clear ownership and accountability must be established for every AI system. Meridian will:

- Assign a designated Model Owner for each AI system, responsible for its performance, compliance, and risk profile.
- Ensure that AI systems do not operate as unaccountable "black boxes" -- all AI-driven decisions that materially affect customers or operations must have a traceable chain of human accountability.
- Maintain audit trails for all AI system inputs, outputs, and decisions for the retention period specified in the Enterprise Records Retention Policy (MFG-REC-001).

### 4.4 Privacy and Data Protection

AI systems must comply with Meridian's data privacy obligations and handle personal data in accordance with the Enterprise Data Privacy Policy (MFG-PRI-001). Specifically:

- AI systems must not be trained on or process customer data without a documented legal basis and data governance approval.
- Data minimization principles apply: AI systems must use only the minimum data necessary to achieve their intended purpose.
- Customer data used for AI model training must be anonymized or pseudonymized unless a specific exemption is granted by the Data Privacy Officer.

### 4.5 Safety and Reliability

AI systems must be tested and validated to ensure they perform reliably and do not cause unintended harm. Meridian will:

- Require pre-deployment testing and ongoing monitoring for all AI systems in production.
- Implement safeguards (guardrails, content filters, output validation) to prevent harmful or inappropriate outputs.
- Maintain the ability to disable or roll back any AI system rapidly if safety concerns arise.

## 5. AI Risk Classification Framework

All AI systems must be classified according to their risk level before deployment. The risk classification determines the level of governance, oversight, testing, and approval required.

### 5.1 High Risk

**Criteria:** AI systems that directly influence decisions with significant financial, legal, or safety impact on customers or the Company. Systems whose failure or misuse could result in regulatory action, material financial loss, or reputational harm.

**Examples:**
- Credit scoring or underwriting models that determine customer eligibility for financial products.
- Fraud detection systems that trigger account restrictions, freezes, or transaction blocks.
- Anti-money laundering (AML) transaction monitoring models.
- AI-powered customer identity verification systems.
- Any AI system making or recommending decisions subject to fair lending regulations.

**Governance Requirements:**
- Full model validation by the independent Model Risk Management (MRM) team before deployment.
- Bias testing and disparate impact analysis before deployment and quarterly thereafter.
- CRO and CIO sign-off required for production deployment.
- Continuous performance monitoring with automated drift detection and alerting.
- Annual independent model review.

### 5.2 Medium Risk

**Criteria:** AI systems that support or augment human decision-making in business operations but do not autonomously make high-impact decisions. Systems whose outputs are reviewed by qualified personnel before action is taken.

**Examples:**
- AI-assisted document summarization for regulatory filings (with human review before submission).
- Customer service chatbots that handle routine inquiries and escalate complex cases to human agents.
- Predictive analytics for operational capacity planning.
- AI-powered internal search and knowledge retrieval tools.
- Code generation assistants used by engineering teams (with mandatory code review).

**Governance Requirements:**
- Model validation by the AI Governance team before deployment.
- Bias testing where applicable (e.g., customer-facing applications).
- Director-level sign-off within the owning business unit.
- Quarterly performance review and semi-annual model refresh assessment.

### 5.3 Low Risk

**Criteria:** AI systems used for internal productivity, exploration, or non-decision-critical functions where outputs do not directly affect customers or trigger business actions without human intervention.

**Examples:**
- AI-powered meeting transcription and summarization for internal use.
- Grammar and writing assistance tools for internal documents.
- AI-generated code suggestions in development environments (with developer review and testing).
- Data visualization recommendations in analytics platforms.

**Governance Requirements:**
- Registration in the AI System Inventory.
- Compliance with data handling and acceptable use policies.
- Team lead approval for adoption.
- Annual review for continued appropriateness.

## 6. Approved AI Usage

The following AI use cases are approved for use at Meridian, subject to the conditions specified for each. Employees seeking to use AI for purposes not listed below must submit a request to the AI Governance team for evaluation.

### 6.1 Code Assistance

AI-powered code generation and completion tools (e.g., GitHub Copilot, internal code assistants) are approved for use by engineering teams under the following conditions:

- All AI-generated code must undergo the same peer review process as human-written code per the Software Development Lifecycle Policy (MFG-ENG-003).
- AI-generated code must not be committed to version control without a human developer verifying its correctness, security, and adherence to Meridian coding standards.
- Proprietary business logic, customer data, and classified information must not be provided as input to external AI code assistants.
- Usage must comply with software licensing requirements; developers must verify that AI-generated code does not introduce licensing conflicts.

### 6.2 Data Analysis and Insights

AI tools for data exploration, pattern identification, and statistical analysis are approved under the following conditions:

- Data used in AI-assisted analysis must comply with the Enterprise Data Governance Policy (MFG-DGV-001) regarding classification, access controls, and handling requirements.
- AI-generated analytical findings must be independently validated by a qualified analyst before being used to inform business decisions.
- Results presented to stakeholders must clearly indicate where AI-assisted analysis was used and the confidence level of the findings.

### 6.3 Document Summarization and Drafting

AI tools may be used to summarize documents, draft communications, and assist with content creation under the following conditions:

- All AI-generated summaries of regulatory, legal, or compliance documents must be reviewed for accuracy by a subject matter expert before distribution or reliance.
- AI-drafted external communications (customer letters, marketing materials, regulatory filings) must undergo the standard review and approval workflow, including Compliance review where required.
- Documents classified as Confidential or Restricted must not be processed through external AI services. Only Meridian-approved, internally-hosted AI tools may be used for classified documents.

## 7. Prohibited AI Usage

The following uses of AI are strictly prohibited at Meridian. Violations will be treated as a serious policy breach subject to the enforcement provisions in Section 13.

### 7.1 Autonomous Financial Decisions

AI systems must not make autonomous decisions regarding credit approvals, loan pricing, account closures, transaction authorizations, or any other financial action affecting a customer without qualified human review and approval. This prohibition applies regardless of the AI system's measured accuracy or the transaction value.

**Rationale:** Regulatory requirements, including OCC SR 11-7 and fair lending laws, require human accountability for financial decisions. Autonomous AI-driven financial decisions create unacceptable model risk and regulatory exposure.

### 7.2 Customer-Facing Deployment Without Human Review

AI-generated content, responses, or recommendations must not be delivered directly to customers without prior review by a qualified human. This includes:

- AI-generated responses to customer inquiries regarding their accounts, products, or complaints.
- AI-generated financial advice, product recommendations, or personalized offers.
- AI-generated disclosures, notices, or contractual language.

Customer-facing chatbots and virtual assistants may handle routine, pre-approved interaction flows (e.g., branch hours, general product information) but must escalate to a human agent for account-specific inquiries, complaints, or advisory interactions.

### 7.3 Processing Classified Data Through Unapproved AI Systems

Data classified as Restricted or Confidential under the Enterprise Data Classification Policy (MFG-DGV-002) must not be processed through AI systems that have not been explicitly approved for that data classification level. This includes but is not limited to:

- Customer personally identifiable information (PII), financial account data, and Social Security numbers.
- Material non-public information (MNPI) subject to insider trading regulations.
- Merger and acquisition planning documents and board-level strategic materials.
- Internal audit findings, regulatory examination reports, and compliance investigation files.

External AI services (including cloud-hosted LLM APIs) are not approved for processing Restricted or Confidential data unless a specific data processing agreement is in place and the service has been approved through the Vendor Risk Management process (MFG-VRM-001).

### 7.4 Additional Prohibited Uses

- Using AI to generate or facilitate deceptive, misleading, or manipulative communications to customers, regulators, or business partners.
- Using AI to circumvent internal controls, access restrictions, or compliance monitoring.
- Training AI models on customer data without Data Governance Committee approval and a documented legal basis.
- Deploying AI systems in production without registration in the AI System Inventory and completion of the required risk classification review.

## 8. Human Oversight Requirements

### 8.1 General Requirement

**Human oversight is required for all AI-generated outputs that inform, influence, or constitute business decisions at Meridian.** The level of oversight must be proportionate to the risk classification of the AI system and the potential impact of the decision.

### 8.2 Oversight by Risk Level

| Risk Level | Oversight Requirement                                                                                     |
|------------|-----------------------------------------------------------------------------------------------------------|
| High       | Qualified subject matter expert must review and explicitly approve every AI-generated output before action is taken. Approval must be documented with the reviewer's identity and timestamp. |
| Medium     | Qualified reviewer must validate AI-generated outputs on a sampling basis (minimum 20% of outputs) with full review for any output flagged by automated quality checks. |
| Low        | User is responsible for reviewing AI-generated outputs before use. Automated quality checks are recommended but not mandated. |

### 8.3 Reviewer Qualifications

Individuals designated as human reviewers for AI-generated outputs must:

- Possess subject matter expertise relevant to the domain of the AI system's output.
- Have completed the AI Literacy and Responsible AI Training (administered annually by the AI Governance team).
- Be independent of the AI system's development team (for High-risk systems).
- Understand the limitations and failure modes of the specific AI system they are reviewing.

## 9. Model Evaluation and Validation

### 9.1 Pre-Deployment Validation

All AI models must undergo validation before production deployment. The scope of validation is determined by the AI risk classification.

#### 9.1.1 Bias Testing

Bias testing is required for all High-risk and Medium-risk AI systems that produce outputs affecting customers. Bias testing must:

- Evaluate model outputs across legally protected classes (race, ethnicity, sex, age, national origin, and other applicable categories).
- Use both statistical parity metrics and individual fairness metrics appropriate to the use case.
- Establish documented thresholds for acceptable disparate impact ratios (the standard threshold is an adverse impact ratio no lower than 0.80, consistent with the four-fifths rule, unless a different threshold is justified and approved by the Fair Lending team).
- Be conducted by the Model Risk Management team or a qualified independent third party.
- Include testing on representative datasets that reflect the demographic composition of Meridian's customer base.

#### 9.1.2 Accuracy Benchmarks

All AI models must meet documented accuracy benchmarks before production deployment. Benchmarks must:

- Be defined collaboratively by the Model Owner, the AI Governance team, and the relevant business stakeholders.
- Include precision, recall, F1-score, and use-case-specific metrics (e.g., false positive rates for fraud detection, default prediction accuracy for credit models).
- Be validated on holdout test datasets that were not used during model training.
- Establish minimum performance thresholds below which the model must not be deployed or must be immediately flagged for review if performance degrades in production.

### 9.2 Ongoing Monitoring

All production AI systems must be monitored continuously for:

- **Performance Drift:** Statistical monitoring of model accuracy, precision, and recall against established benchmarks. Alerts must be configured for performance degradation exceeding defined thresholds.
- **Data Drift:** Monitoring of input data distributions for significant shifts that may indicate the model is operating outside its validated conditions.
- **Bias Drift:** For High-risk models, quarterly reassessment of fairness metrics to detect emerging disparate impact patterns.
- **Operational Health:** Availability, latency, error rates, and resource utilization of AI system infrastructure.

### 9.3 Model Revalidation

Full model revalidation is required:

- Annually for all High-risk models.
- Every two years for Medium-risk models.
- When a model undergoes a material change (retraining on new data, architecture change, feature modification).
- When monitoring detects performance or bias drift exceeding established thresholds.

## 10. Hallucination Mitigation and Output Reliability

AI systems that generate natural language or other content (generative AI, LLMs) present a unique risk of producing plausible but factually incorrect outputs ("hallucinations"). Meridian requires the following mitigations for all generative AI systems.

### 10.1 Retrieval-Augmented Generation (RAG) with Citations

Generative AI systems used for knowledge retrieval, document summarization, or question-answering at Meridian must implement Retrieval-Augmented Generation (RAG) architecture that:

- Retrieves relevant information from curated, authoritative knowledge bases before generating a response.
- Includes explicit citations to source documents in every generated response, enabling the reviewer to verify the factual basis of the output.
- Limits the model's response to information supported by retrieved sources, with clear indication when the model's confidence is below the established threshold.
- Uses Meridian-approved knowledge bases that are maintained, version-controlled, and periodically reviewed for accuracy and completeness.

### 10.2 Confidence Thresholds

All generative AI systems must implement confidence scoring for their outputs:

- A minimum confidence threshold must be established for each AI system based on its risk classification and use case. The default minimum confidence threshold is 0.85 for High-risk systems and 0.75 for Medium-risk systems.
- Outputs below the confidence threshold must be flagged for mandatory human review and must not be presented to the end user as definitive.
- When the system cannot produce a response meeting the confidence threshold, it must clearly indicate its uncertainty and recommend that the user consult a human expert or authoritative source.

### 10.3 Output Validation Controls

- Automated fact-checking against structured data sources must be implemented where feasible (e.g., validating numerical claims against databases).
- Output filters must be deployed to detect and suppress known categories of harmful, inappropriate, or off-topic content.
- For customer-facing applications, output must be constrained to the approved topic domain; the system must decline to respond to out-of-scope requests.

## 11. Data Governance for AI Systems

### 11.1 Training Data Requirements

- All training datasets must be documented in the Enterprise Data Catalog, including source, collection methodology, known limitations, and any demographic annotations.
- Training data must be reviewed for representativeness, label accuracy, and potential sources of bias before use.
- Customer data used for model training requires Data Governance Committee approval and must comply with applicable privacy notices and consent requirements.

### 11.2 Inference Data Handling

- Data processed by AI systems during inference (real-time inputs and outputs) must be handled in accordance with its classification level.
- AI system logs containing customer data must be encrypted at rest and in transit and retained in accordance with the Enterprise Records Retention Policy.
- Access to AI system logs and output records is restricted to authorized personnel on a need-to-know basis.

## 12. AI System Inventory and Lifecycle Management

### 12.1 AI System Inventory

All AI systems -- including proofs of concept, pilots, and production deployments -- must be registered in the centralized AI System Inventory maintained by the AI Governance team. The inventory record must include:

- System name, description, and purpose.
- Risk classification (High/Medium/Low).
- Model Owner and supporting team.
- Data sources and data classification levels.
- Deployment status (development, pilot, production, retired).
- Dates of last validation, bias test, and performance review.

### 12.2 Lifecycle Phases

AI systems at Meridian progress through the following governed lifecycle phases:

1. **Ideation and Proposal:** Business case and initial risk assessment submitted to the AI Governance team.
2. **Development and Testing:** Model development, training, and internal testing in non-production environments.
3. **Validation:** Independent model validation per Section 9, including bias testing and accuracy benchmarking.
4. **Approval and Deployment:** Approval per risk classification governance requirements; deployment via the standard release governance process (MFG-REL-001).
5. **Production Monitoring:** Ongoing monitoring, periodic revalidation, and performance reporting.
6. **Retirement:** Decommissioning, archival of model artifacts and documentation, and notification to dependent systems and stakeholders.

## 13. Compliance and Enforcement

### 13.1 Policy Compliance

Compliance with this policy is mandatory for all personnel within scope. The AI Governance team conducts quarterly compliance reviews, including:

- Verification that all production AI systems are registered in the AI System Inventory.
- Audit of human oversight documentation for High-risk AI systems.
- Review of bias testing and performance monitoring reports.
- Assessment of adherence to approved and prohibited use case requirements.

### 13.2 Non-Compliance

Violations of this policy may result in:

- Immediate suspension of the non-compliant AI system pending investigation.
- Mandatory remedial training for the responsible individual or team.
- Formal performance action, up to and including termination, for willful or repeated violations.
- Regulatory reporting obligations if a violation involves a breach of applicable law or regulation.

### 13.3 Exception Process

Exceptions to this policy must be submitted to the AI Governance team using the AI Policy Exception Request Form. Exceptions require approval from:

- Dr. Priya Anand, VP of Data Science & AI (all exceptions).
- James Whitfield, Chief Risk Officer (exceptions to High-risk AI system requirements).
- Sandra Morales, Chief Information Officer (exceptions to prohibited use cases).

Approved exceptions are time-limited (maximum 12 months), must include compensating controls, and are subject to periodic review.

## 14. Related Documents

| Document                                      | Policy ID    |
|-----------------------------------------------|-------------|
| Enterprise Data Governance Policy              | MFG-DGV-001 |
| Enterprise Data Classification Policy          | MFG-DGV-002 |
| Enterprise Data Privacy Policy                 | MFG-PRI-001 |
| Model Risk Management Framework               | MFG-MRM-001 |
| Software Development Lifecycle Policy          | MFG-ENG-003 |
| Vendor Risk Management Policy                  | MFG-VRM-001 |
| Release Governance Policy                      | MFG-REL-001 |
| Enterprise Records Retention Policy            | MFG-REC-001 |
| Acceptable Use of Technology Policy            | MFG-SEC-002 |

## 15. Version History

| Version | Date              | Author                             | Description                                                                                           |
|---------|-------------------|------------------------------------|-------------------------------------------------------------------------------------------------------|
| 1.0     | June 15, 2024     | Dr. Priya Anand                    | Initial policy creation establishing AI governance framework.                                         |
| 1.1     | September 20, 2024| Dr. Priya Anand, Michael Torres    | Added prohibited use cases for customer-facing AI; clarified human oversight requirements.            |
| 1.2     | January 8, 2025   | Dr. Priya Anand                    | Updated bias testing requirements to align with OCC model risk management guidance; added disparate impact ratio thresholds. |
| 2.0     | July 22, 2025     | Dr. Priya Anand, Karen Liu, Raj Patel | Major revision: introduced AI risk classification framework, expanded hallucination mitigation requirements, added RAG and confidence threshold standards, established AI System Inventory requirement. |
| 2.1     | February 12, 2026 | Dr. Priya Anand                    | Annual review: updated approved AI use cases to include code assistance, refined confidence thresholds, added data governance for AI section, clarified exception process. |

---

*This document is the property of Meridian Financial Group and is classified as Internal Use Only. Unauthorized distribution outside the organization is prohibited. For questions regarding this policy, contact the AI Governance team at ai-governance@meridianfg.com.*
