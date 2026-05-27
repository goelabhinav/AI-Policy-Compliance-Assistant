# Secure Software Development Lifecycle (SSDLC) Policy

| **Field**            | **Value**                                                     |
|----------------------|---------------------------------------------------------------|
| **Policy ID**        | MFG-ENG-001                                                   |
| **Version**          | 3.2                                                           |
| **Effective Date**   | April 1, 2025                                                 |
| **Next Review Date** | April 1, 2026                                                 |
| **Policy Owner**     | Raj Patel, VP of Engineering                                  |
| **Department**       | Engineering & Technology                                      |
| **Classification**   | Internal - Restricted                                         |
| **Approved By**      | Technology Governance Committee                               |
| **Approval Date**    | March 18, 2025                                                |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Secure Development Principles](#4-secure-development-principles)
5. [Security Requirements and Threat Modeling](#5-security-requirements-and-threat-modeling)
6. [Secure Coding Standards](#6-secure-coding-standards)
7. [Code Review Requirements](#7-code-review-requirements)
8. [Static Application Security Testing (SAST)](#8-static-application-security-testing-sast)
9. [Dynamic Application Security Testing (DAST)](#9-dynamic-application-security-testing-dast)
10. [Software Composition Analysis and Dependency Management](#10-software-composition-analysis-and-dependency-management)
11. [Testing Requirements](#11-testing-requirements)
12. [CI/CD Pipeline Security](#12-cicd-pipeline-security)
13. [Release Approval Workflow](#13-release-approval-workflow)
14. [Environment Security](#14-environment-security)
15. [Security Training for Engineers](#15-security-training-for-engineers)
16. [Compliance and Enforcement](#16-compliance-and-enforcement)
17. [Exceptions](#17-exceptions)
18. [Related Documents](#18-related-documents)
19. [Version History](#19-version-history)

---

## 1. Purpose

This policy establishes the mandatory security practices, controls, and quality gates that must be integrated into every phase of the software development lifecycle at Meridian Financial Group. As a financial services organization, Meridian develops and operates software that processes sensitive financial data, personally identifiable information, and facilitates critical financial transactions. The integrity, confidentiality, and availability of this software are paramount.

The Secure Software Development Lifecycle (SSDLC) Policy ensures that security is not an afterthought but a foundational element embedded from requirements gathering through design, implementation, testing, deployment, and ongoing maintenance. This policy defines the minimum requirements for secure development, mandatory security testing, code quality gates, and the release approval process.

## 2. Scope

This policy applies to:

- All software developed, maintained, or operated by Meridian Financial Group, including web applications, mobile applications, APIs, microservices, batch processing systems, data pipelines, and infrastructure-as-code.
- All development teams across Meridian Financial Group, including in-house engineering teams, dedicated offshore development centers, and contracted development firms.
- All environments, including development, staging, quality assurance, user acceptance testing (UAT), pre-production, and production.
- All code repositories hosted on Meridian's approved platforms (GitHub Enterprise, GitLab).
- All programming languages and frameworks used within Meridian, including but not limited to Java, Python, JavaScript/TypeScript, Go, C#, and Kotlin.
- Open-source and third-party components integrated into Meridian software.
- Infrastructure-as-code (Terraform, CloudFormation, Ansible, Helm charts) and CI/CD pipeline configurations.

## 3. Definitions

| Term | Definition |
|------|-----------|
| **SAST** | Static Application Security Testing; analysis of source code or compiled code to find security vulnerabilities without executing the application. |
| **DAST** | Dynamic Application Security Testing; testing of a running application to find security vulnerabilities by simulating external attacks. |
| **SCA** | Software Composition Analysis; identification and analysis of open-source and third-party components for known vulnerabilities and license compliance. |
| **CVE** | Common Vulnerabilities and Exposures; a standardized identifier for known security vulnerabilities. |
| **CVSS** | Common Vulnerability Scoring System; a framework for rating the severity of security vulnerabilities. |
| **CAB** | Change Advisory Board; the governance body that reviews and approves changes to production systems. |
| **OWASP** | Open Web Application Security Project; a nonprofit foundation that provides freely available security resources. |
| **PR** | Pull Request; a request to merge code changes into a shared branch, subject to review and approval. |

## 4. Secure Development Principles

All software development at Meridian Financial Group must adhere to the following principles:

### 4.1 Security by Design

Security requirements must be identified, documented, and incorporated from the earliest stages of software design. Threat modeling must be conducted for all new applications and significant feature additions (see Section 5).

### 4.2 Defense in Depth

Applications must implement multiple layers of security controls so that the failure of any single control does not compromise the overall security posture. Input validation, authentication, authorization, encryption, logging, and error handling must each be independently robust.

### 4.3 Principle of Least Privilege

Applications must be designed and deployed with the minimum permissions necessary. Service accounts, database connections, API clients, and runtime processes must operate with the least privilege required for their function.

### 4.4 Fail Secure

Applications must be designed to fail in a secure state. When an error or unexpected condition occurs, the application must deny access by default rather than grant it. Error messages must not expose sensitive information such as stack traces, database queries, or internal system details to end users.

### 4.5 Secure Defaults

All configuration defaults must be the most secure option. Security features must be enabled by default and require deliberate action to disable (with documented justification and approval).

## 5. Security Requirements and Threat Modeling

### 5.1 Security Requirements

- Every project and significant feature must include documented security requirements derived from the application's risk profile, data classification, and regulatory obligations.
- Security requirements must be captured as acceptance criteria in user stories or as dedicated security stories in the product backlog.
- The Application Security (AppSec) team must be engaged during the requirements phase for all Tier 1 (critical) and Tier 2 (high-risk) applications as defined in the Application Tiering Standard.

### 5.2 Threat Modeling

- Threat modeling must be conducted for all new applications, significant architectural changes, and new integrations with external systems.
- The recommended methodology is STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege), though equivalent methodologies (PASTA, Attack Trees) may be used with AppSec approval.
- Threat models must be documented, reviewed by the AppSec team, and stored in the project's security documentation repository.
- Threat models must be updated when the application architecture changes materially, and reviewed at least annually for actively maintained applications.

### 5.3 Security Architecture Review

- Applications that process Tier 1 (Restricted) or Tier 2 (Confidential) data must undergo a formal Security Architecture Review with the AppSec team before development begins.
- The review must evaluate: authentication and authorization design, data flow and trust boundaries, encryption implementation, logging and monitoring strategy, and integration security.

## 6. Secure Coding Standards

### 6.1 OWASP Compliance

- All web applications and APIs must be developed in accordance with the OWASP Application Security Verification Standard (ASVS) Level 2 at minimum. Tier 1 applications must target ASVS Level 3.
- Development teams must be familiar with and actively mitigate the OWASP Top 10 Web Application Security Risks and the OWASP API Security Top 10.

### 6.2 Input Validation

- All external inputs (user input, API parameters, file uploads, query parameters, headers, cookies) must be validated on the server side using allowlists (permitted values) rather than blocklists (prohibited values).
- Input validation must enforce type, length, range, and format constraints. Inputs that fail validation must be rejected, not sanitized and accepted.

### 6.3 Output Encoding

- All output rendered in web interfaces must be context-aware encoded to prevent Cross-Site Scripting (XSS). The encoding method must match the output context (HTML body, HTML attribute, JavaScript, CSS, URL).
- Parameterized queries or prepared statements must be used for all database interactions. String concatenation for SQL query construction is prohibited.

### 6.4 Authentication and Session Management

- Applications must use Meridian's centralized identity platform (Okta) for authentication. Custom authentication implementations are prohibited without explicit AppSec approval.
- Session tokens must be generated using cryptographically secure random number generators with a minimum of 128 bits of entropy.
- Session tokens must be transmitted only over encrypted channels (HTTPS), flagged as `Secure`, `HttpOnly`, and `SameSite=Strict` (or `Lax` with documented justification).
- Session timeout must not exceed 30 minutes of inactivity for applications processing financial data.

### 6.5 Error Handling and Logging

- Applications must implement centralized error handling. Unhandled exceptions must never be exposed to end users.
- Error responses must provide user-friendly messages without disclosing internal system details. Detailed error information must be logged server-side only.
- Security-relevant events must be logged using the Meridian structured logging standard, including: authentication events (success and failure), authorization failures, input validation failures, privilege escalations, and data access events for Tier 1 data.
- Logs must never contain passwords, tokens, session identifiers, credit card numbers, Social Security Numbers, or other Tier 1 data.

### 6.6 Secrets in Code

- **Hardcoded secrets are strictly prohibited.** No credentials, API keys, tokens, encryption keys, connection strings, or certificates may be embedded in source code, configuration files tracked in version control, or container images.
- All secrets must be retrieved at runtime from the enterprise secrets management platform (HashiCorp Vault) or the approved cloud-native secrets service.
- Environment-specific configuration must be injected via environment variables or secrets management tooling, never committed to the repository.
- Automated secret scanning is enforced in the CI/CD pipeline (see Section 12).

## 7. Code Review Requirements

### 7.1 Mandatory Code Review

- **All code changes must undergo peer review via pull request before merging into any shared branch (development, staging, or production).** Direct commits to protected branches are prohibited.
- **Production-bound code changes require a minimum of two (2) approving reviewers.** At least one reviewer must be a senior engineer (Staff Engineer or above) or the designated team technical lead.
- Changes to non-production branches (feature branches merging to develop) require a minimum of one (1) approving reviewer.

### 7.2 Review Criteria

Code reviewers must evaluate the following during every review:

1. **Correctness**: Does the code implement the intended functionality correctly?
2. **Security**: Does the code follow secure coding standards (Section 6)? Are there potential vulnerabilities (injection, broken access control, data exposure)?
3. **Quality**: Is the code readable, maintainable, and consistent with Meridian coding conventions?
4. **Testing**: Are the changes adequately covered by unit and integration tests (see Section 11)?
5. **Secrets**: Does the code contain any hardcoded secrets, credentials, or sensitive configuration?
6. **Logging**: Are security-relevant events properly logged without exposing sensitive data?
7. **Dependencies**: Are new dependencies justified, from reputable sources, and free of known critical vulnerabilities?

### 7.3 Security-Sensitive Code Reviews

- Changes to authentication, authorization, encryption, session management, payment processing, or data access control logic must include an AppSec team member as one of the required reviewers.
- Infrastructure-as-code changes that modify network security groups, IAM policies, encryption configuration, or public-facing resources must include a Cloud Security team member as a reviewer.

### 7.4 Review Timeliness

- Code reviews should be completed within 1 business day to avoid blocking delivery pipelines. Reviewers who cannot review within this timeframe must communicate the delay and delegate if necessary.
- Stale reviews (open for more than 3 business days without reviewer activity) will be flagged by automated tooling and escalated to the Engineering Manager.

## 8. Static Application Security Testing (SAST)

### 8.1 SAST Requirements

- **SAST scanning is mandatory for all codebases.** Scans must be executed automatically on every pull request and on every merge to a protected branch.
- The approved SAST tools are:
  - **Checkmarx** for Java, C#, and Python codebases.
  - **Semgrep** for JavaScript/TypeScript, Go, and general-purpose rule-based scanning.
  - **Fortify on Demand** for legacy codebases where Checkmarx coverage is unavailable.

### 8.2 Finding Severity and Remediation

- SAST findings are classified using the tool's native severity ratings mapped to Meridian's vulnerability classification:

| Severity | Description | Remediation Requirement |
|----------|-------------|------------------------|
| **Critical** | Exploitable vulnerability with high impact (e.g., SQL injection, remote code execution) | **Must be remediated before merge.** Pull request will be automatically blocked. |
| **High** | Significant vulnerability with moderate-to-high impact (e.g., broken access control, insecure deserialization) | **Must be remediated before merge.** Pull request will be automatically blocked. |
| **Medium** | Moderate vulnerability or security weakness (e.g., missing security headers, weak cryptographic algorithm) | Must be remediated within 30 calendar days of detection. May merge with a tracked remediation ticket. |
| **Low** | Minor security concern or informational finding | Must be reviewed and addressed or accepted-with-justification within 90 calendar days. |

- **No code with Critical or High SAST findings may be merged to any protected branch or deployed to any environment.** This is an automated enforcement gate in the CI/CD pipeline.

### 8.3 False Positive Management

- If a SAST finding is determined to be a false positive, the developer must document the justification and submit it for AppSec review. The AppSec team will confirm the false positive designation and suppress the finding in the scanning tool.
- Suppressed findings are audited quarterly by the AppSec team to ensure continued validity.

## 9. Dynamic Application Security Testing (DAST)

### 9.1 DAST Requirements

- **DAST scanning is mandatory for all web applications and API services that are accessible from external networks or process customer data.** Internal-only tools and batch processing applications are exempt unless they process Tier 1 data.
- DAST scans must be executed in the staging or pre-production environment as part of the release process. DAST must not be run directly against production environments without explicit approval from the AppSec team and the Change Advisory Board.
- The approved DAST tool is **OWASP ZAP** (automated scanning) supplemented by **Burp Suite Professional** for manual penetration testing by the AppSec team.

### 9.2 DAST Scan Frequency

| Application Tier | Automated DAST Scan | Manual Penetration Test |
|-----------------|--------------------|-----------------------|
| Tier 1 (Critical) | Every release + weekly scheduled scan | Annual (or upon major architecture change) |
| Tier 2 (High Risk) | Every release | Annual |
| Tier 3 (Standard) | Monthly scheduled scan | Biennial |

### 9.3 DAST Finding Remediation

- DAST findings follow the same severity classification and remediation requirements as SAST findings (Section 8.2).
- Critical and High findings identified during DAST scanning must be remediated before the release proceeds.
- The AppSec team provides remediation guidance for all DAST findings and is available for consultation during the fix process.

## 10. Software Composition Analysis and Dependency Management

### 10.1 SCA Requirements

- **Software Composition Analysis (SCA) scanning is mandatory for all codebases.** SCA must be executed on every pull request and every merge to a protected branch.
- The approved SCA tools are:
  - **Snyk** for vulnerability scanning and license compliance.
  - **Dependabot** (GitHub native) for automated dependency update pull requests.
- SCA must scan all direct and transitive dependencies in all package manifests (pom.xml, package.json, requirements.txt, go.mod, build.gradle, Gemfile, etc.).

### 10.2 Vulnerability Remediation

- **No known Critical CVEs (CVSS 9.0-10.0) are permitted in production codebases.** Pull requests introducing or maintaining dependencies with known Critical CVEs must be blocked from merging.
- High-severity CVEs (CVSS 7.0-8.9) must be remediated within 14 calendar days of detection.
- Medium-severity CVEs (CVSS 4.0-6.9) must be remediated within 30 calendar days.
- Low-severity CVEs (CVSS 0.1-3.9) must be remediated within 90 calendar days.
- If a vulnerable dependency cannot be updated (e.g., no patched version available, breaking changes), a risk acceptance must be documented with compensating controls and approved by the AppSec team lead. Risk acceptances are valid for a maximum of 90 days and must be re-evaluated upon expiration.

### 10.3 Dependency Governance

- All new direct dependencies must be justified in the pull request description, including the reason for the dependency, an evaluation of alternatives, and confirmation that the dependency is actively maintained.
- Dependencies must be sourced from approved registries only (Meridian Artifactory proxy for Maven Central, npm, PyPI, etc.). Direct downloads from GitHub releases or unverified sources are prohibited.
- Dependency pinning (exact versions) is required for all production dependencies. Version ranges are only permitted for development dependencies.
- A quarterly dependency health review must be conducted for each application, evaluating: outdated dependencies, abandoned or unmaintained packages, license compatibility, and known vulnerability status.

### 10.4 License Compliance

- All open-source dependencies must have licenses compatible with Meridian's software distribution model. Copyleft licenses (GPL, AGPL) require Legal review and approval before use in any product that is distributed or made available to customers.
- The following license categories are pre-approved for use: MIT, Apache 2.0, BSD (2-clause and 3-clause), ISC, and MPL 2.0.

## 11. Testing Requirements

### 11.1 Unit Testing

- **All production codebases must maintain a minimum of 80% code coverage as measured by line coverage.** Code coverage is enforced as a CI/CD pipeline gate.
- Unit tests must cover:
  - All business logic functions and methods.
  - All input validation logic.
  - All error handling paths and edge cases.
  - All security-relevant logic (authentication checks, authorization decisions, data sanitization).
- Code coverage must not decrease with any pull request. If new code introduces a coverage decrease, the pull request will be flagged and the team must either add tests or provide justification.
- Test quality matters: tests must include meaningful assertions, not merely exercise code for coverage. The AppSec team may audit test quality during periodic code assessments.

### 11.2 Integration Testing

- **Integration tests are required for all applications.** Integration tests must validate interactions between components, services, databases, and external integrations.
- All API endpoints must have integration tests covering:
  - Successful request/response flows for all supported HTTP methods.
  - Authentication and authorization enforcement (verifying that unauthenticated and unauthorized requests are properly rejected).
  - Input validation (verifying that invalid inputs are rejected with appropriate error responses).
  - Error handling (verifying graceful degradation when downstream dependencies fail).
- Integration tests must be executed in the CI/CD pipeline and must pass before code can be merged to a protected branch.

### 11.3 Security Testing

- Security-focused test cases must be included in the test suite for all applications that handle authentication, authorization, or sensitive data:
  - **Authentication bypass tests**: Verify that all protected endpoints reject unauthenticated requests.
  - **Authorization boundary tests**: Verify that users cannot access resources or perform actions outside their authorized scope (horizontal and vertical privilege escalation tests).
  - **Injection tests**: Verify that common injection payloads (SQL, XSS, command injection) are properly handled.
  - **Session management tests**: Verify session timeout, secure cookie attributes, and session fixation protections.

### 11.4 Performance Testing

- Performance and load testing must be conducted for all Tier 1 and Tier 2 applications before major releases. Tests must validate that the application meets defined performance SLAs under expected and peak load conditions.
- Performance test results must be documented and reviewed as part of the release approval process.

## 12. CI/CD Pipeline Security

### 12.1 Pipeline Security Gates

All CI/CD pipelines at Meridian Financial Group must include the following mandatory security gates. **All security gates must pass before code can be merged to a protected branch or deployed to any environment.**

| Gate | Tool | Enforcement |
|------|------|-------------|
| Secret scanning | **GitLeaks** + **TruffleHog** | Block merge if secrets detected |
| SAST | **Checkmarx / Semgrep** | Block merge if Critical or High findings |
| SCA (vulnerability) | **Snyk** | Block merge if Critical CVEs present |
| SCA (license) | **Snyk** | Block merge if non-compliant license detected |
| Unit test coverage | **JaCoCo / Istanbul / Coverage.py** | Block merge if coverage < 80% |
| Integration tests | **Framework-specific** | Block merge if any test failure |
| Container image scanning | **Trivy** | Block merge/deploy if Critical or High CVEs in image |
| IaC scanning | **Checkov / tfsec** | Block merge if High or Critical misconfigurations |

### 12.2 Pipeline Integrity

- CI/CD pipeline definitions (Jenkinsfiles, GitHub Actions workflows, GitLab CI configurations) are treated as production code and must follow the same code review requirements (Section 7).
- Pipeline execution must occur on Meridian-managed build infrastructure. Self-hosted runners must be hardened according to the Meridian Server Hardening Standard.
- Pipeline secrets (deployment credentials, API keys, signing keys) must be stored in the CI/CD platform's native secrets management (GitHub Actions Secrets, Jenkins Credentials) and must not be logged or echoed in build output.
- Build artifacts must be signed and the signatures must be verified before deployment.

### 12.3 Container Security

- Container base images must be sourced from the Meridian-approved image registry. Only images that have been scanned and approved by the Platform Engineering team may be used as base images.
- Container images must be scanned by Trivy on every build. Images with Critical or High CVEs must not be deployed.
- Containers must run as a non-root user. Privileged containers are prohibited without explicit Cloud Security approval.
- Container images must be rebuilt and redeployed within 14 days of a base image update that addresses a Critical or High vulnerability.

## 13. Release Approval Workflow

### 13.1 Release Approval Chain

All production deployments must follow the mandatory release approval workflow. Approvals must be obtained sequentially, and each approver must verify that the criteria for their approval stage are met before approving.

| Stage | Approver | Approval Criteria |
|-------|----------|-------------------|
| **1. Development Lead** | Engineering Manager or Staff Engineer for the application | All code reviews completed and approved. All unit and integration tests pass. Code coverage meets or exceeds 80%. All SAST and SCA findings at Critical and High severity are resolved. |
| **2. QA Lead** | QA Manager or Senior QA Engineer for the application | All functional test cases executed and passed. All regression test cases executed and passed. All accessibility tests passed (for customer-facing applications). Performance test results meet SLA thresholds. No open P1 or P2 defects. |
| **3. Security Approval** | Application Security Lead or designated AppSec Engineer | SAST scan results reviewed - no Critical or High findings. DAST scan completed (for web applications) - no Critical or High findings. SCA scan results reviewed - no Critical CVEs. Secret scan passed. Container image scan passed (for containerized applications). Security architecture requirements met. |
| **4. Change Advisory Board (CAB)** | CAB Chair (Director of IT Operations) + designated CAB members | Release documentation complete (release notes, rollback plan, communication plan). All prior approval stages completed. Change risk assessment completed. Deployment window confirmed. Monitoring and alerting configured. |

### 13.2 Emergency Release Process

- For critical production incidents requiring immediate patching (P1 severity), an expedited release process may be invoked by the VP of Engineering or the CISO.
- Emergency releases must still complete SAST and secret scanning, and must have at minimum one code review approval from a senior engineer.
- All security gates bypassed during an emergency release must be retroactively completed within 48 hours, and any findings must be remediated within 5 business days.
- Emergency releases must be documented in the CAB system within 24 hours with full justification.

### 13.3 Release Documentation

Each production release must include:

- Release notes describing all changes, including new features, bug fixes, and security patches.
- A rollback plan with documented steps and verification criteria.
- Updated runbooks if operational procedures have changed.
- Updated architecture diagrams if system architecture has changed.
- Evidence of all approval stage completions.

### 13.4 Post-Release Verification

- After every production deployment, the deployment team must execute a smoke test suite verifying core functionality within 30 minutes of deployment completion.
- Enhanced monitoring must be in place for a minimum of 24 hours following any production release.
- If post-deployment issues are detected that affect customer-facing functionality, data integrity, or security, the release must be rolled back immediately and the incident response process must be initiated.

## 14. Environment Security

### 14.1 Environment Segregation

- Development, staging, QA, UAT, pre-production, and production environments must be logically and, where feasible, physically segregated. Network access between environments must follow the principle of least privilege.
- Production data must never be used in non-production environments unless it has been anonymized or pseudonymized in accordance with the Data Masking Standard and approved by the Data Protection Officer.

### 14.2 Access to Production

- Direct access to production environments (servers, databases, infrastructure) is restricted to personnel with an explicit, documented operational need.
- All production access must be logged and auditable. Just-in-time access through the PAM platform is required for all production administrative actions.
- Developers do not have direct access to production environments by default. Read-only access for debugging may be granted through the PAM platform for a maximum of 4 hours per session with Engineering Manager approval.

### 14.3 Environment Configuration

- All environment configurations must be managed through infrastructure-as-code (IaC) and version controlled.
- Manual configuration changes to any environment are prohibited. All changes must be applied through the CI/CD pipeline.
- Configuration drift detection must be enabled for all production environments, with alerts routed to the Platform Engineering team.

## 15. Security Training for Engineers

### 15.1 Mandatory Training

- All software engineers must complete the Meridian Secure Coding Fundamentals course within 60 days of hire and must pass the associated assessment with a score of 80% or higher.
- Annual refresher training on secure coding practices and emerging threats is mandatory for all engineers. Training must be completed by December 31 of each calendar year.
- Language-specific secure coding training (Java Security, Node.js Security, Python Security) must be completed within 90 days of a developer beginning work in a new language.

### 15.2 Specialized Training

- Engineers working on Tier 1 applications must complete the Advanced Application Security training (16 hours), covering advanced topics such as threat modeling, cryptographic implementation, and secure API design.
- Engineers working on infrastructure-as-code and cloud configurations must complete Cloud Security training specific to the cloud provider (AWS, Azure, GCP) within 90 days.
- New engineering managers must complete the Security Champions Leadership course, which covers security governance, risk management, and fostering a security-aware engineering culture.

### 15.3 Security Champions Program

- Each engineering team must designate at least one Security Champion: a team member who serves as the security liaison, promotes secure development practices, participates in AppSec community meetings, and helps triage security findings.
- Security Champions receive additional training and have a direct communication channel with the AppSec team.

## 16. Compliance and Enforcement

### 16.1 Compliance Monitoring

- The AppSec team conducts continuous monitoring of CI/CD pipeline compliance through automated dashboards that track: SAST/DAST/SCA scan completion rates, finding remediation rates, code review compliance, test coverage metrics, and pipeline security gate pass/fail rates.
- Quarterly compliance reports are presented to the Technology Governance Committee.
- An annual secure development process audit is conducted by the Internal Audit team.

### 16.2 Enforcement

- **Automated enforcement**: CI/CD pipeline security gates automatically block non-compliant code from merging or deploying. These gates cannot be bypassed without an approved exception (Section 17).
- **Process enforcement**: Release approvals are tracked in the release management system and are auditable. Releases that do not follow the prescribed approval workflow are considered unauthorized changes and are subject to investigation.
- **Individual accountability**: Repeated violations of secure coding standards or bypass of security controls will result in:
  - **First violation**: Counseling session with the Engineering Manager and AppSec team, mandatory re-completion of Secure Coding Fundamentals training.
  - **Repeated violations**: Formal performance improvement plan, escalation to VP of Engineering.
  - **Willful violations**: Disciplinary action up to and including termination. Willful introduction of vulnerabilities or backdoors is grounds for immediate termination and potential legal action.

### 16.3 Metrics and KPIs

The following metrics are tracked and reported monthly:

| Metric | Target |
|--------|--------|
| SAST scan compliance (% of PRs scanned) | 100% |
| Mean time to remediate Critical findings | < 5 business days |
| Mean time to remediate High findings | < 10 business days |
| Code coverage across all repositories | >= 80% |
| Dependency vulnerability backlog (Critical) | 0 |
| Security gate bypass rate | < 1% |
| Security training completion rate | 100% |

## 17. Exceptions

Exceptions to any requirement in this policy must be requested through the Security Exception process:

1. The requestor submits a Security Exception Request form documenting: the specific policy requirement for which an exception is sought, the business justification, the risk impact, proposed compensating controls, and the requested duration.
2. The AppSec team reviews the request and provides a risk assessment.
3. Exceptions are approved or denied by the VP of Engineering and the CISO jointly.
4. Approved exceptions are valid for a maximum of 90 days and must be re-evaluated upon expiration.
5. All approved exceptions are logged in the Security Exception Register and audited quarterly.

**Critical and High SAST/DAST/SCA findings cannot be excepted for customer-facing production systems without CISO approval and a documented incident-level remediation plan with a maximum 30-day timeline.**

## 18. Related Documents

| Document ID | Document Title |
|-------------|---------------|
| MFG-ENG-002 | Secure Coding Guidelines (Language-Specific) |
| MFG-ENG-003 | Application Tiering Standard |
| MFG-ENG-004 | Data Masking Standard for Non-Production Environments |
| MFG-ENG-005 | CI/CD Pipeline Configuration Standard |
| MFG-SEC-001 | Information Security Policy |
| MFG-SEC-003 | Vulnerability Management Policy |
| MFG-ENG-006 | Release Management Procedures |
| MFG-ENG-007 | Incident Response Runbook for Engineering |
| MFG-ACC-001 | Digital Accessibility Policy |

## 19. Version History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | June 1, 2021 | Raj Patel | Initial policy creation establishing SAST, code review, and release approval requirements |
| 1.1 | November 15, 2021 | Raj Patel, Linda Chow | Added SCA requirements, defined dependency governance process |
| 2.0 | April 1, 2022 | Raj Patel | Major revision: added DAST requirements for web applications, established CI/CD security gates, defined Security Champions program |
| 2.1 | October 1, 2022 | Michael Torres | Added container security requirements, IaC scanning, environment segregation standards |
| 2.2 | March 15, 2023 | Raj Patel | Updated SAST tooling (migrated from Fortify to Checkmarx for primary scanning), added Semgrep for JavaScript/TypeScript |
| 3.0 | September 1, 2023 | Raj Patel, Linda Chow | Major revision: increased code review requirement to 2 approvers for production, added unit test coverage minimum of 80%, enhanced release approval workflow with 4-stage gate, added security training requirements |
| 3.1 | June 15, 2024 | Michael Torres | Added emergency release process, updated SCA remediation SLAs, added license compliance section, updated container base image requirements |
| 3.2 | April 1, 2025 | Raj Patel | Annual review: added post-release verification requirements, updated DAST scan frequency for Tier 1 applications, enhanced metrics and KPIs section, aligned with updated Information Security Policy (MFG-SEC-001 v4.2) |

---

*This document is the property of Meridian Financial Group and is classified as Internal - Restricted. This policy defines mandatory engineering security standards. Unauthorized distribution outside the organization is prohibited. For questions about this policy, contact the Application Security team at appsec@meridianfg.com or the Engineering Office at engineering-governance@meridianfg.com.*
