# Appendix I: Security Control Frameworks

This appendix collects the control frameworks, standards, and report types referenced in this playbook for system hardening, audit, and compliance. [I.7](#i7-choosing-and-crosswalking) says which one fits which job. How to audit against them is in [Assessment & Audit](../assessment-audit/overview.md).

## I.1 CIS Critical Security Controls v8.1 (Center for Internet Security)

- Prioritized set of 18 Controls containing 153 Safeguards, developed and maintained by the Center for Internet Security. Version 8.1 (2024) is the current release; versions 7.1 and earlier had 20 Controls.

- Organized into three Implementation Groups. IG1 is the "essential cyber hygiene" set every organization should apply; IG2 adds to IG1, and IG3 includes every Safeguard.

- CIS publishes mappings to NIST CSF, ISO 27001, HIPAA Security Rule, FISMA, and PCI-DSS for compliance crosswalks

**Primary Use Cases**

- Baseline assessment of organizational security posture

- Roadmap for staged maturity improvements (IG1 → IG2 → IG3)

- Foundation for service level agreement (SLA) and vendor security requirements

- Evidence framework for audits and regulatory reviews

**Controls Frequently Referenced in This Playbook**

- Control 1 & 2: Inventory and Control of Enterprise and Software Assets

- Control 5 & 6: Account and Access Control Management (MFA, RBAC, least privilege)

- Control 8: Audit Log Management

- Control 11: Data Recovery

- Control 14: Security Awareness and Skills Training

- Control 17: Incident Response Management

### Controls 5 and 6: Account and Access Control Management

Control 5 covers the accounts themselves: which exist, who owns them, and when they go away. Control 6 covers the access those accounts get: how it is granted, revoked, authenticated, and reviewed. Together they are the usual criteria for an access control compliance assessment. The "Test" column lists the evidence an auditor asks for ([Audit Engagement Runbook](../assessment-audit/audit-engagement.md#phase-2-collect-evidence)).

| # | Safeguard | IG | Requirement | Test |
|---|---|---|---|---|
| 5.1 | Establish and Maintain an Inventory of Accounts | 1, 2, 3 | Inventory every account the enterprise manages, user and administrator. Validate that every active account is authorized at least quarterly | Pull the directory export and compare it to HR records; ask for the last quarterly review sign-off |
| 5.2 | Use Unique Passwords | 1, 2, 3 | Unique password on every enterprise asset. Best practice: at least 8 characters on accounts with MFA, at least 14 without | Examine the password policy settings; check for shared or default credentials on devices |
| 5.3 | Disable Dormant Accounts | 1, 2, 3 | Delete or disable accounts after 45 days of inactivity, where supported | Filter the account export on last logon older than 45 days |
| 5.4 | Restrict Administrator Privileges to Dedicated Administrator Accounts | 1, 2, 3 | Admin rights only on dedicated admin accounts; email, browsing, and office work happen on a separate unprivileged account | List members of admin groups and confirm none are everyday user accounts |
| 5.5 | Establish and Maintain an Inventory of Service Accounts | 2, 3 | Inventory service accounts with at least the owning department, review date, and purpose. Review at least quarterly | Compare the service account inventory to accounts that never log on interactively |
| 5.6 | Centralize Account Management | 2, 3 | Manage accounts through a directory or identity service | Look for local accounts on servers and applications outside the directory |
| 6.1 | Establish an Access Granting Process | 1, 2, 3 | Documented process, preferably automated, for granting access on hire or role change | Sample recent hires and role changes; trace each to an approved request |
| 6.2 | Establish an Access Revoking Process | 1, 2, 3 | Process, preferably automated, for revoking access on termination or role change. Disable instead of deleting, to keep audit trails | Sample recent terminations; compare the termination date to the account disable date |
| 6.3 | Require MFA for Externally-Exposed Applications | 1, 2, 3 | All externally exposed enterprise and third-party applications enforce MFA, where supported. MFA through a directory service or SSO provider satisfies it | List internet-facing applications and test a login on each |
| 6.4 | Require MFA for Remote Network Access | 1, 2, 3 | MFA for remote network access | Examine the VPN or remote access authentication configuration and test a connection |
| 6.5 | Require MFA for Administrative Access | 1, 2, 3 | MFA on all administrative accounts, where supported, on all assets, managed on site or by a provider | Test admin logins on hypervisors, network devices, cloud consoles, and directory admin roles |
| 6.6 | Establish and Maintain an Inventory of Authentication and Authorization Systems | 2, 3 | Inventory of on-site and remote authentication and authorization systems, reviewed at least annually | Ask for the inventory and compare it to systems found during the audit |
| 6.7 | Centralize Access Control | 2, 3 | Centralize access control for all assets through a directory service or SSO provider, where supported | Look for applications with their own separate logins |
| 6.8 | Define and Maintain Role-Based Access Control | 3 | Document the access rights each role needs. Review that all privileges are authorized at least annually | Compare a sample of users' actual rights to their documented role |

Six of the eight IG1 Safeguards here (5.1 through 5.4, 6.1, 6.2) are process controls that a small organization can meet with a spreadsheet and a calendar reminder. The three MFA Safeguards need configuration on every system in scope, and they are where most findings come from. A common result in a small environment: an SSO portal meets 6.3 for the published web services, while a hypervisor login with a password only fails 6.5.

## I.2 NIST Cybersecurity Framework (CSF) 2.0

Released February 26, 2024. Version 1.0 (2014) was written for critical infrastructure; 2.0 is written for organizations of every size and sector. It is voluntary and outcome-based: it says what to achieve and points to control catalogs such as SP 800-53 and CIS for how.

| Function | Outcome |
|---|---|
| **Govern (GV)** | Risk strategy, roles, policy, and oversight are set and monitored. New in 2.0; it applies to the other five |
| **Identify (ID)** | Assets, risks, and improvement needs are understood |
| **Protect (PR)** | Safeguards manage risk to assets |
| **Detect (DE)** | Attacks and compromises are found and analyzed |
| **Respond (RS)** | Detected incidents are acted on |
| **Recover (RC)** | Affected assets and operations are restored |

The functions break down into 22 categories and 106 subcategories. Two features matter for audit:

- **Profiles.** A Current Profile records which outcomes the organization achieves today; a Target Profile records the ones it wants. The difference is a ready-made gap analysis.
- **Tiers.** Tier 1 Partial, Tier 2 Risk Informed, Tier 3 Repeatable, Tier 4 Adaptive describe how rigorous the organization's risk governance and management are. They are not a compliance score.

The six functions also line up with the incident lifecycle in [Section 9](../incident-response/09-incident-response-framework.md) and [Appendix C](c-ir-framework-alignment.md).

## I.3 NIST SP 800-53 Revision 5

The control catalog for US federal information systems, required for them under FISMA and FIPS 200, and used as the basis for FedRAMP. Private organizations use it as a detailed control library. Release 5.2.0 (August 27, 2025) is current.

Twenty control families:

| ID | Family | ID | Family |
|---|---|---|---|
| AC | Access Control | PE | Physical and Environmental Protection |
| AT | Awareness and Training | PL | Planning |
| AU | Audit and Accountability | PM | Program Management |
| CA | Assessment, Authorization, and Monitoring | PS | Personnel Security |
| CM | Configuration Management | PT | PII Processing and Transparency |
| CP | Contingency Planning | RA | Risk Assessment |
| IA | Identification and Authentication | SA | System and Services Acquisition |
| IR | Incident Response | SC | System and Communications Protection |
| MA | Maintenance | SI | System and Information Integrity |
| MP | Media Protection | SR | Supply Chain Risk Management |

Companion publications:

- **SP 800-53B** sets the control baselines: Low, Moderate, and High (chosen by the system's FIPS 199 impact level) plus a Privacy baseline.
- **SP 800-53A** gives an assessment procedure for every control, built on three methods (examine, interview, test) at chosen depth and coverage. The [Audit Engagement Runbook](../assessment-audit/audit-engagement.md#phase-2-collect-evidence) uses this model.

## I.4 ISO/IEC 27001:2022

International standard for an information security management system (ISMS). Clauses 4 through 10 are the mandatory management system requirements: context, leadership, planning, support, operation, performance evaluation, and improvement. Annex A lists 93 reference controls in four themes: organizational (37), people (8), physical (14), and technological (34). An organization picks the Annex A controls that apply and justifies every exclusion in a Statement of Applicability.

ISO 27001 is a certifiable standard. An accredited certification body audits the ISMS, issues a certificate valid for three years, and runs surveillance audits in the years between. Certificates against the 2013 edition expired at the end of the transition period on October 31, 2025. ISO/IEC 27002:2022 gives implementation guidance for each Annex A control.

## I.5 COBIT 2019 (ISACA)

Framework for governance and management of enterprise IT. It connects business goals to IT goals and IT processes, which makes it the usual frame for IT general controls in financial audits. Forty objectives in five domains:

| Domain | Type | Objectives |
|---|---|---|
| EDM: Evaluate, Direct and Monitor | Governance | 5 |
| APO: Align, Plan and Organize | Management | 14 |
| BAI: Build, Acquire and Implement | Management | 11 |
| DSS: Deliver, Service and Support | Management | 6 |
| MEA: Monitor, Evaluate and Assess | Management | 4 |

EDM is the board's job; the other four are management's. Capability levels 0 to 5 rate each process for maturity assessment.

## I.6 AICPA SOC Reports

System and Organization Controls reports are independent auditor reports on a service organization, issued by a CPA firm under AICPA attestation standards. They are how a vendor proves its controls to customers without letting every customer audit it.

| Report | Covers | Audience |
|---|---|---|
| **SOC 1** | Controls relevant to customers' financial reporting (payroll, claims processing, billing) | Restricted: customers and their financial auditors |
| **SOC 2** | Controls against the Trust Services Criteria | Restricted: customers, prospects, and their auditors, usually under NDA |
| **SOC 3** | Same scope as a SOC 2, with the opinion and a system description but no test details | General use; can be posted publicly |

The **Trust Services Criteria** have five categories: security (the common criteria, always included), availability, processing integrity, confidentiality, and privacy. The vendor chooses which of the other four to add.

A **Type 1** report covers control design at a single date. A **Type 2** covers design and operating effectiveness over a period, commonly 6 to 12 months, and lists each test performed and any exceptions. A Type 1 is evidence that controls exist; only a Type 2 is evidence that they worked. The review checklist is in the [Audit Engagement Runbook](../assessment-audit/audit-engagement.md#third-party-audits-reviewing-a-soc-report).

## I.7 Choosing and Crosswalking

| Need | Use | Why |
|---|---|---|
| Structure a security program and report it to leadership | NIST CSF 2.0 | Six functions executives can follow; Profiles give the gap analysis |
| Small team, limited budget, where to start | CIS Controls v8.1, IG1 | Prioritized and specific; 56 IG1 Safeguards |
| Detailed control requirements and assessment procedures | NIST SP 800-53 Rev 5 with 800-53A | Mandatory for federal systems; the most complete catalog with a test procedure per control |
| A certificate to show customers internationally | ISO/IEC 27001:2022 | The certifiable ISMS standard |
| IT governance and IT general controls for a financial audit | COBIT 2019 | Ties IT processes to business goals; common in SOX work |
| Prove a vendor's controls, or prove your own as a vendor | SOC 2 Type 2 | The report US customers ask for |
| Card data | PCI DSS | Contractually required by the card brands for anyone storing, processing, or transmitting card data |

These sets overlap heavily. One control (MFA on administrative accounts) satisfies CIS Safeguard 6.5, SP 800-53 IA-2(1), CSF PR.AA, ISO 27001 Annex A 8.5, and the logical access criteria in SOC 2. Test it once, record the mapping, and reuse the evidence for every framework that needs it. CIS publishes free mappings from its Controls to the others; NIST publishes its own CSF-to-800-53 mappings through the Cybersecurity and Privacy Reference Tool.

## I.8 Federal and Contractor Requirements

Requirements that reach an organization through a government contract or a federal system authorization.

### NIST SP 800-171 and CMMC

SP 800-171 sets the security requirements for protecting Controlled Unclassified Information (CUI) on nonfederal systems, such as a contractor's network.

- **Revision 3** (2024) has 97 requirements in 17 families, up from 14 families. The three new families are Planning, System and Services Acquisition, and Supply Chain Risk Management. Its 88 organization-defined parameters let the contracting agency set values such as session lock timeouts.
- **Revision 2** (110 requirements in 14 families) is still the one DoD enforces. A 2024 class deviation to DFARS 252.204-7012 holds contractors to Rev. 2, and CMMC assesses against it.

The Cybersecurity Maturity Model Certification (CMMC) program verifies that DoD contractors meet these requirements. The DFARS rule took effect November 10, 2025, and phases in over four years.

| Level | Applies to | Requirements | Assessment |
|---|---|---|---|
| 1 | Federal Contract Information (FCI) | 15 requirements from FAR 52.204-21 | Annual self-assessment |
| 2 | CUI | SP 800-171 Rev. 2 | Self-assessment for some contracts; certification by a CMMC Third-Party Assessment Organization (C3PAO) for most |
| 3 | High-value CUI | Level 2 plus 24 enhanced requirements from SP 800-172 | Assessed by DoD |

Phase dates: self-assessments at award from November 10, 2025; Level 2 C3PAO certification at award from November 10, 2026; Level 3 at award and certification for option periods from November 10, 2027; full implementation from November 10, 2028.

### NIST SP 800-18 Rev. 2: System Plans

SP 800-18 Rev. 2, *Developing Security, Privacy, and Cybersecurity Supply Chain Risk Management Plans for Systems*, was released June 30, 2026. It replaces Rev. 1 (2006), which NIST withdrew the same day.

- Rev. 1 covered only the system security plan. Rev. 2 covers three linked "system plans": the system security plan, the system privacy plan, and the C-SCRM plan.
- Plan elements are mapped to the steps and tasks of the NIST Risk Management Framework.
- Rev. 2 favors machine-readable plans that GRC, SOAR, and SIEM platforms can read, over static documents.
- It retires the old "general support system" and "major application" categories.

A system plan describes the authorization boundary, data flows, components, responsible people, and the controls planned or in place. It is the document an assessor examines first ([Audit Engagement Runbook](../assessment-audit/audit-engagement.md)).

#### Reading a System Plan for Weaknesses

A plan's environment description often states its own findings. Read it beside the network diagram and write one finding per weakness in this form: the deficiency, the CIA objective at risk, the design principle it breaks ([2.2](../foundations/02-core-security-principles.md#22-fundamental-security-design-principles-fsdps)), and the fix.

| Look for | Example in a plan | Principle broken |
|---|---|---|
| Devices of different trust levels on the same segment | A wireless access point connected to the same core router as the file and mail servers | Isolation, minimize trust surface |
| Access decided by network location | "Internal users have access to the file server" with no roles named | Complete mediation, least privilege |
| Default or shared accounts | A file transfer service that uses the vendor's default administrator account | Least privilege |
| Retired protocols | Telnet to switches; SSL on a web server ([4.2](../foundations/04-cryptography-and-data-protection.md#retired-protocols)) | Defense in depth |
| Performance chosen over protection | Laptop drives left unencrypted for speed | Fail-safe defaults |
| Unpatched device classes | Printers, scanners, and copiers outside the patch cycle | Defense in depth |
| Excess local rights | Remote users are administrators on their laptops | Least privilege |
| Dates | An approval date years old on a plan described as a living document | None; the plan is stale |

Plans written under Rev. 1 categorize the system with the FIPS 199 low, moderate, and high impact levels for confidentiality, integrity, and availability, and label components as a general support system or a major application. Expect to see both in older plans. Findings from this review go into the format in [Findings & Reporting](../assessment-audit/findings-and-reporting.md).

### FedRAMP

FedRAMP authorizes cloud services for federal use. Its Consolidated Rules for 2026 (CR26), valid through December 31, 2028, replaced the old labels:

- **One label.** Every authorization is now a "FedRAMP Certification." There are two types, Rev5 (controls from SP 800-53 Rev. 5, I.3) and 20x (Key Security Indicators verified by automated methods), and two paths: Agency (sponsored by an agency, with a signed authorization to operate) and Program (run directly by the FedRAMP PMO).
- **Classes replace impact levels.** Class A is a temporary pilot class, available only on the Program path, that must be replaced by a Class B, C, or D certification within two years. Class B covers the former LI-SaaS and Low baselines, Class C the former Moderate, and Class D the former High.
- **Assessments.** Classes B, C, and D need an independent assessment completed in the previous three months. Under 20x, the minimum number of automated verification methods per indicator rises with the class: one for B, two for C, four for D.
- **Dates.** Optional adoption began July 4, 2026, and initial 20x certifications under CR26 from that date. Initial Rev5 certifications and ongoing maintenance of every certification follow CR26 from January 1, 2027.

The system security plan is still the core Rev5 document. 20x replaces it with machine-readable evidence. The 20x pilots ran in two phases: Phase 1 (Low) in 2025, and Phase 2 (Moderate) from November 18, 2025 to March 2026, with the first Moderate pilot authorizations granted March 6, 2026.
