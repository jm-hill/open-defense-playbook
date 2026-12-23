# Appendix B: Severity & Impact Matrix

Severity sets who is notified, how fast, and which plan runs. Rate each incident on **impact** (B.1) and **likelihood** that the impact occurs or spreads, then read the overall severity from the matrix. B.2 turns the rating into notification deadlines. B.4 adds the category and root cause recorded with the rating.

| **Impact \\ Likelihood** | **Rare** | **Unlikely** | **Likely** | **Almost Certain** |
|--------------------------|----------|--------------|------------|--------------------|
| Low                      | L        | L            | M          | M                  |
| Moderate                 | L        | M            | H          | H                  |
| High                     | M        | H            | C          | C                  |
| Critical                 | H        | C            | C          | C                  |

![The severity matrix as a heat map, with Critical impact at the top and Low at the bottom, and likelihood from Rare to Almost certain left to right. Critical impact: High, Critical, Critical, Critical. High impact: Moderate, High, Critical, Critical. Moderate impact: Low, Moderate, High, High. Low impact: Low, Low, Moderate, Moderate. Below it, the B.2 response for each severity: Critical and High notify the IR lead and security lead at once and executives and legal within one hour, and Critical also assesses BCP and DRP activation; Moderate notifies the on-duty analyst and IT manager the same business day; Low goes to the ticket queue for the next business day.](../assets/images/severity-matrix.png)

## B.1 Impact Levels

The Low, Moderate, and High definitions follow the incident classification schema in Johansen's *Digital Forensics and Incident Response* (2nd ed., Chapter 1). Johansen leaves the thresholds to each organization's incident response plan. Critical is this playbook's addition for incidents that reach the whole organization.

| Impact | Definition | Examples |
|---|---|---|
| **Low** | Causes inconvenience, or unintentional damage or loss of information that can be recovered | A phishing email reported before anyone clicked; a single workstation infected with adware |
| **Moderate** | May cause damage, corruption, or loss of replaceable information | Malware on one user's laptop with no sign of spread; a shared folder deleted and restored from last night's backup |
| **High** | Expected to cause significant damage, corruption, or loss of critical information or systems | A domain controller, payment system, or customer database compromised; an attacker active on several hosts |
| **Critical** | High impact across the organization: core operations stopped, regulated or sensitive data exposed at scale, or a threat to life safety | Ransomware on the hypervisors; loss of the primary data center; a confirmed breach that triggers notification law ([Appendix F](f-communications-templates.md)) |

Two questions set the rating during triage. **What does it touch?** An incident on identity infrastructure, payment systems, or regulated data starts at High. **Is it still growing?** One click caught by the mail filter is Low. The same click followed by outbound beaconing from three hosts is High, even before any data leaves.

## B.2 Notification and Response Timelines

| Severity | Notify | Deadline from classification | Response |
|---|---|---|---|
| **Critical** | IR lead and security lead; executive leadership and legal | Immediately; executives and legal within one hour | Activate the incident response plan. Assess BCP and DRP activation ([Section 17](../program/17-business-continuity-and-disaster-recovery.md)) |
| **High** | IR lead and security lead; executive leadership and legal | Immediately; executives and legal within one hour | Activate the incident response plan and the matching play |
| **Moderate** | On-duty analyst; IT manager | Same business day | Work the matching play at normal priority |
| **Low** | Ticket queue | Next business day | Handle in normal triage. Close or re-rate |

The one-hour executive deadline for High and Critical is the requirement in the incident response policy ([13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy)). The escalation contact for each incident type is in the [Quick Reference Matrix](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix).

## B.3 Reclassification

- Rate at initial triage, then re-rate whenever new information changes the impact or the likelihood.
- An upgrade triggers the higher row's notifications at once. It needs no approval.
- A downgrade needs the IR lead's approval. Record the reason in the incident log.
- Record every rating change with its time, so the timeline shows when the team knew what.

## B.4 Incident Classification

Severity answers how bad an incident is. Two more fields answer what happened and why it succeeded. Record all three on every incident, with exactly one value in each.

| Field | Question | Value | When to set it |
|---|---|---|---|
| **Category** | What happened? | One RSIT class and type from the category table | At triage. Correct it at closure if the investigation changed the picture |
| **Root cause** | Why did it succeed? | One cause from the root cause table | At the post-incident review: question 4 in [14.1](../program/14-metrics-governance-continuous-improvement.md#141-lessons-learned-process) |
| **Severity** | How bad is it? | Critical, High, Moderate, or Low from B.1 to B.3 | At triage, then re-rate per B.3 |

The three fields are independent. The same unpatched VPN appliance can lead to a cryptominer on one server or to ransomware on every server: one root cause, two categories, two severities. Otmar Lendl of CERT.at, Austria's national CERT, calls packing these dimensions into one attribute a mistake. He recommends a single value for category and for root cause "even if there are multiple ones that could fit", so that counts by category or by cause add up to the number of incidents. The lessons-learned trigger in [14.1](../program/14-metrics-governance-continuous-improvement.md#141-lessons-learned-process) (the same type three times in a quarter) counts by category.

### Picking one value

RSIT gives no rule for choosing between two types that both fit. This playbook uses these:

- **Category records the harm you responded to. Root cause records the way in.** Do not record the way in twice. A server taken over through an application flaw and used to mine cryptocurrency is Infected System; the flaw goes in root cause.
- If two harms remain, pick the one that set the severity rating.
- **Root cause is the failure the attacker needed first.** An attacker who reached an exposed service and then exploited an unpatched flaw in it needed the exposure first.
- One value is a counting rule. The post-incident review still opens an action for every cause it finds.

### Category: the Reference Security Incident Taxonomy

The Reference Security Incident Taxonomy (RSIT) is maintained by the TF-CSIRT working group in a repository under ENISA's GitHub account and is released under CC0. Lendl calls it "a good starting point". It has two levels: a class, then a type. The table lists every class and type in the working copy (version 1003) and the plays that usually handle each class.

| Class | Types | Usual plays |
|---|---|---|
| Abusive Content | Spam; Harmful Speech; (Child) Sexual Exploitation/Sexual/Violent Content | [Scam](../incident-response/playbooks/social-engineering-email/scam.md). Suspected child sexual abuse material follows [M.10](m-evidence-handling.md#m10-suspected-child-sexual-abuse-material) |
| Malicious Code | Infected System; C2 Server; Malware Distribution; Malware Configuration | [Windows Malware Detection](../incident-response/playbooks/endpoint-host/windows-malware-detection.md), [Smartphone Malware](../incident-response/playbooks/mobile-insider-third-party/smartphone-malware.md), [Worm Infection](../incident-response/playbooks/network/worm-infection.md), [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) |
| Information Gathering | Scanning; Sniffing; Social Engineering | [Malicious Network Behavior](../incident-response/playbooks/network/malicious-network-behavior.md), [Social Engineering](../incident-response/playbooks/social-engineering-email/social-engineering.md), [Red Team Detection](../incident-response/playbooks/mobile-insider-third-party/red-team-detection.md) |
| Intrusion Attempts | Exploitation of Known Vulnerabilities; Login Attempts; New Attack Signature | [Malicious Network Behavior](../incident-response/playbooks/network/malicious-network-behavior.md) |
| Intrusions | Privileged Account Compromise; Unprivileged Account Compromise; Application Compromise; System Compromise; Burglary | [Windows Intrusion](../incident-response/playbooks/endpoint-host/windows-intrusion.md), [Unix/Linux Intrusion](../incident-response/playbooks/endpoint-host/unix-linux-intrusion.md), [Large Scale Compromise](../incident-response/playbooks/network/large-scale-compromise.md), [Third Party Compromise](../incident-response/playbooks/mobile-insider-third-party/third-party-compromise.md) |
| Availability | Denial of Service; Distributed Denial of Service; Misconfiguration; Sabotage; Outage | [DDoS](../incident-response/playbooks/network/ddos-attack.md), [Facility / Environmental](../incident-response/playbooks/physical-environmental/facility-environmental.md) |
| Information Content Security | Unauthorised Access to Information; Unauthorised Modification of Information; Data Loss; Leak of Confidential Information | [Information Leakage](../incident-response/playbooks/web-data-integrity/information-leakage.md), [Website Defacement](../incident-response/playbooks/web-data-integrity/website-defacement.md), [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md), [Blackmail/Extortion](../incident-response/playbooks/ransomware-extortion/blackmail-extortion.md) |
| Fraud | Unauthorised Use of Resources; Copyright; Masquerade; Phishing | [Business Email Compromise](../incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md), [Employee Phishing](../incident-response/playbooks/social-engineering-email/employee-collaborator-phishing.md), [Customer Phishing](../incident-response/playbooks/social-engineering-email/customer-phishing.md), [Trademark Infringement](../incident-response/playbooks/web-data-integrity/trademark-infringement.md) |
| Vulnerable | Weak Cryptography; DDoS Amplifier; Potentially Unwanted Accessible Services; Information disclosure; Vulnerable System | [Critical Vulnerability Prioritization](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) |
| Other | Uncategorised; Undetermined | Any play. Re-classify at closure |
| Test | Test | Exercises and drills. Keep them out of the incident counts |

A play is not a category. A ransomware incident runs the Ransomware play and is classed Infected System; a BEC that started with a stolen password runs the BEC play and is classed by the harm (a diverted payment is Masquerade).

### Root cause

This list is the playbook's own. RSIT does not cover causes. The first two and "User ran or approved something" match Lendl's examples ("0-day vulnerability in an Internet-facing device", "social engineered malware installation (e.g., ClickFix)").

| Root cause | Use it when |
|---|---|
| Unpatched known vulnerability | A vendor fix existed before the first attacker activity and was not installed |
| Zero-day vulnerability | No vendor fix existed at the time of the first attacker activity |
| Unintended exposure | A service, port, share, or storage bucket was reachable by people who were never meant to reach it (a forgotten port forward, UPnP, a public cloud bucket) |
| Misconfiguration | A setting other than exposure was wrong: an overbroad permission, a disabled control, logging turned off |
| Weak or missing authentication | Default or guessed credentials worked, or MFA was missing where policy requires it |
| Stolen credentials | Valid credentials from phishing, an infostealer, or another organization's breach were used |
| User ran or approved something | A user opened or ran a file or command, approved an MFA prompt, or released a payment because of a deception |
| Third party | The cause was in a vendor's system, service, or software update |
| Insider misuse | A person with authorized access misused it on purpose |
| Human error | A person made a mistake with no deception involved: a misaddressed email, a deleted share |
| Hardware or environmental failure | Equipment, power, cooling, or water |
| Undetermined | The investigation could not find the cause. Check the share each quarter: a high share means logging is too thin to answer the question |
