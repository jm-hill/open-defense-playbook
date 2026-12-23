# 11. Kill Chain → Defensive Control Mapping

An attacker has to complete every phase of the Kill Chain to reach an objective. A defender has to break only one. Mapping controls phase by phase turns that asymmetry into a checklist: any row where the detective column is empty is a phase the attacker can pass through without generating a signal. [5.2 Models Used](../foundations/05-threat-modeling-frameworks.md#52-models-used) explains why this playbook uses the Kill Chain for detection planning and ATT&CK for technique-level detail. This section joins the two.

## 11.1 Phase-to-Control Mapping

Tools are named generically first, with open-source or homelab-scale examples in parentheses. ATT&CK tactic IDs come from the Enterprise matrix, v20. Version 20 renamed TA0005 from Defense Evasion to Stealth and split tampering with security tools into a new tactic, TA0112 Defense Impairment. Technique-level mappings for each play are in [Appendix L](../appendices/l-attack-coverage.md). Weaponization happens on attacker infrastructure, so its row is mostly threat intelligence.

| Kill Chain Phase | Preventive Controls | Detective Controls / Data Sources | Example Tools | MITRE ATT&CK Tactic(s) |
|---|---|---|---|---|
| Reconnaissance | Minimize public footprint (no internal hostnames in DNS or certificates where avoidable); rate-limit and geo-filter exposed services | Edge firewall deny logs; web server access logs showing directory enumeration; certificate transparency monitoring for your own domains | NGFW or IPS (UniFi IDS/IPS, OPNsense with Suricata); crt.sh watch | TA0043 Reconnaissance |
| Weaponization | None directly; the work happens off your network | Threat intelligence on tooling and infrastructure aimed at your sector | Threat intel feeds and ISAC reports ([Appendix E](../appendices/e-threat-intelligence-sources.md)); MISP | TA0042 Resource Development |
| Delivery | Email filtering with attachment sandboxing; SPF, DKIM, and DMARC at `p=reject`; web proxy and DNS filtering; WAF on public apps | Mail gateway quarantine logs; DNS query logs for newly registered domains; WAF block logs | Secure email gateway; filtering DNS resolver (Technitium, Pi-hole); WAF (ModSecurity with the OWASP CRS) | TA0001 Initial Access |
| Exploitation | Patching on the SLAs in [Section 14](../program/14-metrics-governance-continuous-improvement.md); MFA on every external login; application allowlisting; macro blocking | EDR process-creation telemetry (Office or browser spawning a shell); authentication failure spikes; IDS exploit signatures | EDR or HIDS (Wazuh, Sysmon); NIDS (Suricata, Snort) | TA0002 Execution, TA0004 Privilege Escalation |
| Installation | Least privilege so users cannot write to system paths; host hardening baselines ([12.1](12-automation-and-soar.md#121-baseline-configuration-automation)); signed-driver enforcement | New services, scheduled tasks, Run keys, cron entries, and systemd units; file integrity monitoring on system paths | Sysmon (Event IDs 1, 11, 13); Wazuh FIM; auditd; osquery | TA0003 Persistence, TA0005 Stealth, TA0112 Defense Impairment |
| Command & Control | Default-deny egress; outbound proxy for web traffic; block direct-to-IP and uncategorized domains | Beaconing at fixed intervals; long-lived connections to rare destinations; DNS tunneling (high-entropy subdomains, TXT volume) | NetFlow analysis (Zeek); DNS query logs; IDS C2 signatures | TA0011 Command and Control |
| Actions on Objectives | Network segmentation; data loss prevention; immutable or offline backups; separate admin accounts | Large outbound transfers; mass file renames or encryption; access to file shares outside normal hours; new admin group members | SIEM correlation (Wazuh, Elastic); DLP; backup integrity alerts | TA0008 Lateral Movement, TA0009 Collection, TA0010 Exfiltration, TA0040 Impact |

## 11.2 Coverage Gaps

The weakest rows are the ones where detection depends on data this playbook does not yet collect. [8.3 Detection Gaps and Blind Spots](08-monitoring-detection-and-logging.md#83-detection-gaps-and-blind-spots) lists the general causes. These are the specific ones by phase.

**Weaponization: no internal visibility.** Nothing on the network sees an attacker build a payload. The only lever is threat intelligence, and in a small environment that means a few free feeds that are rarely tuned to the organization. Closing it: subscribe to the ISAC or CISA advisories that match the sector, and turn each relevant advisory into a detection or a patch ticket within one business day.

**Command & Control: encrypted traffic.** Most C2 now runs over HTTPS to cloud services the organization also uses, so payload signatures do not fire. Closing it: collect connection metadata (Zeek conn and ssl logs, or firewall flow logs) and alert on beacon timing, JA4 or JA3 fingerprints, and first-seen destinations. This works without TLS inspection.

**Installation: Linux and container hosts.** Windows has Sysmon and a mature rule set. Linux hosts and container nodes usually have neither auditd rules nor file integrity monitoring configured, and a container that is redeployed destroys its own evidence. Closing it: deploy auditd with a published baseline rule set on every Linux host, add FIM on `/etc`, `/usr/local/bin`, and systemd unit directories, and ship container runtime logs off the node.

**Actions on Objectives: slow exfiltration.** Volume thresholds catch a 40 GB transfer. They miss 200 MB a day to a cloud storage account. Closing it: baseline outbound bytes per host per destination category and alert on a sustained shift, and alert on any new cloud storage domain contacted by a server.

**Reconnaissance: low signal-to-noise.** Every internet-facing address is scanned constantly. Alerting on scans buries analysts. Closing it: log scans without alerting, and alert only when a scanning source later appears in an authentication or application log.
