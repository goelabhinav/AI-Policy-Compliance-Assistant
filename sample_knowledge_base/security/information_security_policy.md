# Information Security Policy

| **Field**            | **Value**                                              |
|----------------------|--------------------------------------------------------|
| **Policy ID**        | MFG-SEC-001                                            |
| **Version**          | 4.2                                                    |
| **Effective Date**   | January 15, 2025                                       |
| **Next Review Date** | January 15, 2026                                       |
| **Policy Owner**     | David Chen, Chief Information Security Officer (CISO)  |
| **Department**       | Information Security & Risk Management                 |
| **Classification**   | Internal - Restricted                                  |
| **Approved By**      | Executive Risk Committee                               |
| **Approval Date**    | January 8, 2025                                        |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Authentication and Password Standards](#4-authentication-and-password-standards)
5. [Multi-Factor Authentication (MFA)](#5-multi-factor-authentication-mfa)
6. [Encryption Standards](#6-encryption-standards)
7. [Access Control](#7-access-control)
8. [Secrets and Credential Management](#8-secrets-and-credential-management)
9. [Endpoint and Device Management](#9-endpoint-and-device-management)
10. [Prohibited Activities](#10-prohibited-activities)
11. [Network Security](#11-network-security)
12. [Incident Response](#12-incident-response)
13. [Compliance and Enforcement](#13-compliance-and-enforcement)
14. [Exceptions](#14-exceptions)
15. [Related Documents](#15-related-documents)
16. [Version History](#16-version-history)

---

## 1. Purpose

The purpose of this Information Security Policy is to establish the security requirements, standards, and controls necessary to protect Meridian Financial Group's information assets, technology infrastructure, customer data, and business operations from unauthorized access, disclosure, alteration, destruction, or disruption. This policy defines the minimum security baselines that all employees, contractors, and third-party personnel must adhere to when accessing Meridian Financial Group systems and data.

## 2. Scope

This policy applies to:

- All employees, contractors, consultants, temporary workers, and other personnel affiliated with Meridian Financial Group, including all subsidiaries and joint ventures where Meridian holds a controlling interest.
- All information systems, applications, databases, networks, cloud environments, and endpoints owned, leased, or operated by Meridian Financial Group.
- All data processed, stored, or transmitted by Meridian Financial Group, regardless of format or storage medium.
- All physical and virtual environments, including on-premises data centers, public cloud (AWS, Azure, GCP), private cloud, and hybrid deployments.
- Third-party service providers who access, process, or store Meridian Financial Group data, as governed by contractual obligations.

## 3. Definitions

| Term | Definition |
|------|-----------|
| **PII** | Personally Identifiable Information; any data that can identify a natural person. |
| **MFA** | Multi-Factor Authentication; authentication requiring two or more independent verification factors. |
| **PAM** | Privileged Access Management; tools and processes for managing elevated access rights. |
| **SIEM** | Security Information and Event Management; centralized log collection and analysis platform. |
| **Vault** | Enterprise secrets management platform (HashiCorp Vault) used for storing and rotating credentials. |
| **Endpoint** | Any device (laptop, desktop, mobile, server) that connects to the Meridian network or accesses Meridian data. |

## 4. Authentication and Password Standards

### 4.1 Password Requirements

All passwords used to access Meridian Financial Group systems must meet the following minimum complexity requirements:

- **Minimum length**: 12 characters. Service accounts and privileged accounts must use a minimum of 16 characters.
- **Complexity**: Passwords must contain at least three of the following four character categories: uppercase letters (A-Z), lowercase letters (a-z), numeric digits (0-9), and special characters (!@#$%^&*()_+-=[]{}|;':",.<>?/).
- **Password history**: The system must prevent reuse of the previous 24 passwords.
- **Maximum age**: Passwords must be rotated every 90 calendar days. Users will receive automated reminders at 14 days, 7 days, and 1 day before expiration.
- **Minimum age**: Passwords must be at least 1 day old before they can be changed, to prevent rapid cycling through password history.
- **Account lockout**: Accounts must lock after 5 consecutive failed authentication attempts. Locked accounts require Service Desk intervention or a 30-minute automatic unlock, whichever occurs first.
- **Prohibited passwords**: Passwords must not contain the user's username, display name, first name, or last name. Passwords are checked against a dictionary of the 100,000 most commonly breached passwords maintained by the Security Operations team.

### 4.2 Service Account Passwords

- Service account passwords must be a minimum of 24 characters and generated using a cryptographically secure random generator.
- Service account passwords must be stored exclusively in the enterprise Vault (see Section 8) and must never be stored in plaintext, configuration files, or source code.
- Service account passwords must be rotated every 60 calendar days, or immediately upon personnel change for any individual with knowledge of the credential.

### 4.3 Passphrase Option

Users may opt to use passphrases of 20 or more characters in lieu of complex passwords. Passphrases are exempt from the three-of-four character category requirement but must still comply with all other password standards including rotation, history, and prohibited password checks.

## 5. Multi-Factor Authentication (MFA)

### 5.1 General MFA Requirements

Multi-Factor Authentication is mandatory for all Meridian Financial Group systems, applications, and services without exception. MFA must be enforced at the identity provider (IdP) level and must be required for every authentication event. Acceptable second factors include:

- **Preferred**: Hardware security keys (FIDO2/WebAuthn compliant), such as YubiKey 5 series or equivalent.
- **Acceptable**: Mobile authenticator applications (Microsoft Authenticator, Okta Verify) using time-based one-time passwords (TOTP) or push notifications.
- **Not Acceptable**: SMS-based one-time passwords are explicitly prohibited as a second factor due to known SIM-swapping and interception vulnerabilities.

### 5.2 MFA Enrollment

- All personnel must enroll in MFA within 24 hours of account provisioning. Accounts that are not MFA-enrolled after 24 hours will be automatically disabled.
- Each user must register a minimum of two (2) independent MFA methods to ensure continuity of access in the event one factor is unavailable.
- MFA bypass codes may only be issued by the Security Operations Center (SOC) and are valid for a single use within a 4-hour window.

### 5.3 Privileged Access MFA

- Privileged accounts (administrator, root, database admin, infrastructure admin) must use phishing-resistant MFA (FIDO2 hardware keys only) and must re-authenticate every 4 hours or upon session timeout, whichever occurs first.
- Just-in-time (JIT) privileged access must be requested through the PAM platform and is limited to a maximum of 8 hours per session.

## 6. Encryption Standards

### 6.1 Encryption at Rest

- All data classified as Confidential, Restricted, or Internal must be encrypted at rest using AES-256 (Advanced Encryption Standard with a 256-bit key length) or an equivalent algorithm approved by the Meridian Cryptography Standards Board.
- Full-disk encryption must be enabled on all endpoints (laptops, desktops, mobile devices) using BitLocker (Windows), FileVault (macOS), or an equivalent enterprise-managed solution.
- Database encryption must use Transparent Data Encryption (TDE) with AES-256 keys. Database column-level encryption must be applied to fields containing PII, financial account numbers, or authentication credentials.
- Cloud storage (S3 buckets, Azure Blob, GCS) must use server-side encryption with customer-managed keys (CMK) stored in a dedicated key management service (AWS KMS, Azure Key Vault, GCP Cloud KMS).
- Encryption keys must be rotated annually or immediately upon suspected compromise. Key rotation must be automated where technically feasible.

### 6.2 Encryption in Transit

- All data transmitted over any network (internal or external) must be encrypted using TLS 1.2 or higher. TLS 1.0 and TLS 1.1 are prohibited and must be disabled on all systems.
- TLS 1.3 is preferred for all new deployments and must be adopted as the minimum standard by December 31, 2025.
- Cipher suites must use forward secrecy (ECDHE or DHE key exchange). The following cipher suites are prohibited: RC4, DES, 3DES, MD5-based MACs, and export-grade ciphers.
- Internal service-to-service communication must use mutual TLS (mTLS) with certificates issued by the Meridian internal Certificate Authority.
- API endpoints must enforce HTTPS exclusively. HTTP-to-HTTPS redirection must be implemented, and HTTP Strict Transport Security (HSTS) headers must be set with a minimum max-age of 31536000 seconds (1 year).

### 6.3 Encryption Key Management

- Encryption keys must be generated using NIST-approved cryptographically secure random number generators.
- Key custodianship must follow a dual-control, split-knowledge model. No single individual may possess or have access to a complete encryption key for Restricted-classification data.
- Key escrow procedures must be documented and tested annually. Escrowed keys must be stored in physically separate, access-controlled locations.

## 7. Access Control

### 7.1 Principle of Least Privilege

- All access to Meridian Financial Group systems and data must be granted on the principle of least privilege. Users and service accounts must be granted only the minimum permissions necessary to perform their assigned duties.
- Default access for newly provisioned accounts must be limited to email, intranet, and general collaboration tools. Access to business applications, databases, and production systems must be explicitly requested through the access management workflow and approved by the resource owner.

### 7.2 Role-Based Access Control (RBAC)

- Access must be governed through role-based access control. Roles must be defined in collaboration between business unit managers and the Identity & Access Management (IAM) team.
- Each role must have a documented access profile specifying the systems, applications, and data classifications accessible to that role.
- Users must not accumulate access rights when transferring between departments. Upon role change, all prior access must be reviewed and revoked if no longer required within 5 business days of the transfer effective date.

### 7.3 Access Reviews

- **Quarterly reviews**: All user access to production systems, financial applications, and systems containing Confidential or Restricted data must be reviewed quarterly by the designated resource owner. The resource owner must certify that each user's access remains appropriate and necessary.
- **Semi-annual reviews**: All access to non-production systems and Internal-classification data must be reviewed semi-annually.
- **Privileged access reviews**: All privileged and administrative access must be reviewed monthly by the IAM team and the CISO.
- Access reviews must be completed within 15 business days of initiation. Users whose access is not certified within the review period will have their access automatically suspended.

### 7.4 Access Termination

- Upon termination of employment or contract, all logical access must be revoked within 4 hours for involuntary terminations and within 24 hours for voluntary terminations.
- Physical access badges and hardware tokens must be collected on the employee's last day.
- The IAM team must maintain an automated feed from the HR system of record to ensure timely de-provisioning.

## 8. Secrets and Credential Management

### 8.1 Secrets Management Platform

- All application secrets, API keys, database credentials, certificates, and tokens must be stored and managed in the enterprise-approved secrets management platform (HashiCorp Vault Enterprise).
- Direct access to Vault must be authenticated via service identity and approved through the application onboarding process.

### 8.2 Prohibited Practices

- **Hardcoded secrets are strictly prohibited.** Under no circumstances may credentials, API keys, tokens, connection strings containing passwords, or encryption keys be embedded in source code, configuration files committed to version control, container images, CI/CD pipeline definitions, or infrastructure-as-code templates.
- Secrets must never be transmitted via email, instant messaging, shared documents, or any unencrypted channel.
- Secrets must never be logged, written to standard output, or included in error messages or stack traces.
- Shared or group credentials are prohibited. Every service and integration must use a unique credential traceable to a specific application and owner.

### 8.3 Secret Rotation

- Application secrets must be rotated every 90 days at minimum. Automated rotation through Vault's dynamic secrets capability is required for all database credentials and cloud provider access keys.
- If a secret is suspected to have been exposed, it must be rotated immediately and the incident must be reported to the SOC within 1 hour.

### 8.4 Scanning and Detection

- All source code repositories must have automated secret scanning enabled (via the approved scanning tool integrated into the CI/CD pipeline). Pull requests containing detected secrets must be automatically blocked from merging.
- The Security Operations team conducts weekly scans of all repositories, artifact registries, and configuration management databases for exposed secrets.

## 9. Endpoint and Device Management

### 9.1 Endpoint Protection Requirements

- All endpoints (laptops, desktops, virtual desktops, servers) connecting to the Meridian network or accessing Meridian data must have the following security agents installed and operational:
  - **Endpoint Detection and Response (EDR)**: CrowdStrike Falcon or equivalent approved EDR agent.
  - **Anti-malware**: Real-time scanning with signatures updated at least every 4 hours.
  - **Host-based firewall**: Enabled with a default-deny inbound rule set.
  - **Disk encryption**: Full-disk encryption enabled and verified (see Section 6.1).
- Endpoints that do not meet these requirements must be blocked from network access via Network Access Control (NAC) policies.

### 9.2 Patch Management

- Critical and high-severity security patches must be applied within 14 calendar days of vendor release for workstations and within 30 calendar days for servers, unless an approved exception is in place.
- Zero-day patches (actively exploited vulnerabilities) must be applied within 72 hours or mitigating compensating controls must be implemented and documented.

### 9.3 Mobile Device Management

- Corporate and personal mobile devices accessing Meridian email or applications must be enrolled in the enterprise Mobile Device Management (MDM) platform.
- MDM policies must enforce: device passcode, remote wipe capability, application allowlisting, and prohibition of jailbroken or rooted devices.

### 9.4 Removable Media

- The use of removable storage media (USB drives, external hard drives, SD cards) is prohibited on all Meridian-managed endpoints unless a documented exception is approved by the CISO. Approved exceptions must use hardware-encrypted media with FIPS 140-2 Level 2 certification or higher.

## 10. Prohibited Activities

The following activities are explicitly prohibited for all personnel with access to Meridian Financial Group systems and data:

### 10.1 Account and Credential Violations

1. **Shared accounts**: Using or creating shared, generic, or group user accounts is prohibited. Each individual must use a uniquely assigned account tied to their identity.
2. **Credential sharing**: Sharing passwords, MFA tokens, security keys, or any authentication credential with another person, regardless of their role or authority, is prohibited.
3. **Credential storage in browsers**: Storing Meridian credentials in browser-based password managers not approved by the Information Security team is prohibited. The approved enterprise password manager (CyberArk Workforce Password Management) must be used.

### 10.2 Unauthorized Software and Tools

4. **Unauthorized applications**: Installing, downloading, or using software, tools, browser extensions, or cloud services not approved through the Meridian Software Approval Process is prohibited. This includes but is not limited to: personal cloud storage services (Dropbox, Google Drive personal, iCloud), unauthorized messaging platforms, personal VPN clients, and remote access tools not sanctioned by IT.
5. **Shadow IT**: Creating or subscribing to cloud services, SaaS platforms, or infrastructure using corporate or personal funds without approval from the IT Governance Board is prohibited.
6. **Unauthorized AI tools**: Using unapproved generative AI platforms, large language models, or AI coding assistants with Meridian data is prohibited. Only AI tools that have undergone the Meridian AI Governance review and are listed on the Approved AI Tools registry may be used.

### 10.3 Data Handling Violations

7. **Unauthorized data transfer**: Transferring Meridian data to personal devices, personal email accounts, personal cloud storage, or any system not owned or authorized by Meridian Financial Group is prohibited.
8. **Disabling security controls**: Disabling, circumventing, or tampering with any security control, including but not limited to EDR agents, firewalls, DLP agents, or encryption mechanisms, is prohibited.
9. **Unauthorized network access**: Connecting unauthorized devices, wireless access points, or network equipment to the Meridian network is prohibited.

## 11. Network Security

### 11.1 Network Segmentation

- Production, development, staging, and corporate networks must be logically segmented using VLANs, firewalls, and access control lists.
- Payment Card Industry (PCI) cardholder data environments (CDE) must be isolated in a dedicated network segment with documented data flow diagrams reviewed annually.

### 11.2 Remote Access

- Remote access to the Meridian network must be conducted exclusively through the approved enterprise VPN (Palo Alto GlobalProtect) or zero-trust network access (ZTNA) solution.
- Split-tunneling is prohibited on all VPN connections to endpoints accessing Restricted or Confidential data.

## 12. Incident Response

### 12.1 Reporting Obligations

- All personnel must report suspected or confirmed security incidents to the Security Operations Center within 1 hour of discovery via the SOC hotline (ext. 7-SECURE), the incident reporting portal, or email to soc@meridianfg.com.
- Failure to report a known or suspected security incident is a policy violation subject to disciplinary action.

### 12.2 Incident Classification

Incidents are classified using the following severity levels:

| Severity | Description | Response Time |
|----------|-------------|---------------|
| **P1 - Critical** | Active data breach, ransomware, or compromise of Restricted data | Immediate (15 minutes) |
| **P2 - High** | Unauthorized access to production systems, malware on multiple endpoints | 1 hour |
| **P3 - Medium** | Phishing with credential compromise, single endpoint malware | 4 hours |
| **P4 - Low** | Policy violation, reconnaissance activity, failed attack attempts | 24 hours |

## 13. Compliance and Enforcement

### 13.1 Compliance Monitoring

- The Information Security team conducts continuous monitoring of policy compliance through automated tooling, periodic audits, and risk assessments.
- All systems must forward security-relevant logs to the centralized SIEM platform for real-time monitoring and alerting.

### 13.2 Violations and Disciplinary Action

Violations of this policy may result in disciplinary action up to and including termination of employment, termination of contractor engagement, civil litigation, and referral to law enforcement authorities where applicable. The severity of disciplinary action will be proportional to the nature and impact of the violation:

- **First minor violation**: Written warning and mandatory security awareness retraining.
- **Repeated minor violations or first major violation**: Formal disciplinary action, suspension of system access, and management review.
- **Critical violations** (e.g., intentional data exfiltration, willful sabotage): Immediate suspension of all access, termination proceedings, and referral to Legal and Compliance.

### 13.3 Regulatory Compliance

This policy is designed to support compliance with applicable regulations and frameworks including but not limited to: SOX (Sarbanes-Oxley Act), GLBA (Gramm-Leach-Bliley Act), PCI DSS v4.0, NIST Cybersecurity Framework 2.0, SOC 2 Type II, and applicable state data breach notification laws.

## 14. Exceptions

Exceptions to this policy must be requested through the Information Security Exception Request process. All exceptions require:

- A documented business justification.
- A risk assessment identifying the risks introduced by the exception.
- Compensating controls to mitigate identified risks.
- Approval from the CISO and the applicable business unit Vice President.
- A defined expiration date not exceeding 12 months. Exceptions must be re-evaluated and re-approved upon expiration.

## 15. Related Documents

| Document ID | Document Title |
|-------------|---------------|
| MFG-SEC-002 | Incident Response Plan |
| MFG-SEC-003 | Vulnerability Management Policy |
| MFG-SEC-004 | Data Classification Standard |
| MFG-ENG-001 | Secure Software Development Lifecycle Policy |
| MFG-PRI-001 | GDPR and Data Privacy Policy |
| MFG-SEC-005 | Third-Party Risk Management Policy |
| MFG-SEC-006 | Business Continuity and Disaster Recovery Policy |

## 16. Version History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | March 10, 2020 | David Chen | Initial policy creation |
| 2.0 | June 1, 2021 | David Chen | Major revision: added MFA requirements, updated encryption standards to mandate AES-256, added secrets management section |
| 2.1 | September 15, 2021 | Karen Wells | Added removable media restrictions, updated incident severity table |
| 3.0 | February 1, 2023 | David Chen | Major revision: prohibited SMS-based MFA, added FIDO2 requirement for privileged accounts, expanded prohibited activities section, aligned with NIST CSF 2.0 |
| 3.1 | August 20, 2023 | David Chen | Added unauthorized AI tools prohibition, updated patch management timelines |
| 4.0 | March 1, 2024 | David Chen, Sarah Nguyen | Major revision: added zero-trust network access, updated TLS requirements to mandate 1.3 migration, added passphrase option, enhanced access review cadence |
| 4.1 | September 10, 2024 | Karen Wells | Updated approved EDR platform to CrowdStrike Falcon, revised exception process timelines |
| 4.2 | January 15, 2025 | David Chen | Annual review: updated PCI DSS reference to v4.0, clarified mTLS requirement for internal services, added cloud encryption key management requirements |

---

*This document is the property of Meridian Financial Group and is classified as Internal - Restricted. Unauthorized distribution outside the organization is prohibited. For questions about this policy, contact the Information Security team at infosec@meridianfg.com.*
