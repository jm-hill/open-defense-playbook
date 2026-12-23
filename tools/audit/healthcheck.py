#!/usr/bin/env python3
"""Common-error checks for the homelab, run from a Swarm manager or any lab host.

SCOPE: read-only, against your own infrastructure. Each check reports OK / WARN /
FAIL and skips cleanly when the tool it needs is not on this host, so the same
script is safe to run on a manager node, a worker, or a plain Linux box. It starts
no containers, pulls no images, and changes no setting.

Checks, grouped the way they fail in practice:

  Connectivity  gateway reachable; each lab resolver answers (and answers the
                internal-only name); the internal name does NOT resolve on a
                public resolver.
  Swarm         every node Ready, every manager reachable, every replicated
                service at its desired replica count, jobs completed.
  Storage       the shared-storage mount is present.
  Ingress       each declared HTTP(S) endpoint answers HTTP; with a hostname,
                its certificate is trusted and not near expiry.
  Gotchas       containers or services that override Docker's embedded DNS with
                a `dns:` entry (a common failure); overlay networks without
                encryption; the VXLAN port (UDP 4789) answering on every address
                with no firewall rule for it (P.5).

    python3 tools/audit/healthcheck.py
    python3 tools/audit/healthcheck.py --json
    python3 tools/audit/healthcheck.py --strict     # exit 1 on any FAIL

Portability: Python 3.6 or later, the standard library, and PyYAML (or a .json
inventory). DNS queries use a built-in client, so dig is not needed.
"""
import argparse
import datetime
import http.client
import json
import os
import random
import re
import shutil
import socket
import ssl
import struct
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OK, WARN, FAIL, SKIP = "OK", "WARN", "FAIL", "SKIP"
SBIN = os.pathsep.join(["/usr/local/sbin", "/usr/sbin", "/sbin"])


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, check, detail=""):
        self.rows.append({"status": status, "check": check, "detail": detail})

    @property
    def failed(self):
        return any(r["status"] == FAIL for r in self.rows)


def run(cmd, timeout=15):
    """Run a read-only command; return (rc, stdout, stderr), or (None, '', '') if it is not installed."""
    exe = shutil.which(cmd[0]) or shutil.which(cmd[0], path=SBIN)
    if not exe:
        return None, "", ""
    try:
        p = subprocess.run([exe] + list(cmd[1:]), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           universal_newlines=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (subprocess.TimeoutExpired, OSError) as e:
        return 1, "", str(e)


def tcp_answers(host, port, timeout=2.0):
    """True if the host answered at all: an accepted or a refused connection both prove it is up."""
    try:
        with socket.create_connection((host, port), timeout):
            return True
    except ConnectionRefusedError:
        return True
    except OSError:
        return False


# ---------------------------------------------------------------- DNS (stdlib client)

RCODES = {0: "NOERROR", 1: "FORMERR", 2: "SERVFAIL", 3: "NXDOMAIN", 4: "NOTIMP", 5: "REFUSED"}


def dns_query(server, name, qtype=1, timeout=2.0):
    """Send one recursive query over UDP. Return (rcode name, [answers]) or raise OSError on no reply."""
    qid = random.randint(0, 0xFFFF)
    labels = [l for l in name.rstrip(".").split(".") if l]
    qname = b"".join(struct.pack("B", len(l)) + l.encode("idna") for l in labels) + b"\x00"
    packet = struct.pack("!HHHHHH", qid, 0x0100, 1, 0, 0, 0) + qname + struct.pack("!HH", qtype, 1)
    family = socket.AF_INET6 if ":" in server else socket.AF_INET
    with socket.socket(family, socket.SOCK_DGRAM) as s:
        s.settimeout(timeout)
        s.sendto(packet, (server, 53))
        while True:
            data, _ = s.recvfrom(4096)
            if len(data) >= 12 and struct.unpack("!H", data[:2])[0] == qid:
                break
    flags, qd, an = struct.unpack("!HHH", data[2:8])
    rcode = RCODES.get(flags & 0x000F, str(flags & 0x000F))
    pos = 12
    for _ in range(qd):
        pos = skip_name(data, pos) + 4
    answers = []
    for _ in range(an):
        pos = skip_name(data, pos)
        rtype, _, _, rdlen = struct.unpack("!HHIH", data[pos:pos + 10])
        rdata = data[pos + 10:pos + 10 + rdlen]
        if rtype == 1 and rdlen == 4:
            answers.append(socket.inet_ntop(socket.AF_INET, rdata))
        elif rtype == 28 and rdlen == 16:
            answers.append(socket.inet_ntop(socket.AF_INET6, rdata))
        elif rtype == 2:
            answers.append("NS")
        pos += 10 + rdlen
    return rcode, answers


def skip_name(data, pos):
    while True:
        length = data[pos]
        if length == 0:
            return pos + 1
        if length & 0xC0 == 0xC0:
            return pos + 2
        pos += length + 1


def check_connectivity(rep, inv):
    for seg in inv.get("segments", []):
        gw = seg.get("gateway")
        if not gw:
            continue
        up = any(tcp_answers(gw, p) for p in (443, 80, 53, 22))
        pinged = None
        if not up:
            rc, _, _ = run(["ping", "-c", "1", "-W", "1", gw])
            pinged = rc
            up = rc == 0
        if up:
            rep.add(OK, "gateway {}".format(seg["name"]), "{} reachable".format(gw))
        elif pinged is None:
            rep.add(WARN, "gateway {}".format(seg["name"]), "{} no TCP answer and ping is not installed".format(gw))
        else:
            rep.add(WARN, "gateway {}".format(seg["name"]), "{} no ICMP/TCP response (may be filtered from this segment)".format(gw))

    dns = inv.get("dns") or {}
    name = dns.get("internal_name") or ""
    for resolver in dns.get("resolvers") or []:
        check = "resolver {}".format(resolver)
        try:
            if name:
                rcode, answers = dns_query(resolver, name)
                if rcode == "NOERROR" and answers:
                    rep.add(OK, check, "{} -> {}".format(name, answers[0]))
                else:
                    rep.add(FAIL, check, "{} for {} (answers but cannot resolve the internal name)".format(rcode, name))
            else:
                rcode, _ = dns_query(resolver, ".", qtype=2)
                rep.add(OK if rcode == "NOERROR" else FAIL, check, "root NS query: " + rcode)
        except OSError:
            rep.add(FAIL, check, "no response on UDP 53")
    if name:
        public = dns.get("public_resolver") or "1.1.1.1"
        try:
            rcode, answers = dns_query(public, name)
            if answers:
                rep.add(FAIL, "internal name leak", "{} resolves publicly to {}".format(name, answers[0]))
            else:
                rep.add(OK, "internal name leak", "{} does not resolve on {} ({})".format(name, public, rcode))
        except OSError:
            rep.add(WARN, "internal name leak", "public resolver {} did not answer".format(public))


# ---------------------------------------------------------------- Swarm

def check_swarm(rep):
    rc, out, err = run(["docker", "node", "ls", "--format", "{{.Hostname}}\t{{.Status}}\t{{.Availability}}\t{{.ManagerStatus}}"])
    if rc is None:
        rep.add(SKIP, "swarm", "docker not installed")
        return
    if rc != 0:
        reason = "not a swarm manager" if "not a swarm manager" in err or "swarm" in err.lower() else (err.strip().splitlines() or ["docker error"])[0]
        rep.add(SKIP, "swarm", reason)
        return
    for line in filter(None, out.splitlines()):
        host, status, avail, mgr = (line.split("\t") + ["", "", ""])[:4]
        if status != "Ready" or mgr == "Unreachable":
            state = FAIL
        elif avail != "Active":
            state = WARN  # Drain or Pause: deliberate, but tasks will not run there
        else:
            state = OK
        rep.add(state, "node {}".format(host), "/".join(x for x in (status, avail, mgr) if x))

    rc, out, _ = run(["docker", "service", "ls", "--format", "{{.Name}}\t{{.Replicas}}\t{{.Mode}}"])
    if rc != 0:
        return
    for line in filter(None, out.splitlines()):
        name, replicas, mode = (line.split("\t") + ["", ""])[:3]
        m = re.match(r"(\d+)/(\d+)", replicas)
        if not m:
            rep.add(WARN, "service {}".format(name), "replicas {!r} not understood".format(replicas))
            continue
        cur, want = int(m.group(1)), int(m.group(2))
        if mode.endswith("job"):
            # replicated-job / global-job: "0/1 (1/1 completed)" is a finished job, not a failure
            done = re.search(r"\((\d+)/(\d+) completed\)", replicas)
            ok = done and done.group(1) == done.group(2)
            rep.add(OK if ok else WARN, "service {}".format(name), "{} ({})".format(replicas, mode))
        elif want == 0:
            rep.add(WARN, "service {}".format(name), "scaled to 0 ({})".format(mode))
        else:
            # "3/3 (max 1 per node)" carries a placement note after the count
            rep.add(OK if cur == want else FAIL, "service {}".format(name), "{} ({})".format(replicas, mode))


# ---------------------------------------------------------------- storage

def check_storage(rep, inv):
    mount = inv.get("storage_mount")
    if not mount:
        return
    try:
        with open("/proc/self/mountinfo", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError:
        rep.add(SKIP, "shared storage", "/proc/self/mountinfo not readable")
        return
    # Parse mountinfo instead of calling stat or findmnt on the path, which can hang on a dead NFS server.
    for line in lines:
        pre, _, post = line.partition(" - ")
        f, g = pre.split(), post.split()
        if len(f) > 4 and f[4].replace("\\040", " ") == mount.rstrip("/") and len(g) >= 2:
            rep.add(OK, "shared storage", "{} {} from {}".format(mount, g[0], g[1]))
            return
    rep.add(FAIL, "shared storage", "{} is not a mount point".format(mount))


# ---------------------------------------------------------------- ingress (HTTP and certificates)

def http_head(host, port, tls, hostname=None, path="/", timeout=4.0):
    """Send one HEAD request. Return (status code, peer certificate or None).

    With a hostname, TLS uses it for SNI and verifies the certificate against it,
    while the TCP connection still goes to the declared address. Without one,
    the certificate is not verified and only liveness is tested."""
    sock = socket.create_connection((host, port), timeout)
    cert = None
    try:
        if tls:
            ctx = ssl.create_default_context()
            if not hostname:
                ctx.check_hostname = False
                ctx.verify_mode = ssl.CERT_NONE
            sock = ctx.wrap_socket(sock, server_hostname=hostname or None)
            cert = sock.getpeercert() if hostname else None
        request = "HEAD {} HTTP/1.1\r\nHost: {}\r\nUser-Agent: self-audit-healthcheck\r\nConnection: close\r\n\r\n"
        sock.sendall(request.format(path, hostname or host).encode("ascii"))
        status_line = sock.recv(256).split(b"\r\n", 1)[0].decode("latin-1")
    finally:
        sock.close()
    m = re.match(r"HTTP/\d(?:\.\d)? (\d{3})", status_line)
    if not m:
        raise http.client.HTTPException("not an HTTP reply: {!r}".format(status_line[:40]))
    return int(m.group(1)), cert


def check_ingress(rep, inv):
    warn_days = int(inv.get("cert_warn_days", 21))
    for seg in inv.get("segments", []):
        for svc in seg.get("expected_services") or []:
            scheme = svc.get("scheme") or {443: "https", 80: "http"}.get(svc["port"])
            if scheme not in ("http", "https"):
                continue
            check = "ingress {}".format(svc["name"])
            hostname = svc.get("hostname")
            target = "{}:{}".format(svc["host"], svc["port"])
            try:
                status, cert = http_head(svc["host"], svc["port"], scheme == "https", hostname, svc.get("path", "/"))
            except ssl.SSLError as e:
                if "CERTIFICATE_VERIFY_FAILED" in str(e):
                    why = getattr(e, "verify_message", None) or "verification failed"
                    rep.add(WARN, check, "{} certificate not trusted for {}: {}".format(target, hostname, why))
                else:
                    rep.add(FAIL, check, "{} TLS error: {}".format(target, getattr(e, "reason", None) or e))
                continue
            except (OSError, http.client.HTTPException) as e:
                rep.add(FAIL, check, "{} no HTTP answer ({})".format(target, e.__class__.__name__))
                continue
            # Any HTTP status means the proxy is alive; 5xx means it is up but its backend is not.
            rep.add(WARN if status >= 500 else OK, check, "{} HTTP {}".format(target, status))
            if cert:
                expires = ssl.cert_time_to_seconds(cert["notAfter"])
                days = int((expires - time.time()) // 86400)
                when = datetime.datetime.fromtimestamp(expires, datetime.timezone.utc).date()
                rep.add(OK if days > warn_days else (WARN if days >= 0 else FAIL),
                        "certificate {}".format(hostname), "expires {} ({} days)".format(when, days))


# ---------------------------------------------------------------- gotchas

def check_gotchas(rep):
    rc, out, _ = run(["docker", "ps", "-q"])
    if rc is None:
        rep.add(SKIP, "docker gotchas", "docker not installed")
        return
    if rc != 0:
        rep.add(SKIP, "docker gotchas", "docker daemon not reachable (try as root or a docker-group user)")
        return

    # A Compose `dns:` entry on a container replaces the resolver it forwards to
    # and broke service-name resolution between containers.
    ids = out.split()
    if ids:
        rc, out, _ = run(["docker", "inspect", "--format", "{{.Name}}\t{{json .HostConfig.Dns}}"] + ids)
        overrides = [ln.split("\t")[0].lstrip("/") for ln in out.splitlines()
                     if "\t" in ln and ln.split("\t")[1] not in ("null", "[]")]
        rep.add(WARN if overrides else OK, "container dns override",
                ", ".join(overrides) if overrides else "no running container sets dns:")
    rc, out, _ = run(["docker", "service", "ls", "-q"])
    if rc == 0 and out.split():
        rc, out, _ = run(["docker", "service", "inspect", "--format",
                          "{{.Spec.Name}}\t{{json .Spec.TaskTemplate.ContainerSpec.DNSConfig}}"] + out.split())
        overrides = [ln.split("\t")[0] for ln in out.splitlines()
                     if "\t" in ln and '"Nameservers"' in ln.split("\t")[1]]
        rep.add(WARN if overrides else OK, "service dns override",
                ", ".join(overrides) if overrides else "no service sets dns:")

    # Overlay encryption. `--opt encrypted` stores the key with an empty value, so the
    # key being present is what counts, not its value.
    rc, out, _ = run(["docker", "network", "ls", "--filter", "driver=overlay", "--format", "{{.Name}}"])
    if rc == 0:
        for net in filter(None, out.splitlines()):
            rc2, detail, _ = run(["docker", "network", "inspect", net, "--format", "{{json .Options}}"])
            try:
                opts = json.loads(detail) or {}
            except ValueError:
                opts = {}
            enc = "encrypted" in opts and str(opts["encrypted"]).lower() != "false"
            rep.add(OK if enc else WARN, "overlay {}".format(net), "encrypted" if enc else "not encrypted")

    # P.5: the kernel VXLAN socket binds UDP 4789 on every address.
    bound = False
    for f in ("/proc/net/udp", "/proc/net/udp6"):
        try:
            with open(f) as fh:
                bound = bound or any(ln.split()[1].endswith(":12B5") for ln in fh.read().splitlines()[1:] if ln.strip())
        except OSError:
            pass
    if bound:
        rc, ruleset, _ = run(["nft", "list", "ruleset"])
        if rc is None:
            rc, ruleset, _ = run(["iptables-save"])
        if rc != 0:
            rep.add(WARN, "vxlan 4789", "bound on this host; run as root to check for a firewall rule")
        elif "4789" in ruleset:
            rep.add(OK, "vxlan 4789", "bound; a firewall rule names port 4789")
        else:
            rep.add(WARN, "vxlan 4789", "bound on every address with no firewall rule for it (see P.5)")


def load_inventory(path):
    if not path.exists():
        sys.exit("{} not found. Copy inventory.example.yml to inventory.yml and edit it.".format(path))
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    try:
        import yaml
    except ImportError:
        sys.exit("PyYAML is not installed. Install python3-yaml (Debian) or python3-pyyaml (RHEL), or use a .json inventory.")
    return yaml.safe_load(text) or {}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--inventory", default=str(HERE / "inventory.yml"))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any FAIL")
    args = ap.parse_args()

    inv = load_inventory(Path(args.inventory))

    rep = Report()
    check_connectivity(rep, inv)
    check_swarm(rep)
    check_storage(rep, inv)
    check_ingress(rep, inv)
    check_gotchas(rep)

    if args.json:
        print(json.dumps(rep.rows, indent=2))
    else:
        width = max((len(r["check"]) for r in rep.rows), default=10)
        for r in rep.rows:
            print("  [{:<4}] {:<{w}}  {}".format(r["status"], r["check"], r["detail"], w=width))
        counts = {s: sum(1 for r in rep.rows if r["status"] == s) for s in (OK, WARN, FAIL, SKIP)}
        print("\n{} OK, {} warn, {} fail, {} skipped".format(counts[OK], counts[WARN], counts[FAIL], counts[SKIP]))
    return 1 if (args.strict and rep.failed) else 0


if __name__ == "__main__":
    sys.exit(main())
