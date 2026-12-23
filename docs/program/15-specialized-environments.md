# 15. Specialized Environments

## 15.1 Cloud Incident Response

- AWS-focused IR
- Identity compromise
- API abuse

The six-phase lifecycle from [Section 9](../incident-response/09-incident-response-framework.md) applies in the cloud unchanged. What changes is the evidence and the containment tools. There is no hypervisor to pull a disk from and no switch port to shut, but every control-plane action is an API call, which means every attacker action in the control plane is logged if logging was turned on beforehand. The Cloud Security Alliance's *Top Threats to Cloud Computing 2024* ranks misconfiguration and inadequate change control first, IAM second, and insecure interfaces and APIs third. The three subsections below follow that order of likelihood.

### AWS-focused IR

An exposed access key, a public storage bucket, or unexpected compute follows the [Cloud Account or Storage Exposure play](../incident-response/playbooks/cloud-infrastructure/cloud-account-storage-exposure.md), which uses the procedures below for instances and evidence.

**Preparation that has to exist before the incident.** CloudTrail Event history keeps 90 days of management events without any setup, but it does not record S3 object access or Lambda invocations, and it cannot be exported after the fact. Create an organization trail that writes to an S3 bucket in a separate logging account, turn on log file integrity validation, and add data events for buckets that hold sensitive data. Turn on GuardDuty in every region in use, including regions nobody uses, since attackers launch crypto-mining instances in regions defenders do not watch. Pre-create a forensic IAM role and an isolation security group so they are not being designed during the incident.

**Identification.** Start from the GuardDuty finding or CloudTrail event and pivot on the identity, not the resource. Questions to answer from CloudTrail: which access key or role session made the call, from what source IP and user agent, what else that identity did in the same window, and whether it created anything that persists (new IAM users, access keys, roles with trust policies to outside accounts, Lambda functions, or EC2 instances). GuardDuty finding types worth a page at any hour include `UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS` (instance role credentials used from outside AWS) and any `CryptoCurrency:EC2/` finding.

**Containment.**

- **Compromised access key:** set the key to inactive (`aws iam update-access-key --status Inactive`). Do not delete it yet; the key ID ties CloudTrail entries together during the investigation.
- **Compromised role or temporary credentials:** temporary credentials cannot be revoked one at a time. Use the IAM console's "Revoke active sessions" on the role, which attaches a deny policy for any session issued before the current time. Then find out how the credentials leaked, usually SSRF to the instance metadata service; requiring IMDSv2 closes that path.
- **Compromised EC2 instance:** enable termination protection, remove it from any Auto Scaling group and load balancer, and replace its security groups with the empty isolation group. Changing a security group does not cut connections that are already tracked, so add a network ACL deny on the subnet if active C2 must stop immediately. Do not stop the instance until memory is captured, because stopping it destroys memory.
- **Persistence created by the attacker:** disable, then document, every IAM user, key, role, and trust relationship created during the attacker's window before removing any of it.

**Evidence collection.** Snapshot every EBS volume attached to the instance (`aws ec2 create-snapshot`), tag the snapshots with the case number, and copy them to the forensic account. Attach copies of the snapshots, never the originals, to a forensic workstation instance in an isolated VPC. Export the relevant CloudTrail logs, VPC Flow Logs, and GuardDuty findings to the case record. Record hashes and timestamps for chain of custody exactly as for on-premises evidence ([Appendix M](../appendices/m-evidence-handling.md)).

**Remediation and recovery.** Rotate every credential the compromised identity could read, including secrets in Secrets Manager and Parameter Store and keys in instance user data. Rebuild instances from a known-good AMI; do not clean them in place. Review the account for the misconfiguration that allowed the initial access, because the CSA ranking says that is where it most likely came from.

### Identity compromise

A stolen session cookie or token, where the attacker never needed the password, follows the [Session Token Theft play](../incident-response/playbooks/identity-access/session-token-theft.md).

In cloud and SaaS environments the identity provider is the perimeter, which is the premise of NIST SP 800-207: no implicit trust based on network location, and every access decision made per request based on identity and device state. An attacker holding a valid session token does not need malware.

- **Detect:** impossible-travel sign-ins, sign-ins from hosting-provider IP ranges, MFA push floods (many denied prompts followed by one approval), a new MFA method registered shortly after a password reset, new OAuth application consents with mail or file scopes, and new inbox forwarding rules.
- **Contain, in this order:** revoke all refresh tokens and active sessions in the IdP; reset the password; remove every MFA method and re-enroll the user in person or over a verified video call; disable or remove OAuth grants and inbox rules the attacker created. Resetting the password alone leaves stolen session tokens working.
- **Scope:** pull the IdP sign-in log and the audit log for the account for the full window since the first suspicious sign-in, and check every SaaS application connected through SSO. Then check whether the account was used to phish others internally, and hand those leads to the [BEC](../incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md) or [Employee Phishing](../incident-response/playbooks/social-engineering-email/employee-collaborator-phishing.md) play.

### API abuse

APIs fail in two ways that look different in logs. Credential abuse is a valid key used by the wrong party, usually after it was committed to a public repository or embedded in a mobile app. Logic abuse is a legitimate client asking for objects it should not see, such as incrementing an ID in `/api/orders/1001`, which the OWASP API Security Top 10 (2023) lists first as Broken Object Level Authorization.

- **Detect:** a key used from a new ASN or country; request volume per key far above its baseline; high ratios of 403 and 404 responses (enumeration); sequential object IDs requested by one client; secret-scanning alerts from GitHub or a similar service.
- **Contain:** revoke and reissue the key, rate-limit or block the client at the API gateway, and if logic abuse is confirmed, disable the affected endpoint until the authorization check is fixed.
- **Remediate:** enforce authorization on every object lookup on the server side, scope keys to the minimum methods and resources, set expiration on keys, and keep secrets out of source code with a vault and pre-commit secret scanning.

## 15.2 Lab / Homelab Security

- Segmentation
- Storage isolation
- Management access protection

A lab that runs real services (media, photos, passwords, a blog, a Git server) has the attack surface of a small business and one administrator. This section describes how to build and protect one: a few hypervisor hosts, a container cluster, shared storage, a directory service, and a gateway firewall that enforces zones between networks. Every address below is an example. Replace it with your own, and keep your real layout out of anything you publish.

**Segmentation.** Give each kind of device its own VLAN, and put each VLAN in a firewall zone on the gateway. A VLAN without zone rules separates broadcast traffic only: the gateway still routes between the networks.

| Network | Example VLAN | Example subnet | DHCP | Zone | Contents |
|---|---|---|---|---|---|
| Servers | 1 (untagged) | 10.0.1.0/24 | Yes | Internal | Wired servers: DNS resolvers, databases, VM guests. No hypervisor management interface |
| Management | 100 | 10.0.100.0/24 | Yes | Management | Every management interface: hypervisors (cluster traffic too), the NAS web UI and SSH, switches and access points, the automation host |
| Overlay | 110 | 10.0.110.0/24 | Yes | Internal | Container cluster east-west traffic and the NFS client side; no internet access |
| Storage | 120 | 10.0.120.0/24 | Yes | Storage | NAS data interfaces |
| Client/LAN | 130 | 10.0.130.0/24 | Yes | Internal | The shared address of the reverse proxy |
| Test Lab | 140 | 10.0.140.0/24 | Yes | Internal | Hosts set aside for attack emulation; reachable only on SSH and RDP from one admin source |
| IoT | 150 | 10.0.150.0/24 | Yes | IoT | Cameras, doorbell, TVs, game console, printer |
| Users | 160 | 10.0.160.0/24 | Yes | Users | Phones and laptops |
| DMZ | 170 | 10.0.170.0/24 | None (static) | DMZ | Any service that strangers reach directly |

What each zone may reach:

| Zone | May reach | Blocked |
|---|---|---|
| IoT | Internet; the DNS resolvers on 53; the media server in the DMZ | Gateway admin ports and every internal or VPN address |
| Users | Internet; DNS; the reverse proxy on 80 and 443; the DMZ service; IoT devices (casting and printing) | Gateway admin ports and every internal network |
| Admin devices | Everything, including the gateway UI. Match them by MAC address and require MFA on each console they reach | Nothing |
| DMZ | Internet; the DNS resolvers on 53; its storage export, read-only | Every other internal address; new connections from Internal on every port except the service port |
| Storage | The gateway; the DNS resolvers | Every internal address. Inbound: NFS from Overlay and the hypervisors only |
| Management | Every other zone and the internet | Inbound from every zone except the admin devices and the VPN |

- Read each network's actual client list before writing block rules. A network that the documentation calls "Wi-Fi and IoT" can hold the DNS servers.
- Add black-hole routes for private ranges that no local network uses. Without them, the gateway sends a scan of an unused subnet out of its default route to the ISP.
- Run the IPS in blocking mode on every zone that it supports, and put a honeypot address in a zone that no scanner of yours covers. An IPS allow-list does not suppress honeypot alerts.
- A zone firewall on the gateway does not stop traffic inside one network. A host on Management can reach every other host on Management directly. A service that faces the internet and must sit on a protected network (a tunnel connector, for example) needs a firewall on its own host or hypervisor that limits it to its targets.

**DNS.** Run at least two internal resolvers on different hypervisors, and give clients a shared address that moves between them ([K.11](../appendices/k-network-defense-reference.md#k11-resilient-internal-dns)). Test the shared address with UDP as well as TCP, and read the zone expiry on each secondary: a secondary whose primary stays down stops answering for every internal zone when the zone expires. Look for public resolvers in every host's network config, because a host with a public resolver cannot resolve internal names. A DNS redirect rule on the gateway ties a whole network to one resolver: if that resolver stops, the network loses DNS.

**Ingress and identity.** Publish web services through one reverse proxy, with an SSO portal in front that requires MFA for every login from outside. Services with a strong login of their own may skip the portal. Mobile apps that cannot pass a forward-authentication portal need their own exception, and that exception is a decision to record. Mark every route that has no public DNS record as LAN-only on the proxy, so a request that arrives through the internet path gets 403.

Prefer an outbound tunnel to port forwards. The gateway then has no 80 or 443 forward, and each public hostname reaches the proxy only through the tunnel, with the hostname pinned per rule. Two points need a test before live traffic:

- The SSO portal sees the tunnel connector's internal address. If the portal gives the internal network a bypass, every request through the tunnel gets that bypass. Exclude the connector's address from every internal-network rule.
- A CDN in front of the tunnel appends to a client-supplied `X-Forwarded-For` header. A ban list or rate limit that reads the first entry reads the client's value. Read the TCP peer address, or have the CDN drop requests that arrive with the header.

**Storage isolation.** Put the NAS data interfaces on Storage, and its web UI and SSH on Management only. Each NFS export names the hosts or subnets that mount it:

| Export | Allowed clients |
|---|---|
| Container service data (configs, data, and secrets of every service) | Overlay subnet only |
| Shared application data | Overlay subnet, the hypervisors |
| Media | Overlay subnet. The DMZ server gets a separate export of the same path, read-only on the server side |

Shared storage that every cluster node mounts is reachable from a container escape on any node, and so is every service's data on it. Make read-only access a setting on the storage server, not only on the client: root on a client can mount the share again with write access. A NAS with one default route sends replies out of the wrong interface for some clients, so check the return path for each client subnet before you zone the Storage network.

**Backups.** Follow the 3-2-1 rule in [17.3](17-business-continuity-and-disaster-recovery.md#173-recovery-site-types). A lab-sized plan:

| Data | Local copy | Off-site copy |
|---|---|---|
| Container service data | Hourly snapshots kept 2 days, daily kept 14 days, replicated to a separate backup pool | Daily push to object storage with version history |
| Shared application data | Hourly snapshots kept 2 days, daily kept 1 month, replicated to the backup pool | Daily push to object storage |
| VM and container guests | Nightly to a backup server on a different host | Weekly copy of the backup datastore to object storage |
| Databases | Nightly logical dump of every database, plus continuous WAL archiving and weekly full backups for PostgreSQL | Through the share's off-site job |
| Large media | None, if the data is replaceable | None. Record this as a decision |

- Give every backup job its own destination folder. A sync job from an empty source to a shared destination deletes the other job's files.
- Cap backup bandwidth when guests share storage with production VMs, and give database VMs their own time slot.
- Encrypt backups of hosts that hold credentials (domain controllers, the automation host, password managers) to an offline key ([17.8](17-business-continuity-and-disaster-recovery.md#178-backups-that-hold-credentials)), and check who can delete each copy ([17.9](17-business-continuity-and-disaster-recovery.md#179-who-can-delete-each-backup-copy)).
- Monitor each backup by the age of its newest copy. A hypervisor whose only notification target is a mail target with no recipient reports nothing.

**Management access protection.** Hypervisor web interfaces, SSH to nodes, the gateway console, and the container manager API are management-plane services. Do not forward them or publish them through the reverse proxy. Administer from outside through a VPN. Require MFA on every console login, and check each path to the console: MFA on the root account does not cover another admin account with a password, and API tokens skip the second factor by design. Turn off console SSH and SNMP where nothing uses them. Give automation its own read-only tokens, scoped to its job.

**Directory services.** A small Active Directory forest gives Windows clients domain accounts, Group Policy, and Windows LAPS. Run two domain controllers on different hypervisors, so losing one host leaves one DC running. A baseline:

| Control | Setting |
|---|---|
| Admin tiering | Each person has an everyday account and a separate tier-0 admin account in Domain Admins and Protected Users, marked sensitive so it cannot be delegated |
| DC hardening | Print Spooler disabled, `ms-DS-MachineAccountQuota` set to 0, LDAP signing required, LDAP channel binding on, NTLMv2 only, no LM hashes, AD Recycle Bin on ([Appendix P](../appendices/p-operating-system-hardening.md#domain-controller-baseline)) |
| Password policy | Match the [Password Management Policy](13-policies-and-organizational-integration.md#134-password-management-policy); lockout after repeated failures |
| Audit | Advanced audit subcategories for Kerberos, credential validation, directory service changes, account and group management, logon, and sensitive privilege use; a Security log large enough for the retention you need |
| Workstations | New computers land in a Workstations OU with a Windows LAPS policy |
| Network | One gateway rule lets the client networks reach the DCs on the AD ports, and nothing else on Management |

A Protected Users account cannot join a workgroup PC as `DOMAIN\user`, because the join falls back to NTLM. Enter the user principal name (`user@domain`) so the join uses Kerberos. DC backups contain the directory database, so store them where no cluster node can read them.

**Automation host.** An automation account or an AI agent that runs operations work holds keys and sudo for most of the lab. Give it its own VM outside the cluster, and fence it on every layer:

| Layer | Control |
|---|---|
| Host firewall | SSH in only from the admin networks and the VPN. Outbound only DNS, NTP, 80 and 443, and the lab's own address space. Log new outbound connections and drops |
| Gateway | A logged block on SSH to the VM from every other internal address |
| SSH | One account, keys only, one authorized key, no forwarding, verbose logging of which key logged in |
| Hypervisor guest agent | Block the exec, file, password, and SSH-key calls, so the hypervisor cannot run commands inside the VM |
| auditd | Every program run, access to secret files, and changes to logins, sudo, sshd, cron, systemd, the firewall, and the agent's config; rules locked (`-e 2`) after tuning ([P.5](../appendices/p-operating-system-hardening.md#p5-linux-accounts-quotas-firewall-and-logs)) |
| File integrity | A nightly check of the system and of the agent's keys and config |
| Log archive | Logs bundled, encrypted to a key only the owner holds, hash-chained, and pushed to object storage with a compliance-mode lock. The upload key can write but not delete |
| Alerts | Logins, sudo, secret access, programs run from temp directories, integrity findings, new listeners, and log shipping failures |

[Appendix H](../appendices/h-generative-ai-in-cybersecurity.md) covers the approval rules for an AI agent. Short-lived SSH certificates ([P.8](../appendices/p-operating-system-hardening.md#p8-ssh-user-certificates)) let one switch on the signer end the automation host's access to every host. A separate break-glass box, reached through an identity-aware proxy with a hardware key, gives the owner access when the proxy or the cluster is down, and it cannot log in to the automation host.

**Lessons from lab changes.** Each of these caused a real problem in a small lab:

- Turn UPnP off on every network that holds servers. A service can open a WAN port that never appears in the port-forward list.
- Give every host its own credentials, and never type a shared one on a host you suspect.
- Put any service that strangers reach in a DMZ that can reach only what it needs, and keep it on automatic updates.
- Watch the folders an application loads code from (plugins, codecs, extensions). A file there that the vendor did not ship runs with the application's rights at each start.
- Alert on sustained hypervisor CPU. A cryptominer in a guest shows there first.
- Read every setting back after an API write. A gateway can accept a write and apply nothing, and some console settings are outside the API.
- After you create a VLAN, check switch ports that have custom VLAN lists. A controller can add the new network to the excluded list of an access point's uplink port.
- Before you delete an address group, search the NAT rules as well as the firewall rules. Give every destination NAT rule a source filter.
- After any firewall or NAT change, test that the resolvers can still resolve a name that is not cached.
- When a DHCP client moves to another VLAN, make the gateway forget its client record. With DHCP snooping on, the old binding can block the client on its new VLAN.
- Verify NFS mounts with `mountpoint -q`. A lookup on an empty mount directory looks the same as a lookup on a mounted share without the file.
- Fix asymmetric routes before you add zones. A host that receives on one interface and replies on another works in an allow-all zone and fails once the gateway tracks state between zones.
- Source-based policy routing does not work for Docker-published ports: Docker's NAT rewrites the reply's source.
- Before DHCP guard starts, send one DHCP discover and list each server that answers.
- A failed reload can look like success. Check the listening sockets after a reload that changes a listen address.
- Test a forensic boot image against a decoy disk, and compare the disk hashes before and after, before you use it on evidence.
- Change network, firewall, and SSH settings on a remote host behind an automatic rollback timer, and stop the timer only from a new session ([P.1](../appendices/p-operating-system-hardening.md#p1-change-method)).
- Re-address hypervisors one at a time, as a live change with an automatic revert, and add the new cluster link before you remove the old one.
- Record traffic with a flow collector before you write zone blocks. An allow rule placed to log traffic sits ahead of existing blocks and opens them. A flow log undercounts long-lived connections such as NFS mounts.
- Before you call a server unused, check its open connections and the applications that name it.
- Before you change a shared credential, list who uses it (for a database, `pg_stat_activity`).
- Script config edits in strict mode (`set -euo pipefail`), write to a temporary file, and check its size before you replace the original.
- Enter secrets with `read -rs`. A password typed in double quotes loses `$` sequences to variable expansion.
- An emailed one-time PIN does not count as MFA.
- A backup copy of a config file keeps every secret the file held, and storage snapshots keep the copy after you delete it.
- Alert on stale data as well as on down targets. A hung exporter shows the last value, which reads as quiet.
- A scheduled repair can hide a fault. An hourly `mount -a` that restores failed mounts hides a boot order fault for months.
- Upgrade a clustered service one node at a time, and wait before you start the next node.
- Before you disable boot files on a disk, put rescue media into the host.
- Remove the mirror port with its sensor. An unused mirror destination is a passive tap.
- Before you move a network into a new zone, copy each rule that names its hosts.
- Test a lockdown with a blocked path as well as with the permitted paths.
- A personal AI chat export keeps every credential pasted into it ([Appendix H](../appendices/h-generative-ai-in-cybersecurity.md)).
- Inventory and remove the keys of an automation tool when you retire the tool.
- Plan for losing things from the first day: backups, and a written plan for using them.
- Run databases outside the container cluster, and plan replication before the first service depends on them.
- Build the security controls in with each service as you deploy it. Adding them later means reworking every service.
- Keep every change in files. A change made only in a web interface cannot be reviewed or repeated.
- Choose the platform for the people who run it. One administrator can spend more time on an orchestrator's node problems than on the services.

**Business impact analysis.** Use the method in [17.2](17-business-continuity-and-disaster-recovery.md#172-business-impact-analysis) at lab scale: list each service, what it depends on, and its MTD, RTO, and RPO. Restore in dependency order: power and the management network, then storage and DNS, then the directory and databases, then the reverse proxy and SSO, then the services behind them.

**Container cluster considerations.**

- A cluster manager has full control of every service. Access to `/var/run/docker.sock` on a manager is root on the cluster. Do not mount the socket into an internet-facing container; give the reverse proxy a read-only socket proxy that exposes only the endpoints it uses.
- A `:ro` bind mount of the Docker socket does not make the API read-only ([P.4](../appendices/p-operating-system-hardening.md#p4-linux-permissions)).
- Check the socket owner after a deploy. A container that starts as root can change the host socket's owner to its own UID.
- An HTTP health check that follows redirects can leave the container and time out through the CDN. Send the header the proxy adds, or do not follow redirects.
- Use Docker secrets for credentials. Swarm secrets cannot be changed, so put a version in the name (`_v1`, `_v2`) and point the stack at the new name to rotate.
- Before an image update that migrates its database one way, take a consistent copy with the database's own online backup.
- The Swarm `--data-path-addr` option sets where overlay traffic comes from, not where nodes listen. Limit UDP 4789 to the overlay subnet with a host firewall rule, and check `ss -ulnp` for `0.0.0.0:4789` on a node with several networks.
- Overlay networks are not encrypted by default. Create them with `--opt encrypted` where traffic crosses a shared segment.
- Do not override Docker's embedded DNS (`127.0.0.11`) with a Compose `dns:` entry. It breaks service-name resolution between containers.
- Swarm's service virtual IPs drop idle TCP connections after about 15 minutes. Set a connection pool's idle timeout below that.
- Pin images to digests and update deliberately ([12.2](../defense/12-automation-and-soar.md#122-external-script-vetting-checklist)).

## 15.3 Small Business and MSP-Supported Offices

A small office (Example Co., 5 to 50 people, no IT staff) usually gets IT from a managed service provider (MSP) or a part-time technician. The first visit sets everything that follows, so it collects the same facts every time and records what is missing as plainly as what is in place.

**First-visit assessment.** Collect these before proposing any work:

| Area | What to record |
|---|---|
| People and devices | Number of staff and of IT users; workstations and phones, and who owns each device (company or personal) |
| Operating systems and servers | The OS mix; servers on site, in the cloud, or both; their age and support status |
| Network | Firewall or router make and model; switches and access points; how remote staff connect (VPN, remote desktop, nothing) |
| Data | Where files live (NAS, a cloud drive, a personal account); which systems hold personal, health, or payment data, and so which laws apply ([O.5](../appendices/o-privacy-law-reference.md#o5-which-laws-does-this-incident-touch)) |
| Backups | None, local only, cloud, or both; the date of the last test restore |
| Security tools | Endpoint protection, email filtering, MFA (on which accounts), and any log collection |
| Applications | The business-critical applications (accounting, line-of-business, Microsoft 365 or Google Workspace) and who administers them |
| Support | The current support model and the hours support is expected |

Record each control as in place, partial, or missing, with the evidence for the rating: a screenshot, a setting, or the owner's answer. A rating without evidence is a guess, and the [audit-readiness](../assessment-audit/audit-readiness.md) work later needs the evidence.

**Findings that come up at a first visit.** One office often has several of these at once:

| Finding | Risk | First fix |
|---|---|---|
| Consumer-grade router and Wi-Fi in an office | No network separation, no logs, firmware updates stop early | A business firewall and access points with separate networks for staff, guests, and devices ([7.1](../defense/07-network-and-system-protection.md#segmentation-and-vlans)) |
| Remote staff connect with no VPN | Office systems published straight to the internet, or files copied to personal accounts | A VPN or an identity-aware access service with MFA |
| Staff use personal phones for work email, files, and business calls, with no device management | Company data on devices the company cannot lock, wipe, or check; a lost phone is a data breach | A written BYOD policy ([13.2](13-policies-and-organizational-integration.md#132-byod-policy)) and mobile device or app management that can remove company data |
| No tested backup | One ransomware incident or disk failure is permanent data loss | Backups that follow the 3-2-1 rule, with a test restore ([17.3](17-business-continuity-and-disaster-recovery.md)) |

**Order of work on a small budget.** Turn on MFA for email and cloud accounts first: it is included in most business plans, and it stops a sign-in that has only a stolen password. Then backups with a test restore, then endpoint protection and patching, then device management, then the network hardware. The [CIS Controls](../appendices/i-security-control-frameworks.md) Implementation Group 1 is the fuller version of the same list.

**When the MSP is the risk.** An MSP holds administrator access to every client it serves, so an attacker who takes over the MSP reaches all of its clients at once. The joint advisory AA22-131A (CISA, NSA, FBI, and the UK, Australian, Canadian, and New Zealand agencies, May 2022) asks both sides to act:

- The contract says which security tasks the MSP owns and which stay with the client. The client checks that the contract covers its own security requirements ([13.6](13-policies-and-organizational-integration.md#136-third-party-security-requirements) lists the clauses).
- The MSP uses MFA on every account that reaches client systems, and removes accounts that are no longer used.
- The MSP logs activity on client systems, remote management tool use included, and keeps those logs separate from the systems they record.
