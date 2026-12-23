# 9. Incident Response Framework

## 9.1 Incident Response Lifecycle

All incident response activities in this playbook follow a standardized six-phase lifecycle:

1.  **Preparation**  
    Policies, tooling, logging, backups, access controls, training, and escalation paths

2.  **Identification**  
    Detection, validation, scoping, classification, and impact assessment

3.  **Containment**  
    Short-term and long-term actions to limit spread and damage

4.  **Remediation (Eradication)**  
    Removal of malicious artifacts, patching, and corrective actions

5.  **Recovery**  
    Secure restoration of systems and services with enhanced monitoring

6.  **Lessons Learned**  
    Documentation, root cause analysis, control improvement, and knowledge sharing

This framework aligns with NIST, ACSC, and SingCERT guidance and is applied consistently across all incident-specific playbooks. The six phases split NIST SP 800-61 Rev. 2's four phases at the points where the work and the decision-maker change: Identification is Rev. 2's Detection & Analysis, and Rev. 2's combined Containment, Eradication & Recovery phase becomes three separate phases. Rev. 3 (2025) replaces the phase model with CSF 2.0 Functions; [Appendix C.1](../appendices/c-ir-framework-alignment.md#c1-nist-sp-800-61-rev-2-and-rev-3) maps the six phases to both.

When the primary site or platform cannot be used, recovery hands off to the disaster recovery plan in [Section 17](../program/17-business-continuity-and-disaster-recovery.md#171-which-plan-does-what).

## 9.2 Universal Incident Response Template (Reference)

See [Appendix A: Universal IRM Template](../appendices/a-universal-irm-template.md).

## 9.3 Preparation Checklist

The plays skip Preparation because it is done once, before any incident, for all of them. Review this list at least once a year and after every High or Critical incident. Each unchecked line is a gap that a play will hit at the worst time.

**Authority and people**

- [ ] The incident response policy is approved, and it names the IR lead and the IR lead's standing authority ([13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy)).
- [ ] Each role has a named backup who can act when the primary person is unavailable.
- [ ] The escalation contacts in the [Quick Reference Matrix](10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix) have current names and phone numbers.
- [ ] Outside contacts are on file: the ISP, critical vendors, legal counsel, law enforcement ([law enforcement contact template](../appendices/communications/law-enforcement-contact.md)), and the cyber insurer if there is one.
- [ ] Each critical system has a named owner, and the inventory marks which systems the business cannot run without.
- [ ] There is a plan for outside help when an incident is bigger than the team: an incident response retainer, the MSP, or a named firm, with who may call them.

**Communication**

- [ ] The team has a way to talk that does not depend on systems that may be compromised: phones and a chat or bridge outside the corporate identity provider.
- [ ] The notification templates in [Appendix F](../appendices/f-communications-templates.md) are filled in as far as they can be before an incident.
- [ ] Staff know how to report a suspected incident, and who to report it to.
- [ ] Users of a compromised system are told by phone or in person, not by email to an account the attacker may read.
- [ ] The team knows where it will report and share indicators: CISA, the sector ISAC, or the national CERT ([Appendix E](../appendices/e-threat-intelligence-sources.md)).

**Visibility**

- [ ] The log sources in [8.1](../defense/08-monitoring-detection-and-logging.md#81-logging-strategy) reach central storage, and retention covers the investigation window.
- [ ] System clocks are synchronized, so timelines from different logs line up.
- [ ] The hardware and software inventory is current. [10.7](playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) starts by matching against it.
- [ ] There is a written baseline of normal activity for key systems (usual logons, ports, and traffic volumes), so a responder can tell what changed.
- [ ] Threat intelligence feeds are monitored, and their indicators reach the SIEM or the firewall ([Appendix E](../appendices/e-threat-intelligence-sources.md)).
- [ ] Security tools and the log server are managed from a separate network or path, and have their own backups.

**Recovery and evidence**

- [ ] Backups of critical systems exist offline or immutable, and a restore was tested this year ([Section 17](../program/17-business-continuity-and-disaster-recovery.md)).
- [ ] Evidence storage, hashing tools, and the chain of custody form are ready ([M.6](../appendices/m-evidence-handling.md#m6-chain-of-custody-record) and [M.7](../appendices/m-evidence-handling.md#m7-evidence-storage)).
- [ ] Tools for disk and memory images are installed and tested, and a clean, hardened workstation is set aside for response work.
- [ ] Each incident gets a ticket or case record from the first report, and access to it is limited to the response team.
- [ ] Responders know not to upload samples to public analysis services during an incident, because the attacker can watch those services for their own files ([9.4](#94-containment-timing-what-the-attacker-sees)).
- [ ] Responders know the severity scale and the notification deadlines ([Appendix B](../appendices/b-severity-impact-matrix.md)).
- [ ] Legal has decided how outside forensics is engaged for a suspected breach (through counsel or directly), and the retainer matches that decision ([N.7](../appendices/n-us-legal-considerations.md#n7-privilege-for-incident-response-work)).

**Practice**

- [ ] At least one tabletop exercise ran this year from a play in Section 10, and its findings are recorded ([Section 14](../program/14-metrics-governance-continuous-improvement.md)).
- [ ] Findings from the last post-incident review are closed or have an owner and a date.

CISA's *Federal Government Cybersecurity Incident and Vulnerability Response Playbooks* (November 2021) include a longer federal version of this list as Appendix C, Incident Response Preparation Checklist. The items above cover the parts of it that apply to a small organization. The rest are federal-only (EINSTEIN, Continuous Diagnostics and Mitigation, the federal logging requirements, and classified information handling) or for teams with dedicated analysts (honeynets and a malware sandbox; [8.2](../defense/08-monitoring-detection-and-logging.md#deception-honeytokens-and-canaries) covers honeytokens).

![Six-phase incident response lifecycle: Preparation, Identification, Containment, Remediation (Eradication), Recovery, and Lessons Learned, in order, with a feedback arrow from Lessons Learned to Preparation. Dashed groupings show the NIST SP 800-61 Rev. 2 phase that contains each step.](../assets/images/incident-lifecycle.png)

## 9.4 Containment Timing: What the Attacker Sees

The attacker can see most containment actions. The joint advisory AA20-245A from the cybersecurity agencies of the US, UK, Canada, Australia, and New Zealand lists the early actions that warn the attacker most often: pinging, looking up, or browsing the attacker's servers from your network; blocking the attacker's addresses before scoping is complete; and resetting passwords before you know which accounts the attacker holds. Testers on authorized engagements record a baseline of the target before they start and compare it while they work, and criminal operators watch for the same changes:

- A new block page or web application firewall response for requests that worked before.
- New rate limits (HTTP 429 responses) or dropped connections from their addresses.
- Expired sessions, password resets, a disabled account, or an MFA prompt that was not there before.
- Lookups, pings, or web requests to their servers from the victim's network.

An attacker who sees one of these changes has cheap options. New addresses and servers cost little, so a blocked address returns as a new one. Other stolen credentials, planted accounts, and persistence keep access open after a password reset. The attacker can also delete evidence, or start the damaging step early: the advisory names ransomware detonation as one result.

The IR lead decides when containment starts, and records the decision and the reason in the case record:

- **Contain at once** when the attacker is causing harm now: encryption is running, data is leaving, privileged access is in use to delete or change systems, or a safety system is affected. Stopping active harm comes before evidence and scoping ([13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy)).
- **Scope first, without visible changes**, in all other cases. Find the accounts, hosts, persistence, and access paths the attacker holds (Identification), and preserve evidence. Then do all containment actions in one planned window, so the attacker loses every access path at the same time. Set a time limit for this quiet phase and review it at each update: each hour of delay is an hour the attacker can act.
- Look up attacker infrastructure only through passive sources (threat intelligence platforms, passive DNS, public sandboxes), never directly from your network.
- Use out-of-band communication when the attacker may read email or chat.

Signs that the attacker noticed: activity from new addresses or user agents right after a block, a burst of activity, new accounts or tokens, or cleared logs. Record these in the case timeline. They mark the point where the attacker's behavior changed.
