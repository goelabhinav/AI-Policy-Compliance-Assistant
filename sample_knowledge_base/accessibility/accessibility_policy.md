# Digital Accessibility Policy

| **Field**            | **Value**                                                   |
|----------------------|-------------------------------------------------------------|
| **Policy ID**        | MFG-ACC-001                                                 |
| **Version**          | 3.1                                                         |
| **Effective Date**   | March 1, 2025                                               |
| **Next Review Date** | March 1, 2026                                               |
| **Policy Owner**     | Maria Santos, VP of Digital Experience                      |
| **Department**       | Digital Experience & Accessibility Center of Excellence     |
| **Classification**   | Internal - General                                          |
| **Approved By**      | Digital Governance Board                                    |
| **Approval Date**    | February 20, 2025                                           |

---

## Table of Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Definitions](#3-definitions)
4. [Accessibility Standards and Compliance Targets](#4-accessibility-standards-and-compliance-targets)
5. [Design Requirements](#5-design-requirements)
6. [Development Requirements](#6-development-requirements)
7. [Testing Requirements](#7-testing-requirements)
8. [Content Accessibility](#8-content-accessibility)
9. [Procurement and Third-Party Components](#9-procurement-and-third-party-components)
10. [Accessibility Center of Excellence (ACE)](#10-accessibility-center-of-excellence-ace)
11. [Release Gate Requirements](#11-release-gate-requirements)
12. [Training and Awareness](#12-training-and-awareness)
13. [Compliance, Monitoring, and Enforcement](#13-compliance-monitoring-and-enforcement)
14. [Exceptions](#14-exceptions)
15. [Related Documents](#15-related-documents)
16. [Version History](#16-version-history)

---

## 1. Purpose

Meridian Financial Group is committed to ensuring that all digital products, services, and content are accessible to all individuals, including persons with disabilities. This Digital Accessibility Policy establishes the mandatory standards, processes, and responsibilities necessary to deliver inclusive digital experiences across all of Meridian's customer-facing and internal platforms.

Accessible design is both a legal obligation and a core business value. As a financial services provider, Meridian must ensure equitable access to banking, investment, and financial planning tools for all customers, regardless of ability. This policy ensures that accessibility is embedded into every phase of the product development lifecycle, from design through deployment and ongoing maintenance.

## 2. Scope

This policy applies to:

- All customer-facing digital products, including web applications, mobile applications (iOS and Android), customer portals, online banking platforms, and digital marketing properties.
- All internal-facing digital tools, including employee portals, HR systems, internal knowledge bases, and collaboration platforms.
- All digital content, including documents (PDF, Word, Excel), multimedia (video, audio), email communications, and electronic forms.
- All new development, redesigns, and significant updates to existing digital properties.
- Third-party components, widgets, plugins, and embedded content integrated into Meridian digital properties.
- All teams involved in design, development, content creation, quality assurance, and product management across Meridian Financial Group and its subsidiaries.

## 3. Definitions

| Term | Definition |
|------|-----------|
| **WCAG** | Web Content Accessibility Guidelines, published by the World Wide Web Consortium (W3C). |
| **WCAG 2.2 AA** | Level AA conformance of WCAG version 2.2, the minimum compliance target for this policy. |
| **ACE** | Accessibility Center of Excellence, Meridian's centralized accessibility governance team. |
| **Assistive Technology** | Software or hardware used by persons with disabilities, including screen readers, magnifiers, voice recognition, and switch devices. |
| **ARIA** | Accessible Rich Internet Applications, a set of attributes for enhancing HTML semantics for assistive technology. |
| **VPAT** | Voluntary Product Accessibility Template, a document describing a product's conformance with accessibility standards. |
| **a11y** | Numeronym for "accessibility" (a + 11 middle characters + y). |

## 4. Accessibility Standards and Compliance Targets

### 4.1 Primary Standard

All Meridian Financial Group digital properties must conform to **Web Content Accessibility Guidelines (WCAG) 2.2 Level AA** as published by the W3C. This is the minimum compliance target and applies to all four WCAG principles:

1. **Perceivable**: Information and user interface components must be presentable to users in ways they can perceive.
2. **Operable**: User interface components and navigation must be operable by all users.
3. **Understandable**: Information and the operation of the user interface must be understandable.
4. **Robust**: Content must be robust enough to be interpreted reliably by a wide variety of user agents, including assistive technologies.

### 4.2 Additional Standards

- **Mobile applications** must additionally conform to the W3C Mobile Accessibility Guidelines and platform-specific accessibility APIs (Apple Accessibility API for iOS, Android Accessibility Framework for Android).
- **Documents and non-web content** must conform to PDF/UA (ISO 14289-1) for PDFs and equivalent standards for other document formats.
- **Multimedia** must conform to WCAG 2.2 AA requirements for time-based media, including Section 508 requirements where applicable.

### 4.3 Target Conformance Levels

| Digital Property Type | Minimum Standard | Target Date for Full Conformance |
|----------------------|------------------|----------------------------------|
| Customer-facing web applications | WCAG 2.2 AA | Achieved / Ongoing |
| Customer-facing mobile applications | WCAG 2.2 AA + Platform Guidelines | June 30, 2025 |
| Internal web applications | WCAG 2.2 AA | December 31, 2025 |
| Marketing websites | WCAG 2.2 AA | Achieved / Ongoing |
| PDF documents (external) | PDF/UA | Achieved / Ongoing |
| PDF documents (internal) | PDF/UA | March 31, 2026 |

### 4.4 Aspirational Target

Meridian Financial Group aspires to meet WCAG 2.2 Level AAA conformance for critical customer journeys (account opening, fund transfers, bill payment, and customer support) by December 31, 2026.

## 5. Design Requirements

### 5.1 Color Contrast

- **Normal text** (below 18pt or below 14pt bold): Minimum contrast ratio of **4.5:1** between text color and background color, as measured against WCAG 2.2 Success Criterion 1.4.3.
- **Large text** (18pt and above, or 14pt bold and above): Minimum contrast ratio of **3:1**.
- **UI components and graphical objects**: Minimum contrast ratio of **3:1** against adjacent colors for interactive elements (buttons, form inputs, icons conveying information), as required by WCAG 2.2 Success Criterion 1.4.11.
- **Focus indicators**: Visible focus indicators must have a minimum contrast ratio of **3:1** against the surrounding background and must not rely solely on color change to indicate focus.
- Contrast ratios must be verified using tools approved by the ACE (e.g., Colour Contrast Analyser, axe DevTools) during the design phase before handoff to development.

### 5.2 Color Independence

- Color must never be used as the sole means of conveying information, indicating an action, prompting a response, or distinguishing a visual element. Supplementary indicators (text labels, patterns, icons, underlines) must accompany color-based information.
- Error states must be communicated using text messages, icons, and ARIA attributes in addition to color changes. A red border alone is insufficient to indicate a form validation error.

### 5.3 Typography and Readability

- Base font size must be a minimum of 16px (1rem) for body text on web platforms.
- Text must be resizable up to 200% without loss of content or functionality.
- Line height (leading) must be at least 1.5 times the font size for body text. Paragraph spacing must be at least 2 times the font size.
- Text must not be presented as images, except for logotypes.

### 5.4 Responsive and Adaptive Design

- All interfaces must be usable at viewport widths from 320px to 2560px without horizontal scrolling for vertical content.
- Touch targets on mobile interfaces must be a minimum of 44x44 CSS pixels, in conformance with WCAG 2.2 Success Criterion 2.5.8 (Target Size).
- Content must reflow correctly at all supported viewport sizes. No information or functionality may be lost when the viewport is resized.

## 6. Development Requirements

### 6.1 Semantic HTML

- All web interfaces must use semantic HTML elements appropriately (e.g., `<nav>`, `<main>`, `<header>`, `<footer>`, `<section>`, `<article>`, `<button>`, `<table>`) to convey document structure and element purpose.
- Headings must follow a logical hierarchical order (h1 through h6) without skipping levels.
- Lists must use appropriate list elements (`<ul>`, `<ol>`, `<dl>`). Data tables must use `<th>`, `<thead>`, `<tbody>`, and appropriate `scope` attributes.

### 6.2 Keyboard Navigation

- **All interactive elements must be fully operable using a keyboard alone.** This includes navigation, form inputs, buttons, links, modals, dropdowns, date pickers, carousels, tabs, and custom widgets.
- Tab order must follow a logical reading order (typically left-to-right, top-to-bottom for LTR languages). The use of positive `tabindex` values is prohibited; only `tabindex="0"` (to add to natural tab order) and `tabindex="-1"` (for programmatic focus management) are permitted.
- **Focus must be visible at all times.** Custom focus styles must meet the contrast requirements defined in Section 5.1 and must be visible across all themes (light and dark mode).
- Keyboard traps are prohibited. Users must be able to navigate away from any component using standard keyboard interactions (Tab, Shift+Tab, Escape).
- Skip navigation links must be provided as the first focusable element on every page to allow keyboard users to bypass repetitive navigation blocks.
- Custom keyboard shortcuts, if implemented, must be documented and must not conflict with assistive technology shortcuts. Users must be able to remap or disable custom shortcuts.

### 6.3 ARIA Implementation

- ARIA attributes must be used to supplement semantic HTML, not as a replacement for it. The first rule of ARIA applies: if a native HTML element provides the required semantics and behavior, use the native element rather than adding ARIA.
- All custom interactive components must implement the appropriate ARIA design pattern as documented in the W3C ARIA Authoring Practices Guide.
- Dynamic content updates must be communicated to assistive technology using ARIA live regions (`aria-live`, `aria-atomic`, `aria-relevant`) as appropriate.
- All form inputs must have programmatically associated labels using `<label>`, `aria-label`, or `aria-labelledby`. Placeholder text is not an acceptable substitute for a label.

### 6.4 Screen Reader Compatibility

- **Screen reader compatibility testing is mandatory for all customer-facing interfaces before release.** Interfaces must be tested with the following screen reader and browser combinations at minimum:
  - NVDA with Mozilla Firefox (Windows)
  - JAWS with Google Chrome (Windows)
  - VoiceOver with Safari (macOS)
  - VoiceOver with Safari (iOS)
  - TalkBack with Chrome (Android)
- All images must have appropriate alternative text. Decorative images must use `alt=""` or be applied via CSS. Complex images (charts, graphs, infographics) must have detailed text descriptions or accessible data tables as alternatives.
- All interactive state changes (expanded/collapsed, selected/unselected, checked/unchecked, enabled/disabled) must be programmatically communicated to assistive technology.

### 6.5 Multimedia Accessibility

- All pre-recorded video content must have synchronized captions (closed captions). Captions must be accurate, synchronized, and include speaker identification and relevant non-speech audio information.
- All pre-recorded audio-only content must have a text transcript.
- Audio descriptions must be provided for pre-recorded video content where the visual information is not conveyed through the audio track alone.
- Auto-playing media is prohibited unless it has no audio or provides a mechanism to pause or stop within the first 3 seconds.

## 7. Testing Requirements

### 7.1 Automated Accessibility Testing

- Automated accessibility testing must be integrated into the CI/CD pipeline for all web and mobile application builds. The approved automated testing tools are:
  - **axe-core** (Deque Systems) integrated into unit and integration test suites.
  - **Lighthouse Accessibility Audit** as a CI/CD gate with a minimum score of 95.
  - **Pa11y** for automated page-level scanning in staging environments.
- Automated scans must be executed on every pull request. Pull requests that introduce new accessibility violations of WCAG 2.2 AA criteria must be blocked from merging until the violations are resolved.
- Automated testing results must be logged and trended in the accessibility dashboard maintained by the ACE.

### 7.2 Manual Accessibility Testing

- Manual accessibility testing is mandatory for all user-facing features before release to production. Automated testing alone is insufficient, as automated tools detect only an estimated 30-50% of accessibility issues.
- Manual testing must include, at minimum:
  1. **Keyboard-only navigation testing**: Complete all primary user workflows using only a keyboard (no mouse, no touch).
  2. **Screen reader testing**: Navigate and complete primary user workflows using each screen reader combination specified in Section 6.4.
  3. **Zoom and magnification testing**: Verify content remains usable at 200% browser zoom and with operating system magnification enabled.
  4. **Color and contrast verification**: Verify all color contrast requirements from Section 5.1 using manual measurement tools.
  5. **Cognitive accessibility review**: Evaluate clarity of language, consistency of navigation, error prevention, and error recovery.
- Manual testing must be performed by team members who have completed the Meridian Accessibility Testing Certification program (see Section 12).

### 7.3 Assistive Technology Compatibility Testing

- In addition to screen reader testing, the following assistive technologies must be validated for customer-facing applications:
  - **Voice control software**: Dragon NaturallySpeaking (Windows), Voice Control (macOS/iOS).
  - **Screen magnification**: ZoomText (Windows), built-in magnification (macOS, iOS, Android).
  - **Switch access**: iOS Switch Control, Android Switch Access.
- Testing with assistive technology must cover the top 10 critical user journeys as defined by the product team and documented in the Accessibility Test Plan.

### 7.4 User Testing with People with Disabilities

- For major releases and redesigns, usability testing with people with disabilities is strongly recommended and is mandatory for Tier 1 applications (online banking, mobile banking, investment platform).
- User testing sessions must include participants with a range of disabilities, including visual, auditory, motor, and cognitive disabilities.
- Findings from user testing sessions must be documented and triaged using the severity classification in Section 13.

## 8. Content Accessibility

### 8.1 Document Accessibility

- All externally published documents (PDFs, Word documents, presentations) must be created using accessibility best practices, including proper heading structure, alternative text for images, tagged content, and a logical reading order.
- PDF documents must conform to PDF/UA (ISO 14289-1). The Meridian Document Accessibility Checklist must be completed before any document is published externally.
- Forms published as PDFs must include properly tagged form fields with labels. Where feasible, web-based forms should be preferred over PDF forms.

### 8.2 Plain Language

- All customer-facing content must be written at or below an 8th-grade reading level (Flesch-Kincaid Grade Level 8.0 or below) to support cognitive accessibility and comprehension by non-native English speakers.
- Legal and regulatory disclosures that cannot meet this readability standard must be accompanied by a plain-language summary.

### 8.3 Email Accessibility

- HTML email templates must meet WCAG 2.2 AA color contrast requirements, include alt text for all images, use semantic structure, and be tested with at least one screen reader.
- All emails must be readable in plain text mode for users who disable HTML rendering.

## 9. Procurement and Third-Party Components

### 9.1 Vendor Accessibility Requirements

- All procurement of digital products, platforms, or components must include accessibility requirements as evaluation criteria. Vendors must provide a current Voluntary Product Accessibility Template (VPAT) or equivalent accessibility conformance report.
- Contracts for third-party digital products and services must include clauses requiring WCAG 2.2 AA conformance, accessibility remediation SLAs, and the right to conduct independent accessibility audits.

### 9.2 Third-Party Component Evaluation

- Third-party UI component libraries, widgets, and plugins must be evaluated for accessibility conformance before integration. The ACE must review and approve any third-party component that is customer-facing.
- If a third-party component has known accessibility deficiencies, the integrating team must document the deficiencies, implement workarounds where possible, and engage the vendor for remediation.

## 10. Accessibility Center of Excellence (ACE)

### 10.1 Mission and Authority

The Accessibility Center of Excellence (ACE) is Meridian Financial Group's centralized team responsible for accessibility governance, standards, tooling, training, and compliance monitoring. The ACE has the authority to:

- Define and maintain accessibility standards and guidelines.
- Approve or reject releases based on accessibility compliance (see Section 11).
- Conduct accessibility audits and assessments across all digital properties.
- Mandate remediation of accessibility defects within defined SLAs.
- Approve exceptions to this policy (see Section 14).

### 10.2 ACE Services

The ACE provides the following services to product and engineering teams:

- **Design reviews**: Accessibility review of UX/UI designs in Figma during the design phase.
- **Code reviews**: Accessibility-focused code review for complex components and patterns.
- **Testing support**: Assistive technology testing and validation support.
- **Training**: Accessibility training programs for designers, developers, QA engineers, content authors, and product managers.
- **Remediation guidance**: Detailed guidance for resolving accessibility defects.
- **Tooling and standards**: Maintenance of approved accessibility testing tools, code libraries, and design patterns.

## 11. Release Gate Requirements

### 11.1 Accessibility Release Gate

**Accessibility approval from the Accessibility Center of Excellence (ACE) is required before any production release of customer-facing digital properties.** This is a mandatory release gate that cannot be bypassed without a formal exception approved by the VP of Digital Experience.

### 11.2 Release Criteria

To pass the accessibility release gate, the following criteria must be met:

1. **Automated testing**: All automated accessibility scans (axe-core, Lighthouse, Pa11y) must pass with zero critical and zero serious violations against WCAG 2.2 AA criteria.
2. **Manual testing**: Manual accessibility testing must be completed for all new or modified features, with results documented in the Accessibility Test Report.
3. **Screen reader testing**: Screen reader testing must be completed using the browser/screen reader combinations defined in Section 6.4, with no critical issues outstanding.
4. **Keyboard testing**: All interactive elements must be keyboard accessible, with logical tab order and visible focus indicators.
5. **Known issues**: Any known accessibility issues must be documented with severity classifications and remediation timelines approved by the ACE.
6. **ACE sign-off**: A member of the ACE must formally approve the release in the release management system.

### 11.3 Severity Classification for Accessibility Defects

| Severity | Description | Remediation SLA |
|----------|-------------|-----------------|
| **Critical** | Prevents a user with a disability from completing a primary task (e.g., cannot log in, cannot complete a transaction using a screen reader) | Must be fixed before release; no exceptions |
| **High** | Significant barrier that severely degrades the experience for users with disabilities (e.g., missing form labels, keyboard trap) | Must be fixed before release, or approved exception with 30-day remediation plan |
| **Medium** | Moderate barrier that causes difficulty but does not prevent task completion (e.g., poor color contrast on secondary text, missing skip navigation) | 60-day remediation from release date |
| **Low** | Minor issue or best practice recommendation that has limited impact (e.g., verbose alt text, inconsistent heading levels in non-critical section) | 90-day remediation from release date |

## 12. Training and Awareness

### 12.1 Mandatory Training

- All designers, developers, QA engineers, product managers, and content authors must complete the Meridian Accessibility Fundamentals course within 60 days of hire or role assignment.
- Role-specific accessibility training must be completed within 90 days of hire:
  - **Designers**: Accessible Design Patterns and Inclusive Design Thinking (8 hours).
  - **Developers**: Accessible Web Development with WCAG 2.2 (12 hours).
  - **QA Engineers**: Accessibility Testing and Assistive Technology Training (12 hours).
  - **Product Managers**: Accessibility Requirements and Prioritization (4 hours).
  - **Content Authors**: Accessible Content Creation (4 hours).

### 12.2 Accessibility Testing Certification

- QA engineers and designated team accessibility champions must complete the Meridian Accessibility Testing Certification program, which includes hands-on proficiency with screen readers, keyboard testing, and manual WCAG evaluation.
- Certification must be renewed annually through a refresher assessment.

### 12.3 Ongoing Awareness

- The ACE will host monthly accessibility office hours open to all teams.
- An annual Accessibility Awareness Week will be held featuring guest speakers, workshops, and user experience demonstrations with assistive technology.

## 13. Compliance, Monitoring, and Enforcement

### 13.1 Compliance Monitoring

- The ACE conducts quarterly accessibility audits of Tier 1 applications and annual audits of Tier 2 and Tier 3 applications.
- Accessibility metrics (automated scan scores, defect counts by severity, remediation rates) are reported monthly to the Digital Governance Board.
- An annual third-party accessibility audit is conducted by an independent accessibility consultancy for all Tier 1 customer-facing applications.

### 13.2 Enforcement

- Teams that fail to meet accessibility release gate requirements will not receive production release approval until deficiencies are remediated.
- Repeated failure to address accessibility defects within SLA timelines will be escalated to the VP of Digital Experience and the relevant business unit leader.
- Accessibility compliance performance is a factor in engineering team performance evaluations and objectives and key results (OKRs).

### 13.3 Legal and Regulatory Context

This policy supports Meridian Financial Group's compliance with applicable accessibility laws and regulations, including but not limited to: the Americans with Disabilities Act (ADA), Section 508 of the Rehabilitation Act, the European Accessibility Act (EAA), and the Accessibility for Ontarians with Disabilities Act (AODA) for Canadian operations.

## 14. Exceptions

Exceptions to this policy must be submitted through the ACE Exception Request process and require the following:

- A documented business justification explaining why the requirement cannot be met.
- An impact assessment describing which users will be affected and how.
- A remediation plan with a committed timeline not exceeding 90 days.
- Approval from the ACE Lead and the VP of Digital Experience.
- Exceptions for Critical-severity accessibility defects will not be granted under any circumstances for customer-facing applications.

## 15. Related Documents

| Document ID | Document Title |
|-------------|---------------|
| MFG-ACC-002 | Accessibility Testing Procedures and Checklists |
| MFG-ACC-003 | Accessible Design System Guidelines |
| MFG-ACC-004 | Document Accessibility Checklist |
| MFG-ACC-005 | Third-Party Accessibility Evaluation Criteria |
| MFG-ENG-001 | Secure Software Development Lifecycle Policy |
| MFG-ACC-006 | Accessibility Training Curriculum |

## 16. Version History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | April 15, 2021 | Maria Santos | Initial policy creation establishing WCAG 2.1 AA as baseline standard |
| 1.1 | October 1, 2021 | James Okafor | Added procurement accessibility requirements, expanded testing requirements |
| 2.0 | March 1, 2022 | Maria Santos | Major revision: established Accessibility Center of Excellence, added mandatory release gate, defined severity SLAs |
| 2.1 | September 15, 2022 | Priya Sharma | Added mobile accessibility requirements, expanded assistive technology testing matrix |
| 2.2 | February 1, 2023 | James Okafor | Updated automated testing tools (added Pa11y), added email accessibility section |
| 3.0 | July 1, 2024 | Maria Santos | Major revision: updated standard to WCAG 2.2 AA, added touch target size requirements, added user testing requirements, expanded ACE authority |
| 3.1 | March 1, 2025 | Maria Santos, Priya Sharma | Added aspirational AAA target for critical journeys, expanded training requirements with certification program, added plain language requirements, updated conformance timelines |

---

*This document is the property of Meridian Financial Group and is classified as Internal - General. For questions about this policy or to engage the Accessibility Center of Excellence, contact ace@meridianfg.com or visit the ACE portal on the Meridian intranet.*
