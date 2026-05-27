# Release Governance Policy

| Field              | Value                                              |
|--------------------|----------------------------------------------------|
| **Policy ID**      | MFG-REL-001                                        |
| **Version**        | 4.0                                                |
| **Effective Date** | February 1, 2026                                   |
| **Review Date**    | February 1, 2027                                   |
| **Policy Owner**   | Marcus Thompson, VP of Engineering                  |
| **Department**     | Enterprise Engineering & Platform Services          |
| **Approved By**    | Sandra Morales, Chief Information Officer            |
| **Classification** | Internal Use Only                                  |
| **Last Reviewed**  | January 10, 2026                                   |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Change Advisory Board](#4-change-advisory-board)
5. [Release Classification](#5-release-classification)
6. [Production Deployment Windows](#6-production-deployment-windows)
7. [Change Freeze Periods](#7-change-freeze-periods)
8. [Release Evidence Requirements](#8-release-evidence-requirements)
9. [Rollback Requirements](#9-rollback-requirements)
10. [Regression Testing Requirements](#10-regression-testing-requirements)
11. [Emergency Change Procedure](#11-emergency-change-procedure)
12. [Release Workflow](#12-release-workflow)
13. [Compliance and Enforcement](#13-compliance-and-enforcement)
14. [Related Documents](#14-related-documents)
15. [Version History](#15-version-history)

---

## 1. Purpose

This policy establishes the governance framework for the planning, approval, execution, and verification of all changes deployed to production environments at Meridian Financial Group ("Meridian" or "the Company"). The objective of this policy is to ensure that production changes are introduced in a controlled, predictable, and auditable manner that minimizes risk to system availability, data integrity, and customer experience.

Financial services organizations operate under heightened regulatory expectations regarding the stability, security, and auditability of technology systems. This policy ensures that Meridian meets those expectations while supporting the agility required to deliver business value and maintain competitive technology capabilities. All production changes -- regardless of scope, technology, or originating team -- must comply with this policy.

## 2. Scope

### 2.1 In Scope

This policy applies to:

- All employees, contractors, and third-party personnel who develop, test, deploy, or support changes to Meridian's production environments.
- All changes to production systems, including but not limited to: application code deployments, infrastructure changes, database schema modifications, configuration changes, network changes, middleware updates, operating system patches, and third-party software upgrades.
- All production environments, including production cloud infrastructure (AWS, Azure), on-premises data center systems, production databases, and production network infrastructure.
- Changes originating from all technology teams, including Engineering, Infrastructure, Database Administration, Network Operations, and Security Operations.

### 2.2 Out of Scope

- Changes to development, testing, staging, and sandbox environments (governed by the Software Development Lifecycle Policy, MFG-ENG-003).
- Content updates to the corporate website that do not involve code changes (governed by the Digital Content Management Policy, MFG-MKT-004).
- End-user device configuration changes managed through mobile device management (MDM) or endpoint management platforms.

## 3. Definitions

| Term                          | Definition                                                                                          |
|-------------------------------|------------------------------------------------------------------------------------------------------|
| **Change Advisory Board (CAB)** | A cross-functional governance body that reviews and approves production changes.                   |
| **Production Environment**    | Any system, platform, or infrastructure component that directly supports live business operations or customer-facing services. |
| **Standard Change**           | A pre-approved, low-risk, routine change that follows an established procedure and does not require individual CAB review. |
| **Normal Change**             | A planned change that follows the full CAB review and approval process.                             |
| **Emergency Change**          | An unplanned change required to resolve a Sev-1 or Sev-2 incident or address an imminent security threat. |
| **Release Evidence**          | The set of documented artifacts that demonstrate a change has met all quality, security, and compliance gates prior to deployment. |
| **Rollback Plan**             | A documented and tested procedure to reverse a production change and restore the previous known-good state. |
| **Change Freeze**             | A defined period during which non-emergency production changes are prohibited.                      |
| **Deployment Window**         | The approved time period during which production changes may be executed.                            |

## 4. Change Advisory Board

### 4.1 CAB Composition

The Change Advisory Board is a standing governance body that convenes to review, assess, and approve or reject proposed production changes. The CAB consists of:

| Role                                   | Member                          | Responsibility                                      |
|----------------------------------------|---------------------------------|-----------------------------------------------------|
| CAB Chair                              | Marcus Thompson, VP of Engineering | Presides over CAB meetings; final approval authority for contested decisions. |
| Infrastructure Lead                    | Rotating (Infrastructure team) | Assesses infrastructure impact and readiness.        |
| Security Representative                | Information Security team delegate | Reviews security implications and scan results.     |
| Database Administration Representative | DBA team delegate              | Reviews database change impact and rollback viability. |
| Quality Assurance Lead                 | QA team delegate               | Validates testing completeness and evidence.         |
| Business Stakeholder Representative    | Rotating by business unit      | Assesses business impact and timing considerations.  |
| Release Manager                        | Release Management team         | Coordinates the release calendar and tracks evidence completeness. |

### 4.2 CAB Meeting Schedule

- **Regular CAB:** Meets every Monday and Wednesday at 2:00 PM ET. Proposed changes must be submitted to the CAB queue in ServiceNow by 12:00 PM ET the business day prior.
- **Ad Hoc CAB:** May be convened by the CAB Chair or delegate for time-sensitive changes that cannot wait for the regular meeting schedule. A minimum of three CAB members must participate.

### 4.3 CAB Approval Requirement

**CAB approval is required for all production deployments.** No change may be deployed to production without documented CAB approval in ServiceNow, except for:

- Pre-approved Standard Changes (see Section 5.1).
- Emergency Changes (see Section 11), which receive expedited approval and retroactive CAB review.

CAB approval is valid for 14 calendar days from the date of approval. If a change is not deployed within this window, it must be re-submitted for CAB review.

## 5. Release Classification

### 5.1 Standard Changes

Standard Changes are low-risk, routine changes that have been pre-approved by the CAB through the Standard Change Catalog. Examples include:

- Renewal of SSL/TLS certificates using established procedures.
- Application of pre-approved operating system security patches within the approved patching window.
- Scheduled log rotation and archival processes.
- Feature flag toggling for features that have already received full CAB approval.

Standard Changes must follow their documented procedure exactly. Any deviation from the approved procedure converts the change to a Normal Change requiring CAB approval.

### 5.2 Normal Changes

Normal Changes encompass all planned production changes that do not qualify as Standard or Emergency Changes. Normal Changes require:

- Submission of a Change Request (CR) in ServiceNow with all required release evidence (Section 8).
- CAB review and approval.
- Deployment within the approved deployment window (Section 6).
- A documented and tested rollback plan (Section 9).
- Post-deployment verification and monitoring.

### 5.3 Emergency Changes

Emergency Changes are unplanned changes required to resolve active Sev-1 or Sev-2 incidents or address imminent security threats. Emergency Changes follow the expedited procedure in Section 11.

## 6. Production Deployment Windows

### 6.1 Standard Deployment Window

**Production deployments for Normal Changes are permitted Tuesday through Thursday, between 6:00 AM and 10:00 AM Eastern Time (ET).** This window is selected to:

- Minimize customer impact during lower-traffic periods.
- Ensure adequate staffing for deployment execution, monitoring, and incident response.
- Provide sufficient time within the business day for post-deployment observation and rapid response if issues arise.
- Avoid deployments on Mondays (to prevent post-weekend instability compounding) and Fridays (to prevent weekend carryover of deployment-related issues).

### 6.2 Extended Deployment Window

For changes that require extended deployment procedures (e.g., large-scale database migrations, infrastructure cutovers), an extended deployment window may be requested through the CAB. Extended windows must:

- Be approved by the CAB Chair and the VP of Technology Operations.
- Include dedicated deployment, monitoring, and rollback teams for the full duration.
- Not extend beyond 2:00 PM ET on the scheduled day unless explicitly approved.
- Have an enhanced communication plan covering all affected stakeholders.

### 6.3 Weekend and Off-Hours Deployments

Weekend and off-hours deployments are reserved for exceptional circumstances only, such as:

- Changes that require extended downtime incompatible with weekday windows.
- Regulatory-mandated changes with immovable deadlines.
- Infrastructure migrations requiring full system quiescence.

Weekend and off-hours deployments require approval from the VP of Engineering and the CIO, and must include full on-call staffing for the deploying team, Infrastructure, and the Service Desk.

## 7. Change Freeze Periods

### 7.1 Quarterly Change Freeze

**Non-emergency production changes are prohibited during the last two weeks of each fiscal quarter** (approximately the 15th through the last day of March, June, September, and December). These change freeze periods are established to:

- Protect the stability of revenue-generating and financial reporting systems during quarter-end processing.
- Reduce operational risk during periods of heightened transaction volumes and regulatory reporting activity.
- Ensure that technology teams are available to support critical business processes without competing deployment responsibilities.

The specific dates for each quarterly change freeze are published in the Release Calendar at least 60 days in advance and communicated to all technology teams.

### 7.2 Additional Change Freezes

Additional change freezes may be imposed by the CIO or CAB Chair for:

- Major business events (e.g., annual enrollment periods, system migrations).
- Regulatory examination periods.
- Periods of heightened cybersecurity risk (as declared by the CISO).

### 7.3 Change Freeze Exceptions

Changes during a change freeze period require:

- Written justification demonstrating that the change cannot wait until the freeze period ends.
- Approval from the CAB Chair, VP of Engineering, and CIO.
- An enhanced rollback plan with a committed rollback decision point no later than 30 minutes after deployment.
- Dedicated monitoring and support for a minimum of 4 hours post-deployment.

## 8. Release Evidence Requirements

All Normal Changes must include the following documented evidence before CAB approval will be granted. Evidence must be attached to the ServiceNow Change Request record.

### 8.1 Test Reports

- **Unit Test Results:** Automated unit test execution report showing all tests passing. Minimum code coverage threshold: 80% for new code, 70% for modified code.
- **Integration Test Results:** Automated integration test execution report demonstrating successful interaction between the changed component and its dependent systems.
- **User Acceptance Testing (UAT):** Sign-off from the designated business owner or product manager confirming that the change meets the defined acceptance criteria.

### 8.2 Security Scan Results

- **Static Application Security Testing (SAST):** Report from the approved SAST tool (Checkmarx) showing no unresolved Critical or High severity findings. Medium findings must have documented risk acceptance from the Information Security team.
- **Dynamic Application Security Testing (DAST):** For web-facing application changes, DAST scan report (Burp Suite Enterprise) showing no unresolved Critical or High severity findings.
- **Software Composition Analysis (SCA):** Report from the approved SCA tool (Snyk) confirming no known Critical or High severity vulnerabilities in third-party dependencies. Any exceptions must be documented with a remediation timeline approved by the Information Security team.
- **Container Image Scanning:** For containerized deployments, image scan report showing no Critical vulnerabilities in the base image or application layers.

### 8.3 Accessibility Approval

For changes affecting customer-facing web or mobile interfaces:

- Accessibility testing report demonstrating compliance with WCAG 2.1 Level AA standards.
- Sign-off from the Accessibility team or a designated accessibility champion.
- Automated accessibility scan results (Axe or equivalent) showing no Critical violations.

Changes that do not affect customer-facing interfaces may request an accessibility exemption by documenting the scope of the change and obtaining Release Manager confirmation.

### 8.4 Performance Benchmarks

- **Load Testing Results:** For changes with potential performance impact, load test report demonstrating that the changed system meets or exceeds its established performance SLOs under expected peak load conditions.
- **Response Time Benchmarks:** P95 and P99 response times must not regress by more than 10% compared to the current production baseline.
- **Resource Utilization:** CPU, memory, and I/O utilization projections must demonstrate adequate headroom under peak load conditions.

Changes with no anticipated performance impact may request a performance testing exemption. Exemption requests must include a technical justification and are subject to CAB review.

### 8.5 Regression Testing

Full regression test results as specified in Section 10.

### 8.6 Additional Evidence

Depending on the nature of the change, the CAB may require additional evidence, including but not limited to:

- Database migration scripts and rollback scripts, reviewed by the DBA team.
- Network change diagrams and traffic flow analysis.
- Data migration validation reports, including record count reconciliation and data integrity checks.
- Compliance review sign-off for changes affecting systems subject to regulatory requirements (PCI DSS, SOX, GLBA).

## 9. Rollback Requirements

### 9.1 Rollback Plan Requirement

**Every production deployment must have a documented rollback plan.** The rollback plan is a mandatory component of the Change Request and must be reviewed by the CAB as part of the approval process.

### 9.2 Rollback Plan Contents

Each rollback plan must document:

1. **Rollback Decision Criteria:** Specific, measurable conditions under which rollback will be initiated (e.g., error rate exceeding 5%, P95 latency exceeding 2x baseline, core business function unavailable).
2. **Rollback Procedure:** Step-by-step instructions for reverting the change, including commands, configuration changes, and database rollback scripts.
3. **Rollback Owner:** The designated individual responsible for executing the rollback.
4. **Estimated Rollback Duration:** The expected time to complete the rollback and restore the previous state.
5. **Verification Steps:** Procedures to confirm that the rollback was successful and the system is restored to the pre-change state.
6. **Dependencies:** Any downstream systems, teams, or external parties that must be notified or coordinated during rollback.

### 9.3 Rollback Testing

**The rollback plan must be tested and verified to complete successfully within 30 minutes** in a pre-production environment prior to production deployment. Evidence of successful rollback testing must be included in the Change Request.

For changes where a 30-minute rollback is not technically achievable (e.g., large-scale data migrations), an alternative recovery strategy must be documented, approved by the CAB Chair, and include:

- Detailed recovery steps with realistic time estimates.
- Interim mitigation measures to minimize customer impact during the extended recovery window.
- A point-of-no-return threshold beyond which rollback is no longer viable and forward-fix becomes the primary strategy.

### 9.4 Rollback Decision Authority

During a production deployment, the rollback decision authority is as follows:

| Scenario                          | Decision Authority                              |
|-----------------------------------|--------------------------------------------------|
| Within the first 30 minutes       | Deployment lead may initiate rollback autonomously. |
| After 30 minutes, during window   | Deployment lead with Release Manager concurrence.  |
| Outside deployment window         | On-call Incident Commander per Incident Management Policy (MFG-INC-001). |

## 10. Regression Testing Requirements

### 10.1 Regression Testing Mandate

**Regression testing is required for all Normal Changes deployed to production.** The purpose of regression testing is to verify that the proposed change does not introduce defects or degradation in existing functionality.

### 10.2 Regression Test Scope

The scope of regression testing is determined by the nature and risk of the change:

| Change Type                       | Required Regression Scope                                                |
|-----------------------------------|--------------------------------------------------------------------------|
| Application code change           | Full automated regression suite for the affected service plus integration tests for directly dependent services. |
| Database schema change            | Data integrity regression tests plus application regression for all services that access the affected schema. |
| Infrastructure change             | Infrastructure validation tests plus smoke tests for all hosted applications. |
| Configuration change              | Targeted regression tests for functionality affected by the changed configuration. |
| Third-party library/dependency update | Full automated regression suite plus security regression tests.       |

### 10.3 Regression Test Automation

Meridian requires a minimum of 85% automation for regression test suites on critical systems. Manual regression testing may supplement automated tests but is not an acceptable substitute for the automated suite.

Regression test results must be generated from the final release candidate build (the identical artifact that will be deployed to production). Test results from earlier builds are not acceptable as release evidence.

### 10.4 Regression Failure Handling

If any regression test fails:

- The deployment must not proceed until the failure is investigated and resolved.
- Failures determined to be false positives must be documented with a technical explanation and approved by the QA Lead before the change may proceed.
- If a legitimate regression is identified, the change must be remediated and the full regression suite re-executed against the corrected build.

## 11. Emergency Change Procedure

### 11.1 Emergency Change Criteria

A change qualifies as an Emergency Change only when:

- It is required to resolve an active Sev-1 or Sev-2 incident as defined in the Incident Management Policy (MFG-INC-001), **or**
- It is required to address an imminent security threat (e.g., active exploitation of a zero-day vulnerability) as declared by the CISO or Information Security team.

Changes driven by business urgency, missed deadlines, or stakeholder pressure do not qualify as Emergency Changes. Such changes must follow the Normal Change process or request an expedited CAB review.

### 11.2 Emergency Change Approval

Emergency Changes require approval from a minimum of two of the following:

- CAB Chair (or delegate from the VP of Engineering's office)
- On-call Incident Commander
- Information Security team lead (for security-related emergencies)

Approval may be obtained verbally (phone, video conference, or incident bridge) and must be documented in the ServiceNow Change Request within 2 hours of deployment.

### 11.3 Emergency Change Evidence Requirements

The following evidence requirements are adjusted for Emergency Changes:

| Evidence Type              | Requirement for Emergency Changes                                  |
|----------------------------|--------------------------------------------------------------------|
| Test Reports               | Targeted testing of the fix is required; full regression may be deferred to within 48 hours. |
| Security Scan Results      | May be deferred to within 48 hours if the change is a security hotfix itself. |
| Accessibility Approval     | Deferred to within 5 business days.                                |
| Performance Benchmarks     | Smoke-level performance validation required; full benchmarking deferred to within 48 hours. |
| Rollback Plan              | **Required -- no deferral.** A rollback plan must exist before an emergency deployment proceeds. |

### 11.4 Retroactive CAB Review

All Emergency Changes must be submitted for retroactive CAB review at the next scheduled CAB meeting. The retroactive review must include:

- Justification for the emergency classification.
- Description of the change and the incident or threat it addressed.
- Evidence of approvals obtained.
- Post-deployment monitoring results.
- Status of any deferred evidence requirements and timeline for completion.

If the CAB determines that a change was inappropriately classified as an Emergency Change, the violation will be documented and escalated per Section 13.

## 12. Release Workflow

### 12.1 Standard Release Workflow

The following workflow applies to all Normal Changes:

1. **Change Request Submission:** The change requestor submits a CR in ServiceNow with all required evidence, rollback plan, and deployment plan.
2. **Release Manager Review:** The Release Manager verifies evidence completeness and compliance with this policy. Incomplete CRs are returned to the requestor.
3. **CAB Review and Approval:** The CR is presented at the CAB meeting. The CAB reviews the evidence, assesses risk, and approves, rejects, or defers the change.
4. **Deployment Scheduling:** Approved changes are scheduled within an available deployment window. The Release Manager coordinates scheduling to avoid deployment conflicts.
5. **Pre-Deployment Verification:** On the day of deployment, the deployment lead confirms that the environment is ready, the rollback plan is in place, and monitoring dashboards are active.
6. **Deployment Execution:** The deployment is executed per the approved deployment plan during the approved window.
7. **Post-Deployment Verification:** The deployment lead executes smoke tests and verifies that all success criteria are met. Monitoring is reviewed for the observation period (minimum 1 hour for critical systems, 30 minutes for non-critical systems).
8. **Closure:** The CR is updated with deployment results and closed. Any post-deployment issues are documented.

### 12.2 Release Calendar

The Release Manager maintains a centralized Release Calendar in ServiceNow that provides visibility into:

- Scheduled deployment windows and assigned changes.
- Change freeze periods.
- Extended maintenance windows.
- Conflicting deployments or resource constraints.

All technology teams must consult the Release Calendar when planning deployments.

## 13. Compliance and Enforcement

### 13.1 Policy Compliance

Compliance with this policy is mandatory for all personnel within scope. Adherence is monitored through:

- ServiceNow workflow enforcement (changes without CAB approval cannot progress to the deployment stage).
- Weekly compliance reports generated by the Release Management team, highlighting unauthorized changes, evidence gaps, and SLA violations.
- Quarterly audit by Internal Audit of a sample of production changes for compliance with this policy.

### 13.2 Non-Compliance

The following actions constitute non-compliance:

- Deploying a change to production without CAB approval (except for approved Standard Changes and authorized Emergency Changes).
- Deploying a change outside the approved deployment window without authorization.
- Deploying a change during a change freeze period without the required approvals.
- Submitting incomplete or falsified release evidence.
- Failing to execute a rollback when rollback decision criteria have been met.

Non-compliance may result in:

- Mandatory remedial training.
- Revocation of production deployment access.
- Formal performance action, up to and including termination, for willful or repeated violations.
- Reporting to Internal Audit and the Technology Risk Committee.

### 13.3 Exception Process

Exceptions to this policy must be requested through the ServiceNow Policy Exception workflow. Exceptions require approval from the VP of Engineering and the CIO. All exceptions are time-limited, documented with compensating controls, and reviewed quarterly.

## 14. Related Documents

| Document                                      | Policy ID    |
|-----------------------------------------------|-------------|
| Incident Management Policy                    | MFG-INC-001 |
| Software Development Lifecycle Policy          | MFG-ENG-003 |
| Information Security Policy                    | MFG-SEC-001 |
| AI Governance Policy                           | MFG-AIG-001 |
| Vendor Risk Management Policy                  | MFG-VRM-001 |
| Business Continuity Plan                       | MFG-BCP-001 |
| Change Management Standard Operating Procedure | MFG-REL-SOP-001 |

## 15. Version History

| Version | Date              | Author                          | Description                                                                                      |
|---------|-------------------|---------------------------------|--------------------------------------------------------------------------------------------------|
| 1.0     | January 20, 2021  | Marcus Thompson                 | Initial policy creation.                                                                         |
| 1.1     | June 15, 2021     | Marcus Thompson                 | Added Standard Change catalog concept; clarified CAB composition.                                |
| 2.0     | March 1, 2022     | Marcus Thompson, Lisa Park      | Major revision: introduced deployment windows (Tuesday-Thursday), added release evidence requirements, formalized rollback plan standards. |
| 2.1     | August 12, 2022   | Lisa Park                       | Updated security scan requirements to include SCA and container scanning.                         |
| 2.2     | December 5, 2022  | Marcus Thompson                 | Added accessibility approval requirement for customer-facing changes.                             |
| 3.0     | May 20, 2023      | Marcus Thompson, Raj Patel      | Major revision: introduced change freeze periods (last 2 weeks of each quarter), enhanced emergency change procedure, added retroactive CAB review requirement. |
| 3.1     | October 8, 2023   | Marcus Thompson                 | Tightened rollback testing requirement to 30-minute completion window; added performance benchmark requirements. |
| 3.2     | April 15, 2024    | Marcus Thompson, Lisa Park      | Updated regression testing requirements; added minimum 85% automation threshold for critical systems. |
| 3.3     | September 30, 2024| Marcus Thompson                 | Clarified extended deployment window procedures; added weekend deployment approval requirements.   |
| 4.0     | January 10, 2026  | Marcus Thompson                 | Annual review and major revision: consolidated deployment window to 6AM-10AM ET, updated CAB meeting cadence, enhanced evidence requirements for third-party dependency changes, clarified change freeze exception process. |

---

*This document is the property of Meridian Financial Group and is classified as Internal Use Only. Unauthorized distribution outside the organization is prohibited. For questions regarding this policy, contact the Release Management team at release-management@meridianfg.com.*
