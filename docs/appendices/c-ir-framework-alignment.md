# Appendix C: Incident Response Framework Alignment

This appendix maps the playbook's lifecycle, templates, and severity scale to the four government sources it draws on: NIST, CISA, the Australian Cyber Security Centre (ACSC), and SingCERT. Use it to audit a play against the source or to explain the playbook to someone who already works from one of them.

## C.1 NIST SP 800-61 (Rev. 2 and Rev. 3)

Rev. 2 (2012) is the source of this playbook's phase-based lifecycle. Rev. 3 (2025) supersedes it and drops the phase model: incident response becomes part of cybersecurity risk management and is described through the six CSF 2.0 Functions. In Rev. 3, Govern, Identify, and Protect cover preparation; Detect, Respond, and Recover cover the incident itself; and the Improvement category under Identify carries lessons learned forward.

The six-phase model stays because a responder at 2 a.m. needs an ordered sequence, and CSF Functions are outcomes that run concurrently. The table shows where each phase sits in both revisions, so a play written in phases can be audited against Rev. 3.

| Playbook phase | SP 800-61 Rev. 2 phase | CSF 2.0 Function and categories (Rev. 3) |
|---|---|---|
| 1. Preparation | Preparation | Govern (GV.OC organizational context, GV.RM risk management strategy, GV.RR roles, responsibilities, and authorities, GV.PO policy, GV.OV oversight, GV.SC supply chain risk management); Identify (ID.AM asset management, ID.RA risk assessment); Protect (PR.AA identity management, authentication, and access control, PR.AT awareness and training, PR.DS data security, PR.PS platform security, PR.IR technology infrastructure resilience) |
| 2. Identification | Detection & Analysis | Detect (DE.CM continuous monitoring, DE.AE adverse event analysis); Respond (RS.MA incident management: triage, categorization, escalation) |
| 3. Containment | Containment, Eradication & Recovery | Respond (RS.MI incident mitigation, RS.AN incident analysis, RS.CO incident response reporting and communication) |
| 4. Remediation (Eradication) | Containment, Eradication & Recovery | Respond (RS.MI incident mitigation) |
| 5. Recovery | Containment, Eradication & Recovery | Recover (RC.RP incident recovery plan execution, RC.CO incident recovery communication) |
| 6. Lessons Learned | Post-Incident Activity | Identify (ID.IM improvement), feeding back into Govern and Protect |

**Priority ratings.** Rev. 3 is written as a CSF 2.0 Community Profile: Table 2 covers preparation and lessons learned, and Table 3 covers the response itself. Each row gives a priority for incident response. High marks a core incident response activity, Medium one that directly supports a core activity, and Low one that supports it indirectly. Most rows in Table 3 are High. Use the ratings to order preparation work when the [9.3 checklist](../incident-response/09-incident-response-framework.md#93-preparation-checklist) has more open items than time: High rows first. NIST tells each organization to adjust the ratings to its own situation.

**Roles.** Rev. 3 Section 2.2 names the people an incident response capability depends on: leadership, incident handlers (staff, contractors, or on call), technology professionals, legal, public affairs, human resources, physical security, and asset owners. Third parties such as managed security providers and cloud providers can share the work, and the contract sets their share. [13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy) requires a named contact for each.

## C.2 CISA Federal Incident & Vulnerability Response Playbooks

CISA published two playbooks on November 16, 2021, as required by Section 6 of Executive Order 14028: one for incident response and one for vulnerability response. They are written for Federal Civilian Executive Branch agencies, and CISA encourages other organizations to use them to benchmark their own practice.

- **Format.** Each playbook combines illustrated decision trees with step-by-step checklists that CISA states can be adapted to any organization. This playbook uses the same split: the Quick Reference Matrix in [10.8](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix) is the decision layer, and each play's Checklist section is the step layer.
- **Ransomware.** The separate *#StopRansomware Guide* (CISA, FBI, NSA, and MS-ISAC; updated 2023) supplies the response checklist behind the [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) play, including taking a system image and memory capture of a sample of affected devices before recovery.

## C.3 ACSC Cyber Incident Response Plan Guidance

The ACSC, part of the Australian Signals Directorate, publishes guidance and a fill-in template for an organization's Cyber Incident Response Plan. The template's document control table dates its first draft to June 2022.

| ACSC template element | Where this playbook covers it |
|---|---|
| High-level incident response process; detection, investigation, analysis and activation; containment, evidence collection and remediation; recovery; learn and improve | The six-phase lifecycle in [Section 9](../incident-response/09-incident-response-framework.md) |
| Common security incidents and responses; supporting procedures and playbooks | The plays in [Section 10](../incident-response/10-incident-response-playbooks.md) |
| ACSC Incident Categorisation Matrix 2022 (Critical, High, Medium, Low, with thresholds for staff, systems, data, financial, and reputational impact) | [Appendix B](b-severity-impact-matrix.md) uses the same four levels from an impact and likelihood grid |
| Roles and responsibilities, role cards, a 24/7 primary and secondary contact | IR lead authority in [13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy) and each play's Escalation & Communications section |
| Communications, situation report, incident notification and reporting | [Appendix F](f-communications-templates.md) templates |
| Evidence register: who handled each item, when, and identifying details such as hashes | Each play's preservation steps; no shared evidence register form yet |
| Post-incident review, action register | [Section 14](../program/14-metrics-governance-continuous-improvement.md) and [Appendix G](g-continuous-improvement-metrics.md) |

The ACSC guidance sets no fixed testing interval. It suggests review on a schedule (annually or twice a year) and after incidents, exercises, or significant changes. The 13.3 policy requires one tabletop exercise per year.

## C.4 SingCERT

SingCERT is the national CERT run by Singapore's Cyber Security Agency (CSA). Its public resources include an Incident Response Checklist covering preparation, response, and recovery, a collection of incident response playbooks and advisories, and Cyber Aid, its channel for reporting an incident to SingCERT.

SingCERT's [Incident Response Playbooks](https://www.csa.gov.sg/resources/singcert/incident-response-playbooks/) page (last updated June 12, 2026) publishes five documents. The documents carry no individual dates or version numbers.

| SingCERT document | Playbook coverage |
|---|---|
| Playbook for Malware Infection | [Windows Malware Detection](../incident-response/playbooks/endpoint-host/windows-malware-detection.md), [Worm Infection](../incident-response/playbooks/network/worm-infection.md) |
| Ransomware Response Checklist | [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) |
| Playbook for Business Email Compromise | [Business Email Compromise](../incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md) |
| Playbook for Distributed Denial-of-Service | [DDoS Attack](../incident-response/playbooks/network/ddos-attack.md) |
| AWS Cloud IR Playbook | [15.1 AWS-focused IR](../program/15-specialized-environments.md#aws-focused-ir) |

The same page links an infographic on mitigating DDoS attacks. Because the documents are undated, check the page for revisions when reviewing these plays.
