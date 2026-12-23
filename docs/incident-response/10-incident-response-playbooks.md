# 10. Incident Response Playbooks

This section holds the incident response playbooks and the quick reference matrix. The plays draw on guidance from SOC Cyber WA, SingCERT, ACSC, CISA, and NIST SP 800-61 (Rev. 2 for the phase model, Rev. 3 for CSF 2.0 alignment; see [Appendix C](../appendices/c-ir-framework-alignment.md)).

The goal of this section is to provide repeatable, defensible, and scalable response guidance suitable for homelab environments and small-to-medium security teams.

Each play ends with Real-World Examples: one or more documented incidents of that type, with their CVE IDs and CISA KEV status, the steps of the play that applied, and the reports, advisories, and court records they come from ([references](../references.md#real-world-incident-sources)).

## Playbook Catalog


### 10.1 Endpoint & Host

- [Windows Intrusion Response](playbooks/endpoint-host/windows-intrusion.md)
- [Unix / Linux Intrusion Response](playbooks/endpoint-host/unix-linux-intrusion.md)
- [Windows Malware Detection Response](playbooks/endpoint-host/windows-malware-detection.md)
- [Resource Hijacking (Cryptojacking) Response](playbooks/endpoint-host/resource-hijacking.md)
- [IoT or Embedded Device Compromise Response](playbooks/endpoint-host/iot-embedded-device-compromise.md)

### 10.2 Network-Centric

- [DDoS Attack Response](playbooks/network/ddos-attack.md)
- [Malicious Network Behavior Response](playbooks/network/malicious-network-behavior.md)
- [Large-Scale Compromise Response](playbooks/network/large-scale-compromise.md)
- [Worm Infection Response](playbooks/network/worm-infection.md)
- [Edge Device or VPN Appliance Compromise Response](playbooks/network/edge-device-compromise.md)
- [Rogue or Look-Alike Wireless Access Point Response](playbooks/network/rogue-wireless-access-point.md)

### 10.3 Web, Data & Integrity

- [Website Defacement Response](playbooks/web-data-integrity/website-defacement.md)
- [Information Leakage Response](playbooks/web-data-integrity/information-leakage.md)
- [Trademark Infringement Response](playbooks/web-data-integrity/trademark-infringement.md)
- [Web Application Compromise Response](playbooks/web-data-integrity/web-application-compromise.md)
- [GenAI Tool Incident Response](playbooks/web-data-integrity/genai-tool-incident.md)

### 10.4 Social Engineering, Fraud & Email

- [Social Engineering Response](playbooks/social-engineering-email/social-engineering.md)
- [Employee / Collaborator Phishing Response](playbooks/social-engineering-email/employee-collaborator-phishing.md)
- [Customer Phishing Response](playbooks/social-engineering-email/customer-phishing.md)
- [Business Email Compromise (BEC) Response](playbooks/social-engineering-email/business-email-compromise-bec.md)
- [Scam Response](playbooks/social-engineering-email/scam.md)

### 10.5 Ransomware & Extortion

- [Ransomware Response](playbooks/ransomware-extortion/ransomware.md)
- [Blackmail / Extortion Response](playbooks/ransomware-extortion/blackmail-extortion.md)
- [Backup or Hypervisor Compromise Response](playbooks/ransomware-extortion/backup-hypervisor-compromise.md)
- [Destructive Attack (Wiper) Response](playbooks/ransomware-extortion/destructive-wiper-attack.md)

### 10.6 Mobile, Insider & Third-Party

- [Smartphone Malware Response](playbooks/mobile-insider-third-party/smartphone-malware.md)
- [Insider Abuse Response](playbooks/mobile-insider-third-party/insider-abuse.md)
- [Third-Party Compromise Response](playbooks/mobile-insider-third-party/third-party-compromise.md)
- [Red Team Detection Response](playbooks/mobile-insider-third-party/red-team-detection.md)
- [Lost or Stolen Device Response](playbooks/mobile-insider-third-party/lost-stolen-device.md)
- [Malicious Software Update or Package Response](playbooks/mobile-insider-third-party/malicious-software-update.md)
- [Source Code Repository or CI/CD Pipeline Compromise Response](playbooks/mobile-insider-third-party/source-code-pipeline-compromise.md)

### 10.7 Vulnerability & Exposure Management

- [Critical Vulnerability Prioritization (CTI-Driven)](playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md)

### 10.9 Physical & Environmental

Numbered 10.9 so the Quick Reference Matrix keeps its 10.8 number.

- [Facility / Environmental Incident Response](playbooks/physical-environmental/facility-environmental.md)

### 10.10 Identity & Access

- [Customer Account Takeover (Credential Stuffing) Response](playbooks/identity-access/customer-account-takeover.md)
Numbered 10.10 for the same reason as 10.9.

- [Identity Provider Compromise Response](playbooks/identity-access/identity-provider-compromise.md)
- [Session Token Theft Response](playbooks/identity-access/session-token-theft.md)

### 10.11 Cloud & Internet Infrastructure

Numbered 10.11 for the same reason as 10.9.

- [Cloud Account or Storage Exposure Response](playbooks/cloud-infrastructure/cloud-account-storage-exposure.md)
- [Domain or DNS Hijack Response](playbooks/cloud-infrastructure/domain-dns-hijack.md)
- [Certificate Authority Compromise or Certificate Expiry Outage Response](playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md)

## 10.8 Incident Response Quick Reference Matrix

This matrix provides a rapid reference for incident handlers. Each row highlights an IRM type, a common trigger, the first immediate response, and the escalation path.

| Incident Type | Trigger/Indicator | First Response | Escalation Contact |
|---|---|---|---|
| [Backup or Hypervisor Compromise](playbooks/ransomware-extortion/backup-hypervisor-compromise.md) | Backups deleted or retention changed, many VMs stopped, unknown hypervisor sign-ins | Protect intact backup copies, limit management to the management network | IR Lead / Infrastructure Owner / SOC |
| [Blackmail/Extortion](playbooks/ransomware-extortion/blackmail-extortion.md) | Threatening email or demand | Escalate to exec/legal, preserve evidence | Exec / Legal / Law Enforcement |
| [Business Email Compromise](playbooks/social-engineering-email/business-email-compromise-bec.md) | Unusual payment request | Disable account, block rules, contact bank | SOC / Exec / Legal / Finance |
| [CA Compromise or Certificate Expiry](playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md) | Certificates nobody requested, CA key access, or many services failing on certificate errors | Compromise: stop the CA and revoke. Expiry: renew by business impact | PKI Owner / SOC / IR Lead |
| [Cloud Account or Storage Exposure](playbooks/cloud-infrastructure/cloud-account-storage-exposure.md) | Exposed access key notice, public bucket, unexpected compute or cost | Deactivate the key or remove public access, keep the provider quarantine | Cloud Admin / SOC / IR Lead |
| [Critical Vulnerability Prioritization](playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) | CTI reports, vuln scans | Triage vulnerabilities, assign SLA | SOC / Vulnerability Mgmt. |
| [Customer Account Takeover](playbooks/identity-access/customer-account-takeover.md) | Failed customer sign-ins from many addresses, new-device successes, customer reports | Challenge and rate-limit sign-ins, lock accounts with a correct password | Application Owner / SOC / Customer Support |
| [Customer Phishing](playbooks/social-engineering-email/customer-phishing.md) | Customer reports phishing emails | Request domain takedown, notify customers | SOC / Comms |
| [DDoS](playbooks/network/ddos-attack.md) | Traffic spikes, service outage | Contact ISP, apply traffic filtering | Network Ops / ISP |
| [Destructive Attack (Wiper)](playbooks/ransomware-extortion/destructive-wiper-attack.md) | Hosts that fail to boot, overwritten data, a ransom note with no working contact | Disable the deployment path, disconnect segments and backups | IR Lead / Exec / Law Enforcement |
| [Domain or DNS Hijack](playbooks/cloud-infrastructure/domain-dns-hijack.md) | Unticketed DNS or registrar changes, unexpected certificate for your domain | Secure registrar and DNS accounts, set records back, revoke attacker certificates | Network Ops / SOC / Registrar / Legal |
| [Edge Device or VPN Appliance](playbooks/network/edge-device-compromise.md) | Exploited-in-the-wild advisory or KEV entry for your appliance, unknown files or outbound traffic on it | Copy logs and configuration, take management off the internet, disable the bind account | Network Ops / SOC / IR Lead |
| [Employee Phishing](playbooks/social-engineering-email/employee-collaborator-phishing.md) | User clicked link, suspicious mail | Quarantine mail, reset account | SOC / IT Support |
| [Facility / Environmental](playbooks/physical-environmental/facility-environmental.md) | Water, suppression discharge, power or cooling loss | Keep people out, cut power, fail over | Facilities / IR Lead / Exec |
| [GenAI Tool Incident](playbooks/web-data-integrity/genai-tool-incident.md) | Sensitive data in an unapproved AI tool, agent actions nobody asked for | Export prompts and tool calls, disable agent tools, revoke exposed secrets | SOC / IR Lead / AI System Owner / Legal |
| [Identity Provider Compromise](playbooks/identity-access/identity-provider-compromise.md) | Password spray, MFA prompt floods, correct password from unknown source | Find accounts with a correct password, revoke sessions | SOC / Identity Admin / IR Lead |
| [Information Leakage](playbooks/web-data-integrity/information-leakage.md) | Data posted online or shared | Takedown request, revoke access | SOC / Legal / Comms |
| [Insider Abuse](playbooks/mobile-insider-third-party/insider-abuse.md) | Suspicious user activity | Restrict access, investigate | SOC / HR / Legal |
| [IoT or Embedded Device](playbooks/endpoint-host/iot-embedded-device-compromise.md) | A camera, printer, board computer, or controller that scans, floods, or calls unknown hosts | Quarantine the port or VLAN, copy logs before reboot, find the entry point | Network Ops / SOC / Device Owner |
| [Large Scale Compromise](playbooks/network/large-scale-compromise.md) | Multiple hosts compromised | Segment network, disable accounts | SOC / IR Lead / Exec |
| [Lost or Stolen Device](playbooks/mobile-insider-third-party/lost-stolen-device.md) | User reports a lost or stolen laptop, phone, or drive | Record encryption status, revoke sessions, MDM lock then wipe | IT Support / SOC / Legal |
| [Malicious Network Behavior](playbooks/network/malicious-network-behavior.md) | IDS/IPS alerts, abnormal traffic | Block malicious IPs, capture PCAP | SOC / Threat Intel |
| [Malicious Software Update or Package](playbooks/mobile-insider-third-party/malicious-software-update.md) | Advisory of a malicious release, trusted software misbehaving after an update | Stop installs, find affected systems, revoke secrets they could read | SOC / IR Lead / Development Lead / Vendor |
| [Ransomware](playbooks/ransomware-extortion/ransomware.md) | Ransom note, encrypted files | Isolate network shares, disable access | SOC / Exec / Law Enforcement |
| [Red Team Detection](playbooks/mobile-insider-third-party/red-team-detection.md) | Unexpected penetration test activity | Confirm scope, monitor activity | SOC / IR Lead |
| [Resource Hijacking](playbooks/endpoint-host/resource-hijacking.md) | Sustained CPU or GPU load, mining pool traffic, unrequested containers or cloud cost | Find the workload and its entry point, isolate the host, stop pool traffic | SOC / System Owner / Cloud Admin |
| [Rogue Wireless Access Point](playbooks/network/rogue-wireless-access-point.md) | Controller alert for an unknown access point or your network name from an unapproved BSSID | Shut the switch port or locate the device, change exposed credentials | Network Ops / SOC / Facilities |
| [Scam](playbooks/social-engineering-email/scam.md) | Reports of fraudulent messages | Block accounts, notify users | SOC / Legal / Comms |
| [Session Token Theft](playbooks/identity-access/session-token-theft.md) | Anomalous token or AiTM alert, infostealer on a device | Revoke sessions and refresh tokens, remove the malware | SOC / Identity Admin / IR Lead |
| [Smartphone Malware](playbooks/mobile-insider-third-party/smartphone-malware.md) | Unusual mobile behavior, reports | Isolate device (airplane/Faraday) | Mobile Admin / Forensics |
| [Social Engineering](playbooks/social-engineering-email/social-engineering.md) | Suspicious calls/emails | Terminate contact, report internally | SOC / HR / Exec |
| [Source Code or CI/CD Pipeline](playbooks/mobile-insider-third-party/source-code-pipeline-compromise.md) | Secret pushed to a repository, unreviewed workflow change, compromised action or runner | Revoke exposed secrets and pipeline tokens, stop releases | Engineering Lead / SOC / IR Lead |
| [Third Party Compromise](playbooks/mobile-insider-third-party/third-party-compromise.md) | Vendor breach notification | Suspend access, contact vendor | SOC / Vendor Mgmt. |
| [Trademark Infringement](playbooks/web-data-integrity/trademark-infringement.md) | Unauthorized logo/domain use | File takedown request | Legal / SOC |
| [Unix/Linux Intrusion](playbooks/endpoint-host/unix-linux-intrusion.md) | Unknown accounts/files, suspicious processes | Isolate host, collect logs | SOC / Forensics |
| [Web Application Compromise](playbooks/web-data-integrity/web-application-compromise.md) | Injection alerts accepted, web server starting a shell, new script files | Preserve logs, disable the vulnerable function | SOC / App Owner / IR Lead |
| [Website Defacement](playbooks/web-data-integrity/website-defacement.md) | Altered web pages, defaced content | Take site offline, restore from backup | Web Admin / Comms |
| [Windows Intrusion](playbooks/endpoint-host/windows-intrusion.md) | Unusual logins, Event Log anomalies | Capture volatile memory, isolate system | SOC / Forensics |
| [Windows Malware Detection](playbooks/endpoint-host/windows-malware-detection.md) | AV/EDR alerts, unusual processes | Isolate host, run AV scan | SOC / Forensics |
| [Worm Infection](playbooks/network/worm-infection.md) | Rapid spread, high network traffic | Isolate infected hosts, disable network ports | SOC / IR Lead |

**Operational Guidance:** Use this matrix during the first 15–30 minutes of incident handling to prevent analysis paralysis and ensure timely escalation.
