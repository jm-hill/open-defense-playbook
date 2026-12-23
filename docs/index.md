# Open Defense Playbook

A consolidated reference for cyber defense concepts, methodologies, and incident response, tested in a lab environment. Start with [Purpose and Scope](foundations/01-purpose-and-scope.md) for audience and assumptions.

It is written for a person doing a process for the first time, with no mentor available to ask: the decisions come first, and each step should be clear on the first read.

**In an active incident?** Go straight to the [Quick Reference Matrix](incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix), then rate it with the [Severity & Impact Matrix](appendices/b-severity-impact-matrix.md).

## Part I: Foundations

1. [Purpose and Scope](foundations/01-purpose-and-scope.md)
2. [Core Security Principles](foundations/02-core-security-principles.md): CIA triad, design principles, control-to-principle mapping, systems thinking
3. [Threat Landscape Overview](foundations/03-threat-landscape.md): actor types, motivation and capability
4. [Cryptography & Data Protection](foundations/04-cryptography-and-data-protection.md): data states, techniques, retired protocols, decision guide, PKI
5. [Threat Modeling Frameworks](foundations/05-threat-modeling-frameworks.md): STRIDE, Kill Chain, ATT&CK, incident taxonomy
6. [Human Factors & Governance](foundations/06-human-factors-and-governance.md): human risk, culture, access control, RBAC matrix

## Part II: Defense

7. [Network & System Protection](defense/07-network-and-system-protection.md)
8. [Monitoring, Detection, and Logging](defense/08-monitoring-detection-and-logging.md)
11. [Kill Chain → Defensive Control Mapping](defense/11-kill-chain-control-mapping.md)
12. [Automation & SOAR Opportunities](defense/12-automation-and-soar.md)

## Part III: Incident Response

9. [Incident Response Framework](incident-response/09-incident-response-framework.md): six-phase lifecycle, preparation checklist, containment timing
10. [Incident Response Playbooks](incident-response/10-incident-response-playbooks.md): catalog and quick reference matrix

| Category | Playbooks |
|---|---|
| 10.1 Endpoint & Host | [Windows Intrusion](incident-response/playbooks/endpoint-host/windows-intrusion.md) · [Unix/Linux Intrusion](incident-response/playbooks/endpoint-host/unix-linux-intrusion.md) · [Windows Malware](incident-response/playbooks/endpoint-host/windows-malware-detection.md) · [Resource Hijacking](incident-response/playbooks/endpoint-host/resource-hijacking.md) · [IoT or Embedded Device](incident-response/playbooks/endpoint-host/iot-embedded-device-compromise.md) |
| 10.2 Network-Centric | [DDoS](incident-response/playbooks/network/ddos-attack.md) · [Malicious Network Behavior](incident-response/playbooks/network/malicious-network-behavior.md) · [Large-Scale Compromise](incident-response/playbooks/network/large-scale-compromise.md) · [Worm Infection](incident-response/playbooks/network/worm-infection.md) · [Edge Device or VPN Appliance](incident-response/playbooks/network/edge-device-compromise.md) · [Rogue Wireless Access Point](incident-response/playbooks/network/rogue-wireless-access-point.md) |
| 10.3 Web, Data & Integrity | [Website Defacement](incident-response/playbooks/web-data-integrity/website-defacement.md) · [Information Leakage](incident-response/playbooks/web-data-integrity/information-leakage.md) · [Trademark Infringement](incident-response/playbooks/web-data-integrity/trademark-infringement.md) · [Web Application Compromise](incident-response/playbooks/web-data-integrity/web-application-compromise.md) · [GenAI Tool Incident](incident-response/playbooks/web-data-integrity/genai-tool-incident.md) |
| 10.4 Social Engineering, Fraud & Email | [Social Engineering](incident-response/playbooks/social-engineering-email/social-engineering.md) · [Employee Phishing](incident-response/playbooks/social-engineering-email/employee-collaborator-phishing.md) · [Customer Phishing](incident-response/playbooks/social-engineering-email/customer-phishing.md) · [BEC](incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md) · [Scam](incident-response/playbooks/social-engineering-email/scam.md) |
| 10.5 Ransomware & Extortion | [Ransomware](incident-response/playbooks/ransomware-extortion/ransomware.md) · [Blackmail/Extortion](incident-response/playbooks/ransomware-extortion/blackmail-extortion.md) · [Backup or Hypervisor Compromise](incident-response/playbooks/ransomware-extortion/backup-hypervisor-compromise.md) · [Destructive Attack (Wiper)](incident-response/playbooks/ransomware-extortion/destructive-wiper-attack.md) |
| 10.6 Mobile, Insider & Third-Party | [Smartphone Malware](incident-response/playbooks/mobile-insider-third-party/smartphone-malware.md) · [Insider Abuse](incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) · [Third-Party Compromise](incident-response/playbooks/mobile-insider-third-party/third-party-compromise.md) · [Red Team Detection](incident-response/playbooks/mobile-insider-third-party/red-team-detection.md) · [Lost or Stolen Device](incident-response/playbooks/mobile-insider-third-party/lost-stolen-device.md) · [Malicious Software Update or Package](incident-response/playbooks/mobile-insider-third-party/malicious-software-update.md) · [Source Code or CI/CD Pipeline](incident-response/playbooks/mobile-insider-third-party/source-code-pipeline-compromise.md) |
| 10.7 Vulnerability Management | [Critical Vulnerability Prioritization](incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) |
| 10.9 Physical & Environmental | [Facility / Environmental](incident-response/playbooks/physical-environmental/facility-environmental.md) |
| 10.10 Identity & Access | [Identity Provider Compromise](incident-response/playbooks/identity-access/identity-provider-compromise.md) · [Session Token Theft](incident-response/playbooks/identity-access/session-token-theft.md) · [Customer Account Takeover](incident-response/playbooks/identity-access/customer-account-takeover.md) |
| 10.11 Cloud & Internet Infrastructure | [Cloud Account or Storage Exposure](incident-response/playbooks/cloud-infrastructure/cloud-account-storage-exposure.md) · [Domain or DNS Hijack](incident-response/playbooks/cloud-infrastructure/domain-dns-hijack.md) · [CA Compromise or Certificate Expiry](incident-response/playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md) |

## Part IV: Program

13. [Policies & Organizational Integration](program/13-policies-and-organizational-integration.md)
14. [Metrics, Governance, and Continuous Improvement](program/14-metrics-governance-continuous-improvement.md)
15. [Specialized Environments](program/15-specialized-environments.md)
16. [Executive Summary](program/16-executive-summary.md)
17. [Business Continuity & Disaster Recovery](program/17-business-continuity-and-disaster-recovery.md)

## Assessment & Audit

How to assess or audit an environment against a requirement and report the results: [audits, assessments, and tests compared](assessment-audit/assessment-types.md), an [engagement runbook](assessment-audit/audit-engagement.md) including SOC report review, [preparing for an outside audit](assessment-audit/audit-readiness.md), [writing findings and briefing leadership](assessment-audit/findings-and-reporting.md), [rating risks and keeping a risk register](assessment-audit/risk-assessment.md), and a [glossary](assessment-audit/glossary.md). Start with the [overview](assessment-audit/overview.md).

## Investigations (Reference)

Reference material on legal process, examination method, reporting and testimony, open-source investigation, child exploitation cases, and investigator wellness. It does not change the plays or policies above. Start with the [overview](investigations/overview.md).

## Appendices

See the [appendix index](appendices/index.md).

| | |
|---|---|
| [A. Universal IRM Template](appendices/a-universal-irm-template.md) | [G. Continuous Improvement & Metrics](appendices/g-continuous-improvement-metrics.md) |
| [B. Severity & Impact Matrix](appendices/b-severity-impact-matrix.md) | [H. Generative AI in Cybersecurity](appendices/h-generative-ai-in-cybersecurity.md) |
| [C. IR Framework Alignment](appendices/c-ir-framework-alignment.md) | [I. Security Control Frameworks](appendices/i-security-control-frameworks.md) |
| [D. Threat Modeling & Adversary Frameworks](appendices/d-threat-modeling-adversary-frameworks.md) | [J. Application Security Reference](appendices/j-application-security-reference.md) |
| [E. Threat Intelligence Sources](appendices/e-threat-intelligence-sources.md) | [K. Network Defense Reference](appendices/k-network-defense-reference.md) |
| [F. Communications & Notification Templates](appendices/f-communications-templates.md) | [L. ATT&CK Coverage](appendices/l-attack-coverage.md) |
| [M. Evidence Handling & Chain of Custody](appendices/m-evidence-handling.md) | [N. US Legal Considerations for Responders](appendices/n-us-legal-considerations.md) |
| [O. Privacy Law Reference](appendices/o-privacy-law-reference.md) | [P. Operating System Hardening Reference](appendices/p-operating-system-hardening.md) |
| [Q. Glossary](appendices/q-glossary.md) | [R. EU Incident Reporting](appendices/r-eu-incident-reporting.md) |

[References](references.md)
