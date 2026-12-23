# 8. Monitoring, Detection, and Logging

## 8.1 Logging Strategy

A logging strategy defines what data is collected, where it is stored, and how long it is retained. Logs are the foundation for detection, incident response, forensics, and compliance. In practice, organizations must balance completeness with storage, performance, and privacy considerations.

### What to log

Key log sources typically include:

- Network devices (firewalls, routers, switches)

- Endpoints and servers (authentication events, process execution, file changes)

- Applications (errors, access logs, API usage)

- Cloud platforms (IAM activity, resource changes, audit logs)

Priority should be given to authentication events, privilege changes, network connections, and system configuration changes, as these frequently appear in intrusion timelines.

**Named file streams on Windows.** An NTFS file can carry named streams (alternate data streams) next to its visible content, and Explorer and `dir` report only the visible content's size. Sysmon event 15 (FileCreateStreamHash) records each named stream when it is created, with a hash of the file and a hash of the stream. Collect it with Sysmon process creation (event 1). Browsers write a `Zone.Identifier` stream, the Mark of the Web, on each downloaded file. It holds the security zone (`ZoneId=3` is the Internet) and, from current browsers, the download address (`HostUrl`) and the page it came from (`ReferrerUrl`). Read it with `Get-Content <file> -Stream Zone.Identifier`. When tracing how a file arrived, a file from outside the network with no `Zone.Identifier` had it removed (Unblock-File, the Unblock box in Properties, or an attacker who wants to avoid SmartScreen and Office Protected View) or came by a route that does not write it, such as some archive tools, removable media, or a network share. [Forensic Methodology](../investigations/forensic-methodology.md) lists streams with the other data-hiding methods.

### Flow records

A flow record summarizes one connection: the source and destination addresses and ports, the protocol, the bytes and packets, the start and end times, and the interfaces it used. It carries no content. Routers and firewalls export flow records as NetFlow v9 or IPFIX (RFC 7011) to a collector, and many gateways also keep a short flow history of hours to a day in their own interface. Flow records answer the scope question of an investigation, which host talked to which address and when, long after the gateway's own history is gone. They also show beaconing, exfiltration volumes, and connections to mining pools or command-and-control servers when the payload is encrypted.

Check four things before an investigation depends on flow records:

- **What the exporter meters.** Some gateways export only flows that cross the internet link. They route traffic between internal networks but never export it, so lateral movement is missing. Compare a sample from the collector with the device's own flow view, and include pairs of internal addresses in the sample. If the device has a flow API, a job that reads it on a schedule can fill the gap. Traffic that a switch forwards inside one network never reaches the gateway, so only a sensor on a mirror port records it.
- **Sampling.** An exporter that sees 1 packet in N can miss a short connection completely: one DNS query, a small beacon, or the first packets of an exploit. Use unsampled export where the device can carry it, and compare the device's CPU load before and after the change. Some devices refuse a rate of 1 and turn sampling off with a separate mode setting.
- **Inherited settings.** An export setting left by a retired sensor keeps its old collector address, sampling rate, and list of networks. Read every field before you turn the export on again.
- **Who can read them.** Flow records show the behavior of every device on the network, including personal phones and family devices. Limit queries to the people who investigate, and keep them away from automated agents that send what they read to an outside service ([H.4.3](../appendices/h-generative-ai-in-cybersecurity.md#h43-data-leakage-and-insecure-model-usage)).

Keep the records long enough to reach back past the usual detection delay. Thirty days is a practical minimum. At the start of an investigation, export the related records with a hash to the evidence store ([Appendix M](../appendices/m-evidence-handling.md)), because the collector deletes them on its schedule. An attacker on the exporting device can stop or change the export, so flow records are a second view, not proof that nothing happened.

Use this procedure to add a flow source:

1.  Make a backup of the export settings of the device.

2.  Read each setting: the collector address and port, the sampling rate and mode, and the list of networks.

3.  Set the collector to accept flow packets only from the address of the device.

4.  Start the export with the sampling that you selected.

5.  Make sure that the records show the expected sampling rate.

6.  In the flow view of the device, select ten flows, with internal pairs and internet pairs.

7.  Find each of the ten flows in the collector.

    If the collector has no internal pair, the device exports only internet flows. Record this as a gap.

8.  Measure the record volume for 24 hours, and compare it with the storage limit.

9.  Compare the CPU load of the device before and after the change.

10. Add an alert for a collector that gets no flow record for 6 hours.

11. Give query access only to the people who investigate.


### Where logs live

Logs should be centralized whenever possible to prevent tampering and to enable correlation across systems. Common approaches include:

- Centralized log servers

- SIEM platforms

- Cloud-native logging services

Centralization supports faster investigations and reduces reliance on individual system availability during incidents.

A shipper that sends logs to cloud object storage must retry. Services such as Backblaze B2 return HTTP 503 (and sometimes 408 or 429) as routine load shedding, and their documentation tells clients to retry, after a failed upload with a new upload URL. A shipper that keeps a local queue loses no data when it gives up at the first error, but its health check reports a failure on a share of runs, and false alarms teach people to ignore the check. Retry each call a few times with a growing wait, follow a `Retry-After` header, and report a failure only after the last retry.

Test each new log source with a live event, and make sure that the event arrives at the collector. A setting that reads back correctly can still send nothing. On a UniFi gateway, the remote syslog setting has a destination mode. With "UniFi Controller" (API field `this_controller: true`), the gateway keeps its logs and does not use the remote address. A collector received nothing from such a gateway for two days. Also add an alert for a source that stops, for example no line from the gateway in six hours.

A journal forwarder can send the full history of the host on its first start. `systemd-netlogd` with no saved position can send weeks of old lines from one host. Write the current position to its state file, then restart it:

```bash
C=$(journalctl -n 0 --show-cursor -q | sed -n 's/^-- cursor: //p')
printf 'LAST_CURSOR=%s\n' "$C" | sudo tee /var/lib/systemd/journal-netlogd/state
sudo systemctl restart systemd-netlogd
```

### Retention considerations

Log retention policies must account for:

- Incident investigation timelines

- Regulatory, legal, and contractual requirements

- Storage constraints

Short retention windows increase the risk of losing evidence, while overly long retention can increase cost and complexity. Retention should be risk-based and aligned with organizational needs.

### Protecting the monitoring stack

The monitoring servers hold credentials for the systems they watch and the record an investigator needs, so attackers look for them.

- **Grafana.** Each data source stores the credentials Grafana uses to query it, and a Grafana administrator can query every data source. Change the `admin` password at first sign-in, leave anonymous access off (`[auth.anonymous] enabled = false`, the default), and give each data source a read-only account. Keep Grafana patched: CVE-2021-43798 let anyone without an account read files from the Grafana server through `/public/plugins/<plugin-id>/` in versions 8.0.0-beta1 through 8.3.0, and CISA lists it as known exploited. The fixed versions are 8.0.7, 8.1.8, 8.2.7, and 8.3.1.
- **Prometheus and exporters.** They answer anyone who can reach them unless a web configuration file (`--web.config.file`, Prometheus 2.24.0 and later) sets TLS and basic authentication. Anyone who reaches the Prometheus endpoint can read every stored series. Limit the ports by firewall to the Prometheus server and the dashboard host, and put TLS and authentication on exporters that leave the management network.
- **Syslog.** UDP syslog has no sender authentication, so any host on the network can write lines that look like they came from another host. Use syslog over TLS (RFC 5425) between collectors and the log server where both ends support it, and record the receiving interface with each line.
- **SNMP.** Versions 1 and 2c send the community string in clear text. Use SNMPv3 with authentication and encryption, or turn SNMP off ([K.8](../appendices/k-network-defense-reference.md)).

## 8.2 Detection Capabilities

Detection transforms raw logs into actionable security signals. Modern environments rely on multiple detection layers rather than a single tool.

### SIEM (Security Information and Event Management)

SIEM platforms aggregate logs from across the environment and apply correlation rules to identify suspicious patterns. They are especially effective for:

- Identifying lateral movement

- Detecting anomalous authentication behavior

- Correlating low-severity events into meaningful alerts

**Sigma rules.** Sigma is an open, vendor-neutral format for SIEM detection rules, written in YAML. A rule names the log source (for example `product: windows`, `category: process_creation`), the field values to match, a condition, a severity level, and ATT&CK tags such as `attack.t1003.001`. The SigmaHQ repository holds more than 3,000 community-reviewed rules under the Detection Rule License 1.1, and the `sigma` command-line tool converts them to a SIEM's own query language:

```bash
pip install sigma-cli
sigma plugin list                           # the SIEM backends available
sigma plugin install splunk                 # one backend per SIEM
sigma convert -t splunk -p sysmon rules/windows/process_creation/
```

The `-p` option names a processing pipeline, which maps Sigma's generic field names to the names the log source uses. A converted rule that matches nothing usually has the wrong pipeline. Write a new rule in Sigma when a play needs one, so the rule moves with the playbook if the SIEM changes.

### EDR (Endpoint Detection and Response)

EDR provides deep visibility into endpoint behavior, including process execution, memory activity, and persistence mechanisms. EDR tools are critical for:

- Detecting malware and ransomware

- Identifying post-exploitation activity

- Enabling rapid containment through host isolation

### IDS alerts

Intrusion Detection Systems monitor network traffic for known attack signatures or anomalous behavior. IDS is particularly useful for:

- Detecting reconnaissance and exploitation attempts

- Monitoring east–west traffic in segmented networks

- Supporting Kill Chain–based detection strategies

### Threat intelligence enrichment

Threat intelligence enhances detection by adding context. Enrichment can include:

- Known malicious IPs or domains

- Indicators of compromise (IOCs)

- Adversary tactics and techniques (MITRE ATT&CK)

When combined with internal telemetry, threat intelligence improves prioritization and reduces false positives.

### Deception: honeytokens and canaries

A honeytoken is a credential, file, or address that no legitimate user or process ever touches, so any use of one is an alert with almost no false positives. Examples: an AWS access key in a file on a file server, a document named for a sensitive project, a DNS name in an old configuration file, a fake user account in Active Directory that nobody signs in to.

- **Canarytokens** (Thinkst) makes these for free at canarytokens.org. Token types include AWS API keys, Kubeconfig files, Word and PDF documents, Windows folders, DNS names, and web images. Each one alerts when it is used or opened. The hosted service sends every alert through canarytokens.org, and a careful attacker can recognize its tokens. For tokens that must not look like canaries, run the open source server yourself (`thinkst/canarytokens-docker`, BSD-3-Clause), which needs an internet-facing Docker host and a domain whose name servers point at that host.
- **OpenCanary** (Thinkst, BSD-3-Clause) is a small honeypot that pretends to be network services such as SSH, SMB, FTP, and HTTP, and logs every connection. Put one on each internal network segment. Nothing should connect to it, so a connection shows a scan or an attacker who is looking around.

Rules for placement:

- Put each token where an attacker searches and staff do not: backup folders, scripts, old configuration files, and password-manager exports.
- Record every token, its location, and its trigger in a register, so the alert can be traced to a place quickly and an old token is removed when its host is retired.
- Send token alerts to the same queue as other high-severity alerts, and test each one once after placement.

## 8.3 Detection Gaps and Blind Spots

No monitoring strategy is complete without acknowledging its limitations. Detection gaps often arise from technical, architectural, or human factors.

Common blind spots include:

- Unlogged or misconfigured systems

- Encrypted traffic without inspection or metadata analysis

- Shadow IT and unmanaged devices

- Cloud misconfigurations and API abuse

- Alert fatigue leading to missed signals

- Attacks that use the system's own programs (living off the land). A signed Windows program such as `certutil`, `mshta`, or `rundll32`, or a Linux program run through `sudo`, raises no malware alert. The LOLBAS project (lolbas-project.github.io) lists Microsoft-signed programs with the abuse each allows. GTFOBins (gtfobins.org) does the same for Unix programs, and marks which abuses work through `sudo` or a SUID bit. Detection for these needs a rule that combines the program with an unusual parent process, argument, or network connection. A rule on the program name alone fires on normal administration

- Collectors that stop without going down: a hung exporter or an expired API token leaves the last value or an empty panel, which reads as quiet

- Repair jobs that correct a fault and report nothing. An hourly `mount -a` kept the network shares mounted for months and hid a boot order fault

- Failure messages that go nowhere. A hypervisor sent each backup failure to a mail target with no recipient. Thus nobody knew about two backups that did not occur

- Queries that do not show a type of record. A firewall's flow API gives blocked flows only to a query with a blocked filter. A block monitor with the default query found no block for days

- Flow exporters that meter only one link. A gateway exported only the flows that crossed its internet link, so traffic between internal networks never reached the collector ([Flow records](#flow-records))

- Security components set to fail open. A bouncer, a WAF, or an authorization check that lets traffic through when its decision source is down keeps the sites up and stops protecting them, and no user sees an error. The CrowdSec bouncer plugin for Traefik, for example, blocks traffic after failed updates by default, and the value `-1` for `updateMaxFailure` makes it never block. When you choose fail open for availability, add an alert on the health of the decision source, at the priority of the sites that the component protects

Test each alert path from end to end one time. Cause a failure, and make sure that the message comes to a person. Monitor each backup by the age of its newest copy, not only by the status of the job. The age also shows a job that did not start, for example because its host was off.

Before you use a query for detection, make sure that it shows one record of the type that you must see. For a firewall, cause one block and find it with the query.

Alert on missing data as well as on failed checks. A Prometheus `absent()` rule, or a check on the age of the newest sample, catches a collector that still answers but sends nothing new.

Page on what users notice, and keep the causes for dashboards. Google's *Site Reliability Engineering* book (chapter 6, "Monitoring Distributed Systems") separates symptoms (what is broken) from causes (why), and names four signals to watch on every service: latency, traffic, errors, and saturation. Its paging rules: every page needs an action, and a page that only merits a fixed, robotic response should not be a page. A security alert follows the same test: if the response is always "close as expected," tune or remove the rule.

Make each repair job report each repair that it does. Then a fault that the job corrects also causes an alert, and someone looks for the cause.

Write each rule for the fault itself, not for a sign that usually comes with it. A rule on the age of the newest archived database log (WAL) fired on an idle primary, which writes no log and so has nothing to archive. The repaired rule fires only when the primary wrote log data in the last hour and none of it was archived. A rule that fires when nothing is wrong teaches people to ignore it.

Detection maturity is not solely about adding tools. It requires continuous tuning, validation, and feedback from real incidents and exercises. Regular testing, threat modeling, and post-incident reviews help identify gaps and improve coverage over time.

![Detection pipeline: logs from network, endpoint, application, identity provider, and cloud sources go to collection, which also raises a missing-data alert when a source goes quiet. Collection feeds correlation and detection rules, which threat intelligence enriches. Rules raise an alert, and triage decides: a true positive goes to response under the Section 9 lifecycle, a false positive goes to tuning. Lessons learned from response also go to tuning, and tuning feeds back into the detection rules.](../assets/images/detection-pipeline.png)

## 8.4 Detection Testing

A detection rule that has never fired on a known event has not been tested. Detection testing runs one ATT&CK technique on a lab host and checks whether the signal a play lists under "Watch for" arrives in the SIEM. [Appendix L](../appendices/l-attack-coverage.md) lists the techniques each play maps, which makes it the test list.

Three rules apply to every test:

- **Test only hosts you own that are set aside for testing,** such as an isolated test network ([15.2](../program/15-specialized-environments.md#152-lab-homelab-security)). The tests run real attacker behavior. Some download tools that antivirus flags, and some change system settings.
- **Run one technique at a time.** Two techniques in one run make it impossible to tell which one caused an alert.
- **Take a snapshot before the test** and revert to it after. The test library's cleanup commands remove what each test is written to remove, and nothing else.

### Before the first test

1. Apply the baseline hardening in [Appendix P](../appendices/p-operating-system-hardening.md) to each test host.
    A test against an unhardened host finds gaps that no detection rule would close.
2. Send a test event from each host and find it in the SIEM.
    On Linux: `logger --udp -n <collector> -P 514 "detection-test $(date +%s)"`. Use `--tcp` if the collector listens on TCP. Search the SIEM for the string. On Windows, sign in to the host and find the new logon event (Security event 4624) in the SIEM.
3. If the event is missing, capture traffic on the collector: `sudo tcpdump -ni <interface> port 514`.
    No packets: the fault is on the sender or the network path (sender configuration, a firewall rule between the networks). Packets but no event: the fault is on the collector (its own host firewall, an allow-list of permitted senders, or parsing).
4. For each technique, write the alert you expect: its name, the host field, and the severity.
    Writing it first stops a near miss from being counted as a pass.
    If the SIEM has no rule for the technique, look for a SigmaHQ rule with the technique's tag (`attack.t1003.001`), convert it (8.2), and load it before the test.

### Running one test

Atomic Red Team (Red Canary, MIT license) is a library of small tests, each tied to one ATT&CK technique. The Invoke-AtomicRedTeam PowerShell module runs them. The example uses T1003.001 (LSASS memory), the first technique in the ransomware chain.

1. Read what the test will run: `Invoke-AtomicTest T1003.001 -ShowDetails`.
2. Check its prerequisites: `Invoke-AtomicTest T1003.001 -TestNumbers 1 -CheckPrereqs`.
    `-GetPrereqs` downloads what is missing. Run it only on the test host.
3. Record the time. Run one test: `Invoke-AtomicTest T1003.001 -TestNumbers 1`.
4. Search the SIEM for the expected alert for 15 minutes after the recorded time.
5. Run the cleanup: `Invoke-AtomicTest T1003.001 -TestNumbers 1 -Cleanup`.
6. Revert the host to the snapshot before the next technique.
7. Record the result in the test record.

| Technique | Test | Play | Expected signal | Result | Time to alert | Fix |
|---|---|---|---|---|---|---|
| T1003.001 | Atomic test 1 | [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) | (written before the run) | Fired, Partial, or Missed | Minutes from the recorded time | Rule or log source changed, if any |

"Partial" means an alert fired but one of the written expectations failed: wrong severity, no host name, or a different rule. After a fix, run the same test again and record the second run on its own row. A technique stays open until a run passes.

**Hunting for what the rules miss.** A test that is recorded as Missed, and a technique with no rule, are hunting topics. The OTRF Threat Hunter Playbook (threathunterplaybook.com, MIT license) gives hunt notes by ATT&CK technique, each with the data it needs, the hypothesis, and queries run against pre-recorded attack data sets. Use a hunt to learn what the technique looks like in your own logs, then write the rule.
