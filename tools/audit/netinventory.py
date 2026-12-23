#!/usr/bin/env python3
"""Reconcile the live hosts and open services on your own network against inventory.yml.

SCOPE: read-only, and only against the address ranges you declare in inventory.yml.
This is asset reconciliation for infrastructure you own and operate, not a scanner
to point at other people's networks. It uses ordinary TCP connections (no raw
sockets, no root) and reports, per segment:

  DOWN      expected services that are not answering
  UNKNOWN   live hosts that are not in the inventory
  PORT      known hosts with an open probe port that the inventory does not list
  EXPOSED   management-plane ports answering outside the Management segment
  BREACH    with --from: hosts in other segments that an isolated segment can reach

    python3 tools/audit/netinventory.py                   # human-readable report
    python3 tools/audit/netinventory.py --json            # machine-readable
    python3 tools/audit/netinventory.py --segment Storage # one segment only
    python3 tools/audit/netinventory.py --strict          # exit 1 if any drift found
    python3 tools/audit/netinventory.py --from Guest  # run from a host in an isolated segment

Liveness without ICMP: a TCP connect that is refused (RST) proves the host is up
with the port closed, the same as a successful connect. Only a timeout counts as
down or filtered. That keeps the sweep unprivileged and quiet.

Portability: Python 3.6 or later, the standard library, and PyYAML (or a .json
inventory). IPv4 and IPv6 ranges both work; a range larger than --max-hosts is
refused, so a stray /64 cannot start a sweep that never ends.
"""
import argparse
import datetime
import ipaddress
import json
import socket
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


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


def probe(host, port, timeout):
    """Return 'open', 'closed' (host up, port closed), or 'down' (no answer)."""
    try:
        with socket.create_connection((host, port), timeout):
            return "open"
    except ConnectionRefusedError:
        return "closed"
    except OSError:
        return "down"


def host_state(host, ports, timeout):
    """Probe a host across ports; return (host, is_up, sorted open ports)."""
    up = False
    open_ports = []
    for port in ports:
        result = probe(host, port, timeout)
        if result == "open":
            up = True
            open_ports.append(port)
        elif result == "closed":
            up = True
    return host, up, open_ports


def sweep(cidr, ports, args):
    net = ipaddress.ip_network(cidr, strict=False)
    if net.num_addresses > args.max_hosts:
        raise ValueError("{} has {} addresses, more than --max-hosts {}. List the used ranges as smaller segments.".format(
            cidr, net.num_addresses, args.max_hosts))
    hosts = [str(h) for h in (net.hosts() if net.num_addresses > 2 else net)]
    live = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for host, up, open_ports in pool.map(lambda h: host_state(h, ports, args.timeout), hosts):
            if up:
                live[host] = open_ports
    return live


def is_management(seg):
    return seg.get("management", seg["name"].lower() == "management")


def scan_segment(seg, probe_ports, mgmt_ports, args):
    ports = sorted(set(probe_ports) | set(mgmt_ports))
    live = sweep(seg["cidr"], ports, args)

    services = seg.get("expected_services") or []
    declared = {}  # host -> ports the inventory says may be open
    for svc in services:
        declared.setdefault(svc["host"], set()).add(int(svc["port"]))
    for h in seg.get("expected_hosts") or []:
        if isinstance(h, dict):
            declared.setdefault(h["host"], set()).update(int(p) for p in h.get("ports", []))
        else:
            declared.setdefault(h, set())
    gateway = seg.get("gateway")

    down_services = [svc for svc in services if int(svc["port"]) not in live.get(svc["host"], [])]
    unexpected_hosts = sorted((h for h in live if h not in declared and h != gateway), key=ipaddress.ip_address)
    mgmt_seg = is_management(seg)

    unexpected_ports, mgmt_exposed = [], []
    for host, open_ports in sorted(live.items(), key=lambda kv: ipaddress.ip_address(kv[0])):
        for port in open_ports:
            if port in mgmt_ports and not mgmt_seg:
                mgmt_exposed.append({"host": host, "port": port, "service": mgmt_ports[port]})
            elif host in declared and port not in declared[host] and not (mgmt_seg and port in mgmt_ports):
                # The gateway is skipped: its DNS and web ports are expected and vary by model.
                unexpected_ports.append({"host": host, "port": port})

    return {
        "segment": seg["name"],
        "cidr": seg["cidr"],
        "live_count": len(live),
        "down_services": down_services,
        "unexpected_hosts": [{"host": h, "open_ports": live[h]} for h in unexpected_hosts],
        "unexpected_ports": unexpected_ports,
        "management_exposed": mgmt_exposed,
    }


def isolation_check(source, segments, probe_ports, args):
    """From a host in an isolated segment, every live host in another segment is a breach."""
    breaches = []
    for seg in segments:
        if seg is source:
            continue
        try:
            live = sweep(seg["cidr"], sorted(set(probe_ports)), args)
        except ValueError as e:
            print("skipping isolation test of {}: {}".format(seg["name"], e), file=sys.stderr)
            continue
        for host, open_ports in sorted(live.items(), key=lambda kv: ipaddress.ip_address(kv[0])):
            breaches.append({"segment": seg["name"], "host": host, "open_ports": open_ports})
    return breaches


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--inventory", default=str(HERE / "inventory.yml"))
    ap.add_argument("--segment", help="limit to one segment by name")
    ap.add_argument("--from", dest="source", metavar="SEGMENT",
                    help="the segment this host sits in; if it is isolated, also test that it cannot reach the others")
    ap.add_argument("--timeout", type=float, default=0.6, help="seconds per connection attempt (default 0.6)")
    ap.add_argument("--workers", type=int, default=128, help="parallel hosts (default 128)")
    ap.add_argument("--max-hosts", type=int, default=4096, help="largest range to sweep (default 4096)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any drift is found")
    args = ap.parse_args()

    inv = load_inventory(Path(args.inventory))
    mgmt_ports = {int(k): v for k, v in (inv.get("management_ports") or {}).items()}
    probe_ports = [int(p) for p in inv.get("probe_ports") or [22, 80, 443]]
    all_segments = inv.get("segments") or []
    segments = all_segments
    if args.segment:
        segments = [s for s in all_segments if s["name"].lower() == args.segment.lower()]
        if not segments:
            sys.exit("no segment named {!r}".format(args.segment))

    try:
        results = [scan_segment(s, probe_ports, mgmt_ports, args) for s in segments]
    except ValueError as e:
        sys.exit(str(e))
    breaches = []
    if args.source:
        src = [s for s in all_segments if s["name"].lower() == args.source.lower()]
        if not src:
            sys.exit("no segment named {!r}".format(args.source))
        if src[0].get("isolated"):
            breaches = isolation_check(src[0], all_segments, probe_ports, args)

    drift = sum(len(r["down_services"]) + len(r["unexpected_hosts"]) + len(r["unexpected_ports"])
                + len(r["management_exposed"]) for r in results) + len(breaches)

    if args.json:
        print(json.dumps({"collected_at": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
                          "results": results, "isolation_breaches": breaches, "drift": drift}, indent=2))
    else:
        for r in results:
            print("\n== {} ({}): {} live host(s)".format(r["segment"], r["cidr"], r["live_count"]))
            for svc in r["down_services"]:
                print("  DOWN     {} expected on {}:{}, no answer".format(svc["name"], svc["host"], svc["port"]))
            for h in r["unexpected_hosts"]:
                ports = ", ".join(str(p) for p in h["open_ports"]) or "no open ports in probe set"
                print("  UNKNOWN  {} responding ({}), not in inventory".format(h["host"], ports))
            for p in r["unexpected_ports"]:
                print("  PORT     {}:{} open, not listed for this host".format(p["host"], p["port"]))
            for m in r["management_exposed"]:
                print("  EXPOSED  {} ({}:{}) answering outside Management".format(m["service"], m["host"], m["port"]))
            if not any(r[k] for k in ("down_services", "unexpected_hosts", "unexpected_ports", "management_exposed")):
                print("  OK       matches inventory")
        if args.source:
            print("\n== Isolation from {}".format(args.source))
            for b in breaches:
                print("  BREACH   {} {} reachable ({})".format(b["segment"], b["host"], ", ".join(map(str, b["open_ports"])) or "refused"))
            if not breaches:
                print("  OK       no host in another segment answered" if any(
                    s.get("isolated") for s in all_segments if s["name"].lower() == args.source.lower())
                    else "  SKIP     segment is not marked isolated: true")
        print("\n{} drift item(s) across {} segment(s)".format(drift, len(results)))

    return 1 if (args.strict and drift) else 0


if __name__ == "__main__":
    sys.exit(main())
