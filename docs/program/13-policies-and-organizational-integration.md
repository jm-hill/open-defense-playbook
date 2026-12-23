# 13. Policies & Organizational Integration

A control without a policy behind it is a configuration someone can argue with. Policy is what lets the help desk refuse a password reset over the phone, lets IT wipe a lost phone, and lets the IR lead pull a server offline at 2 a.m. without waiting for a vote. Sections 6 through 8 describe the controls; the four policies below make them mandatory and name who enforces them. The playbooks in Section 10 assume these policies exist. The Insider Abuse play, for example, depends on the Acceptable Use Policy having told employees in writing that their activity is monitored.

Each summary uses the same five fields so policies can be compared and audited side by side.

## 13.1 Acceptable Use Policy

- **Purpose:** Define what employees and contractors may and may not do with organization systems, accounts, and data, and give notice that use is monitored.
- **Scope:** Every person with an organization account, on any device that connects to organization systems, including personal devices enrolled under 13.2.
- **Key requirements:**
    - Organization systems are for business use; limited personal use is allowed if it does not violate any other requirement.
    - No sharing of credentials, MFA devices, or session tokens with anyone, including IT staff.
    - No installing software, browser extensions, or AI tools that are not on the approved list. Requests go through IT.
    - No uploading organization data to personal cloud storage, personal email, or public AI services ([Appendix H.6](../appendices/h-generative-ai-in-cybersecurity.md#h6-governance-and-policy-considerations)).
    - Users have no expectation of privacy on organization systems, accounts, and devices, or in organization offices, desks, and storage media. Activity, email, and network traffic are logged and may be reviewed, and those places may be searched during an investigation ([N.6](../appendices/n-us-legal-considerations.md#n6-workplace-searches-and-seizures)).
    - Report suspected phishing, lost devices, and security incidents to the help desk immediately. Reporting a mistake is never a disciplinary matter on its own.
- **Enforcement:** Technical controls (application allowlisting, DLP, web filtering) block what they can. Violations go to the employee's manager and HR, with sanctions scaled to intent and harm, up to termination and referral to law enforcement. Users acknowledge the policy at onboarding and annually.
- **Owner / review cycle:** CISO (or IT manager in a small organization) with HR and Legal. Reviewed annually and whenever a new class of tool, such as generative AI, enters common use.

## 13.2 BYOD Policy

- **Purpose:** Allow personal phones, tablets, and laptops to reach organization email and applications while keeping organization data separable and removable. This puts the controls in [7.3 Mobile & Emerging Technology Protection](../defense/07-network-and-system-protection.md#73-mobile-emerging-technology-protection) into effect.
- **Scope:** Any personally owned device used to access organization email, chat, files, or applications. Administrative access to production systems from personal devices is out of scope because it is prohibited.
- **Key requirements:**
    - Enroll the device in MDM using a work profile or app-level management. IT manages the work container only and does not see personal photos, messages, or browsing.
    - Device must run a vendor-supported OS version, have a screen lock with a six-digit PIN or biometric, and have storage encryption on.
    - No jailbroken or rooted devices. MDM compliance checks enforce this.
    - Organization data stays in managed apps. Copy and paste from managed to unmanaged apps is blocked.
    - On site, personal devices connect only to the designated personal-device wireless network. That network has internet access and no route to internal servers, management interfaces, or the corporate wireless network. Connecting a personal device to a wired port or the corporate SSID is prohibited.
    - Report a lost or stolen device within 24 hours.
    - On departure or loss, IT performs a selective wipe of the work profile. A full device wipe requires the owner's consent unless the device is the subject of a legal hold.
- **Enforcement:** Conditional access blocks non-compliant devices from organization resources automatically. Repeated attempts to bypass MDM are handled under the Acceptable Use Policy.
- **Owner / review cycle:** IT manager with Legal and HR. Reviewed annually and when the MDM platform or supported OS list changes.

## 13.3 Incident Response Policy

- **Purpose:** Establish the authority, roles, and obligations for responding to security incidents using the six-phase lifecycle in [Section 9](../incident-response/09-incident-response-framework.md).
- **Scope:** All security incidents affecting organization systems, data, or accounts, including incidents at third parties that hold organization data.
- **Key requirements:**
    - All staff must report suspected incidents to the SOC or help desk as soon as they notice them. Staff must not investigate on their own, power off affected systems, or contact attackers.
    - The IR lead has standing authority to isolate systems, disable accounts, and block network traffic during an incident without prior management approval. Actions are documented in the case record and reviewed afterward.
    - Severity is rated with [Appendix B](../appendices/b-severity-impact-matrix.md), and notification deadlines follow [B.2](../appendices/b-severity-impact-matrix.md#b2-notification-and-response-timelines). High and Critical incidents notify executive leadership within one hour of classification. Escalation contacts by incident type are in the [Quick Reference Matrix](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix).
    - Evidence is preserved before remediation whenever doing so does not prolong active harm. Chain of custody is recorded for anything that may go to law enforcement or court, using the procedure and record in [Appendix M](../appendices/m-evidence-handling.md). Suspected child sexual abuse material is never copied, forwarded, or examined internally; staff stop and follow [M.10](../appendices/m-evidence-handling.md#m10-suspected-child-sexual-abuse-material).
    - Only Legal and Communications release information outside the organization ([Appendix F](../appendices/f-communications-templates.md)). Regulatory deadlines start at discovery, so Legal is notified of every incident that may involve personal data ([Appendix O](../appendices/o-privacy-law-reference.md) lists the laws).
    - Every High or Critical incident gets a post-incident review (14.1).
    - Forensic actions are authorized by role, per NIST SP 800-86 (section 2.4.2). The policy lists what each role may do in normal work and during an incident. Network administrators may capture traffic to fix operational problems, but they read no user's email without specific authorization. The help desk monitors only the workstation it is troubleshooting. The policy names who may use secure-deletion and wiping tools, and for what (device disposal, removal of data on request). Anyone who sees sensitive data they were not looking for, such as passwords or medical records, records that they saw it, does not copy it, and tells the IR lead.
    - Each role that NIST SP 800-61 Rev. 3 names has a named contact and a deputy, kept with the escalation contacts: leadership, incident handlers, technology owners, Legal, public affairs, HR, physical security, and the owner of each critical asset. Contracts with managed security and cloud providers state which response tasks they perform and how fast they notify the organization ([C.1](../appendices/c-ir-framework-alignment.md#c1-nist-sp-800-61-rev-2-and-rev-3)).
- **Enforcement:** Failure to report a known incident, or acting outside the IR lead's direction during one, is handled under the Acceptable Use Policy. The policy is tested by at least one tabletop exercise per year.
- **Owner / review cycle:** CISO, approved by executive leadership. Reviewed annually and after any incident whose review identifies a policy gap.

## 13.4 Password Management Policy

- **Purpose:** Set authentication requirements that resist credential stuffing, phishing, and guessing, following NIST SP 800-63B-4 and NCSC guidance.
- **Scope:** All organization accounts: user, administrator, service, and shared accounts, on every system that supports organization authentication.
- **Key requirements:**
    - MFA on every account. Phishing-resistant MFA (FIDO2 security keys or passkeys) for administrators, remote access, and email. SMS codes are allowed only as a temporary fallback.
    - An emailed one-time code or sign-in link is not a second factor, and it is not allowed as the only login for administrative or remote access. SP 800-63B-4 (section 3.1.3.1) prohibits email for out-of-band authentication. The code proves only that the user can read a mailbox, so the login is as strong as the weakest mailbox on the allow list. An attacker who holds a stolen mailbox session reads the code without passing the mailbox's own MFA, and can delete the message so the user never sees it.
    - When an access proxy adds its own MFA on top of an emailed code, enroll a security key on every identity in the access policy before the app goes live, and allow only security keys. A proxy can let a user enroll a first authenticator after only the emailed code (Cloudflare Access exempts its user portal from MFA for this reason), so whoever reads a mailbox with no enrolled key can enroll their own. Remove from the policy any identity that cannot hold the key.
    - Applications that do their own second-factor check meet the implementation checklist in [Appendix J.10](../appendices/j-application-security-reference.md#j10-mfa-implementation-checklist).
    - Minimum password length of 15 characters where the password is the only factor, and 8 where it is one part of MFA, matching SP 800-63B-4. Systems must accept at least 64 characters and all printable characters, including spaces.
    - No composition rules (required symbols, numbers, or mixed case). They produce `Password1!`.
    - No scheduled password expiration. Passwords change when there is evidence or reasonable suspicion of compromise.
    - New passwords are checked against a blocklist of breached and common passwords and context terms such as the organization name. SP 800-63B-4 section 3.1.1.2 makes this a SHALL. For on-premises Active Directory the check needs a password filter on every domain controller, for example the Microsoft Entra Password Protection DC agent (global and custom banned lists from Entra ID) or the open source OpenPasswordFilter, which Yelp's engineering team described in 2018 with a list of about one million breached and common passwords. A filter checks only passwords set after it is installed, and a domain controller without the agent does not check the passwords sent to it, so install the agent on all of them.
    - A password manager is provided and required for any credential not covered by single sign-on.
    - Service account credentials live in a secrets vault, are unique per service, and are rotated when anyone with access leaves.
    - Help desk resets require identity verification that does not rely on information an attacker can find or phish. A caller's knowledge of a manager's name does not count.
- **Enforcement:** The identity provider enforces length, blocklist, and MFA settings technically. Accounts without MFA enrolled after a 14-day grace period are disabled.
- **Owner / review cycle:** IT manager with the CISO. Reviewed annually and when NIST or NCSC guidance is revised.

## 13.5 Policy Lifecycle

A policy that is never reviewed drifts away from the systems it governs until nobody follows it. Each policy above moves through the same lifecycle. The review step runs on its annual date and also whenever an incident review, audit finding, or major technology change shows the policy no longer matches practice.

![Policy lifecycle: draft, stakeholder review, approval, communication and acknowledgment, enforcement and monitoring, then periodic review, which either loops back to draft for revision or retires the policy. Triggers such as incident findings, audits, and technology changes feed the review step.](../assets/images/policy-lifecycle.png)

## 13.6 Third-Party Security Requirements

Vendors that hold the organization's data or reach its systems (MSPs, SaaS and cloud providers, payroll processors, developers with repository access) can start an incident or slow the response to one. The contract is the only lever after signing, so the requirements go into it before signing. NIST SP 800-53 control SA-9 (external system services) and the supply chain family SR, including SR-8 (notification agreements), are the federal basis; NIST SP 800-161 Rev. 1 covers supply chain risk management in full.

- **Purpose:** Make every vendor that holds organization data or connects to organization systems meet stated security requirements, and report incidents fast enough for the organization to meet its own deadlines.
- **Scope:** New contracts and renewals with any vendor that stores, processes, or transmits organization data, has remote access, or supplies software that runs with administrative rights.
- **Key requirements (contract clauses):**
    - **Incident notice:** the vendor notifies the organization within a fixed number of hours of discovering an incident that affects organization data or systems, and names a 24-hour contact. Set the number from the organization's own shortest deadline: a 72-hour regulator clock leaves no room for a vendor that reports in 30 days ([B.2](../appendices/b-severity-impact-matrix.md#b2-notification-and-response-timelines), [Appendix R](../appendices/r-eu-incident-reporting.md)).
    - **Cooperation:** during an incident the vendor preserves its logs for the organization's systems and data, gives the organization the evidence it needs, and does not notify the organization's customers or regulators on the organization's behalf without agreement.
    - **Security baseline:** MFA on every account that reaches organization systems, patching within stated times, logging kept for a stated period, and access only by named staff.
    - **Assurance:** a current SOC 2 Type II or ISO/IEC 27001 certificate each year, or a right to audit. Review the report with [Third-Party Audits](../assessment-audit/audit-engagement.md#third-party-audits-reviewing-a-soc-report).
    - **Data processing:** what data the vendor holds, for what purpose, where it is stored, and which subprocessors handle it. Subprocessors receive the same terms.
    - **Exit:** at the end of the contract the vendor returns or deletes the data and confirms the deletion in writing; remote access and accounts are removed on the last day.
- **Insurance:** before signing an incident response retainer, check the cyber insurance policy's notice deadline and any list of pre-approved response firms, and route the engagement through counsel where [N.7](../appendices/n-us-legal-considerations.md#n7-privilege-for-incident-response-work) applies.
- **Owner / review cycle:** Procurement with Legal and the CISO. Each vendor's tier and evidence are reviewed at renewal, and after any incident at the vendor.
