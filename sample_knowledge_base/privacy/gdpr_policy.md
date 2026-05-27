# GDPR and Data Privacy Policy

| **Field**            | **Value**                                                  |
|----------------------|------------------------------------------------------------|
| **Policy ID**        | MFG-PRI-001                                                |
| **Version**          | 3.0                                                        |
| **Effective Date**   | February 1, 2025                                           |
| **Next Review Date** | February 1, 2026                                           |
| **Policy Owner**     | Dr. Anya Petrova, Data Protection Officer (DPO)            |
| **Department**       | Legal, Privacy & Data Protection                           |
| **Classification**   | Internal - Confidential                                    |
| **Approved By**      | Board Privacy & Ethics Committee                           |
| **Approval Date**    | January 22, 2025                                           |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Data Protection Principles](#4-data-protection-principles)
5. [Personal Data Classification](#5-personal-data-classification)
6. [Lawful Basis for Processing](#6-lawful-basis-for-processing)
7. [Consent Requirements](#7-consent-requirements)
8. [Data Subject Rights](#8-data-subject-rights)
9. [Data Retention and Disposal](#9-data-retention-and-disposal)
10. [Data Protection Impact Assessments (DPIA)](#10-data-protection-impact-assessments-dpia)
11. [International Data Transfers](#11-international-data-transfers)
12. [Data Breach Notification](#12-data-breach-notification)
13. [Data Processor Management](#13-data-processor-management)
14. [Privacy by Design and Default](#14-privacy-by-design-and-default)
15. [Records of Processing Activities](#15-records-of-processing-activities)
16. [Compliance and Enforcement](#16-compliance-and-enforcement)
17. [Exceptions](#17-exceptions)
18. [Related Documents](#18-related-documents)
19. [Version History](#19-version-history)

---

## 1. Purpose

This policy establishes Meridian Financial Group's requirements and procedures for the protection of personal data in compliance with the General Data Protection Regulation (EU) 2016/679 ("GDPR"), the UK General Data Protection Regulation ("UK GDPR"), and all other applicable data protection and privacy laws in jurisdictions where Meridian Financial Group operates.

Meridian Financial Group handles significant volumes of personal data, including sensitive financial information, as part of its banking, investment management, insurance, and advisory services. The protection of this data is fundamental to maintaining customer trust, regulatory compliance, and the integrity of our business operations.

This policy defines the standards, processes, and responsibilities for collecting, processing, storing, sharing, and disposing of personal data across the organization.

## 2. Scope

This policy applies to:

- All personal data processed by Meridian Financial Group, its subsidiaries, and affiliates where Meridian acts as a data controller or data processor.
- All employees, contractors, consultants, and temporary personnel who access, process, or handle personal data in any capacity.
- All systems, applications, databases, and storage media (physical and digital) that contain personal data.
- All processing activities, whether automated or manual, conducted within the European Economic Area (EEA), the United Kingdom, or involving the data of individuals located in the EEA or UK, regardless of where the processing takes place.
- Third-party data processors and sub-processors acting on behalf of Meridian Financial Group.

Where other jurisdictions impose stricter data protection requirements, those requirements take precedence for data subjects in the applicable jurisdiction.

## 3. Definitions

| Term | Definition |
|------|-----------|
| **Personal Data** | Any information relating to an identified or identifiable natural person ("data subject"). |
| **Special Category Data** | Personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data, health data, or data concerning a person's sex life or sexual orientation. |
| **Processing** | Any operation performed on personal data, including collection, recording, organization, structuring, storage, adaptation, retrieval, consultation, use, disclosure, combination, restriction, erasure, or destruction. |
| **Data Controller** | The entity that determines the purposes and means of processing personal data. |
| **Data Processor** | An entity that processes personal data on behalf of the controller. |
| **Data Subject** | An identified or identifiable natural person whose personal data is processed. |
| **DPO** | Data Protection Officer, the designated officer responsible for overseeing data protection strategy and compliance. |
| **DPIA** | Data Protection Impact Assessment, a process for assessing the privacy risks of data processing activities. |
| **PII** | Personally Identifiable Information, used interchangeably with Personal Data in this policy. |

## 4. Data Protection Principles

All processing of personal data at Meridian Financial Group must adhere to the following principles, which are directly aligned with GDPR Article 5:

### 4.1 Lawfulness, Fairness, and Transparency

Personal data must be processed lawfully, fairly, and in a transparent manner. Data subjects must be informed about how their data will be used through clear, accessible privacy notices provided at the point of data collection.

### 4.2 Purpose Limitation

Personal data must be collected for specified, explicit, and legitimate purposes and must not be further processed in a manner incompatible with those purposes. Any new processing purpose requires a compatibility assessment or fresh consent.

### 4.3 Data Minimization

Only personal data that is adequate, relevant, and limited to what is necessary for the stated processing purpose may be collected and retained. Teams must regularly evaluate their data collection practices to eliminate unnecessary data gathering.

### 4.4 Accuracy

Personal data must be accurate and, where necessary, kept up to date. Reasonable steps must be taken to ensure that inaccurate data is erased or rectified without delay.

### 4.5 Storage Limitation

Personal data must not be kept in a form that permits identification of data subjects for longer than is necessary for the purposes for which it is processed. Retention periods are defined in Section 9 of this policy.

### 4.6 Integrity and Confidentiality

Personal data must be processed in a manner that ensures appropriate security, including protection against unauthorized or unlawful processing, accidental loss, destruction, or damage, using appropriate technical and organizational measures.

### 4.7 Accountability

Meridian Financial Group must be able to demonstrate compliance with all of the above principles. Processing activities must be documented, and evidence of compliance must be maintained.

## 5. Personal Data Classification

Meridian Financial Group classifies personal data into four tiers based on sensitivity and regulatory impact. All personal data must be classified before processing begins, and the classification determines the applicable security and handling controls.

### 5.1 Tier 1 - Restricted Personal Data

**Description**: The most sensitive categories of personal data whose unauthorized disclosure would cause severe harm to individuals and significant regulatory, legal, and reputational risk to Meridian.

**Examples**:
- Financial account numbers (bank account numbers, credit/debit card numbers, investment account identifiers)
- Social Security Numbers, National Insurance Numbers, or equivalent government-issued identification numbers
- Authentication credentials (passwords, PINs, security question answers)
- Biometric data used for identification or authentication
- Special Category Data as defined by GDPR Article 9
- Tax identification numbers and tax return data

**Controls**: Encryption at rest and in transit (AES-256 / TLS 1.2+), strict access controls with need-to-know enforcement, full audit logging of all access events, data masking in non-production environments, prohibited from use in test data without explicit DPO approval.

### 5.2 Tier 2 - Confidential Personal Data

**Description**: Personal data whose unauthorized disclosure would cause significant harm to individuals and material risk to Meridian.

**Examples**:
- Full name combined with date of birth, address, and contact information
- Employment and income information
- Credit history and credit scores
- Account transaction history and balances
- Investment portfolio details and beneficiary information
- Loan and mortgage application data

**Controls**: Encryption at rest and in transit, role-based access controls, audit logging of access events, data masking recommended in non-production environments.

### 5.3 Tier 3 - Internal Personal Data

**Description**: Personal data that is used for internal business operations and whose unauthorized disclosure would cause moderate risk.

**Examples**:
- Employee names, job titles, and business contact information
- Internal performance review data
- Office location and department information
- Internal communication metadata

**Controls**: Encryption in transit, role-based access controls, standard audit logging.

### 5.4 Tier 4 - Public Personal Data

**Description**: Personal data that is publicly available or has been explicitly authorized for public disclosure.

**Examples**:
- Publicly listed corporate officer names and titles
- Business contact information published on the Meridian website
- Information included in public regulatory filings

**Controls**: Standard security controls; no additional privacy-specific controls required.

## 6. Lawful Basis for Processing

### 6.1 Identifying the Lawful Basis

Before any processing activity begins, the team responsible must identify and document the lawful basis under GDPR Article 6. The six lawful bases are:

1. **Consent**: The data subject has given clear, affirmative consent for a specific purpose.
2. **Contract**: Processing is necessary for the performance of a contract with the data subject or to take pre-contractual steps at their request.
3. **Legal Obligation**: Processing is necessary to comply with a legal obligation to which Meridian is subject.
4. **Vital Interests**: Processing is necessary to protect the vital interests of the data subject or another natural person.
5. **Public Interest**: Processing is necessary for the performance of a task carried out in the public interest.
6. **Legitimate Interests**: Processing is necessary for the legitimate interests of Meridian or a third party, provided those interests are not overridden by the data subject's rights.

### 6.2 Legitimate Interest Assessments

When legitimate interests are relied upon as the lawful basis, a Legitimate Interest Assessment (LIA) must be completed and documented before processing begins. The LIA must evaluate:

- The nature and purpose of the legitimate interest.
- The necessity of the processing for that interest.
- The impact on the data subject's rights and freedoms.
- Any safeguards or measures to mitigate impact.

LIAs must be reviewed annually and updated when the nature of the processing changes. All LIAs must be approved by the DPO.

## 7. Consent Requirements

### 7.1 Standards for Valid Consent

Where consent is the lawful basis for processing, it must meet the following requirements:

- **Freely given**: Consent must not be a precondition for receiving a service that does not require the data for its delivery. Bundled consent (combining multiple purposes into a single consent request) is prohibited.
- **Specific**: Consent must be obtained for each distinct processing purpose. Blanket consent covering multiple unrelated purposes is not valid.
- **Informed**: The data subject must be clearly informed of the identity of the controller, the purpose of processing, the types of data collected, and their right to withdraw consent.
- **Unambiguous affirmative action**: Consent must be given through a clear, affirmative act. **Explicit opt-in is required.** Pre-ticked checkboxes, implied consent through inaction, or consent inferred from silence are prohibited.
- **Documented**: The organization must maintain a record of when and how consent was obtained, what information was provided to the data subject, and the specific scope of the consent.

### 7.2 Consent for Marketing

- Consent for marketing communications must be collected separately from consent for service delivery. Marketing consent must specify the channel (email, SMS, telephone, postal) and the type of marketing content.
- Consent for marketing to existing customers may rely on the "soft opt-in" where permitted by applicable local law (e.g., UK PECR), but must always include a clear and easy mechanism to opt out.

### 7.3 Consent Withdrawal

- Data subjects must be able to withdraw consent as easily as they gave it. A mechanism for consent withdrawal (e.g., unsubscribe link, account settings, privacy request form) must be readily accessible.
- Upon withdrawal of consent, all processing based on that consent must cease without undue delay and within a maximum of 5 business days. Data collected under the withdrawn consent must be deleted unless another lawful basis for retention exists.

### 7.4 Children's Data

- Meridian Financial Group does not knowingly offer services to or collect data from children under the age of 16. Where services may be accessed by minors (e.g., custodial accounts), consent must be obtained from the holder of parental responsibility in accordance with GDPR Article 8.

## 8. Data Subject Rights

Meridian Financial Group must facilitate the exercise of data subject rights as defined under GDPR Articles 15-22. All requests must be handled in accordance with the following procedures and timelines.

### 8.1 Right of Access (Article 15)

- Data subjects have the right to obtain confirmation of whether their personal data is being processed and, if so, to receive a copy of that data along with information about the processing.
- **SLA**: Access requests must be fulfilled within 30 calendar days of receipt of a verified request. The timeline may be extended by an additional 60 days for complex requests, with notification to the data subject within the initial 30-day period.

### 8.2 Right to Rectification (Article 16)

- Data subjects have the right to have inaccurate personal data corrected and incomplete data completed.
- **SLA**: Rectification requests must be completed within 15 business days.

### 8.3 Right to Erasure / Right to Be Forgotten (Article 17)

- Data subjects have the right to request deletion of their personal data where the data is no longer necessary for its original purpose, consent has been withdrawn, or the data has been unlawfully processed.
- **SLA**: Deletion requests must be completed within **30 calendar days** of receipt of a verified request. Deletion must encompass all systems, backups (at the next scheduled backup rotation), and third-party processors.
- **Exceptions**: Meridian may refuse a deletion request where retention is required for compliance with a legal obligation (e.g., financial recordkeeping requirements), the establishment, exercise, or defense of legal claims, or archiving in the public interest. Refusals must be documented with a specific legal basis and communicated to the data subject within the 30-day SLA.

### 8.4 Right to Restriction of Processing (Article 18)

- Data subjects may request restriction of processing while the accuracy of data is contested, processing is unlawful but the subject opposes erasure, or Meridian no longer needs the data but the subject requires it for legal claims.
- **SLA**: Restriction must be applied within 5 business days. Restricted data must be flagged in all systems and excluded from active processing.

### 8.5 Right to Data Portability (Article 20)

- Data subjects have the right to receive their personal data in a structured, commonly used, and machine-readable format (JSON or CSV), and to have that data transmitted to another controller where technically feasible.
- **SLA**: Portability requests must be fulfilled within 30 calendar days.

### 8.6 Right to Object (Article 21)

- Data subjects have the right to object to processing based on legitimate interests or direct marketing at any time. Processing for direct marketing must cease immediately upon objection.
- **SLA**: Objection requests must be assessed and responded to within 15 business days.

### 8.7 Rights Related to Automated Decision-Making (Article 22)

- Data subjects have the right not to be subject to a decision based solely on automated processing (including profiling) that produces legal effects or similarly significant effects.
- Where automated decision-making is used (e.g., credit scoring, fraud detection), data subjects must be informed and provided with a mechanism to request human review.

### 8.8 Request Verification and Processing

- All data subject requests must be submitted through the Meridian Privacy Request Portal or via email to privacy@meridianfg.com.
- Identity verification is required before fulfilling any request. Verification must use a method proportionate to the sensitivity of the data (e.g., knowledge-based authentication for Tier 1 and Tier 2 data).
- All requests must be logged in the Privacy Request Management System with timestamps, actions taken, and outcomes.

## 9. Data Retention and Disposal

### 9.1 Retention Principles

Personal data must not be retained longer than necessary for the purpose for which it was collected. All teams must apply the retention periods defined in this section unless a documented legal or regulatory requirement mandates a longer retention period.

### 9.2 Retention Schedule

| Data Category | Retention Period | Legal / Regulatory Basis |
|---------------|-----------------|--------------------------|
| Customer personal data (contact information, account profiles, preferences) | **Maximum 3 years** after the end of the customer relationship | GDPR storage limitation principle; internal policy |
| Financial transaction records | **7 years** from the date of the transaction | Sarbanes-Oxley Act (SOX), Anti-Money Laundering (AML) regulations, IRS requirements |
| Tax-related records and filings | **7 years** from the date of filing | IRS regulations, local tax authority requirements |
| KYC (Know Your Customer) documentation | **5 years** after the end of the customer relationship | AML/CFT regulations (4th EU Anti-Money Laundering Directive) |
| Marketing consent records | **3 years** after consent withdrawal or last interaction | GDPR accountability requirements |
| Customer complaints and dispute records | **5 years** from resolution date | Financial Conduct Authority (FCA) requirements, FINRA recordkeeping |
| Employee personal data | **7 years** after termination of employment | Employment law, tax obligations |
| Job applicant data (unsuccessful) | **12 months** from the date of rejection notification | GDPR data minimization; legal claims limitation |
| Website cookies and analytics data | **13 months** from collection | ePrivacy Directive, CNIL guidance |
| CCTV and physical security footage | **90 days** unless related to an active investigation | Proportionality principle |
| Data subject request records | **5 years** from request closure | GDPR accountability requirements |

### 9.3 Data Disposal

- Upon expiration of the retention period, personal data must be securely destroyed within 90 calendar days.
- Digital data must be destroyed using methods that render the data irrecoverable: cryptographic erasure (destruction of encryption keys) for encrypted data, or NIST SP 800-88 compliant media sanitization (clear, purge, or destroy) for unencrypted media.
- Physical documents containing personal data must be cross-cut shredded to DIN 66399 Level P-4 or higher.
- Disposal activities must be logged, and disposal certificates must be retained for audit purposes.

### 9.4 Backup Retention

- Personal data subject to deletion requests will be removed from active systems within the SLA defined in Section 8.3. Deletion from backup media will occur at the next scheduled backup rotation cycle, not to exceed 90 calendar days from the active deletion date.
- Backup retention periods must not exceed the retention period of the source data by more than 90 days.

## 10. Data Protection Impact Assessments (DPIA)

### 10.1 When a DPIA is Required

A Data Protection Impact Assessment must be conducted before initiating any processing activity that is likely to result in a high risk to the rights and freedoms of data subjects. The following activities require a DPIA:

1. Systematic and extensive profiling or automated decision-making with legal or similarly significant effects (e.g., credit scoring models, automated fraud detection, automated loan decisioning).
2. Large-scale processing of Special Category Data or criminal offense data.
3. Systematic monitoring of a publicly accessible area (e.g., CCTV in branch lobbies).
4. Processing of personal data using new technologies where the privacy impact is not well understood.
5. Large-scale data matching or combining of datasets from different sources.
6. Processing of personal data of vulnerable individuals (e.g., minors, elderly customers).
7. Any transfer of personal data outside the EEA or UK to a country without an adequacy decision.
8. **Any new processing activity, system, application, or vendor engagement that involves personal data** must undergo a DPIA screening assessment. If the screening identifies high-risk indicators, a full DPIA is required.

### 10.2 DPIA Process

The DPIA must include:

- A systematic description of the processing operations, their purposes, and the lawful basis.
- An assessment of the necessity and proportionality of the processing in relation to the purpose.
- An assessment of the risks to the rights and freedoms of data subjects.
- The measures envisaged to address the risks, including safeguards, security measures, and mechanisms to demonstrate compliance.

### 10.3 DPIA Approval

- All DPIAs must be reviewed and approved by the Data Protection Officer before the processing activity commences.
- Where the DPIA identifies a high residual risk that cannot be mitigated, the DPO must consult with the relevant supervisory authority before processing begins, as required by GDPR Article 36.
- DPIAs must be reviewed and updated whenever there is a material change to the processing activity, and at minimum annually.

## 11. International Data Transfers

### 11.1 Transfer Restrictions

Personal data originating from the EEA or UK must not be transferred to a country outside the EEA or UK unless one of the following safeguards is in place:

1. **Adequacy decision**: The European Commission or UK Secretary of State has determined that the receiving country provides an adequate level of data protection.
2. **Standard Contractual Clauses (SCCs)**: The transfer is governed by the European Commission's approved Standard Contractual Clauses (June 2021 version) supplemented by a Transfer Impact Assessment (TIA).
3. **Binding Corporate Rules (BCRs)**: For intra-group transfers, approved Binding Corporate Rules are in effect.
4. **Derogations**: In limited circumstances, transfers may be made under GDPR Article 49 derogations (explicit consent, contract performance, public interest, legal claims, vital interests).

### 11.2 Transfer Impact Assessments

- For all transfers relying on SCCs, a Transfer Impact Assessment must be conducted to evaluate the laws and practices of the receiving country and determine whether supplementary measures are needed.
- TIAs must be reviewed annually and updated when there are material changes in the legal framework of the receiving country.

### 11.3 US Data Transfers

- Transfers to the United States may rely on the EU-US Data Privacy Framework for certified organizations, supplemented by SCCs. The Legal & Privacy team must verify the recipient's active certification status before any transfer.

## 12. Data Breach Notification

### 12.1 Breach Detection and Reporting

- All personnel must report any confirmed or suspected personal data breach to the Security Operations Center (SOC) and the Data Protection Officer within **1 hour** of discovery. Reports must be submitted via the SOC hotline, the incident reporting portal, or email to dpo@meridianfg.com.
- The DPO must be notified of all security incidents that may involve personal data, even if the personal data impact is unconfirmed.

### 12.2 Notification to Supervisory Authority

- Where a personal data breach is likely to result in a risk to the rights and freedoms of data subjects, the DPO must notify the relevant supervisory authority (e.g., the ICO in the UK, the lead DPA in the EU) **within 72 hours** of Meridian becoming aware of the breach, as required by GDPR Article 33.
- The notification must include: the nature of the breach, the categories and approximate number of data subjects affected, the categories and approximate number of personal data records concerned, the likely consequences of the breach, and the measures taken or proposed to address the breach.
- If full information is not available within 72 hours, an initial notification must be submitted with available information, followed by supplementary notifications as additional details become available.

### 12.3 Notification to Data Subjects

- Where a personal data breach is likely to result in a **high risk** to the rights and freedoms of data subjects, Meridian must communicate the breach to the affected data subjects **without undue delay**, as required by GDPR Article 34.
- Notification to data subjects must be made in clear, plain language and must include: a description of the nature of the breach, the name and contact details of the DPO, a description of the likely consequences, and a description of the measures taken to address the breach and mitigate potential adverse effects.
- The notification method must be direct (email, letter, or secure message through the customer portal). Public communication may only be used if direct notification would involve disproportionate effort, and only with DPO approval.

### 12.4 Breach Documentation

- All personal data breaches, regardless of whether notification to the supervisory authority or data subjects is required, must be documented in the Breach Register. The documentation must include the facts of the breach, its effects, and the remedial actions taken. The Breach Register must be available for inspection by supervisory authorities upon request.

## 13. Data Processor Management

### 13.1 Processor Selection

- Third-party data processors must be selected based on their ability to provide sufficient guarantees that they will implement appropriate technical and organizational measures to meet GDPR requirements.
- Before engaging a data processor, a due diligence assessment must be conducted evaluating the processor's security certifications (SOC 2 Type II, ISO 27001), data protection policies, breach history, and sub-processing arrangements.

### 13.2 Data Processing Agreements

- A Data Processing Agreement (DPA) compliant with GDPR Article 28 must be executed with every data processor before any personal data is shared. The DPA must include:
  - The subject matter, duration, nature, and purpose of the processing.
  - The types of personal data and categories of data subjects.
  - Obligations and rights of the controller.
  - Processor obligations regarding confidentiality, security, sub-processing, data subject rights, breach notification, audits, and data return/deletion.

### 13.3 Processor Monitoring

- Data processors must be subject to periodic compliance reviews. High-risk processors (those processing Tier 1 or Tier 2 personal data at scale) must be audited annually.
- Processors must notify Meridian of any changes to sub-processors and must obtain prior written authorization before engaging new sub-processors.

## 14. Privacy by Design and Default

### 14.1 Privacy by Design

- Privacy must be considered and embedded into the design of all new systems, applications, products, and business processes from the earliest stage of development. This includes:
  - Minimizing the collection of personal data to what is strictly necessary.
  - Pseudonymizing or anonymizing personal data wherever feasible.
  - Implementing access controls that restrict data access to authorized personnel.
  - Building in data retention enforcement mechanisms (automated deletion at end of retention period).

### 14.2 Privacy by Default

- Default settings for all systems and applications must be the most privacy-protective option. Users must not be required to take action to protect their privacy; rather, they must take action to reduce their privacy (opt-in model).
- Data collection forms must not include optional fields that are pre-populated or pre-selected. Only data fields that are strictly necessary for the stated purpose may be designated as mandatory.

## 15. Records of Processing Activities

### 15.1 Maintaining the Register

- Meridian Financial Group must maintain a comprehensive Record of Processing Activities (ROPA) as required by GDPR Article 30. The ROPA must include:
  - The name and contact details of the controller, DPO, and any joint controllers.
  - The purposes of processing.
  - The categories of data subjects and categories of personal data.
  - The categories of recipients, including recipients in third countries.
  - Transfers to third countries and the safeguards in place.
  - Retention periods for each category of data.
  - A general description of technical and organizational security measures.

### 15.2 ROPA Maintenance

- Each business unit is responsible for maintaining the accuracy of their entries in the ROPA.
- The DPO conducts a quarterly review of the ROPA to ensure completeness and accuracy.
- The ROPA must be available for inspection by supervisory authorities upon request.

## 16. Compliance and Enforcement

### 16.1 Compliance Monitoring

- The DPO conducts annual privacy compliance assessments for each business unit.
- Privacy metrics (data subject request volumes, response times, breach statistics, DPIA completion rates) are reported quarterly to the Board Privacy & Ethics Committee.
- An independent third-party privacy audit is conducted biennially.

### 16.2 Training

- All employees must complete mandatory GDPR and data privacy awareness training within 30 days of hire and annually thereafter.
- Personnel in roles with significant data processing responsibilities (customer service, HR, marketing, IT) must complete role-specific privacy training.

### 16.3 Violations and Disciplinary Action

Violations of this policy may result in:

- **Minor violations** (e.g., failure to complete training, minor procedural lapses): Written warning and mandatory retraining.
- **Significant violations** (e.g., unauthorized data access, failure to report a breach, ignoring a data subject request): Formal disciplinary action, suspension of data access, management review.
- **Severe violations** (e.g., intentional unauthorized disclosure, selling or misappropriating personal data): Immediate termination, referral to Legal for civil action, and referral to law enforcement authorities where applicable.

Non-compliance with GDPR can result in fines of up to 20 million EUR or 4% of global annual turnover, whichever is higher. Individuals may also face personal liability under applicable law.

## 17. Exceptions

Exceptions to this policy must be approved by the Data Protection Officer and the Chief Legal Officer. Exception requests must include:

- A detailed justification for the exception.
- A privacy risk assessment identifying the risks to data subjects.
- Compensating controls to mitigate identified risks.
- A defined duration not exceeding 6 months, with mandatory re-evaluation upon expiration.

Exceptions that may result in non-compliance with GDPR or other applicable data protection law will not be approved.

## 18. Related Documents

| Document ID | Document Title |
|-------------|---------------|
| MFG-PRI-002 | Privacy Notice (Customer-Facing) |
| MFG-PRI-003 | Cookie and Tracking Technology Policy |
| MFG-PRI-004 | Data Subject Request Procedures |
| MFG-PRI-005 | International Data Transfer Standard |
| MFG-PRI-006 | Data Processing Agreement Template |
| MFG-PRI-007 | Data Retention Schedule (Detailed) |
| MFG-SEC-001 | Information Security Policy |
| MFG-SEC-004 | Data Classification Standard |
| MFG-PRI-008 | Breach Notification Procedures |

## 19. Version History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | May 15, 2018 | Dr. Anya Petrova | Initial policy creation in preparation for GDPR enforcement date |
| 1.1 | November 1, 2018 | Dr. Anya Petrova | Post-enforcement revisions based on supervisory authority guidance, added breach notification procedures |
| 1.2 | April 30, 2019 | Thomas Becker | Added international data transfer section, incorporated Schrems II preparatory guidance |
| 2.0 | September 1, 2020 | Dr. Anya Petrova | Major revision: updated SCCs to new June 2021 version (pre-adoption), expanded DPIA requirements, added PII classification tiers |
| 2.1 | March 15, 2021 | Dr. Anya Petrova | Updated SCC references to final adopted version, added Transfer Impact Assessment requirements |
| 2.2 | January 10, 2022 | Thomas Becker | Added UK GDPR specific provisions post-Brexit, updated data retention schedule |
| 2.3 | July 1, 2023 | Dr. Anya Petrova | Added EU-US Data Privacy Framework provisions, updated consent requirements based on EDPB guidelines |
| 2.4 | January 15, 2024 | Dr. Anya Petrova, Laura Mendez | Enhanced data subject rights SLAs, added automated decision-making section, updated processor management requirements |
| 3.0 | February 1, 2025 | Dr. Anya Petrova | Major revision: restructured PII classification to four tiers, added Privacy by Design and Default section, enhanced children's data provisions, updated retention schedule for regulatory alignment, comprehensive review of all sections |

---

*This document is the property of Meridian Financial Group and is classified as Internal - Confidential. This policy contains information about Meridian's data protection obligations and practices. Unauthorized distribution outside the organization is prohibited. For questions about this policy, contact the Data Protection Officer at dpo@meridianfg.com.*
