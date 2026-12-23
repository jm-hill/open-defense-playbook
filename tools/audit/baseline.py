#!/usr/bin/env python3
"""Config-baseline drift for a Linux host: compare live settings to baseline.yml.

SCOPE: read-only, local host. Every value is collected by reading a file under
/proc, /sys, or /etc, or by a read-only command (`sshd -T`, `systemctl show`,
`auditctl -s`, `nft list ruleset`). Nothing is changed. Run it on each host and
it reports where the running config has drifted from the baseline you committed.

This is the "known-good vs actual" check: the Linux equivalent of auditing Group
Policy against a baseline, for a fleet that has no domain. The checks follow
Appendix P (P.4 permissions and the Docker socket, P.5 accounts, firewall,
listening services, patching, locked audit rules, and Proxmox MFA and API
tokens; P.7 hypervisors) and K.14 (time).

    python3 tools/audit/baseline.py
    python3 tools/audit/baseline.py --json
    python3 tools/audit/baseline.py --strict       # exit 1 on any drift
    python3 tools/audit/baseline.py --baseline baseline.prod.yml

Run it as root. Several sources (sshd -T, /etc/shadow, auditctl, nft, ufw) are
readable only by root; without it those checks report WARN, not a false OK.

Portability: Python 3.6 or later and the standard library. PyYAML is needed only
for a .yml baseline; a .json baseline needs nothing else. systemd, nftables,
iptables, ufw, firewalld, apt, and dnf are each optional: a check whose source is
absent reports SKIP.
"""
import argparse
import datetime
import grp
import json
import os
import platform
import pwd
import re
import shutil
import socket
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SBIN = os.pathsep.join(["/usr/local/sbin", "/usr/sbin", "/sbin"])
OK, DRIFT, MISSING, WARN, SKIP = "OK", "DRIFT", "MISSING", "WARN", "SKIP"
IS_ROOT = hasattr(os, "geteuid") and os.geteuid() == 0


class Skip(Exception):
    """The source for a check is not on this host."""


class NeedRoot(Exception):
    """The source exists but only root can read it."""


# ---------------------------------------------------------------- helpers

def which(name):
    return shutil.which(name) or shutil.which(name, path=SBIN)


def run(cmd, timeout=20):
    """Run a read-only command. Return (rc, stdout, stderr); rc is None if the program is absent."""
    exe = which(cmd[0])
    if not exe:
        return None, "", ""
    try:
        p = subprocess.run([exe] + list(cmd[1:]), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           universal_newlines=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (subprocess.TimeoutExpired, OSError) as e:
        return 1, "", str(e)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except FileNotFoundError:
        return None
    except PermissionError:
        raise NeedRoot(path)


def norm(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    return " ".join(str(v).split()).lower()


def as_list(v):
    return v if isinstance(v, list) else [v]


def first_line(text):
    return (text.strip().splitlines() or [""])[0]


class Rows:
    def __init__(self):
        self.rows = []

    def add(self, status, key, detail=""):
        self.rows.append({"status": status, "key": key, "detail": detail})

    def equal(self, key, want, have):
        """OK when the live value matches the wanted value or any value in a wanted list."""
        if have is None:
            self.add(MISSING, key, "not set / not found")
            return
        allowed = [norm(x) for x in as_list(want)]
        if norm(have) in allowed:
            self.add(OK, key, str(have))
        else:
            self.add(DRIFT, key, "got {!r}, want {}".format(have, " or ".join(allowed)))

    def section(self, name, fn, *args):
        """Run one section; turn Skip and NeedRoot into a single row."""
        try:
            fn(self, *args)
        except Skip as e:
            self.add(SKIP, name, str(e) or "source not present on this host")
        except NeedRoot as e:
            self.add(WARN, name, "needs root to read {}".format(e))


# ---------------------------------------------------------------- sshd (P.8, 13.4)

# OpenSSH 8.7 renamed ChallengeResponseAuthentication to KbdInteractiveAuthentication.
# Hosts three releases back (OpenSSH 7.9 to 8.4) report only the old name.
SSHD_ALIASES = {"kbdinteractiveauthentication": "challengeresponseauthentication"}


def sec_sshd(rows, want):
    if not which("sshd"):
        raise Skip("sshd not installed")
    rc, out, err = run(["sshd", "-T"])
    if rc != 0:
        if not IS_ROOT:
            raise NeedRoot("the host keys (sshd -T)")
        # Ubuntu socket activation leaves /run/sshd missing until the first connection.
        raise Skip("sshd -T failed: {}".format(first_line(err) or "no output"))
    live = {}
    for line in out.splitlines():
        k, _, v = line.partition(" ")
        if k:
            live.setdefault(k.lower(), v.strip())
    for key, value in want.items():
        key = key.lower()
        have = live.get(key, live.get(SSHD_ALIASES.get(key, ""), None))
        rows.equal("sshd." + key, value, have)


# ---------------------------------------------------------------- sysctl

def sec_sysctl(rows, want):
    for key, value in want.items():
        text = read("/proc/sys/" + key.replace(".", "/"))
        if text is None:
            rc, out, _ = run(["sysctl", "-n", key])
            text = out if rc == 0 else None
        rows.equal("sysctl." + key, value, None if text is None else " ".join(text.split()))


# ---------------------------------------------------------------- firewall (P.5)

def firewall_default_input():
    """Return (backend, policy) for the host firewall's default inbound action."""
    rc, out, _ = run(["ufw", "status", "verbose"])
    if rc == 0 and "Status: active" in out:
        m = re.search(r"Default:\s*(\w+)\s*\(incoming\)", out)
        return "ufw", m.group(1).lower() if m else None
    rc, out, _ = run(["firewall-cmd", "--state"])
    if rc == 0 and out.strip() == "running":
        _, zone, _ = run(["firewall-cmd", "--get-default-zone"])
        _, target, _ = run(["firewall-cmd", "--zone=" + zone.strip(), "--get-target"])
        target = target.strip().lower()
        # A zone target of "default" rejects traffic that no rule in the zone accepts.
        return "firewalld (zone {})".format(zone.strip()), {"default": "reject", "%%reject%%": "reject"}.get(target, target)
    rc, out, _ = run(["nft", "list", "ruleset"])
    if rc == 0 and out.strip():
        policies = re.findall(r"type filter hook input priority [^;]+;\s*policy (\w+)", out)
        if policies:
            # A packet must pass every base chain on the input hook: one drop policy drops it.
            return "nftables", "drop" if "drop" in policies else policies[0]
    rc, out, _ = run(["iptables", "-S", "INPUT"])
    if rc == 0:
        m = re.search(r"^-P INPUT (\w+)", out, re.M)
        if m:
            return "iptables", m.group(1).lower()
    if not IS_ROOT and any(which(t) for t in ("ufw", "firewall-cmd", "nft", "iptables")):
        raise NeedRoot("the firewall ruleset")
    raise Skip("no active ufw, firewalld, nftables, or iptables ruleset")


def sec_firewall(rows, want):
    backend, policy = firewall_default_input()
    for key, value in want.items():
        if key == "default_input":
            rows.equal("firewall.default_input", value, policy)
            rows.rows[-1]["detail"] += " ({})".format(backend)
        else:
            rows.add(WARN, "firewall." + key, "unknown key")


# ---------------------------------------------------------------- Docker daemon (P.4)

def sec_docker_daemon(rows, want):
    path = Path("/etc/docker/daemon.json")
    if not path.exists():
        if not which("dockerd") and not which("docker"):
            raise Skip("Docker not installed")
        live = {}  # Docker with no daemon.json runs every key at its default
    else:
        try:
            live = json.loads(read(str(path)) or "{}")
        except ValueError as e:
            rows.add(DRIFT, "docker_daemon", "daemon.json is not valid JSON: {}".format(e))
            return
    for key, value in want.items():
        rows.equal("docker_daemon." + key, value, live.get(key))


# ---------------------------------------------------------------- systemd units

def unit_props(unit):
    rc, out, err = run(["systemctl", "show", unit, "-p", "LoadState", "-p", "ActiveState", "-p", "UnitFileState"])
    if rc is None:
        raise Skip("systemctl not present (not a systemd host)")
    if rc != 0 or "LoadState=" not in out:
        # e.g. a container: "System has not been booted with systemd"
        raise Skip("systemd not running: {}".format(first_line(err) or "no unit data"))
    props = dict(line.partition("=")[::2] for line in out.splitlines() if "=" in line)
    return props


def sec_services(rows, want):
    """unit: active          -> ActiveState must be active
    unit: {active: active, enabled: enabled}  -> also check it starts at boot (P.5)"""
    for unit, value in want.items():
        props = unit_props(unit)
        if props.get("LoadState") == "not-found":
            rows.add(MISSING, "service." + unit, "unit not installed")
            continue
        spec = value if isinstance(value, dict) else {"active": value}
        if "active" in spec:
            rows.equal("service.{}.active".format(unit), spec["active"], props.get("ActiveState"))
        if "enabled" in spec:
            rows.equal("service.{}.enabled".format(unit), spec["enabled"], props.get("UnitFileState"))


# ---------------------------------------------------------------- files (P.4)

def sec_files(rows, want):
    """path: {owner: root, group: docker, mode: "0660"}  or  {mode_max: "0640"}"""
    for path, spec in want.items():
        try:
            st = os.stat(path)
        except FileNotFoundError:
            rows.add(MISSING if spec.get("required", True) else OK, "file." + path, "does not exist")
            continue
        except PermissionError:
            raise NeedRoot(path)
        mode = stat.S_IMODE(st.st_mode)
        try:
            owner = pwd.getpwuid(st.st_uid).pw_name
        except KeyError:
            owner = str(st.st_uid)
        try:
            group = grp.getgrgid(st.st_gid).gr_name
        except KeyError:
            group = str(st.st_gid)
        if "owner" in spec:
            rows.equal("file.{}.owner".format(path), spec["owner"], owner)
        if "group" in spec:
            rows.equal("file.{}.group".format(path), spec["group"], group)
        if "mode" in spec:
            rows.equal("file.{}.mode".format(path), [format(int(str(m), 8), "04o") for m in as_list(spec["mode"])],
                       format(mode, "04o"))
        if "mode_max" in spec:
            cap = int(str(spec["mode_max"]), 8)
            extra = mode & ~cap
            rows.add(OK if not extra else DRIFT, "file.{}.mode".format(path),
                     "{:04o}".format(mode) + ("" if not extra else " (want no bits beyond {:04o})".format(cap)))


# ---------------------------------------------------------------- mounts

def mountinfo():
    """Mount point -> (fstype, source, set of options), from /proc/self/mountinfo (no stat, so a hung NFS mount cannot hang the check)."""
    text = read("/proc/self/mountinfo") or ""
    mounts = {}
    for line in text.splitlines():
        pre, _, post = line.partition(" - ")
        f, g = pre.split(), post.split()
        if len(f) < 6 or len(g) < 3:
            continue
        point = f[4].replace("\\040", " ")
        opts = set(f[5].split(",")) | set(g[2].split(","))
        mounts[point] = (g[0], g[1], opts)
    return mounts


def sec_mounts(rows, want):
    """/dev/shm: [nodev, nosuid, noexec]"""
    mounts = mountinfo()
    if not mounts:
        raise Skip("/proc/self/mountinfo not readable")
    for point, opts in want.items():
        if point not in mounts:
            rows.add(MISSING, "mount." + point, "not a separate mount")
            continue
        missing = [o for o in as_list(opts) if o not in mounts[point][2]]
        rows.add(DRIFT if missing else OK, "mount." + point,
                 "missing " + ", ".join(missing) if missing else ", ".join(as_list(opts)))


# ---------------------------------------------------------------- auditd (P.5 locked rules)

def sec_auditd(rows, want):
    if not which("auditctl"):
        raise Skip("auditctl not installed")
    rc, out, err = run(["auditctl", "-s"])
    if rc != 0:
        if not IS_ROOT:
            raise NeedRoot("the audit status (auditctl -s)")
        raise Skip("auditctl -s failed: {}".format(first_line(err)))
    live = dict((ln.split(" ", 1) + [""])[:2] for ln in out.splitlines() if ln.strip())
    for key, value in want.items():
        rows.equal("auditd." + key, value, live.get(key, "").strip() or None)


# ---------------------------------------------------------------- mandatory access control

def mac_state():
    states = []
    enforce = read("/sys/fs/selinux/enforce")
    if enforce is not None:
        states.append("selinux enforcing" if enforce.strip() == "1" else "selinux permissive")
    aa = read("/sys/module/apparmor/parameters/enabled")
    if aa is not None and aa.strip().upper() == "Y":
        states.append("apparmor enabled")
    return states or ["none"]


def sec_mac(rows, want):
    """mac: ["selinux enforcing", "apparmor enabled"]  (any one is enough)"""
    states = mac_state()
    allowed = [norm(x) for x in as_list(want)]
    hit = [s for s in states if s in allowed]
    rows.add(OK if hit else DRIFT, "mac", ", ".join(states) + ("" if hit else " (want {})".format(" or ".join(allowed))))


# ---------------------------------------------------------------- time (K.14)

def time_synchronized():
    rc, out, _ = run(["timedatectl", "show", "-p", "NTPSynchronized", "--value"])
    if rc == 0 and out.strip() in ("yes", "no"):
        return out.strip(), "timedatectl"
    rc, out, _ = run(["timedatectl", "status"])  # systemd before 239 has no `show`
    m = re.search(r"(?:System clock|NTP) synchronized:\s*(yes|no)", out or "")
    if m:
        return m.group(1), "timedatectl"
    rc, out, _ = run(["chronyc", "tracking"])
    if rc == 0:
        m = re.search(r"Leap status\s*:\s*(\w+)", out)
        return ("yes" if m and m.group(1) == "Normal" else "no"), "chronyc"
    raise Skip("no timedatectl or chronyc")


def sec_time(rows, want):
    for key, value in want.items():
        if key == "synchronized":
            have, src = time_synchronized()
            rows.equal("time.synchronized", value, have)
            rows.rows[-1]["detail"] += " ({})".format(src)
        else:
            rows.add(WARN, "time." + key, "unknown key")


# ---------------------------------------------------------------- updates (P.5 patching)

def apt_automatic():
    rc, out, _ = run(["apt-config", "dump"])
    if rc != 0:
        return None
    conf = dict(re.findall(r'^(APT::Periodic::[\w-]+) "([^"]*)";', out, re.M))
    enable = conf.get("APT::Periodic::Enable", "1")  # apt's default is on
    uu = conf.get("APT::Periodic::Unattended-Upgrade", "0")
    installed = bool(which("unattended-upgrade"))
    ok = enable != "0" and uu not in ("0", "") and installed
    detail = "APT::Periodic::Enable={} Unattended-Upgrade={} unattended-upgrades {}".format(
        enable, uu, "installed" if installed else "not installed")
    return ("yes" if ok else "no"), detail


def dnf_automatic():
    # dnf 4 ships dnf-automatic*.timer; Fedora's dnf5 ships dnf5-automatic.timer.
    timers = ["dnf-automatic-install.timer", "dnf-automatic.timer", "dnf5-automatic.timer"]
    if not which("dnf") or not which("systemctl"):
        return None
    try:
        active = [t for t in timers if unit_props(t).get("ActiveState") == "active"]
    except Skip:
        return None
    if not active:
        return "no", "no dnf automatic timer active"
    if active == ["dnf-automatic.timer"]:
        conf = read("/etc/dnf/automatic.conf") or ""
        m = re.search(r"^\s*apply_updates\s*=\s*(\S+)", conf, re.M)
        if not m or m.group(1).lower() not in ("yes", "true", "1"):
            # The timer runs but only downloads: the case P.5 warns about.
            return "no", "dnf-automatic.timer active but apply_updates is not yes"
    return "yes", ", ".join(active) + " active"


def kernel_key(name):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", name)]


def reboot_required():
    if os.path.exists("/var/run/reboot-required"):
        pkgs = (read("/var/run/reboot-required.pkgs") or "").split()
        return "yes", "/var/run/reboot-required" + (" ({})".format(", ".join(sorted(set(pkgs))[:5])) if pkgs else "")
    for cmd in (["needs-restarting", "-r"], ["dnf", "needs-restarting", "-r"]):
        rc, out, _ = run(cmd)
        if rc in (0, 1):
            return ("yes" if rc == 1 else "no"), " ".join(cmd)
    # Fallback for any distro: is the running kernel the newest one installed?
    for base in ("/usr/lib/modules", "/lib/modules"):
        if os.path.isdir(base):
            kernels = [k for k in os.listdir(base) if os.path.isdir(os.path.join(base, k, "kernel"))]
            if kernels:
                newest = max(kernels, key=kernel_key)
                running = platform.release()
                return ("no" if running == newest else "yes"), "running {}, newest installed {}".format(running, newest)
    raise Skip("no reboot-required marker, needs-restarting, or module tree")


def sec_updates(rows, want):
    for key, value in want.items():
        if key == "automatic":
            got = apt_automatic() or dnf_automatic()
            if got is None:
                rows.add(SKIP, "updates.automatic", "neither apt nor dnf found")
                continue
            rows.equal("updates.automatic", "yes" if value is True else value, got[0])
            rows.rows[-1]["detail"] += " ({})".format(got[1])
        elif key == "reboot_required":
            have, src = reboot_required()
            rows.equal("updates.reboot_required", "yes" if value is True else "no" if value is False else value, have)
            rows.rows[-1]["detail"] += " ({})".format(src)
        else:
            rows.add(WARN, "updates." + key, "unknown key")


# ---------------------------------------------------------------- disk encryption (P.6)

def sec_encryption(rows, want):
    if "root_on_luks" not in want:
        return
    root = mountinfo().get("/")
    if not root:
        raise Skip("root mount not found")
    source = re.sub(r"\[.*\]$", "", root[1])  # btrfs shows /dev/x[/@subvol]
    if not source.startswith("/dev/"):
        raise Skip("root is on {} ({}), not a block device".format(source, root[0]))
    rc, out, _ = run(["lsblk", "-nso", "TYPE", source])
    if rc is None:
        raise Skip("lsblk not installed")
    on_luks = "crypt" in out.split()
    rows.equal("encryption.root_on_luks", want["root_on_luks"], on_luks)
    rows.rows[-1]["detail"] += " ({})".format(source)


# ---------------------------------------------------------------- accounts (P.5)

def sec_accounts(rows, want):
    users = pwd.getpwall()
    if "uid0" in want:
        uid0 = sorted(u.pw_name for u in users if u.pw_uid == 0)
        extra = [u for u in uid0 if u not in as_list(want["uid0"])]
        rows.add(DRIFT if extra else OK, "accounts.uid0", ", ".join(uid0) + (" (unexpected: {})".format(", ".join(extra)) if extra else ""))
    if "password_allowed" in want or want.get("no_empty_passwords"):
        shadow = read("/etc/shadow")
        if shadow is None:
            raise Skip("/etc/shadow not present")
        entries = [ln.split(":") for ln in shadow.splitlines() if ln.count(":") >= 2]
        if want.get("no_empty_passwords"):
            empty = sorted(e[0] for e in entries if e[1] == "")
            rows.add(DRIFT if empty else OK, "accounts.no_empty_passwords",
                     "empty password: " + ", ".join(empty) if empty else "none empty")
        if "password_allowed" in want:
            # A hash (not "!", "*", or empty) means the account can log in with a password,
            # including through a PAM realm such as Proxmox's (P.5).
            withpw = sorted(e[0] for e in entries if e[1] and e[1][0] not in "!*")
            extra = [u for u in withpw if u not in as_list(want["password_allowed"])]
            rows.add(DRIFT if extra else OK, "accounts.password_allowed",
                     (", ".join(withpw) or "no account has a password hash") + (" (unexpected: {})".format(", ".join(extra)) if extra else ""))
    if want.get("history_not_devnull"):
        bad = []
        for u in users:
            if u.pw_uid != 0 and u.pw_uid < 1000:
                continue
            hist = os.path.join(u.pw_dir, ".bash_history")
            try:
                if os.path.islink(hist) and os.path.realpath(hist) == "/dev/null":
                    bad.append(u.pw_name)
            except OSError:
                pass
        rows.add(DRIFT if bad else OK, "accounts.history_not_devnull",
                 "history linked to /dev/null: " + ", ".join(bad) if bad else "no history file linked to /dev/null")


def sec_groups(rows, want):
    """docker: [alice]   (every member of docker is root on the host, P.4)"""
    users = pwd.getpwall()
    for name, allowed in want.items():
        try:
            g = grp.getgrnam(name)
        except KeyError:
            rows.add(OK, "group." + name, "group does not exist")
            continue
        members = sorted(set(g.gr_mem) | {u.pw_name for u in users if u.pw_gid == g.gr_gid})
        extra = [m for m in members if m not in as_list(allowed or [])]
        rows.add(DRIFT if extra else OK, "group." + name,
                 (", ".join(members) or "no members") + (" (unexpected: {})".format(", ".join(extra)) if extra else ""))


# ---------------------------------------------------------------- listening services (P.5)

def hex_addr(h):
    raw = bytes.fromhex(h)
    if len(raw) == 4:
        return socket.inet_ntop(socket.AF_INET, raw[::-1])
    # /proc stores IPv6 as four little-endian 32-bit words.
    return socket.inet_ntop(socket.AF_INET6, b"".join(raw[i:i + 4][::-1] for i in range(0, 16, 4)))


def socket_owners():
    """Socket inode -> process name. Complete only for root."""
    owners = {}
    for pid in filter(str.isdigit, os.listdir("/proc")):
        fd_dir = "/proc/{}/fd".format(pid)
        try:
            fds = os.listdir(fd_dir)
            comm = (read("/proc/{}/comm".format(pid)) or "?").strip()
        except (OSError, NeedRoot):
            continue
        for fd in fds:
            try:
                link = os.readlink(os.path.join(fd_dir, fd))
            except OSError:
                continue
            if link.startswith("socket:["):
                owners[link[8:-1]] = comm
    return owners


def listening():
    """Yield (proto, address, port, inode) for sockets that accept traffic from other hosts."""
    for proto, files, state in (("tcp", ("tcp", "tcp6"), "0A"), ("udp", ("udp", "udp6"), "07")):
        for f in files:
            text = read("/proc/net/" + f)
            for line in (text or "").splitlines()[1:]:
                p = line.split()
                if len(p) < 10 or p[3] != state:
                    continue
                addr_hex, port_hex = p[1].split(":")
                addr = hex_addr(addr_hex)
                if addr.startswith("127.") or addr == "::1" or addr.startswith("::ffff:127."):
                    continue
                yield proto, addr, int(port_hex, 16), p[9]


def sec_listening(rows, want):
    """listening: {tcp: [22], udp: []}  -> any other port bound to a non-loopback address is drift"""
    if read("/proc/net/tcp") is None:
        raise Skip("/proc/net not available")
    owners = socket_owners()
    seen = {}
    for proto, addr, port, inode in listening():
        seen.setdefault((proto, port), set()).add("{} {}".format(addr, owners.get(inode, "")).strip())
    for proto in ("tcp", "udp"):
        if proto not in want:
            continue
        allowed = set(int(p) for p in as_list(want[proto] or []))
        extra = sorted(p for (pr, p) in seen if pr == proto and p not in allowed)
        for port in extra:
            rows.add(DRIFT, "listening.{}.{}".format(proto, port), "; ".join(sorted(seen[(proto, port)])) + " (not in baseline)")
        absent = sorted(allowed - {p for (pr, p) in seen if pr == proto})
        rows.add(OK if not extra else DRIFT, "listening." + proto,
                 "{} allowed port(s) listening, {} unexpected".format(len(allowed) - len(absent), len(extra))
                 + ("" if IS_ROOT else "; run as root to name the owning programs"))


# ---------------------------------------------------------------- filesystem walk (P.4)

def sec_filesystem(rows, want):
    """suid_allowed: [...]; no_world_writable_without_sticky: true. Walks / on its own filesystem only."""
    if not want:
        return
    root_dev = os.stat("/").st_dev
    exclude = set(as_list(want.get("exclude", ["/proc", "/sys", "/dev", "/run", "/var/lib/docker", "/var/lib/containers"])))
    suid, ww = [], []
    for dirpath, dirnames, filenames in os.walk("/", onerror=None):
        keep = []
        for d in dirnames:
            full = os.path.join(dirpath, d)
            if full in exclude:
                continue
            try:
                st = os.lstat(full)
            except OSError:
                continue
            if st.st_dev != root_dev or stat.S_ISLNK(st.st_mode):
                continue
            if st.st_mode & stat.S_IWOTH and not st.st_mode & stat.S_ISVTX:
                ww.append(full)
            keep.append(d)
        dirnames[:] = keep
        for f in filenames:
            full = os.path.join(dirpath, f)
            try:
                st = os.lstat(full)
            except OSError:
                continue
            if stat.S_ISREG(st.st_mode) and st.st_mode & stat.S_ISUID:
                suid.append(full)
    if "suid_allowed" in want:
        allowed = set(as_list(want["suid_allowed"] or []))
        extra = sorted(set(suid) - allowed)
        for path in extra:
            rows.add(DRIFT, "filesystem.suid", "{} is SUID and not in the baseline list".format(path))
        rows.add(OK if not extra else DRIFT, "filesystem.suid_allowed", "{} SUID file(s), {} not in the list".format(len(suid), len(extra)))
    if want.get("no_world_writable_without_sticky"):
        for path in sorted(ww)[:20]:
            rows.add(DRIFT, "filesystem.world_writable", path + " is world-writable with no sticky bit")
        rows.add(OK if not ww else DRIFT, "filesystem.no_world_writable_without_sticky", "{} found".format(len(ww)))


# ---------------------------------------------------------------- Proxmox VE access (P.5, P.7)

def pvesh_json(path):
    rc, out, err = run(["pvesh", "get", path, "--output-format", "json"], timeout=30)
    if rc != 0:
        raise ValueError(first_line(err) or "pvesh failed")
    return json.loads(out or "null")


def sec_proxmox(rows, want):
    """tfa_required: every enabled user has a second factor (TOTP on root@pam covers root only);
    tfa_exempt: users allowed without one; token_privsep_required: no token holds all of its user's rights."""
    if not which("pvesh"):
        raise Skip("not a Proxmox VE node")
    if not IS_ROOT:
        raise NeedRoot("the Proxmox access configuration (pvesh)")
    try:
        users = [u for u in pvesh_json("/access/users") or [] if str(u.get("enable", 1)) not in ("0", "False", "false")]
    except ValueError as e:
        raise Skip("pvesh get /access/users: {}".format(e))
    exempt = set(as_list(want.get("tfa_exempt") or []))
    no_tfa, open_tokens = [], []
    for u in users:
        uid = u["userid"]
        if want.get("tfa_required") and uid not in exempt:
            try:
                entries = pvesh_json("/access/tfa/" + uid) or []
            except ValueError:
                entries = []
            # A recovery key list is a fallback, not a second factor.
            factors = [e for e in entries if e.get("type") != "recovery" and str(e.get("enable", 1)) not in ("0", "False", "false")]
            if not factors:
                no_tfa.append(uid)
        if want.get("token_privsep_required"):
            try:
                tokens = pvesh_json("/access/users/{}/token".format(uid)) or []
            except ValueError:
                tokens = []
            open_tokens += ["{}!{}".format(uid, t.get("tokenid")) for t in tokens if str(t.get("privsep", 1)) in ("0", "False", "false")]
    if want.get("tfa_required"):
        rows.add(DRIFT if no_tfa else OK, "proxmox.tfa_required",
                 "no second factor: " + ", ".join(no_tfa) if no_tfa else "{} enabled user(s) checked".format(len(users)))
    if want.get("token_privsep_required"):
        rows.add(DRIFT if open_tokens else OK, "proxmox.token_privsep_required",
                 "full user rights (privsep 0): " + ", ".join(open_tokens) if open_tokens else "every token has privilege separation")


# ---------------------------------------------------------------- main

SECTIONS = [
    ("sshd", sec_sshd), ("sysctl", sec_sysctl), ("firewall", sec_firewall),
    ("docker_daemon", sec_docker_daemon), ("services", sec_services), ("files", sec_files),
    ("mounts", sec_mounts), ("auditd", sec_auditd), ("mac", sec_mac), ("time", sec_time),
    ("updates", sec_updates), ("encryption", sec_encryption), ("accounts", sec_accounts),
    ("groups", sec_groups), ("listening", sec_listening), ("proxmox", sec_proxmox), ("filesystem", sec_filesystem),
]


def load_baseline(path):
    if not path.exists():
        sys.exit("{} not found. Copy baseline.example.yml to baseline.yml and edit it.".format(path))
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    try:
        import yaml
    except ImportError:
        sys.exit("PyYAML is not installed. Install python3-yaml (Debian) or python3-pyyaml (RHEL), "
                 "or convert the baseline to JSON and pass --baseline baseline.json.")
    return yaml.safe_load(text) or {}


def host_facts():
    osr = read("/etc/os-release") or ""
    m = re.search(r'^PRETTY_NAME="?([^"\n]+)', osr, re.M)
    return {"os": m.group(1) if m else platform.system(), "kernel": platform.release(),
            "python": platform.python_version(), "root": IS_ROOT,
            "collected_at": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--baseline", default=str(HERE / "baseline.yml"))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any DRIFT or MISSING")
    args = ap.parse_args()

    base = load_baseline(Path(args.baseline))
    if "packages" in base and "services" not in base:
        base["services"] = base.pop("packages")  # name used before December 2026
    unknown = sorted(set(base) - {n for n, _ in SECTIONS})

    rows = Rows()
    if not IS_ROOT:
        rows.add(WARN, "privileges", "not running as root: sshd, shadow, auditd, and firewall checks will be incomplete")
    for name, fn in SECTIONS:
        if name in base and base[name] not in (None, {}, []):
            rows.section(name, fn, base[name])
    for name in unknown:
        rows.add(WARN, name, "unknown baseline section, not checked")

    drifted = sum(1 for r in rows.rows if r["status"] in (DRIFT, MISSING))
    if args.json:
        print(json.dumps({"host": host_facts(), "rows": rows.rows, "drift": drifted}, indent=2))
    else:
        facts = host_facts()
        print("{os}, kernel {kernel}, Python {python}, collected {collected_at}\n".format(**facts))
        width = max((len(r["key"]) for r in rows.rows), default=10)
        for r in rows.rows:
            print("  [{:<7}] {:<{w}}  {}".format(r["status"], r["key"], r["detail"], w=width))
        print("\n{} drift/missing item(s) of {} checked".format(drifted, len(rows.rows)))
    return 1 if (args.strict and drifted) else 0


if __name__ == "__main__":
    sys.exit(main())
