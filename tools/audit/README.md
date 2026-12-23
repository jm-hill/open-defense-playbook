# Self-Audit Toolkit

Read-only scripts that check your own homelab against what it is supposed to be.
Nothing here changes a system, and every script acts only on the infrastructure
you declare in a config file. Do not point these at networks or hosts you do not
own and operate.

These support the playbook in three ways:

- They automate the host-outward troubleshooting order in
  [Appendix K](../../docs/appendices/k-network-defense-reference.md).
- They check for the hardening gaps in
  [Appendix P](../../docs/appendices/p-operating-system-hardening.md) and the
  segmentation guidance in
  [Section 15.2](../../docs/program/15-specialized-environments.md#152-lab-homelab-security).
- They are the blue-team half of a purple-team loop: run a safe emulation of an
  ATT&CK technique from [Appendix L](../../docs/appendices/l-attack-coverage.md),
  then use these to confirm the configuration it abused is actually closed.

## Supported platforms

| Side | Runs on | Needs |
|---|---|---|
| Linux / network | Any distribution with Python 3.6 or later: Debian 10 and later, Ubuntu 20.04 and later, RHEL and its rebuilds 8 and later (the platform `python3` is 3.6), Fedora, openSUSE | The standard library. PyYAML (`python3-yaml` or `python3-pyyaml`) only for `.yml` configs; every script also reads a `.json` config with the same structure. |
| Windows | Windows 10 or 11 | PowerShell 7. Every module the script uses runs natively in PowerShell 7 on Windows 10 1809 and later. |

The Linux scripts read `/proc`, `/sys`, and `/etc` directly where they can, and
treat systemd, nftables, iptables, ufw, firewalld, apt, dnf, Docker, and dig as
optional: a check whose source is absent reports `SKIP`. DNS checks use a
built-in client, so `dig` is not needed.

## Setup

```bash
cp tools/audit/inventory.example.yml tools/audit/inventory.yml   # then edit for your network
cp tools/audit/baseline.example.yml  tools/audit/baseline.yml    # then edit per host role
```

The filled-in `inventory.yml`, `baseline.yml`, and `windows/baseline.json` are
gitignored, so your real addresses and settings stay on your machine. The
`*.example.*` files are the templates and the only versions in git.

## Linux / network

| Script | What it answers | Run it on |
|---|---|---|
| `netinventory.py` | Is every expected service up? Is any host or port answering that the inventory does not list? Is a management port (SSH, Proxmox, Docker API) answering outside the Management segment? Can an isolated segment reach the others (`--from`)? | Any host that can reach the segments; for `--from`, a host inside the isolated segment |
| `healthcheck.py` | Gateways reachable; each lab resolver answers the internal name, and the name does not resolve publicly; Swarm nodes Ready and managers reachable; services at their replica counts; shared storage mounted; HTTP(S) endpoints answering, with certificate trust and expiry when a hostname is given; containers or services that override Docker's embedded DNS; overlay networks without encryption; the VXLAN port open with no firewall rule | A Swarm manager (skips cleanly elsewhere) |
| `baseline.py` | Has this host drifted from its baseline? sshd, sysctl, firewall default policy, Docker daemon, systemd units (running and enabled at boot), file owner and mode (the Docker socket), mount options, locked audit rules, SELinux or AppArmor, time sync, automatic updates that really apply, pending reboot, root on LUKS, UID 0 and password-holding accounts, group members (`docker`, `sudo`), listening ports, Proxmox VE second factors and API token privilege separation, and optionally SUID files and world-writable directories | Each host, locally, as root |

```bash
python3 tools/audit/netinventory.py              # or --segment Storage, --from Guest, --json, --strict
python3 tools/audit/healthcheck.py               # or --json, --strict
sudo python3 tools/audit/baseline.py             # or --baseline baseline.prod.yml, --json, --strict
```

`--strict` makes a script exit non-zero when it finds drift, so any of them can
run from cron or a CI job against the lab and page you on a change. `--json`
output includes a UTC collection time, so a saved run is dated evidence.

`baseline.py` needs root for `sshd -T`, `/etc/shadow`, `auditctl -s`, and the
firewall ruleset. Without root, those checks report `WARN`, never a false `OK`.

`netinventory.py` finds live hosts without ICMP: a refused TCP connection proves
a host is up just as well as an accepted one, so it needs no privileges and makes
no raw packets. It probes only the small `probe_ports` set from your inventory,
so it reconciles your asset list rather than scanning every port. It refuses a
range larger than `--max-hosts` (4096 by default), so an IPv6 /64 must be listed
as the smaller ranges you actually use.

An intrusion prevention system on the path, such as a UniFi gateway or Suricata,
can classify the sweep as port scanning and block the scanning host for some
minutes (see
[K.10](../../docs/appendices/k-network-defense-reference.md#k10-assessment-tool-quick-reference)).
Before a sweep that crosses the gateway, add the scanning host to the IPS allow
list for the run, or lower the rate, for example `--workers 8 --timeout 1`. A
sweep inside one segment does not pass through the gateway.

## Windows

`windows/Get-HostAudit.ps1` is the same idea for a Windows 10 or 11 host. It was
written for a host with no Active Directory to receive Group Policy, and it also
runs on a domain member: it reads the same local settings and adds a `WARN` row,
because domain Group Policy can set or revert them. Compare with `gpresult /h`
before you change a setting locally. It reads and compares to
`windows/baseline.json`:

- OS build, firewall state and default inbound action per profile
- SMB signing (server and client), SMBv1 (setting and optional feature), insecure guest logons
- LLMNR, NetBIOS over TCP/IP, RDP state and NLA
- Local password, history, and lockout policy (read through `NetUserModalsGet`, so it works in any display language and on a domain member)
- Advanced audit policy subcategories and the subcategory override (P.2)
- Logon banner, Guest and built-in Administrator state, members of the local Administrators group (by SID). On a domain member, add `Domain Admins` to `AdministratorsAllowed` (the join adds that group), and expect the password and lockout rows to show the domain's values, not the values set locally before the join
- UAC, LSA protection (confirmed from the boot event), Credential Guard (Enterprise and Education only), WDigest
- Secure Boot, BitLocker on the system drive
- Defender state, tamper protection, running mode, signature age, PUA and network protection, ASR rules in Block mode
- PowerShell script block logging (Windows PowerShell and PowerShell 7) and PowerShell 2.0 removal
- Security log size, days since the last successful update, pending reboot, AutoRun, and service states

```powershell
Copy-Item tools\audit\windows\baseline.example.json tools\audit\windows\baseline.json
# edit baseline.json, then, in an elevated PowerShell 7 session:
.\tools\audit\windows\Get-HostAudit.ps1            # or -Json, -Strict
```

A copy downloaded through a browser carries the Windows mark of a file from the
internet. Under the `RemoteSigned` execution policy that blocks an unsigned
script, and a hidden or scheduled run then prints nothing. Read the script, then
remove the mark with `Unblock-File .\tools\audit\windows\Get-HostAudit.ps1`. A
clone made with `git` has no mark.

Run it elevated: audit policy, BitLocker, and the Security log need it, and
without elevation those checks report `WARN`. The exit code is 0, 1 with
`-Strict` when a row is `DRIFT` or `MISSING`, and 2 when the baseline file is
not found. Service rows are named `service.<name>.Status` (running or stopped)
and `service.<name>.StartType` (disabled). The audit policy check parses
English `auditpol` output; on another display language those rows report `SKIP`.

## What the results mean

`OK` matches the baseline. `DRIFT` is a live value that differs from what you
declared. `MISSING` is a thing the baseline expects that is not there. `WARN` is
something the script could not fully confirm (missing privileges, or a control
working as intended, such as a gateway that filters management traffic from a
client VLAN). `SKIP` means the source for that check is not present on this host.

A finding is a prompt to look, not proof of compromise. Reconcile it against a
recent change first, the same way the [Malicious Network Behavior](../../docs/incident-response/playbooks/network/malicious-network-behavior.md)
play says to rule out legitimate causes before escalating.

## Testing

The Linux scripts were run against a live Ubuntu 24.04 host and against local
stand-ins (a stub DNS server, HTTP and TLS servers, a stub `docker` command).
The Windows script was parsed and checked with PSScriptAnalyzer against the
PowerShell 7.0 Windows 10 compatibility profile, and run under PowerShell 7 with
stubbed Windows cmdlets for a hardened host and a misconfigured one. It
has run elevated and non-elevated on a domain-joined Windows 11
25H2 host. That run found the two problems fixed since: the password policy
section reported `SKIP` on a domain member, and the non-elevated Security log
check reported `SKIP` instead of `WARN`. A second run of the fixed script on the
same host, elevated and non-elevated, confirmed both fixes and the domain `WARN`
row: the password section read the same values as `net accounts`, and every
other row matched the first run.
The same day it ran on a Windows 11 Pro 26H2 virtual machine with PowerShell 7.7:
as a workgroup host, again after the baseline settings were applied (20 rows
changed from `DRIFT` to `OK`), and again after a domain join. A standard user
over SSH found a third problem, fixed since: Windows refused every WMI query in
that session, and the script stopped before it printed a report. It now takes
the host facts from the registry, and domain membership from
`NetGetJoinInformation`, and adds a `WARN` row named `wmi`.
