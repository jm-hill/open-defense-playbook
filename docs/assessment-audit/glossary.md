# Audit & Compliance Glossary

Terms used in this section. Where a term has a defining standard, the definition follows it. Several of these get garbled in secondary sources; the notes call out the common errors. General security terms are in [Appendix Q](../appendices/q-glossary.md).

| Term | Definition |
|---|---|
| **Acceptable Use Policy (AUP)** | Policy that states what users may and may not do with organizational systems and data. See [13.1](../program/13-policies-and-organizational-integration.md#131-acceptable-use-policy). |
| **Assessment** | A review of security posture against a chosen framework or target state that produces gaps and recommendations, with no formal opinion. Can be performed by the system owner. |
| **Assurance** | The level of confidence that controls are in place and working as intended. Audits provide reasonable assurance, never absolute assurance. |
| **Attestation** | A formal written conclusion by an independent practitioner about a subject matter, such as a SOC 2 report. Performed under AICPA attestation standards (SSAE). |
| **Audit** | An independent, evidence-based examination of controls, policies, and activities against defined criteria that ends in a conclusion and findings. |
| **Audit period** | The span of time over which operating effectiveness is tested. A SOC 2 Type 2 states it on the cover. |
| **Availability** | Authorized users can reach information and systems when they need them, within an acceptable time. |
| **Baseline** | The minimum security configuration for a class of system, such as a CIS Benchmark or DISA STIG. |
| **Baseline controls** | Controls applied across the whole infrastructure, such as logging and account management. NIST SP 800-53B also uses "control baseline" for the Low, Moderate, High, and Privacy control sets. |
| **Bridge letter** | A letter from a service organization's management stating that no material control changes occurred between the end of its last SOC report period and a later date. Not audited. |
| **CIA triad** | Confidentiality, integrity, and availability, the three security objectives used to classify impact (FIPS 199). |
| **CIS Critical Security Controls** | Prioritized control set from the Center for Internet Security. Version 8.1 has 18 Controls containing 153 Safeguards, grouped into Implementation Groups IG1 to IG3. The "20 controls" count is from version 7.1 and earlier. |
| **COBIT** | ISACA's framework for governance and management of enterprise IT. COBIT 2019 has 40 governance and management objectives in five domains. |
| **Compensating control** | An alternative control that meets the intent of a required control the organization cannot implement as written. It has to be documented, tested, and at least as strong. |
| **Complementary user entity controls (CUECs)** | Controls a service organization's SOC report assumes the customer performs. If the customer skips them, the vendor's controls do not fully cover the customer. |
| **Condition** | The part of a finding that states what the auditor actually observed. |
| **Confidentiality** | Information is not disclosed to unauthorized people, processes, or devices. |
| **Control objective** | A statement of the result a set of controls must achieve, such as "only authorized changes reach production." |
| **Criteria** | The requirements an audit measures against: laws, standards, contracts, policies. A finding cites the specific criterion it fails. |
| **Cybersecurity Framework (CSF)** | NIST's voluntary framework for managing cybersecurity risk. Version 1.0 (2014) was written for critical infrastructure; CSF 2.0 (February 2024) applies to organizations of every size and sector and adds the Govern function. |
| **Descriptive control** | A control stated as an outcome, leaving the method open. Frameworks are mostly descriptive. |
| **Design effectiveness** | Whether a control, operating as described, would meet its objective. |
| **Executive summary** | The one-page opening of a report for decision-makers: conclusion, top findings, decisions needed. |
| **External compliance** | Meeting requirements set outside the organization: laws, regulations, industry standards, contracts. |
| **Finding** | A documented gap between criteria and condition, with cause, effect, and recommendation. Findings can also report fraud, abuse, or noncompliance. |
| **Framework** | A structure for organizing a security or governance program that an organization adapts to its needs. No certification is issued against a framework itself. |
| **Gap analysis** | Comparison of the current state to the required or target state, listing the differences. |
| **Governance** | How leadership directs, controls, and holds people accountable for an organization's use of information and technology. |
| **Integrity** | Information and systems are protected from unauthorized or undetected modification. |
| **Internal compliance** | Meeting the organization's own policies and standards. |
| **ISACA** | Professional association for IT governance, audit, and security. Publishes COBIT and the CISA and CISM certifications. |
| **Least privilege** | Users and processes get only the access needed for their duties, for only as long as needed. |
| **Multifactor authentication (MFA)** | Authentication that requires two or more factors from different categories: something you know, have, or are. Two-factor authentication is MFA with exactly two. Two passwords are one factor used twice. |
| **Node** | Any addressable device on a network: a host, router, switch, or printer. Not a synonym for switch. |
| **Operating effectiveness** | Whether a control actually worked as designed throughout the audit period. |
| **Penetration test** | Authorized simulated attack that tries to bypass controls and reach a stated objective, proving which weaknesses are exploitable. |
| **Policy** | Management's high-level statement of required behavior and its purpose. Standards and procedures implement it. |
| **Prescriptive control** | A control that states the exact method, such as a required setting. |
| **Procedure** | Step-by-step instructions for carrying out a standard. |
| **RACI matrix** | Table assigning each task to who is Responsible (does it), Accountable (owns it; one per task), Consulted, and Informed. |
| **Risk** | The potential for loss when a threat exploits a vulnerability, measured as likelihood and impact. |
| **Risk acceptance** | A documented decision by someone with authority to tolerate a known risk without further treatment, ideally with an expiry date. |
| **Risk appetite** | The amount and type of risk an organization is willing to pursue or accept to meet its objectives. |
| **Risk tolerance** | The acceptable variation around risk appetite for a specific objective or risk. |
| **Rotation of duties** | Moving people between roles on a schedule so that one person's ongoing misconduct is more likely to be found. |
| **Sample** | A subset of a control's population selected for testing. Record population, sample size, and selection method. |
| **Scope creep** | Growth of an engagement's scope beyond what was approved, without a matching change to time, budget, or authorization. |
| **Security configuration management** | Managing and monitoring security-relevant settings against approved baselines (NIST SP 800-128). Shares the SCM abbreviation with software configuration management; spell it out on first use. |
| **Separation of duties** | Dividing a critical process among people so no single person can complete and conceal misuse alone. |
| **SOC reports** | AICPA System and Organization Controls reports on a service organization. SOC 1 covers controls relevant to customers' financial reporting, SOC 2 covers the Trust Services Criteria, SOC 3 is a general-use version of SOC 2. See [I.6](../appendices/i-security-control-frameworks.md#i6-aicpa-soc-reports). |
| **Software configuration management** | Controlling and tracking changes to software source code, builds, and releases. |
| **Standard** | Either an external published set of requirements that can be certified or attested against (ISO/IEC 27001), or an internal document of mandatory specifics that implement a policy. |
| **Transparent data encryption (TDE)** | Database feature that encrypts data files and backups at rest, decrypting automatically for authorized database sessions. Protects against stolen disks or backup files, not against a user with database access. |
| **Trust Services Criteria (TSC)** | AICPA criteria used in SOC 2, in five categories: security (always included), availability, processing integrity, confidentiality, and privacy. |
| **Type 1 / Type 2** | A SOC Type 1 report covers control design at a single date. A Type 2 covers design and operating effectiveness over a period. |
| **Vulnerability scan** | Automated check of systems against a database of known vulnerabilities and misconfigurations. Identifies likely issues; does not prove exploitability. |
| **Zero-day vulnerability** | A vulnerability that is unknown to the vendor or has no available fix when it is discovered or exploited. |
