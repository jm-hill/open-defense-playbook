# 12. Automation & SOAR Opportunities

Security Orchestration, Automation, and Response (SOAR) connects the SIEM, EDR, ticketing, and chat tools so that a playbook step runs as code instead of as an analyst's copy and paste. The gain is in the repetitive first ten minutes of an alert: pulling reputation data, checking whether the user is traveling, opening the ticket. The risk is in actions that are hard to undo. This playbook automates collection and enrichment freely, automates containment only when the trigger is high-confidence and the action is reversible, and leaves account deletion, data destruction, and anything customer-facing to a human.

## SOAR Use Cases

| Use Case | Trigger | Automated Action | Human Decision Point |
|---|---|---|---|
| Alert triage | Any SIEM or EDR alert at medium severity or above | Deduplicate against open cases; attach the last 24 hours of activity for the host and user; set a preliminary severity from [Appendix B](../appendices/b-severity-impact-matrix.md) | Analyst confirms true or false positive and final severity before escalation |
| Host isolation | EDR detection with high confidence (ransomware behavior, known-bad hash, credential dumping) | Network-isolate the host through the EDR, keeping the EDR management channel open; snapshot the VM if virtualized; page the on-call analyst | Analyst approves release from isolation. Servers tagged critical are never auto-isolated; the automation pages and waits |
| IOC enrichment | New IP, domain, hash, or URL in an alert or a submitted phishing email | Query reputation sources (VirusTotal, AbuseIPDB, URLhaus), passive DNS, and WHOIS age; write results to the case | Analyst decides whether to block. Auto-block only on indicators already on a curated internal blocklist |
| Ticket routing | Case created or severity changed | Open or update the ticket; assign by category using the escalation column of the [Quick Reference Matrix](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix); post to the incident channel | IR lead reassigns ownership and decides when to notify executives, legal, or outside parties |

Every automated action writes to the case record with a timestamp and the playbook version that ran. An action nobody can reconstruct later is an evidence problem. A case flagged as suspected child sexual abuse material turns off every automated file submission to sandboxes and outside services, because each upload distributes the material ([Appendix M.10](../appendices/m-evidence-handling.md#m10-suspected-child-sexual-abuse-material)).

![SOAR workflow: an alert flows to enrichment, then a decision point. High-confidence, reversible cases go to automated containment, and an analyst approves any release of that containment; everything else goes to analyst review. Both paths end in a ticket update and notification, with a feedback loop to detection tuning.](../assets/images/soar-workflow.png)

## 12.1 Baseline Configuration Automation

Scripted baselines are the automation pattern with the highest return for the least tooling. Define the configuration once in a script, apply it identically to every system, and keep the script under version control so the baseline is documented by the code itself. The script and its checklist are paired artifacts: the script implements each control, and the checklist (requirement plus control overview, NIST SP 800-70 style) defines responsibility and what a successful verification looks like. The script drives deployment; the checklist drives the audit.

Benefits beyond time savings: consistency across the fleet with no configuration drift between the first machine and the fiftieth, auditability because the script is the documentation, rapid rebuild to a known-good state after compromise or failure, and reduced privilege exposure compared to interactive root sessions.

Execution-context note: user-session settings (gsettings/dconf) fail silently when a script runs under sudo or from a non-desktop session. Run scripts unprivileged with sudo inline on only the commands that need it, and verify session-level settings from the user context afterward.

### From Guideline to Baseline

CIS Benchmarks, DISA STIGs, and NIST checklists are written for every organization, so each one needs tailoring before it becomes a baseline. NIST SP 800-70 describes the same cycle for security configuration checklists: select, customize, test, deploy, maintain.

1. Pick the guideline that matches the operating system and the system's role (a CIS Benchmark level, a STIG for that OS version).
2. Read each recommendation against the system: what it does, which regulations apply, what local policy requires, and what the setting would break.
3. Sort each recommendation into one of three groups: apply as written, apply with a changed value, or do not apply.
4. Write a justification for every changed value and every exclusion. An undocumented exception looks the same as a missed control to an auditor.
5. Test the tailored settings on a non-production copy. A setting that breaks a business function gets reversed under pressure and is rarely re-applied.
6. Put the result under version control as the baseline, deploy it with the script, and review it on a schedule and when the source guideline publishes a new version.

A changed value needs a reason tied to the environment. Example: a guideline sets a 15-minute idle screen lock, and a remote site with weak physical security sets 3 minutes.

### Example Baseline Checklist Rows

Each row pairs a requirement with a control overview that names the responsible party and the verification. The `BL-1` IDs and the hostname convention belong to an example organization, Example Co.

| Requirement | Control overview |
|---|---|
| BL-1(A): Hostname follows the naming convention | IT applies the convention to every new or relocated asset. Verification: `hostnamectl` shows the assigned name. |
| BL-1(B): Time zone matches the site's location | IT sets the local time zone so log timestamps match the site. Verification: `timedatectl` shows the expected zone and the correct local time. |
| BL-1(C): Running processes recorded at baseline | IT saves the process list (`ps -e`) when the baseline is applied. Verification: the saved list exists. Compare later process lists against it to find unauthorized software. |
| BL-1(D): Idle screen lock at 180 seconds | IT sets the idle delay to 180 seconds with an immediate lock. Verification: `gsettings get org.gnome.desktop.session idle-delay` returns 180 from the user's session, and the session locks after the idle period. |
| BL-1(E): Recent system log captured at baseline | IT exports the last 50 syslog entries to the security log file. Verification: the file exists, has entries, and is kept for the log retention period ([8.1](08-monitoring-detection-and-logging.md#81-logging-strategy)). |

## 12.2 External Script Vetting Checklist

Community scripts are a supply chain. Before any externally sourced script touches a system:

- **Read the entire script** before first execution, every line. Treat base64 blobs and deliberately obfuscated one-liners as a stop condition; legitimate automation has no reason to hide what it does.

- **Never pipe a download directly into a shell** (`curl | bash`). Download, review, execute the local copy. A server can serve different content to a browser than to a pipe.

- **Scrutinize runtime fetches.** A second-stage download outsources the payload, and review of the first file says nothing about the second. First run happens with no network access so those calls fail loudly.

- **Pin to a specific commit hash** or keep a local reviewed copy. The code reviewed must be the code that runs next month; branches move, forum posts get edited, maintainer accounts get compromised.

- **Question privilege requests.** Does it need root, or does it merely ask for it?

- **Detonate in isolation first.** First execution in a throwaway container or VM, watching what it touches. Verify checksums or signatures when the project publishes them.

- **Capture execution output** somewhere durable so changes can be reconstructed later instead of guessed at.

- **List what the script leaves behind.** A script with no malicious code can still make lasting changes: a new systemd unit, a cron entry, a package, a changed setting that is applied again at every boot. Write the list down before the first run, and record the current value of each setting it changes (for a network card's offload settings, `ethtool -k <interface>`) so the change can be undone.

- **Run network changes from a console.** A script that changes interfaces, bridges, routes, or firewall rules can cut off the SSH session it runs in before it finishes. Run it from the hypervisor console, the server's out-of-band management (iDRAC, iLO, IPMI), or a local keyboard.

- **Read the error handling as closely as the main path.** Yuan and colleagues studied 198 user-reported failures in five widely used distributed systems (*Simple Testing Can Prevent Most Critical Failures*, USENIX OSDI 2014). In 92% of the catastrophic failures, the system mishandled an error it had already detected. In 35%, the error handler was empty or only wrote a log line, stopped everything on a broad exception, or held a `TODO` or `FIXME` comment. In a shell script, look for `|| true`, a missing `set -e`, and `2>/dev/null` on a command whose failure matters; in Python, look for `except: pass` and `except Exception` blocks that only log. Then test the failure path once: unplug the network, fill the disk, or give a wrong password, and see what the script does.

- **Treat antivirus results as weak assurance** for scripts; signature engines are built for binaries, and trivial edits evade them. Manual review carries the weight.
