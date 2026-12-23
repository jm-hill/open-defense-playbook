# Open Defense Playbook

A structured, version-controlled reference for cyber defense: core principles, threat modeling, detection, and incident response playbooks. It is organized as an operational reference for small SOC and homelab environments.

> Repeatable decision-making over tool-specific procedures.

The reader the playbook is written for is a person doing the process for the first time, with no mentor available to ask. Every step, table, and figure in `docs/` should let that person act correctly on the first read: the decisions come first, and tool-specific detail (where to click, what the output looks like) is added where a first-timer would otherwise get stuck.

## Repository Layout

```text
open-defense-playbook/
├── docs/
│   ├── index.md                     # Playbook home / table of contents
│   ├── foundations/                 # Sections 1–6: scope, principles, threats, crypto, threat modeling, human factors
│   ├── defense/                     # Sections 7, 8, 11, 12: network/system protection, monitoring, kill chain, automation
│   ├── incident-response/           # Sections 9–10: IR framework, quick reference matrix
│   │   └── playbooks/<category>/    # One file per incident playbook
│   ├── program/                     # Sections 13–17: policy, metrics, specialized environments, executive summary, BC/DR
│   ├── assessment-audit/            # Audits vs. assessments, engagement runbook, audit readiness, findings and reporting, glossary
│   ├── investigations/              # Reference only: legal process, forensic method, testimony, OSINT, child exploitation cases, wellness
│   ├── appendices/                  # Appendices A–R (templates, matrices, framework and technical references, ATT&CK coverage, evidence handling, US law, privacy law, OS hardening, glossary, EU incident reporting)
│   │   └── communications/          # Appendix F notification templates
│   ├── references.md
│   └── assets/images/               # Diagrams
├── templates/                       # Copy-ready templates for new playbooks
├── tools/build_playbook.py          # Rebuild a single combined document (Markdown / DOCX / PDF)
├── tools/check_playbook.py          # Cross-reference check (runs in CI)
├── tools/attack_map.py              # Renders ATT&CK sections + Appendix L from tools/attack/mappings.yml
├── tools/diagrams/                  # diagram specs (ELK layout), HTML and Python sources for generated figures (build.sh)
├── tools/audit/                     # Read-only self-audit scripts for your own lab (see below)
├── tools/release/                   # PDF stylesheet and release packager (see Releases)
├── .github/workflows/docs.yml       # CI: ATT&CK check, cross-reference check, strict MkDocs build
├── .github/workflows/release.yml    # Publishes a GitHub release with the PDF and tools archive
├── mkdocs.yml                       # Optional static-site build
└── LICENSE, LICENSE-CODE, NOTICE.md # CC BY 4.0 for content, MIT for code, third-party terms
```

Section numbers match the original Word document, so `docs/defense/11-...` is still Section 11 even though it lives next to Section 7.

## Quick Links

| Need | Go to |
|---|---|
| Active incident, first 15–30 minutes | [Quick Reference Matrix](docs/incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix) |
| How bad is it, who to notify, and how to classify it | [Appendix B: Severity & Impact Matrix](docs/appendices/b-severity-impact-matrix.md) |
| The IR lifecycle | [Section 9: Incident Response Framework](docs/incident-response/09-incident-response-framework.md) |
| Are we ready for an incident? | [9.3 Preparation Checklist](docs/incident-response/09-incident-response-framework.md#93-preparation-checklist) |
| Contain now, or scope first without warning the attacker? | [9.4 Containment Timing](docs/incident-response/09-incident-response-framework.md#94-containment-timing-what-the-attacker-sees) |
| Rating a risk, or recording a risk decision | [Risk Assessment & Risk Register](docs/assessment-audit/risk-assessment.md) |
| How far may I share this? | [Traffic Light Protocol (Appendix F)](docs/appendices/f-communications-templates.md#marking-shared-information-traffic-light-protocol-tlp) |
| Which crypto to use | [4.3 Practical Crypto Decision Guide](docs/foundations/04-cryptography-and-data-protection.md#43-practical-crypto-decision-guide) |
| Which threat model to use | [5.3 Model Selection Guidance](docs/foundations/05-threat-modeling-frameworks.md#53-model-selection-guidance) |
| Running someone else's script | [12.2 External Script Vetting Checklist](docs/defense/12-automation-and-soar.md#122-external-script-vetting-checklist) |
| Writing firewall rules | [K.4 Edge Firewall Rule Design](docs/appendices/k-network-defense-reference.md#k4-edge-firewall-rule-design) |
| Writing a router or switch ACL | [K.6 Access Control Lists](docs/appendices/k-network-defense-reference.md#k6-access-control-lists) |
| Every device on one network loses DNS, and changes to client DNS settings do not help | [K.1 Host-Outward Troubleshooting](docs/appendices/k-network-defense-reference.md#k1-host-outward-troubleshooting) |
| Internal DNS must survive the loss of one server, or a DNS cluster needs an upgrade | [K.11 Resilient Internal DNS](docs/appendices/k-network-defense-reference.md#k11-resilient-internal-dns) |
| Moving a database or other stateful service to new hardware | [17.7 Planned Migration of a Stateful Service](docs/program/17-business-continuity-and-disaster-recovery.md#177-planned-migration-of-a-stateful-service) |
| Backing up a domain controller, password manager, CA, or automation host | [17.8 Backups That Hold Credentials](docs/program/17-business-continuity-and-disaster-recovery.md#178-backups-that-hold-credentials) |
| Can one stolen key or one compromised host delete every backup copy? | [17.9 Who Can Delete Each Backup Copy](docs/program/17-business-continuity-and-disaster-recovery.md#179-who-can-delete-each-backup-copy) |
| Removing an account from Windows Administrators when it logs in with an SSH key | [P.3 OpenSSH key logins on Windows](docs/appendices/p-operating-system-hardening.md#openssh-key-logins-on-windows) |
| Putting files in place for a Windows task or service that runs as SYSTEM | [P.3 Files for a task that runs as SYSTEM](docs/appendices/p-operating-system-hardening.md#files-for-a-task-that-runs-as-system) |
| A legitimate user is blocked by an automatic ban (CrowdSec, fail2ban) | [K.7 Choosing and Placing an IDS](docs/appendices/k-network-defense-reference.md#k7-choosing-and-placing-an-ids) |
| Nmap switches, Wireshark filters, recovering files from a capture | [K.10 Assessment Tool Quick Reference](docs/appendices/k-network-defense-reference.md#k10-assessment-tool-quick-reference) |
| Building or reviewing an application's own MFA check | [Appendix J.10 MFA Implementation Checklist](docs/appendices/j-application-security-reference.md#j10-mfa-implementation-checklist) |
| A remote change to a network, firewall, or SSH setting could lock you out | [P.1 Change Method](docs/appendices/p-operating-system-hardening.md#p1-change-method) |
| An unknown service listens on a single-board computer (for example `adbd` on port 5555) | [P.5 Linux: Accounts, Quotas, Firewall, and Logs](docs/appendices/p-operating-system-hardening.md#p5-linux-accounts-quotas-firewall-and-logs) |
| Auditing Active Directory for Kerberoasting, AD CS, or shadow credential paths | [P.3 Directory attack paths to audit](docs/appendices/p-operating-system-hardening.md#directory-attack-paths-to-audit) |
| Locking down Proxmox VE or ESXi management | [P.7 Hypervisor Hosts](docs/appendices/p-operating-system-hardening.md#p7-hypervisor-hosts) |
| Replacing an automation account's static SSH keys with short-lived certificates | [P.8 SSH User Certificates](docs/appendices/p-operating-system-hardening.md#p8-ssh-user-certificates) |
| Writing or converting a SIEM detection rule | [8.2 Sigma rules](docs/defense/08-monitoring-detection-and-logging.md#siem-security-information-and-event-management) |
| Setting up honeytokens or a canary honeypot | [8.2 Deception: honeytokens and canaries](docs/defense/08-monitoring-detection-and-logging.md#deception-honeytokens-and-canaries) |
| Decoding an encoded command, or sweeping evidence for one malware family | [Decoding and Rule-Based Scanning](docs/investigations/forensic-methodology.md#decoding-and-rule-based-scanning) |
| An appliance or application must use domain accounts (single sign-on, LDAP bind, or domain join) | [P.3 Connecting an appliance to the domain](docs/appendices/p-operating-system-hardening.md#connecting-an-appliance-to-the-domain) |
| Hardening a Windows or Linux host, or a domain controller | [Appendix P: Operating System Hardening Reference](docs/appendices/p-operating-system-hardening.md) |
| A term you do not know | [Appendix Q: Glossary](docs/appendices/q-glossary.md) |
| A Windows host that restarted or lost power without an explanation | [How the Last Windows Shutdown Ended](docs/investigations/forensic-methodology.md#how-the-last-windows-shutdown-ended) |
| A captured memory image and no idea what to do with it | [Examining a Memory Image](docs/investigations/forensic-methodology.md#examining-a-memory-image) |
| Bringing in outside forensics for a possible breach | [N.8 Privilege for Incident Response Work](docs/appendices/n-us-legal-considerations.md#n7-privilege-for-incident-response-work) |
| Writing up an incident after it closes | [Post-Incident Report template](docs/appendices/communications/post-incident-report.md) |
| Key storage, encryption modes, password hashing, post-quantum planning | [4.5 Key Management and Everyday Choices](docs/foundations/04-cryptography-and-data-protection.md#45-key-management-and-everyday-choices) |
| Securing Wi-Fi or switch ports | [K.12 Wireless Networks](docs/appendices/k-network-defense-reference.md#k12-wireless-networks) and [K.8](docs/appendices/k-network-defense-reference.md#k8-switch-and-router-configuration-cisco-ios) |
| Checking a forensic boot USB or network boot before use | [Validating a Forensic Boot Environment](docs/investigations/forensic-methodology.md#validating-a-forensic-boot-environment) |
| Moving web services behind a CDN tunnel without opening login bypasses | [K.3 Web Application Firewalls](docs/appendices/k-network-defense-reference.md#k3-web-application-firewalls) |
| Private files behind a login that a CDN could serve from its cache | [K.3 Web Application Firewalls](docs/appendices/k-network-defense-reference.md#k3-web-application-firewalls) |
| Containing a tunnel connector so that it cannot get to internal hosts | [K.3 Web Application Firewalls](docs/appendices/k-network-defense-reference.md#k3-web-application-firewalls) |
| Setting up a network boot (PXE) server safely | [K.13 Network Boot Servers](docs/appendices/k-network-defense-reference.md#k13-network-boot-servers) |
| Protecting time synchronization (NTS, internal time servers) | [K.14 Time Synchronization](docs/appendices/k-network-defense-reference.md#k14-time-synchronization) |
| Collecting flow records (NetFlow/IPFIX) for investigations | [8.1 Flow records](docs/defense/08-monitoring-detection-and-logging.md#flow-records) |
| Security terms for a vendor contract | [13.6 Third-Party Security Requirements](docs/program/13-policies-and-organizational-integration.md#136-third-party-security-requirements) |
| Checking that an alert actually fires | [8.4 Detection Testing](docs/defense/08-monitoring-detection-and-logging.md#84-detection-testing) |
| Rating a source or saying how sure you are | [Appendix E: Grading Sources and Confidence](docs/appendices/e-threat-intelligence-sources.md#grading-sources-and-confidence) |
| Assessing a small office or an MSP client | [15.3 Small Business and MSP-Supported Offices](docs/program/15-specialized-environments.md#153-small-business-and-msp-supported-offices) |
| Which plays cover an ATT&CK technique | [Appendix L: ATT&CK Coverage](docs/appendices/l-attack-coverage.md) |
| Recovery targets, plan types, recovery sites, restore order | [Section 17: Business Continuity & Disaster Recovery](docs/program/17-business-continuity-and-disaster-recovery.md) |
| Which privacy laws an incident touches | [Appendix O.5](docs/appendices/o-privacy-law-reference.md#o5-which-laws-does-this-incident-touch) |
| A leaked file that the owner calls anonymized or de-identified | [Appendix O.6](docs/appendices/o-privacy-law-reference.md#o6-de-identified-and-pseudonymized-data) |
| Connecting an application to single sign-on (who gets an account, who becomes administrator) | [J.14 Connecting an Application to Single Sign-On](docs/appendices/j-application-security-reference.md#j14-connecting-an-application-to-single-sign-on) |
| A released binary does something its source code does not explain | [J.8 Build Integrity](docs/appendices/j-application-security-reference.md#build-integrity) |
| An application trusts a user header from the reverse proxy (`Remote-User`) | [J.15 Identity Headers From a Reverse Proxy](docs/appendices/j-application-security-reference.md#j15-identity-headers-from-a-reverse-proxy) |
| A component on the newest patch of a branch that no longer gets security fixes | [J.13 Supported Release Branches](docs/appendices/j-application-security-reference.md#supported-release-branches) |
| Reading a CVE record, a CVSS v4.0 score, EPSS, or a KEV entry | [J.13 CVE and KEV Data](docs/appendices/j-application-security-reference.md#j13-cve-and-kev-data) |
| A buffer overflow or use-after-free CVE in a C or C++ component | [J.12 Memory-Corruption Vulnerabilities](docs/appendices/j-application-security-reference.md#j12-memory-corruption-vulnerabilities) |
| EU reporting deadlines (CRA, NIS2, DORA, GDPR) | [Appendix R: EU Incident Reporting](docs/appendices/r-eu-incident-reporting.md) |
| Water, power, or cooling loss in a server room | [Facility / Environmental play](docs/incident-response/playbooks/physical-environmental/facility-environmental.md) |
| Searching an employee's office, devices, or accounts | [Appendix N.7 Workplace Searches and Seizures](docs/appendices/n-us-legal-considerations.md#n6-workplace-searches-and-seizures) |
| An account left the admin groups but may still control objects it created | [P.3 Directory attack paths to audit](docs/appendices/p-operating-system-hardening.md#directory-attack-paths-to-audit) |
| An SSH client reports that the host key changed | [M.12 A Changed SSH Host Key](docs/appendices/m-evidence-handling.md#m12-a-changed-ssh-host-key) |
| Collecting evidence that may go to court | [Appendix M: Evidence Handling & Chain of Custody](docs/appendices/m-evidence-handling.md) |
| Password spray, MFA prompt floods, or IdP configuration changes | [Identity Provider Compromise play](docs/incident-response/playbooks/identity-access/identity-provider-compromise.md) |
| A stolen session cookie or token, or an infostealer on a signed-in device | [Session Token Theft play](docs/incident-response/playbooks/identity-access/session-token-theft.md) |
| A lost or stolen laptop, phone, or drive | [Lost or Stolen Device play](docs/incident-response/playbooks/mobile-insider-third-party/lost-stolen-device.md) |
| An exposed cloud access key, a public storage bucket, or surprise cloud compute | [Cloud Account or Storage Exposure play](docs/incident-response/playbooks/cloud-infrastructure/cloud-account-storage-exposure.md) |
| DNS records, name servers, or registrar contacts changed without a ticket | [Domain or DNS Hijack play](docs/incident-response/playbooks/cloud-infrastructure/domain-dns-hijack.md) |
| A malicious vendor update or open-source package | [Malicious Software Update or Package play](docs/incident-response/playbooks/mobile-insider-third-party/malicious-software-update.md) |
| Data entered into an AI tool, or an AI agent following injected instructions | [GenAI Tool Incident play](docs/incident-response/playbooks/web-data-integrity/genai-tool-incident.md) |
| A CA or signing key compromised, or a certificate expiry outage | [CA Compromise or Certificate Expiry play](docs/incident-response/playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md) |
| A web application or API used to read data, run code, or reach the cloud metadata service | [Web Application Compromise play](docs/incident-response/playbooks/web-data-integrity/web-application-compromise.md) |
| A coin miner, proxyware, or unexplained CPU, container, or SMS cost | [Resource Hijacking play](docs/incident-response/playbooks/endpoint-host/resource-hijacking.md) |
| A camera, printer, single-board computer, or smart device acting as a bot or foothold | [IoT or Embedded Device play](docs/incident-response/playbooks/endpoint-host/iot-embedded-device-compromise.md) |
| A firewall, VPN gateway, or remote access appliance with an exploited flaw | [Edge Device or VPN Appliance play](docs/incident-response/playbooks/network/edge-device-compromise.md) |
| An unknown access point on the wired network, or a look-alike of your Wi-Fi name | [Rogue Wireless Access Point play](docs/incident-response/playbooks/network/rogue-wireless-access-point.md) |
| Deleted backups, changed retention, or an attacker on a hypervisor or backup console | [Backup or Hypervisor Compromise play](docs/incident-response/playbooks/ransomware-extortion/backup-hypervisor-compromise.md) |
| Hosts that will not boot or data overwritten, with no real ransom path | [Destructive Attack (Wiper) play](docs/incident-response/playbooks/ransomware-extortion/destructive-wiper-attack.md) |
| A secret in a repository, a compromised build action or runner, or an unapproved pipeline change | [Source Code or CI/CD Pipeline play](docs/incident-response/playbooks/mobile-insider-third-party/source-code-pipeline-compromise.md) |
| Credential stuffing or takeover of customer accounts on your site or app | [Customer Account Takeover play](docs/incident-response/playbooks/identity-access/customer-account-takeover.md) |
| Sending logs, HAR files, or screenshots to a vendor or support desk | [Appendix M.11 Sharing Evidence Outside the Response Team](docs/appendices/m-evidence-handling.md#m11-sharing-evidence-outside-the-response-team) |
| Running an audit or writing up findings | [Audit Engagement Runbook](docs/assessment-audit/audit-engagement.md), [Findings & Reporting](docs/assessment-audit/findings-and-reporting.md) |
| Getting ready for an outside audit | [Audit Readiness](docs/assessment-audit/audit-readiness.md) |
| Reviewing a vendor's SOC 2 report | [SOC report checklist](docs/assessment-audit/audit-engagement.md#third-party-audits-reviewing-a-soc-report) |
| How investigations and examinations work (reference) | [Investigations overview](docs/investigations/overview.md) |
| Checking the lab against its intended config | [Self-Audit Toolkit](tools/audit/README.md) |

Full table of contents: [docs/index.md](docs/index.md).

## Working With the Docs

Everything is plain GitHub-flavored Markdown and reads fine on GitHub as-is. Two optional build paths:

**Static site (MkDocs Material)**

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000
mkdocs build          # static site in ./site
```

**Single combined document** (for printing or sharing as one file). Requires [pandoc](https://pandoc.org/) for DOCX and PDF, and WeasyPrint for PDF (`pip install -r tools/release/requirements.txt`).

```bash
python tools/build_playbook.py                  # build/open-defense-playbook.md
python tools/build_playbook.py --format docx    # build/open-defense-playbook.docx
python tools/build_playbook.py --format docx --reference-doc template.docx  # reuse your Word styles
python tools/build_playbook.py --format pdf --version v1.2.0                # cover page, contents with page numbers
```

The build script follows the `nav` order in `mkdocs.yml`, so that file is the single source of truth for document order.

## Self-Audit Toolkit

Read-only scripts in [`tools/audit/`](tools/audit/README.md) that check your own lab against what it is supposed to be. They act only on the ranges and hosts you declare, and they change nothing.

| Script | Checks |
|---|---|
| `netinventory.py` | Expected services down, unknown hosts and undeclared open ports, management ports (SSH, Proxmox, Docker API) answering outside the Management segment, and reachability out of an isolated segment |
| `healthcheck.py` | Gateways, the lab resolvers and internal-name leaks, Swarm nodes and replicas, shared storage, HTTP(S) endpoints with certificate expiry, embedded-DNS overrides, overlay encryption, the VXLAN port |
| `baseline.py` | Drift from a committed baseline in sshd, sysctl, firewall default policy, Docker daemon, systemd units, file modes (the Docker socket), mounts, locked audit rules, SELinux or AppArmor, time sync, automatic updates, pending reboot, disk encryption, accounts and groups, listening ports, and Proxmox MFA and API tokens |
| `windows/Get-HostAudit.ps1` | The same baseline check for a Windows 10 or 11 host, workgroup or domain member (PowerShell 7): firewall, SMB, LLMNR/NetBIOS, RDP, password and lockout policy, audit policy, local administrators, UAC, LSA protection and Credential Guard, Secure Boot and BitLocker, Defender and ASR rules, PowerShell logging, updates, services |

The Linux scripts run on Python 3.6 or later on any distribution (RHEL 8's platform Python included) and need only the standard library, plus PyYAML for `.yml` configs.

```bash
cp tools/audit/inventory.example.yml tools/audit/inventory.yml   # describe your network
cp tools/audit/baseline.example.yml  tools/audit/baseline.yml    # describe the expected host config
python3 tools/audit/netinventory.py --strict                     # exit 1 on drift; also --json, --segment, --from
python3 tools/audit/healthcheck.py
sudo python3 tools/audit/baseline.py
```

The filled-in `inventory.yml`, `baseline.yml`, and `windows/baseline.json` are gitignored, so your real addresses stay local. Full usage and result meanings are in the [toolkit README](tools/audit/README.md).

## Releases

Each [GitHub release](https://github.com/jm-hill/open-defense-playbook/releases) has three assets:

- `open-defense-playbook-vX.Y.Z.pdf`: the full playbook, with the version on the cover.
- `open-defense-playbook-vX.Y.Z.zip`: the PDF, the combined Markdown source, `tools/` (self-audit scripts, ATT&CK and diagram generators, build and check scripts), `templates/`, and a `MANIFEST.txt` with SHA-256 for every file.
- `SHA256SUMS`: checksums for the PDF and zip. Verify with `sha256sum -c SHA256SUMS`.

The `release` workflow publishes one when:

- **A labeled PR is merged.** Put `release:major`, `release:minor`, or `release:patch` on the PR before merging.
- **A commit says so.** A commit pushed to `main` contains `[release:major]`, `[release:minor]`, or `[release:patch]` in its message.
- **You run it by hand.** Go to Actions > release > Run workflow, pick the bump, and optionally add notes.

All other merges skip it. Use `major` for a new play, a removed section, a new ATT&CK major version, or a changed lifecycle. Use `minor` for a new reference section or a significant change to an existing play or reference section, and `patch` for corrections and minor changes. Every release first runs the same three checks as CI, so a broken tree cannot be published. Only git-tracked files go into the zip, so gitignored local files never ship.

To build the same assets locally: `python tools/release/package.py --version v1.2.0` (writes `dist/`).

## Adding or Changing a Playbook

1. Copy [`templates/incident-playbook-template.md`](templates/incident-playbook-template.md) into the matching folder under `docs/incident-response/playbooks/`.
2. Fill in every phase. Numbered steps in Identification through Recovery use the Simplified Technical English (ASD-STE100) structure: imperative, one instruction per step, 20 words or fewer. Put a reason or a detail in an indented note under the step. Terms the author approved for STE text (for example RUN for scripts and tools) are in `tools/ste_glossary.json`.
3. Add a row (or link) in the [Quick Reference Matrix](docs/incident-response/10-incident-response-playbooks.md) and the catalog above it.
4. Add the page to `nav` in `mkdocs.yml` and to the category table in `docs/index.md`.
5. Add the play's techniques to `tools/attack/mappings.yml` and run `python tools/attack_map.py --refresh` (validates IDs against MITRE's current data and writes the ATT&CK section).
6. Run `python tools/check_playbook.py`. It fails if the play is missing from any listing, if a page has a TODO or PLACEHOLDER marker, or if the "N of M playbooks" counts here and in Section 16 no longer match. It also reports numbered steps that break the STE structure rule (`--verbose` lists them, `--ste-strict` fails on them). CI runs the same check, `attack_map.py --check`, and `mkdocs build --strict` on every push and pull request.
7. Commit with a message that says what changed and why (`ransomware: add backup-integrity check to recovery`).

## Status

All sections, playbooks, and communication templates are written; 40 of 40 playbooks are at full depth. Each play ends with Real-World Examples: documented incidents with their CVE and CISA KEV status, the steps that applied, and the after-action reports, advisories, or court records behind them. Every play has an ATT&CK v20 mapping, collected in Appendix L (the facility and environmental play has no adversary and maps to no techniques), and the self-audit toolkit covers the lab side of the purple-team loop.

## Author

J.M. Hill. GenAI assistants like Claude and ChatGPT have been used to assist in research and creation of this project. All original works remain the property of their respective owners and are used under license as specified below.

## License

The playbook text, templates, and original images are licensed under [CC BY 4.0](LICENSE). The scripts and build tooling are licensed under the [MIT License](LICENSE-CODE). MITRE ATT&CK content, the IBM Plex fonts, and cited third-party sources keep their own terms; [NOTICE.md](NOTICE.md) lists them.
