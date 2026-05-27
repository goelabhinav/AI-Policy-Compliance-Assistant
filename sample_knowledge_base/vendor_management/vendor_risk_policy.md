# Vendor Risk Management Policy

| Field              | Value                                              |
|--------------------|----------------------------------------------------|
| **Policy ID**      | MFG-VRM-001                                        |
| **Version**        | 3.1                                                |
| **Effective Date** | November 1, 2025                                   |
| **Review Date**    | November 1, 2026                                   |
| **Policy Owner**   | Angela Rivera, VP of Third-Party Risk Management    |
| **Department**     | Enterprise Risk Management                          |
| **Approved By**    | James Whitfield, Chief Risk Officer                 |
| **Classification** | Internal Use Only                                  |
| **Last Reviewed**  | October 15, 2025                                   |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Vendor Tier Classification](#4-vendor-tier-classification)
5. [Vendor Onboarding and Risk Assessment](#5-vendor-onboarding-and-risk-assessment)
6. [Vendor Access Controls](#6-vendor-access-controls)
7. [Contractual Security Obligations](#7-contractual-security-obligations)
8. [Ongoing Compliance Verification](#8-ongoing-compliance-verification)
9. [Vendor Exit Strategy](#9-vendor-exit-strategy)
10. [Incident Management for Vendor-Related Events](#10-incident-management-for-vendor-related-events)
11. [Fourth-Party Risk Management](#11-fourth-party-risk-management)
12. [Compliance and Enforcement](#12-compliance-and-enforcement)
13. [Related Documents](#13-related-documents)
14. [Version History](#14-version-history)

---

## 1. Purpose

This policy establishes the governance framework for identifying, assessing, managing, and monitoring risks associated with third-party vendors and service providers engaged by Meridian Financial Group ("Meridian" or "the Company"). As a financial services institution, Meridian is subject to regulatory expectations set forth by the Office of the Comptroller of the Currency (OCC), the Federal Financial Institutions Examination Council (FFIEC), and other regulatory bodies that require sound risk management practices for third-party relationships.

The use of third-party vendors introduces risks across multiple domains, including information security, data privacy, operational resilience, regulatory compliance, and reputational integrity. This policy ensures that Meridian conducts appropriate due diligence before engaging vendors, establishes contractual protections, monitors vendor performance and risk posture on an ongoing basis, and maintains viable exit strategies for critical vendor relationships.

This policy aligns with OCC Bulletin 2023-17 (Third-Party Relationships: Risk Management Guidance) and the FFIEC IT Examination Handbook guidance on outsourcing technology services.

## 2. Scope

### 2.1 In Scope

This policy applies to:

- All employees, contractors, and business units that engage, manage, or oversee third-party vendor relationships on behalf of Meridian.
- All third-party vendors, service providers, consultants, and contractors that provide products or services to Meridian, including but not limited to: technology service providers, cloud infrastructure providers, SaaS platform vendors, data processors, managed service providers, professional services firms, and staffing agencies.
- All stages of the vendor relationship lifecycle: planning, due diligence, onboarding, contract negotiation, ongoing management, and termination.
- Vendor relationships at all Meridian entities and wholly-owned subsidiaries.

### 2.2 Out of Scope

- Individual employment relationships (governed by Human Resources policies).
- Government and regulatory agencies.
- Correspondent banking relationships (governed by the Correspondent Banking Policy, MFG-FIN-008).
- Relationships where Meridian is the service provider to another organization.

## 3. Definitions

| Term                           | Definition                                                                                          |
|--------------------------------|------------------------------------------------------------------------------------------------------|
| **Vendor**                     | Any third party that provides products, services, or technology to Meridian under a contractual agreement. |
| **Third-Party Risk Assessment (TPRA)** | A structured evaluation of the risks associated with a vendor relationship, conducted before onboarding and periodically thereafter. |
| **SOC 2 Report**               | A Service Organization Control report that evaluates a service organization's controls relevant to security, availability, processing integrity, confidentiality, and privacy. |
| **Data Processing Agreement (DPA)** | A contractual document that establishes the terms and conditions for processing personal data on behalf of Meridian. |
| **Fourth Party**               | A subcontractor or sub-service provider engaged by a Meridian vendor to deliver components of the contracted service. |
| **Vendor Relationship Owner (VRO)** | The Meridian employee designated as the primary point of accountability for a vendor relationship. |
| **Business Impact Analysis (BIA)** | An assessment of the potential business impact of a disruption to a vendor-provided service.        |
| **Exit Strategy**              | A documented plan for transitioning away from a vendor relationship in an orderly manner.           |

## 4. Vendor Tier Classification

All vendor relationships must be classified into a risk tier at the time of onboarding and reassessed annually. The vendor tier determines the level of due diligence, contractual requirements, ongoing monitoring, and exit planning required.

### 4.1 Critical Tier

**Criteria:** Vendors that provide services essential to Meridian's core business operations, where a disruption or failure would have an immediate and severe impact on customers, revenue, regulatory compliance, or the Company's ability to operate.

**Examples:**
- Core banking platform provider.
- Payment network processors (card networks, ACH processors, wire transfer services).
- Primary cloud infrastructure provider (AWS, Azure) hosting production workloads.
- Cybersecurity monitoring and incident response partners.
- Regulatory reporting platform vendors.

**Governance Requirements:**
- Comprehensive Third-Party Risk Assessment before onboarding (see Section 5).
- CRO and CIO approval required for engagement.
- Annual on-site or virtual security assessment.
- Documented exit strategy (see Section 9).
- Business continuity and disaster recovery testing with the vendor annually.
- Quarterly performance review meetings with the Vendor Relationship Owner.
- Board-level reporting on Critical vendor risk posture semi-annually.

### 4.2 High Tier

**Criteria:** Vendors that provide important services that support significant business functions, where a disruption would materially impact operations, data security, or customer experience but would not immediately threaten the Company's ability to operate.

**Examples:**
- Customer relationship management (CRM) platform providers.
- Data analytics and business intelligence platform providers.
- Enterprise communication platforms (email, collaboration tools).
- External audit and professional services firms.
- IT staffing and managed services providers with access to Meridian systems.

**Governance Requirements:**
- Full Third-Party Risk Assessment before onboarding.
- VP-level approval within the owning business unit and Third-Party Risk Management team approval.
- Annual security review (remote assessment acceptable).
- Exit considerations documented (full exit strategy recommended but not mandatory).
- Semi-annual performance review meetings.

### 4.3 Medium Tier

**Criteria:** Vendors that provide services supporting general business operations, where a disruption would cause inconvenience or reduced efficiency but would not significantly impact customers or critical business functions.

**Examples:**
- Office supplies and facilities management vendors.
- Training and professional development platform providers.
- Marketing and creative services agencies (without access to customer data).
- Travel management services.

**Governance Requirements:**
- Abbreviated risk assessment (security questionnaire and reference checks).
- Manager-level approval within the owning business unit.
- Biennial security review.
- Annual performance review.

### 4.4 Low Tier

**Criteria:** Vendors providing commoditized products or services with minimal operational dependency and no access to Meridian systems or data.

**Examples:**
- Office catering and food service vendors.
- General janitorial and physical plant services.
- Print and promotional material suppliers.
- Subscription-based publications and research services (without integration into Meridian systems).

**Governance Requirements:**
- Basic vendor registration and compliance verification (insurance, business licensing).
- Standard procurement approval per the Procurement Policy (MFG-FIN-002).
- Review upon contract renewal.

## 5. Vendor Onboarding and Risk Assessment

### 5.1 Pre-Engagement Due Diligence

**A Third-Party Risk Assessment (TPRA) is required before any vendor is onboarded and granted access to Meridian systems, data, or facilities.** The scope and depth of the assessment is determined by the vendor's tier classification.

### 5.2 Security Questionnaire

All vendors classified as Critical, High, or Medium must complete the Meridian Vendor Security Questionnaire, which evaluates the vendor's security posture across the following domains:

- **Information Security Program:** Policies, governance structure, CISO or equivalent role, and security awareness training.
- **Access Management:** Authentication mechanisms, privileged access controls, access review frequency, and multi-factor authentication (MFA) implementation.
- **Data Protection:** Encryption standards (at rest and in transit), data classification practices, data loss prevention (DLP) controls, and data retention and disposal procedures.
- **Network Security:** Firewall management, intrusion detection/prevention, network segmentation, and vulnerability management.
- **Incident Response:** Incident response plan, breach notification procedures, and incident response testing frequency.
- **Business Continuity and Disaster Recovery:** BC/DR plans, recovery time objectives (RTO), recovery point objectives (RPO), and DR testing frequency.
- **Personnel Security:** Background check policies, security clearance requirements, and termination procedures.
- **Compliance:** Regulatory compliance posture, audit findings, and known material issues.

The completed questionnaire is reviewed by the Third-Party Risk Management (TPRM) team and scored against Meridian's risk tolerance thresholds. Vendors that do not meet minimum thresholds may be required to implement compensating controls or may be disqualified.

### 5.3 SOC 2 Report Review

**All vendors classified as Critical or High that process, store, or transmit Meridian data must provide a current SOC 2 Type II report** (issued within the preceding 12 months). The TPRM team reviews the SOC 2 report to:

- Verify the scope of the report covers the services provided to Meridian.
- Evaluate the auditor's opinion and identify any qualified opinions or exceptions.
- Review all reported control deficiencies, management responses, and remediation status.
- Assess the relevance of the Trust Services Criteria covered (Security, Availability, Processing Integrity, Confidentiality, and Privacy) relative to the services consumed by Meridian.

Vendors unable to provide a SOC 2 Type II report must undergo an enhanced security assessment conducted by the TPRM team or a qualified third-party assessor. The enhanced assessment may include an on-site audit of the vendor's security controls.

### 5.4 Additional Due Diligence (Critical Tier)

For Critical-tier vendors, the following additional due diligence is required:

- **Financial Viability Assessment:** Review of the vendor's financial statements, credit ratings, and market stability to assess the risk of vendor insolvency or significant business disruption.
- **Regulatory Compliance Review:** Verification of the vendor's compliance with applicable regulations (e.g., PCI DSS certification for payment processors, HIPAA compliance for health data processors).
- **Business Impact Analysis:** Assessment of the potential impact to Meridian's operations if the vendor's service is disrupted, degraded, or terminated.
- **Reference Checks:** Contact with two or more current clients of the vendor, preferably in the financial services industry.
- **Penetration Test Results:** Review of the vendor's most recent independent penetration test results (within 12 months).

### 5.5 Risk Assessment Outcomes

Upon completion of the TPRA, the TPRM team issues a risk rating (Acceptable, Acceptable with Conditions, or Unacceptable):

| Rating                      | Action                                                                                    |
|-----------------------------|-------------------------------------------------------------------------------------------|
| **Acceptable**              | Vendor may proceed to contract negotiation and onboarding.                                |
| **Acceptable with Conditions** | Vendor may proceed contingent on the implementation of specified compensating controls within a defined timeline. Controls must be verified before the vendor is granted access to Meridian systems or data. |
| **Unacceptable**            | Vendor engagement is not approved. The requesting business unit may appeal to the CRO, who has final authority. |

## 6. Vendor Access Controls

### 6.1 General Access Principles

Vendor access to Meridian systems and data must follow the principle of least privilege. Vendors are granted only the minimum access necessary to perform their contracted services, and all access is subject to the controls specified in this section.

### 6.2 No Direct Production Access

**Vendors must not be granted direct, unmediated access to production systems or production data** unless explicitly approved by the CIO and CISO. When vendors require access to production environments for support or maintenance, the following controls must be in place:

- Access must be facilitated through a managed privileged access management (PAM) platform (CyberArk or equivalent) that provides session recording, command auditing, and access approval workflows.
- A Meridian employee must authorize and monitor each vendor access session to production systems.
- All vendor activities in production must be logged, and logs must be retained for a minimum of 2 years.

### 6.3 Time-Limited Access

**All vendor access to Meridian systems must be time-limited.** Vendor access credentials and permissions are granted for a defined period aligned with the vendor's contractual engagement and specific task requirements:

- Access grants must specify an expiration date. The maximum access duration without renewal is 90 days.
- Access must be reviewed and re-approved by the Vendor Relationship Owner at each renewal interval.
- Access must be revoked within 24 hours of contract termination, personnel change (vendor staff departure), or completion of the specific task for which access was granted.
- Dormant vendor accounts (no login activity for 30 consecutive days) must be automatically disabled and require formal reactivation.

### 6.4 Multi-Factor Authentication Requirement

**Multi-factor authentication (MFA) is required for all vendor access to Meridian systems**, without exception. This includes:

- Remote access via VPN or secure access service edge (SASE) platforms.
- Access to cloud management consoles and APIs.
- Access to SaaS platforms that contain Meridian data.
- Access to any internal system via web portal, SSH, RDP, or other remote protocol.

Vendors must use Meridian-approved MFA methods. SMS-based one-time passwords (OTP) are not accepted as a sole MFA factor for Critical and High tier vendor access.

### 6.5 Network Segmentation

Vendor access must be restricted to designated network segments. Vendors must not be granted access to network segments hosting systems or data outside the scope of their contracted services. Network access control lists (ACLs) and firewall rules must enforce vendor-specific segmentation.

## 7. Contractual Security Obligations

### 7.1 Standard Contractual Requirements

All vendor contracts must include the following security and risk management provisions. The Legal and TPRM teams maintain standard contract templates and addenda that incorporate these requirements.

### 7.2 Data Processing Agreements

**A Data Processing Agreement (DPA) is required for all vendors that process, store, or access personal data on behalf of Meridian.** The DPA must address:

- The nature, purpose, and duration of data processing.
- The categories of personal data processed and the categories of data subjects.
- The vendor's obligations regarding data security, confidentiality, and data protection.
- Restrictions on sub-processing (fourth-party engagement) without Meridian's prior written consent.
- Data subject rights facilitation (access, correction, deletion requests).
- Data return and secure destruction obligations upon contract termination.
- Compliance with applicable data protection regulations (GLBA, CCPA, GDPR as applicable to Meridian's operations).

### 7.3 Breach Notification Requirements

**Vendors must notify Meridian of any security incident, data breach, or suspected compromise affecting Meridian data within 24 hours of the vendor becoming aware of the event.** The contractual breach notification clause must specify:

- The 24-hour notification window from discovery.
- The designated Meridian contact for incident notification (the TPRM team and the Information Security Operations Center, ISOC).
- The information to be included in the notification: nature of the incident, data affected, estimated scope, containment actions taken, and point of contact for ongoing coordination.
- The vendor's obligation to cooperate fully with Meridian's incident response and forensic investigation.
- The vendor's obligation to provide regular status updates until the incident is fully resolved.
- Preservation of evidence and audit trail requirements during and after the incident.

### 7.4 Audit Rights

Contracts with Critical and High tier vendors must include a right-to-audit clause granting Meridian the right to:

- Conduct security assessments and audits of the vendor's controls, either directly or through a qualified third party, at least annually.
- Request and review relevant audit reports, security assessments, and penetration test results.
- Access the vendor's premises (with reasonable notice) for on-site audit purposes.
- Receive timely remediation of identified control deficiencies.

### 7.5 Insurance Requirements

Vendors classified as Critical or High must maintain the following minimum insurance coverage:

| Coverage Type                     | Minimum Coverage                |
|-----------------------------------|---------------------------------|
| Commercial General Liability      | $2,000,000 per occurrence       |
| Professional Liability (E&O)      | $5,000,000 per occurrence       |
| Cyber Liability / Data Breach     | $10,000,000 per occurrence      |
| Workers' Compensation             | Statutory limits                |

Insurance certificates must be provided annually and whenever coverage changes.

### 7.6 Compliance Certifications

Vendors must maintain and provide evidence of compliance with applicable industry standards and regulations, including:

- PCI DSS certification (for vendors processing payment card data).
- SOC 2 Type II report (for vendors processing or hosting Meridian data).
- ISO 27001 certification (recommended for Critical-tier vendors).
- HITRUST certification (for vendors processing health-related data).
- FedRAMP authorization (for cloud service providers serving government-related business units).

### 7.7 Termination Provisions

All vendor contracts must include provisions addressing:

- Termination for cause (including material security breach, failure to maintain required certifications, or insolvency).
- Transition assistance period (minimum 90 days for Critical-tier vendors).
- Data return and secure destruction timeline (all Meridian data returned or securely destroyed within 30 days of termination, with certification of destruction).
- Intellectual property and work product ownership upon termination.

## 8. Ongoing Compliance Verification

### 8.1 Annual Vendor Security Review

**An annual vendor security review is required for all vendors classified as Critical or High.** The review is coordinated by the TPRM team and includes:

- Updated Vendor Security Questionnaire or review of material changes since the last assessment.
- Review of the vendor's most recent SOC 2 Type II report (or equivalent independent audit).
- Assessment of any security incidents or breaches reported by the vendor during the review period.
- Validation that previously identified control deficiencies have been remediated.
- Review of the vendor's compliance certifications and their current validity.
- Evaluation of material changes in the vendor's ownership, financial condition, or business operations.

For Medium-tier vendors, security reviews are conducted biennially unless the TPRM team identifies elevated risk indicators.

### 8.2 Continuous Monitoring

For Critical-tier vendors, the TPRM team supplements annual reviews with continuous monitoring, including:

- Automated vendor risk intelligence feeds (monitoring for reported data breaches, adverse media, financial distress indicators, and regulatory actions).
- Quarterly review of vendor access logs and access utilization reports.
- Monitoring of the vendor's externally-facing security posture through security rating platforms (e.g., BitSight, SecurityScorecard).
- Review of the vendor's patch management and vulnerability disclosure history.

### 8.3 Performance Monitoring

The Vendor Relationship Owner is responsible for monitoring vendor performance against contracted service level agreements (SLAs), including:

- Service availability and uptime metrics.
- Incident response and resolution times.
- Compliance with agreed-upon maintenance windows.
- Quality and timeliness of deliverables.
- Customer satisfaction and issue escalation trends.

Performance deficiencies must be documented and escalated through the vendor governance process. Persistent performance failures for Critical-tier vendors are reported to the CRO.

### 8.4 Reassessment Triggers

A reassessment of a vendor's risk profile outside the regular review cycle must be initiated when any of the following events occur:

- The vendor experiences a significant security incident or data breach.
- The vendor undergoes a material change in ownership, merger, or acquisition.
- The vendor's financial condition deteriorates materially (e.g., credit downgrade, missed financial obligations).
- The scope of the vendor's services to Meridian changes materially.
- Regulatory guidance or requirements change in a manner affecting the vendor relationship.
- The vendor's security rating drops below the acceptable threshold established by the TPRM team.

## 9. Vendor Exit Strategy

### 9.1 Exit Strategy Requirement

**A documented exit strategy is required for all Critical-tier vendor relationships.** Exit strategies are strongly recommended for High-tier vendors and are required when the vendor provides a service for which viable alternatives are limited.

### 9.2 Exit Strategy Contents

Each vendor exit strategy must document:

1. **Transition Triggers:** Conditions under which the exit strategy would be activated (e.g., vendor insolvency, material breach, regulatory action, strategic decision to change providers).
2. **Alternative Providers:** Identification of at least two alternative vendors or in-house capabilities that could assume the contracted services. For Critical vendors, at least one alternative must be validated through preliminary due diligence.
3. **Data Migration Plan:** Procedures for extracting, migrating, and validating all Meridian data held by the vendor, including data formats, migration tools, and estimated timelines.
4. **Transition Timeline:** A realistic timeline for transitioning from the current vendor to an alternative, including key milestones, dependencies, and resource requirements. For Critical vendors, the transition timeline must not exceed 12 months.
5. **Service Continuity Plan:** Interim measures to maintain business operations during the transition period, including temporary manual processes, reduced service levels, or parallel operation.
6. **Communication Plan:** Notification requirements for internal stakeholders, customers (if applicable), and regulatory bodies.
7. **Cost Estimate:** Estimated costs for the transition, including termination fees, migration costs, and alternative vendor onboarding costs.
8. **Intellectual Property and Data:** Confirmation of intellectual property ownership and data return/destruction obligations per the contract.

### 9.3 Exit Strategy Maintenance

Exit strategies must be reviewed and updated:

- Annually, as part of the vendor's annual security review.
- When a material change occurs in the vendor relationship or the availability of alternatives.
- When a transition trigger event occurs or is reasonably anticipated.

### 9.4 Exit Execution

When an exit strategy is activated:

- The VP of Third-Party Risk Management notifies the CRO and CIO.
- A Transition Manager is assigned to coordinate the exit execution.
- A formal project plan is established based on the documented exit strategy, with regular status reporting to the CRO.
- The TPRM team ensures that all contractual termination provisions are followed, including data return, destruction certification, and access revocation.

## 10. Incident Management for Vendor-Related Events

### 10.1 Vendor Incident Reporting

All vendor-related security incidents, data breaches, and material service disruptions must be reported to the TPRM team and the Information Security Operations Center (ISOC) immediately upon notification from the vendor.

### 10.2 Vendor Incident Response Coordination

For vendor-related incidents affecting Critical or High tier vendors:

- The Incident Commander (per MFG-INC-001) coordinates the overall Meridian response.
- The Vendor Relationship Owner serves as the primary liaison with the vendor during the incident.
- The TPRM team assesses the risk impact and advises on contractual remedies.
- The Legal team is engaged for incidents involving potential regulatory notification obligations.

### 10.3 Post-Incident Review

Following a vendor-related incident, the TPRM team conducts a post-incident review that includes:

- Assessment of the vendor's incident response timeliness and effectiveness.
- Evaluation of the adequacy of contractual protections.
- Identification of improvements to the vendor risk management process.
- Determination of whether the vendor's risk tier should be reassessed.

## 11. Fourth-Party Risk Management

### 11.1 Subcontractor Visibility

Meridian requires visibility into the fourth-party (subcontractor) relationships of Critical and High tier vendors. Vendors must:

- Disclose all material subcontractors that process Meridian data or support services provided to Meridian.
- Obtain Meridian's prior written approval before engaging new subcontractors for services involving Meridian data.
- Ensure that subcontractors are bound by security and confidentiality obligations at least as stringent as those in the vendor's contract with Meridian.
- Provide notification of any material changes to subcontractor relationships within 30 days.

### 11.2 Concentration Risk

The TPRM team maintains awareness of fourth-party concentration risk -- the risk that multiple Meridian vendors depend on the same fourth-party provider (e.g., a common cloud infrastructure provider or data center). Concentration risk is assessed as part of the annual vendor portfolio review and reported to the Technology Risk Committee.

## 12. Compliance and Enforcement

### 12.1 Policy Compliance

Compliance with this policy is mandatory for all personnel within scope. The TPRM team monitors compliance through:

- Review of all new vendor engagements for completion of required due diligence.
- Quarterly audit of vendor access controls and access reviews.
- Annual assessment of contract compliance with required security provisions.
- Tracking of vendor security review completion rates against required timelines.

### 12.2 Non-Compliance

Failure to comply with this policy may result in:

- Suspension of the vendor relationship pending remediation.
- Mandatory remedial training for the responsible Vendor Relationship Owner.
- Formal performance action for repeated or willful violations.
- Escalation to the CRO and reporting to the Board Risk Committee for material non-compliance.

### 12.3 Exception Process

Exceptions to this policy must be requested using the Vendor Risk Policy Exception Form and require approval from:

- Angela Rivera, VP of Third-Party Risk Management (all exceptions).
- James Whitfield, Chief Risk Officer (exceptions for Critical-tier vendors).

Approved exceptions are time-limited (maximum 12 months), must include compensating controls, and are documented in the Vendor Risk Exception Register.

## 13. Related Documents

| Document                                      | Policy ID    |
|-----------------------------------------------|-------------|
| Information Security Policy                    | MFG-SEC-001 |
| Enterprise Data Privacy Policy                 | MFG-PRI-001 |
| Enterprise Data Classification Policy          | MFG-DGV-002 |
| Incident Management Policy                     | MFG-INC-001 |
| Business Continuity Plan                       | MFG-BCP-001 |
| Procurement Policy                             | MFG-FIN-002 |
| AI Governance Policy                           | MFG-AIG-001 |
| Correspondent Banking Policy                   | MFG-FIN-008 |

## 14. Version History

| Version | Date              | Author                             | Description                                                                                           |
|---------|-------------------|------------------------------------|-------------------------------------------------------------------------------------------------------|
| 1.0     | April 5, 2021     | Angela Rivera                      | Initial policy creation establishing vendor risk management framework.                                |
| 1.1     | September 15, 2021| Angela Rivera                      | Added vendor tier classification system; clarified SOC 2 review requirements.                         |
| 2.0     | March 28, 2022    | Angela Rivera, Thomas Grant        | Major revision: introduced vendor access control requirements (no direct production access, MFA, time-limited access), added contractual security obligation standards. |
| 2.1     | August 10, 2022   | Angela Rivera                      | Updated breach notification requirement from 48 hours to 24 hours; added fourth-party risk management section. |
| 2.2     | January 22, 2023  | Angela Rivera, Thomas Grant        | Enhanced exit strategy requirements for Critical vendors; added financial viability assessment to onboarding due diligence. |
| 2.3     | June 14, 2023     | Angela Rivera                      | Aligned policy with OCC Bulletin 2023-17 third-party relationship risk management guidance.           |
| 3.0     | February 5, 2024  | Angela Rivera, Lisa Okonkwo        | Major revision: introduced continuous monitoring for Critical vendors, added insurance requirements, expanded performance monitoring standards, introduced concentration risk assessment. |
| 3.1     | October 15, 2025  | Angela Rivera                      | Annual review: updated security questionnaire domains, added penetration test review for Critical vendors, clarified dormant account handling, updated insurance minimums. |

---

*This document is the property of Meridian Financial Group and is classified as Internal Use Only. Unauthorized distribution outside the organization is prohibited. For questions regarding this policy, contact the Third-Party Risk Management team at tprm@meridianfg.com.*
