# Incident Management Policy

| Field              | Value                                              |
|--------------------|----------------------------------------------------|
| **Policy ID**      | MFG-INC-001                                        |
| **Version**        | 3.2                                                |
| **Effective Date** | January 15, 2026                                   |
| **Review Date**    | January 15, 2027                                   |
| **Policy Owner**   | David Chen, VP of Technology Operations             |
| **Department**     | Enterprise Technology & Infrastructure              |
| **Approved By**    | Sandra Morales, Chief Information Officer            |
| **Classification** | Internal Use Only                                  |
| **Last Reviewed**  | December 3, 2025                                   |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Severity Classifications](#4-severity-classifications)
5. [Incident Response Workflow](#5-incident-response-workflow)
6. [Roles and Responsibilities](#6-roles-and-responsibilities)
7. [Escalation Requirements](#7-escalation-requirements)
8. [Communication Requirements](#8-communication-requirements)
9. [Root Cause Analysis](#9-root-cause-analysis)
10. [Metrics and Reporting](#10-metrics-and-reporting)
11. [Compliance and Enforcement](#11-compliance-and-enforcement)
12. [Related Documents](#12-related-documents)
13. [Version History](#13-version-history)

---

## 1. Purpose

The purpose of this policy is to establish a structured and consistent approach to the detection, reporting, escalation, resolution, and post-incident analysis of technology incidents at Meridian Financial Group ("Meridian" or "the Company"). This policy ensures that incidents affecting the confidentiality, integrity, or availability of Meridian's information systems, applications, and services are managed in a manner that minimizes business impact, protects customer data, satisfies regulatory obligations, and supports continuous improvement of operational resilience.

This policy applies to all technology incidents regardless of origin, including but not limited to infrastructure failures, application defects, cybersecurity events, data integrity issues, and third-party service disruptions that impact Meridian's operations or its customers.

## 2. Scope

### 2.1 In Scope

This policy applies to:

- All employees, contractors, consultants, and temporary staff of Meridian Financial Group and its wholly-owned subsidiaries.
- All information systems, applications, platforms, network infrastructure, and cloud environments owned, operated, or managed by Meridian.
- All third-party hosted services and vendor-managed platforms that support Meridian business functions.
- Incidents originating from internal operations, external threat actors, vendor failures, or environmental events.

### 2.2 Out of Scope

This policy does not cover:

- Physical security incidents that do not involve technology systems (governed by MFG-PHY-003).
- Human resources incidents (governed by MFG-HR-012).
- Planned maintenance activities that follow the Release Governance Policy (MFG-REL-001).

## 3. Definitions

| Term                    | Definition                                                                                       |
|-------------------------|--------------------------------------------------------------------------------------------------|
| **Incident**            | An unplanned interruption to, or degradation of, a technology service or system.                 |
| **Incident Commander**  | The designated individual responsible for coordinating all response activities during an active incident. |
| **Mean Time to Detect (MTTD)** | The average elapsed time between the onset of an incident and its detection.              |
| **Mean Time to Resolve (MTTR)** | The average elapsed time between detection and full service restoration.                 |
| **Root Cause Analysis (RCA)** | A structured investigation to identify the fundamental cause(s) of an incident.           |
| **Stakeholder**         | Any individual, team, or business unit affected by or with interest in an incident.              |
| **Service Level Objective (SLO)** | A target value or range for a service level measured by a service level indicator.      |

## 4. Severity Classifications

All incidents must be assigned a severity level at the time of triage. Severity levels determine the urgency of response, escalation paths, communication cadence, and post-incident requirements. The Incident Commander has the authority to reclassify severity at any point during the incident lifecycle.

### 4.1 Severity 1 (Sev-1) -- Critical

**Definition:** A complete outage or severe degradation of a business-critical production system affecting a substantial portion of customers or revenue-generating operations, with no viable workaround available.

**Examples:**
- Core banking platform is unavailable to all users.
- Payment processing system is unable to complete transactions.
- Confirmed data breach involving customer personally identifiable information (PII) or financial records.
- Complete loss of access to production trading systems during market hours.

**Impact Threshold:** Affects more than 50% of customers or involves a confirmed security breach of sensitive data.

### 4.2 Severity 2 (Sev-2) -- High

**Definition:** Significant degradation of a production system that impacts a material number of customers or internal users, where a partial workaround may exist but business operations are substantially impaired.

**Examples:**
- Online banking portal experiencing intermittent failures affecting approximately 20-50% of login attempts.
- Batch processing for end-of-day settlement is delayed beyond the established SLO by more than 2 hours.
- Internal fraud detection system producing a high rate of false negatives.
- Loss of redundancy in a critical system (e.g., database failover cluster reduced to a single node).

**Impact Threshold:** Affects 10-50% of customers or degrades a critical business function without complete loss.

### 4.3 Severity 3 (Sev-3) -- Moderate

**Definition:** A partial degradation of a production or non-production system that affects a limited number of users or a non-critical business function, with a reasonable workaround available.

**Examples:**
- A reporting dashboard displaying stale data due to a delayed ETL pipeline.
- A single branch office experiencing connectivity issues to centralized systems.
- Non-critical API endpoint returning intermittent 500 errors with low traffic volume.
- Email delivery delays affecting internal corporate email.

**Impact Threshold:** Affects fewer than 10% of customers or impacts non-revenue-critical systems.

### 4.4 Severity 4 (Sev-4) -- Low

**Definition:** A minor issue with minimal or no immediate business impact, often cosmetic, informational, or affecting non-production environments.

**Examples:**
- UI rendering defect in a low-traffic internal tool.
- Non-production environment instability.
- Monitoring alert threshold misconfiguration producing false-positive alerts.
- Documentation inaccuracies in operational runbooks.

**Impact Threshold:** No measurable customer impact; limited to internal tooling or non-production environments.

## 5. Incident Response Workflow

All incidents at Meridian must follow the six-phase incident response lifecycle. Each phase has defined activities, responsible parties, and exit criteria.

### 5.1 Phase 1: Detection

Incidents may be detected through any of the following channels:

- Automated monitoring and alerting systems (Datadog, PagerDuty, Splunk).
- Customer-reported issues via the Service Desk or customer support channels.
- Internal staff observation and reporting.
- Third-party notifications from vendors or partners.
- Security information and event management (SIEM) correlation rules.

All personnel are required to report suspected incidents immediately through the incident management system (ServiceNow) or the dedicated incident hotline (+1-555-MFG-INCI). The Service Desk operates 24/7/365 and serves as the initial point of contact for all reported incidents.

### 5.2 Phase 2: Triage

Upon detection, the on-call engineer or Service Desk analyst must:

1. Create an incident record in ServiceNow within 10 minutes of detection.
2. Assign an initial severity classification per Section 4.
3. Identify the affected systems, services, and business functions.
4. Notify the designated Incident Commander (for Sev-1 and Sev-2 incidents).
5. Assemble the appropriate response team based on the affected technology domain.

The triage phase must be completed within 15 minutes for Sev-1 incidents, 30 minutes for Sev-2 incidents, 2 hours for Sev-3 incidents, and within the next business day for Sev-4 incidents.

### 5.3 Phase 3: Containment

The response team, under the direction of the Incident Commander, must take immediate action to limit the scope and impact of the incident. Containment activities include but are not limited to:

- Isolating affected systems or network segments.
- Enabling traffic redirection or failover to redundant systems.
- Disabling compromised user accounts or access credentials.
- Applying temporary configuration changes to stabilize the affected service.

All containment actions must be documented in the incident record in real time. Containment actions that may cause additional customer impact require Incident Commander approval before execution.

### 5.4 Phase 4: Eradication

Once the incident is contained, the response team must identify and eliminate the root cause or contributing factors. Eradication activities include:

- Patching or updating vulnerable software components.
- Removing malicious code, unauthorized access, or compromised artifacts.
- Correcting configuration errors or data integrity issues.
- Engaging vendor support for third-party system defects.

The response team must validate that the root cause has been addressed before proceeding to recovery. For security incidents, eradication plans must be reviewed by the Information Security team before execution.

### 5.5 Phase 5: Recovery

Recovery involves restoring affected systems and services to full operational status. Recovery activities include:

- Restoring systems from verified backups where applicable.
- Gradually reintroducing traffic to recovered systems with active monitoring.
- Validating data integrity through reconciliation checks.
- Confirming that all SLOs are met for a minimum observation period (1 hour for Sev-1, 30 minutes for Sev-2).

The Incident Commander is responsible for declaring the incident resolved. An incident is considered resolved when the affected service has been restored to normal operations and the observation period has elapsed without recurrence.

### 5.6 Phase 6: Lessons Learned (Post-Incident Review)

A post-incident review must be conducted for all Sev-1 and Sev-2 incidents. Post-incident reviews for Sev-3 incidents are conducted at the discretion of the responsible engineering manager.

The post-incident review must:

- Be scheduled within 3 business days of incident resolution.
- Include all members of the incident response team and affected stakeholders.
- Follow a blameless methodology focused on systemic improvements.
- Produce a written post-incident report documenting findings, root cause, contributing factors, and corrective action items with assigned owners and due dates.
- Be stored in the Post-Incident Review repository in Confluence.

## 6. Roles and Responsibilities

### 6.1 Incident Commander

The Incident Commander (IC) is the single point of accountability during an active Sev-1 or Sev-2 incident. The IC is responsible for:

- Coordinating all technical response activities across teams.
- Making time-critical decisions regarding containment and recovery strategies.
- Authorizing actions that may cause additional customer impact.
- Managing the communication cadence to stakeholders and executive leadership.
- Ensuring that the incident record is maintained accurately in real time.
- Declaring incident resolution and initiating the post-incident review process.

The IC role is assigned from the on-call Incident Commander rotation. For Sev-1 incidents, a senior IC (Director level or above) must be engaged within 30 minutes if not already assigned. The IC may delegate specific responsibilities but retains overall accountability.

### 6.2 On-Call Engineers

On-call engineers are the first responders for technology incidents. Each critical technology domain maintains a 24/7 on-call rotation. On-call engineers must:

- Acknowledge pages within 5 minutes.
- Begin active investigation within 15 minutes of acknowledgment.
- Escalate to the Incident Commander when severity thresholds are met.
- Participate in the response bridge and document findings in real time.

### 6.3 Service Desk

The Service Desk serves as the centralized intake point for incident reports and coordinates communications to affected end users. Responsibilities include:

- Logging all reported incidents in ServiceNow.
- Performing initial classification and routing.
- Providing status updates to internal requesters.
- Tracking SLA compliance for initial response and resolution.

### 6.4 Executive Stakeholders

For Sev-1 incidents, the following executive stakeholders must be notified:

- Chief Information Officer (CIO)
- Chief Information Security Officer (CISO) -- for security-related incidents
- Chief Risk Officer (CRO) -- for incidents with regulatory implications
- Business unit heads for affected lines of business

## 7. Escalation Requirements

### 7.1 Sev-1 Escalation Timeline

| Elapsed Time       | Required Action                                                      |
|---------------------|----------------------------------------------------------------------|
| 0 - 15 minutes      | Incident Commander engaged, response bridge opened, initial assessment communicated. |
| 15 - 30 minutes     | CIO and relevant C-level executives notified. Business impact statement drafted. |
| 30 - 60 minutes     | Containment strategy in execution. Regulatory Affairs notified if customer data is potentially impacted. |
| 60+ minutes         | VP of Technology Operations provides direct oversight. External communications team on standby. |

**Sev-1 incidents must be escalated to the Incident Commander within 15 minutes of detection.** Failure to meet this escalation timeline must be documented and reviewed during the post-incident review.

### 7.2 Sev-2 Escalation Timeline

| Elapsed Time       | Required Action                                                      |
|---------------------|----------------------------------------------------------------------|
| 0 - 30 minutes      | Incident Commander engaged, response team assembled, initial triage complete. |
| 30 - 60 minutes     | Director-level management notified. Business impact assessment provided. |
| 60 - 120 minutes    | VP of Technology Operations notified if resolution is not imminent.   |
| 120+ minutes        | Escalation to Sev-1 procedures if impact broadens or resolution timeline extends beyond 4 hours. |

**Sev-2 incidents must be escalated to the Incident Commander within 30 minutes of detection.**

### 7.3 Sev-3 and Sev-4 Escalation

Sev-3 incidents are managed by the responsible engineering team with oversight from the team lead. Escalation to management is required if the incident is not resolved within 24 hours.

Sev-4 incidents are managed through the standard ticketing workflow and do not require formal escalation unless they persist beyond 5 business days or recur within a 30-day period.

## 8. Communication Requirements

### 8.1 Internal Communication

| Severity | Communication Cadence                          | Distribution                                   |
|----------|------------------------------------------------|-------------------------------------------------|
| Sev-1    | Status updates every 30 minutes                | Incident bridge, executive stakeholders, affected business units, Service Desk |
| Sev-2    | Status updates every 60 minutes                | Incident bridge, director-level management, Service Desk |
| Sev-3    | Status updates every 4 hours or upon material change | Responsible engineering team, Service Desk      |
| Sev-4    | Updates upon resolution                        | Requestor, Service Desk                         |

**For Sev-1 incidents, status updates must be issued every 30 minutes** until the incident is resolved. Updates must include: current status, actions taken since the last update, next steps, and estimated time to resolution (if known).

### 8.2 External Communication

External communications (customer notifications, regulatory disclosures, press statements) are managed by the Corporate Communications team in coordination with Legal and Regulatory Affairs. No external communication may be issued without approval from the CIO and General Counsel.

For incidents involving a confirmed or suspected data breach, the Information Security team must engage Legal and Regulatory Affairs within 1 hour to assess notification obligations under applicable data protection regulations (e.g., GLBA, CCPA, GDPR, state breach notification laws).

### 8.3 Communication Templates

Standardized communication templates are maintained in the Incident Communication Playbook (Confluence: MFG-INC-PLAYBOOK). All incident communications must use approved templates to ensure consistency and completeness.

## 9. Root Cause Analysis

### 9.1 RCA Requirements

**Root Cause Analysis is mandatory for all Sev-1 and Sev-2 incidents and must be completed within 5 business days of incident resolution.** The RCA document must be reviewed and approved by the VP of Technology Operations (or delegate) before it is considered final.

For Sev-3 incidents, an abbreviated RCA (summary of findings and immediate corrective actions) is required at the discretion of the responsible engineering manager.

### 9.2 RCA Content Requirements

Each RCA document must include:

1. **Incident Summary:** Brief description, timeline, severity, duration, and impact.
2. **Root Cause Identification:** The fundamental technical or process failure that caused the incident, using the "5 Whys" methodology or a formal fault tree analysis.
3. **Contributing Factors:** Additional conditions that enabled or amplified the incident.
4. **Timeline of Events:** A chronological log of detection, triage, response actions, and resolution.
5. **Impact Assessment:** Quantified business impact including affected customers, transactions, revenue, and any regulatory implications.
6. **Corrective Actions:** Specific, measurable action items with assigned owners and due dates. Actions must be tracked in Jira (project: INC-RCA) and reviewed at the monthly Operational Resilience Review.
7. **Preventive Measures:** Systemic improvements to prevent recurrence, including monitoring enhancements, process changes, and architectural improvements.

### 9.3 RCA Review and Tracking

All RCA corrective actions are reviewed monthly at the Operational Resilience Review, chaired by the VP of Technology Operations. Actions that are overdue by more than 30 days require written justification and re-prioritization approval from the CIO.

A quarterly summary of incident trends, RCA findings, and corrective action completion rates is presented to the Technology Risk Committee.

## 10. Metrics and Reporting

The following metrics are tracked and reported on a monthly basis:

| Metric                          | Target                  | Reporting Frequency |
|----------------------------------|-------------------------|---------------------|
| Mean Time to Detect (MTTD)      | < 5 minutes (Sev-1)    | Monthly             |
| Mean Time to Resolve (MTTR)     | < 4 hours (Sev-1)      | Monthly             |
| Sev-1 Escalation Compliance     | 100%                    | Monthly             |
| RCA Completion within SLA       | 100%                    | Monthly             |
| Corrective Action Closure Rate  | > 90% within due date   | Monthly             |
| Incident Recurrence Rate        | < 5%                    | Quarterly           |

## 11. Compliance and Enforcement

### 11.1 Policy Compliance

Compliance with this policy is mandatory for all personnel within scope. Adherence is monitored through:

- Automated ServiceNow workflow compliance checks.
- Monthly audit of incident records for completeness and escalation timeline adherence.
- Quarterly review by Internal Audit and the Technology Risk Committee.

### 11.2 Non-Compliance

Failure to comply with this policy may result in:

- Mandatory remedial training for the responsible individual or team.
- Documented performance feedback for repeated violations.
- Escalation to Human Resources for willful or egregious non-compliance.
- Regulatory or legal consequences in cases involving a failure to report incidents affecting customer data.

### 11.3 Exceptions

Exceptions to this policy must be requested in writing, approved by the VP of Technology Operations and the CIO, and documented in the Policy Exception Register. Exceptions are subject to annual review and must include compensating controls.

## 12. Related Documents

| Document                                  | Policy ID    |
|-------------------------------------------|-------------|
| Information Security Incident Response Plan | MFG-SEC-005 |
| Release Governance Policy                  | MFG-REL-001 |
| Business Continuity Plan                   | MFG-BCP-001 |
| Disaster Recovery Policy                   | MFG-DR-002  |
| Vendor Risk Management Policy              | MFG-VRM-001 |
| Data Breach Notification Procedures        | MFG-SEC-011 |

## 13. Version History

| Version | Date             | Author                        | Description                                                                 |
|---------|------------------|-------------------------------|-----------------------------------------------------------------------------|
| 1.0     | March 10, 2022   | David Chen                    | Initial policy creation.                                                    |
| 1.1     | August 22, 2022  | David Chen                    | Added Sev-4 classification; clarified Service Desk responsibilities.        |
| 2.0     | February 14, 2023| David Chen, Karen Liu         | Major revision: introduced Incident Commander role, revised escalation timelines, added communication cadence requirements. |
| 2.1     | July 5, 2023     | Karen Liu                     | Updated external communication procedures to align with revised GLBA guidance. |
| 2.2     | November 30, 2023| David Chen                    | Added metrics and reporting section; updated RCA template requirements.      |
| 3.0     | April 18, 2024   | David Chen, Raj Patel         | Major revision: aligned severity definitions with ITIL v4, added containment phase, introduced blameless post-incident review methodology. |
| 3.1     | September 9, 2025| David Chen                    | Revised Sev-1 escalation timeline from 30 minutes to 15 minutes; added regulatory notification requirements for data-related incidents. |
| 3.2     | December 3, 2025 | David Chen                    | Annual review: updated executive stakeholder list, clarified Sev-2 escalation to Sev-1 criteria, added corrective action tracking in Jira. |

---

*This document is the property of Meridian Financial Group and is classified as Internal Use Only. Unauthorized distribution outside the organization is prohibited. For questions regarding this policy, contact the Technology Operations team at techops@meridianfg.com.*
