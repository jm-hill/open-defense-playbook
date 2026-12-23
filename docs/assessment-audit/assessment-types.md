# Audits, Assessments & Tests

The four activities below get used interchangeably in conversation. They produce different outputs, need different authority, and answer different questions. Agree on which one you are doing before scoping starts, because the answer decides who can perform it and what the report can claim.

## Comparison

| Activity | Question it answers | Who performs it | Measured against | Output |
|---|---|---|---|---|
| **Audit** | Do the controls meet a stated requirement, and can we prove it? | Someone independent of the work being audited (internal audit, an external firm, a regulator) | Fixed criteria: a law, a standard, a contract, or internal policy | An opinion or conclusion plus findings. External audits may produce a formal attestation |
| **Assessment** | How good is our security posture, and where are the gaps? | Can be the system owner's own team | A framework or target profile the organization chose | Prioritized gaps and recommendations; no formal opinion |
| **Vulnerability scan** | Which known weaknesses are present right now? | Automated tool, run by operations or security | The scanner's vulnerability database (CVEs, missing patches, weak configs) | A list of detected issues with severities; includes false positives |
| **Penetration test** | Can an attacker get past the controls, and how far? | Authorized testers working under written rules of engagement | The tester's objective (reach a host, read a dataset, gain domain admin) | Attack paths that worked, with evidence; proves exploitability |

NIST SP 800-115 groups technical techniques into review (documents, logs, rule sets), target identification and analysis (discovery, scanning), and target vulnerability validation (password cracking, penetration testing, social engineering). A scan identifies; a penetration test validates. A scan result alone does not prove a weakness is exploitable, and a clean penetration test does not prove there are no weaknesses, only that the testers did not reach their objective in the time they had.

A **gap analysis** is the comparison step inside an assessment or audit: the documented current state against the desired state. NIST CSF 2.0 builds this in as a Current Profile and a Target Profile.

## Internal and External Compliance

- **Internal compliance** is meeting the organization's own policies and standards (for example, the MFA-on-every-account rule in [13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy)).
- **External compliance** is meeting requirements set outside the organization: laws (HIPAA, GLBA, FISMA, SOX, state breach laws), industry rules (PCI DSS for card data), and contracts (a customer that demands a SOC 2 report).

External requirements set the floor. Internal policy usually goes further, and an internal audit tests against both.

## Standards, Frameworks, and the Policy Hierarchy

| Term | What it is | Can you be certified or attested against it? | Example |
|---|---|---|---|
| **Standard (external)** | A published set of requirements written with "shall" | Yes | ISO/IEC 27001:2022, PCI DSS |
| **Framework** | A structure for organizing a program; you pick and tailor what fits | No formal certification; organizations self-assess or map to it | NIST CSF 2.0, COBIT 2019 |
| **Control catalog** | A library of specific controls to select from | Through a program that mandates it (FISMA authorization, FedRAMP) | NIST SP 800-53 Rev 5, CIS Controls v8.1 |

Inside the organization, documents nest from general to specific:

1. **Policy:** management's statement of what must happen and why. Approved by leadership, changed rarely. ("All accounts with administrative access require MFA.")
2. **Standard (internal):** the mandatory specifics that make the policy measurable. ("Approved second factors are WebAuthn and TOTP. SMS is not approved.")
3. **Procedure:** step-by-step instructions to carry out a standard. ("Enroll a Proxmox user in TOTP: Datacenter > Permissions > Two Factor ...")
4. **Guideline:** recommended practice, not mandatory.
5. **Baseline:** the minimum configuration for a class of system, often a CIS Benchmark or DISA STIG.

Auditors test the top of this stack by reading it and the bottom by checking systems. A gap between the two (a policy that says MFA everywhere and a hypervisor with password-only login) is a finding.

**Descriptive and prescriptive controls.** A descriptive control states an outcome and leaves the method open ("protect the confidentiality of stored data"). A prescriptive control states the method ("encrypt stored data with AES-256"). Frameworks lean descriptive; baselines and internal standards are prescriptive. Prescriptive controls are faster to audit. Descriptive controls make the auditor judge whether the chosen method meets the outcome, so record that reasoning in the workpapers.

**Baseline controls** apply across the whole infrastructure (logging, patching, account management). System-specific controls apply to one system and are tested in that system's scope.

## Scoping by Domain

Johnson, Weiss, and Solomon divide a typical IT infrastructure into seven domains. Each one has its own control set and its own evidence sources, so scoping an audit domain by domain makes it harder to skip a layer.

| Domain | Covers | Typical evidence | In a small lab ([15.2](../program/15-specialized-environments.md#152-lab-homelab-security)) |
|---|---|---|---|
| User | People and their accounts, training, AUP acknowledgment | HR and account rosters, training records, signed AUPs | Admin accounts on the hypervisors, the gateway, and the container cluster managers |
| Workstation | End-user devices | Endpoint protection console, patch reports, disk encryption status | Laptops, phones, and smart TVs on the Wi-Fi networks |
| LAN | Internal network, switches, VLANs, shared storage | Switch and VLAN configs, NAC logs, network diagram | VLANs and zones, the storage network |
| LAN-to-WAN | The boundary: firewalls, proxies, DMZ | Firewall rule export, NAT and port forward list | Gateway rules, port forwards, a CDN or tunnel in front of web services |
| WAN | Links between sites and to the internet | ISP and circuit contracts, WAN device configs | Single ISP uplink |
| Remote Access | VPN, remote desktop, mobile access | VPN configs, MFA settings, remote session logs | A WireGuard VPN |
| System/Application | Servers, applications, databases, data | Hardening baselines, application logs, access reviews | Hypervisor hosts, container services, the reverse proxy and SSO portal |

A review that starts from the firewall, port forward, and network list configuration covers the LAN, LAN-to-WAN, and System/Application domains. It does not examine the User, Workstation, or WAN domains, so record those as out of scope or audit them next. Sorting each finding into its domain shows which layers the review covered and which it did not.
