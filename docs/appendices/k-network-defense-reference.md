# Appendix K: Network Defense Reference

Reference material for troubleshooting segmented networks, choosing IDS components, and writing edge firewall rules. Examples come from GNS3 lab networks.

## K.1 Host-Outward Troubleshooting

Use this order when some hosts on a segment fail and other hosts on the same segment work.

1.  Compare a host that has the fault with a host that operates correctly on the same segment.

2.  On each host that has the fault, enter `ipconfig /all`.

3.  Compare the IP address, subnet mask, default gateway, and DNS server with the values on the correct host.

4.  Ping the default gateway from each host that has the fault.

5.  If the gateway does not reply, examine the VLAN of the switch port for that host.

6.  Correct each fault that you find. One failure can have more than one cause.

7.  Ping an external address from each host that had the fault.

8.  Record each fault and its correction.

Example: three of four HR workstations on a segmented lab network could not reach the internet. The three hosts had incorrect default gateways, including 192.168.30.250 and 192.168.30.252, where the correct gateway was 192.168.30.254. Switch ports 2 and 4 were tagged to VLANs 10 and 20 instead of VLAN 30. Correcting only one of the two faults left some hosts offline.

**All devices on a segment cannot resolve names.** A DNS redirect on the gateway can cause this fault. A DNS redirect is a destination NAT rule that sends all port 53 traffic from a network to one local resolver. It gives local filtering to devices with hardcoded public resolvers.

If that resolver stops, no lookup from the network gets an answer. A change to the DNS servers on the clients has no effect, because the gateway rewrites each query. Devices that keep a long-lived connection continue to operate, thus the fault can look like a fault in one device.

1.  Record the address of a device on the segment that cannot resolve names.

2.  In the NAT rules of the gateway, find a destination NAT rule on port 53 for this address.

3.  If a rule applies, send a query to the target of the rule from a different network: `dig example.com @<target>`.

4.  Compare the hit count of the DNS rule on the gateway with the client list of the resolver.

    Hits on the gateway rule with no queries at the resolver show that the queries go to a different address.

5.  Change the target of the redirect to a resolver that answers.

6.  Make sure that the resolver statistics show queries from the segment.

7.  Make sure that each device that had the fault connects again.

    Some devices connect again only after a restart or a new setup.

**Testing the public path from inside the network.** With split-horizon DNS, the internal resolvers answer a public hostname with an internal address. A test from inside then goes straight to the reverse proxy and skips the CDN, its WAF, and any tunnel. To test the path that internet users take:

1.  Get the public address of the hostname from a public DNS over HTTPS (DoH) resolver.

    The command is `curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=<host>&type=A'`. DoH operates also where the gateway stops port 53 to outside resolvers.

2.  Send the request to that address with the public hostname.

    The command is `curl -s -o /dev/null -w '%{http_code} %{remote_ip}\n' --resolve <host>:443:<address> https://<host>/`. The `--resolve` option keeps the hostname in the TLS server name and the `Host` header, so the CDN selects the correct site.

3.  Make sure that the `remote_ip` value is the address from step 1.

4.  Compare the result with the same request from inside without `--resolve`.

    A hostname with no CDN points at your own WAN address. That test also depends on NAT loopback (hairpin NAT) on the gateway.

Access scoping without user accounts: an FTP server with no per-user authentication was scoped by subnet instead; so IIS FTP IP Address and Domain Restrictions on the Customer Data folder allowed the Sales (192.168.10.0/24) and Customer Service (192.168.20.0/24) subnets and denied HR (192.168.30.0/24). In production, group-based permissions tied to authenticated accounts are the stronger fix.

Playbook use: a working host on the same segment is the fastest baseline, since every difference in its configuration is a lead. The `tools/audit/` scripts automate this reconciliation: `netinventory.py` compares live hosts and services against a declared inventory, and `healthcheck.py` runs the gateway, DNS, and routing checks above across every segment at once.

## K.2 IDS Components and CIA Impact

What each component sees, what an attacker gets when nobody watches it, and the CIA tenet that takes the hit.

| **Component**             | **Detects**                                                                              | **If unmonitored**                                                        | **CIA tenet**   |
|---------------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|-----------------|
| Signature-based detection | Traffic or files that match known attack patterns and malware signatures                 | Known malware and public exploit kits run with no alert                   | Integrity       |
| Anomaly-based detection   | Deviations from a baseline of normal network, user, or host behavior                     | Zero-day and low-volume techniques blend into normal traffic              | Confidentiality |
| Network IDS (NIDS)        | Scans, floods, and exploit traffic crossing the monitored segment                        | Reconnaissance and volumetric attacks arrive with no early warning        | Availability    |
| Host IDS (HIDS)           | File integrity changes, unauthorized processes, and configuration changes on an endpoint | Persistence, privilege escalation, and modified system files go unnoticed | Integrity       |
| Log aggregation / SIEM    | Patterns across several systems that no single log shows                                 | Lateral movement with stolen credentials looks normal on each host        | Confidentiality |

An IDS detects and alerts. Blocking takes an IPS, a firewall rule, or a person acting on the alert.

Playbook use: for a small single-site organization, start with a hybrid NIDS (signature plus anomaly rules) at the internet edge and HIDS agents on every host that stores sensitive data. Open-source tools (Snort or Suricata for the NIDS, Wazuh for HIDS) keep the cost mostly to staff time. Sensor framework terms follow NIST SP 800-94.

## K.3 Web Application Firewalls

- A basic firewall filters at Layers 3 and 4 on IP address, port, and protocol. A WAF works at Layer 7 and reads the HTTP and HTTPS content itself: URLs, headers, cookies, and request bodies.

- A WAF catches attacks that ride on allowed ports, such as SQL injection or cross-site scripting inside a valid HTTPS request. It does not see port scans or SYN floods, which never reach the application layer.

- A WAF can block a known exploit pattern while developers fix the application code (virtual patching).

- To inspect HTTPS, the WAF has to terminate TLS or hold the server's certificate.

- Deploy a WAF in front of any public web application or API that handles credentials, payment data, or customer records.

**Origin exposure behind a CDN WAF.** A WAF at the edge of a content delivery network (CDN) examines only the traffic that goes through the edge.

- A client can connect directly to an origin that accepts connections from all addresses. The edge WAF rules, rate limits, and access policies then do not apply.
- An allow list of the CDN's published address ranges stops most direct connections. But all customers of that CDN use the same ranges.
- Thus a different account on that CDN can send traffic to your origin, and your rules do not apply.
- Authenticated origin pulls (mutual TLS between the edge and the origin) or an outbound tunnel close that gap.
- With an outbound tunnel (for example Cloudflare Tunnel), a connector inside the network connects out to the edge. The origin then has no inbound port.

**Moving an origin behind a tunnel.** After the move, the reverse proxy and the authentication layer see each request come from the connector's internal address. Each rule that trusts a source address then applies to all internet clients. In one case, an authentication layer gave a login bypass to internal networks. Through the new tunnel, an outside client got to the application without a login. The test found it before live traffic used the tunnel.

1.  Find each rule that uses the source address of a request.

    Examples are login bypasses for internal networks, address filters, rate limits, and trusted proxies.

2.  Give the tunnel connector one fixed internal address.

3.  In the reverse proxy, trust forwarded headers from that address only.

4.  Remove that address from each internal network that gets a login bypass.

    Do not make the authentication layer trust `X-Forwarded-For` as an alternative. The CDN adds to a value that the client sends, and many tools read the first entry.

5.  From outside, record the response of each public hostname before the move.

6.  Move one hostname that has a login and a backend that operates.

7.  From outside, make sure that this hostname shows the login.

8.  Send one request with an incorrect `X-Forwarded-For` that contains an internal address. Make sure that it also gets the login.

9.  Make sure that the proxy log shows the public address of the client.

10. Move the other hostnames. Compare each response with the record from step 5.

11. Remove the inbound port forwards only after all hostnames operate through the tunnel.

**Contain the tunnel connector.** An attacker who controls the connector starts inside the network. A zone firewall on the gateway does not see traffic between two hosts on one network, because that traffic does not go through the gateway. In one case, a scan from the connector got to all hosts on its management network. One of them was the management interface of a storage server with NFS. An NFS export that permits clients by address accepts any host that uses a permitted address. Root in a container can change the address of the container.

12. Put the connector on its own network, or put a firewall for the connector on its hypervisor host.

    A firewall inside the connector is not sufficient. Root in the connector can change it.

13. Let the connector send only to the origin, its DNS servers, and the tunnel and update ports on the internet.

14. Stop all other traffic from the connector to private addresses. Record each stopped connection.

15. Let the connector send only from its own address.

    On Proxmox, the IP filter option of the guest firewall does this.

16. From the connector, try to connect to internal hosts. Make sure that only the origin and the DNS servers answer.

17. Add a second address in the connector. Make sure that the origin does not receive traffic from that address.

18. Remove the second address.

**Bans by address behind a CDN.** An authentication layer behind a CDN often bans an address after failed logins, and it often reads the first address in `X-Forwarded-For`. The CDN adds the real client address after a value that the client sends. Thus the client controls the first address and can avoid each ban by address. Bans by user name still operate. Cloudflare does not let a transform rule change or remove `X-Forwarded-For`. Add a WAF rule that stops requests to the login hostname that arrive with an `X-Forwarded-For` header. Browsers do not send this header.

- In Cloudflare rules, `http.request.headers.names` keeps the letter case that the client sends. Thus `any(http.request.headers.names[*] == "x-forwarded-for")` does not match `X-Forwarded-For`. The keys of the map `http.request.headers` are lowercase. Use `len(http.request.headers["x-forwarded-for"]) > 0`.
- Test the rule from outside with the header in lowercase, in mixed case, and in uppercase, with two addresses, and with an empty value. Each request must get 403. A request without the header, and requests to the other hostnames, must get through.

**Private files in a CDN cache.** A login check at the origin, such as forward authentication in the reverse proxy, sees only the requests that reach the origin. When the CDN answers from its cache, the origin gets no request and no login check runs. A user who has logged in opens a private image, the CDN stores it, and the next client with the same URL gets the image without a login.

- Cloudflare selects files for its cache by file extension, including images, PDF, and Office documents. HTML and JSON are outside the default list, so a test of the home page alone shows the login and misses this fault.
- The `Cache-Control` header from the application decides whether the CDN stores the file. `private` and `no-store` stop it. `public` or `s-maxage` permit it. With no header, Cloudflare stores a response with status 200 for 120 minutes by default.
- `no-cache` permits storage. The CDN must ask the origin again before it uses the copy.
- A cache rule with a fixed edge time that ignores the origin's header stores the file even when the application sends `private` or `no-store`.
- The web cache deception row in [J.11](j-application-security-reference.md#j11-web-vulnerability-classes-outside-the-owasp-top-10-names) covers an attacker who causes this on purpose. Here, normal use is sufficient.

Do this procedure before a hostname with a login becomes public, and again after a change to the cache rules:

1.  In the CDN, add a cache rule that bypasses the cache for the full hostname.

    Put it after the general cache rules. In Cloudflare, the last rule that matches sets the value. Public JavaScript and style files then also come from the origin, which is a small cost for a service with few users.

2.  In the application, set private files to `Cache-Control: private, no-store`.

    This protects the files if a person later removes the cache rule.

3.  Log in from outside, and open a private image or document two times.

4.  Copy the URL of the file.

5.  Open the URL in a private browser window that has no login.

    The result must be the login page or an error. If the file opens, the cache or the application gives it out without a login.

6.  If the file opens, correct the cache rule and remove the stored files from the CDN cache.

    Cloudflare calls this function Purge Cache. A corrected rule stops new copies.

7.  Do steps 3 to 5 again with one file of each type that users can upload.

## K.4 Edge Firewall Rule Design

The first two rules follow NIST SP 800-41 Rev. 1.

- Block all inbound and outbound traffic that the firewall policy does not expressly permit.

- Write each rule as specifically as possible: protocol, destination, and port.

- pfSense and OPNsense apply the first rule that matches. Put each pass rule above the block rule it is an exception to.

- Match web traffic on the destination port and leave the source port as any. Clients connect from random high ports.

- Give each rule an owner and a review date. A rule with zero hits over a review cycle is a removal candidate, but check its documented purpose first, because disaster recovery paths and quarterly jobs look unused on a hit-count report.

- Investigate repeated hits on a deny rule. Traffic that keeps trying to reach a blocked destination is a lead.

- Give every destination NAT (port redirect) rule a source filter. Some gateways, UniFi among them, do not limit a destination NAT rule to its inbound interface, so a redirect meant for one network can catch traffic from another.

- Point a DNS redirect at an address that stays available if one resolver stops. An address that the resolvers share through VRRP is an example. A redirect to one resolver makes that resolver a single point of failure for the full network. Monitor the target from the network that the rule applies to.

- Before deleting an address group or network list, search NAT and port-forward rules as well as firewall rules. A NAT rule that loses its group can start matching everything.

- After a change made through an API, read the setting back. A gateway can accept a write and not apply it.

- On a zone-based gateway, find out where the reply rules sit in the evaluation order before you add a block. UniFi Network evaluates custom policies before the automatic rules that let replies through, so a custom block that matches every connection state also drops the replies to connections that a policy allows in the opposite direction. Set such a block to match only new and invalid connections. Then test the traffic that starts on the far side of the block, not only the traffic that the block must stop: for a block into a DMZ, the DMZ host's own DNS and storage connections.

- Do not trust a device by its MAC address alone. Any device on the same network can send with a copied MAC address, which it can read from ARP replies, and it gets the trusted device's access while that device is off. For administrative access, use an authenticated path: a VPN, or 802.1X on the switch port. If you keep a rule on a MAC address, record the acceptance, the reason, and the networks from which a device can copy that address.

- A host with an interface in a network takes its containers into that network. Docker sends container traffic out through the host interface that the route selects, and changes the source to the address of that interface (masquerade). Containers thus reach each network that the host has an interface in, and that traffic does not go through the gateway, so the gateway's zone rules do not apply to it. Filter it on the host. With Docker's iptables backend, put the rules in the `DOCKER-USER` chain: Docker runs that chain before its own rules and does not remove rules from it. Log new connections first, with a rate limit per source, destination, and port (iptables `hashlimit`), for at least one week. Then write the allow list from the log. A list made from memory misses connections that occur only once a day or once a week.

- Add black-hole routes on the edge router for the private ranges 10.0.0.0/8, 172.16.0.0/12, and 192.168.0.0/16. Without them, the default route sends a private destination that no local network uses to the ISP. The routes of the local networks and the VPN networks are more specific, so they still apply. A black-hole route makes no firewall log entry. To test, trace the route to an unused private address: the trace must stop at the router.

Example segmented layout that the ruleset below protects. Each department has its own VLAN and /24, the servers sit behind their own router, and every segment reaches the internet through one edge firewall:

| Segment | VLAN | Subnet | Gateway | Hosts |
|---|---|---|---|---|
| Backbone (edge firewall LAN, both routers) | 1 | 192.168.1.0/24 | 192.168.1.1 (edge firewall) | Core router .2, server router .3 |
| Customer Experience | 2 | 192.168.2.0/24 | 192.168.2.1 (core router) | Six PCs, .11 to .16 |
| HR | 3 | 192.168.3.0/24 | 192.168.3.1 (core router) | Three PCs, .11 to .13 |
| Servers | 4 | 192.168.4.0/24 | 192.168.4.1 (server router) | Web server .2, authentication server .3 |

Before writing rules, build a layout table like this one: device, interface, address, mask, switch port, VLAN, and gateway for every device. The rules then reference rows of the table, and a host with a wrong gateway or VLAN shows up during the build. The same columns serve the troubleshooting order in K.1.

Example WAN ruleset for a single public web server, in evaluation order:

1.  Pass TCP/UDP, destination 192.168.4.2 (Web Server), port 80.

2.  Pass TCP/UDP, destination 192.168.4.2 (Web Server), port 443.

3.  Block TCP/UDP, destination any, port 80.

4.  Block TCP/UDP, destination any, port 443.

**Gateway accounts for automation.** A tool that changes one item on the gateway needs an account, and the role of that account sets what else the tool can change. Test the role before you give the account to a tool.

- UniFi Network API keys have no scopes. A key gets the role of the admin who makes it, and an admin with the View Only role cannot make a key.
- A local UniFi admin can use the API with a user name and a password, without a key. A test on a UniFi Network 11.0 gateway found no role between View Only and admin. The admin role for one site could power-cycle a PoE port, and it could also change firewall rules.
- Test a role with requests that change nothing: a command for an empty port, and a create request without a necessary field. A validation error (for example `api.err.FirewallGroupNameRequired`) shows that the role has the right. A 401 or 403 response shows that it does not.
- If the smallest role that does the work can also change the firewall, keep that account off tools that other people or other systems can reach, or do the work by hand.

## K.5 IDS Blind Spots and How to Close Them

A network IDS sees packets on the wire and has to guess how each destination host will interpret them. Ptacek and Newsham's 1998 paper *Insertion, Evasion, and Denial of Service* showed that wherever the IDS and the host interpret traffic differently, detection fails. Their three failure classes still describe what to tune for:

| Failure class | What goes wrong | Countermeasure |
|---|---|---|
| Insertion | The IDS accepts traffic the host discards, so it reassembles something the host never saw | Normalize traffic before inspection; validate checksums; configure reassembly to match each protected host's operating system |
| Evasion | The host accepts traffic the IDS discards, so the IDS misses what the host processed | The same reassembly and normalization settings; inline normalization at the edge |
| Denial of service | The IDS runs out of CPU, memory, or bandwidth, and a passive sensor fails open | Alert on sensor health (dropped packets, CPU, memory); size sensors for peak traffic |

Three blind spots matter more today than packet tricks:

- **Encrypted traffic.** Most traffic is TLS, and a signature NIDS cannot read payloads it cannot decrypt. Close the gap with TLS inspection where policy and law allow it, metadata analysis (certificate details, destination reputation, connection timing and volume), and HIDS or EDR on the endpoints, which see activity after decryption.
- **Low-and-slow activity.** Small, irregular transfers stay under volume thresholds. Baseline normal volume per host and alert on deviation sustained over days, in addition to sudden spikes.
- **Networks that the IPS does not inspect.** A gateway IPS examines only the networks that its settings select. Traffic between two hosts on one network does not go through the gateway at all. In one case, a port scan from a management host to dozens of hosts on several networks caused no IPS alert, also on the inspected networks. A honeypot address on a user network detected the scan. Record which networks the IPS inspects and which signatures are suppressed. Put a honeypot address on each network, and test detection with a scan from each network.

A HIDS covers the endpoint even when the network view is blind, which is why K.2 recommends both. The [Malicious Network Behavior](../incident-response/playbooks/network/malicious-network-behavior.md) play is where these alerts land.

## K.6 Access Control Lists

K.4 covers rule design on a GUI firewall. This section covers the same job on a router or layer 3 switch that filters with access control lists (ACLs). Syntax is Cisco IOS; the rules of evaluation apply to most vendors.

How an ACL is evaluated:

- Entries are checked top to bottom, and the first match decides. Nothing after the match is read.
- Every ACL ends with an implicit `deny any` that does not appear in the configuration. An ACL with only deny entries blocks everything.
- An interface takes one ACL per direction. `in` filters packets arriving on the interface; `out` filters packets leaving it.
- A flow has to pass every filter on its path. If the router ACL permits it and the destination's host firewall denies it, it fails, and the reverse is also true. When a permitted flow times out, check the host firewall before rewriting the ACL.

![The same packet, TCP to the web server 192.168.4.2 on port 443, checked against two orders of the K.4 example ruleset. In the correct order the two pass rules for the web server come first, so the packet matches rule 2 and passes, and port 80 and 443 traffic to other hosts still meets the block rules below. In the wrong order the broad rules that block ports 80 and 443 to any destination come first, so the packet matches the port 443 block and the web site is down; the pass rules below are shadowed and never match. Both lists end with an implicit deny.](../assets/images/firewall-rule-order.png)

| Type | Matches on | Place it |
|---|---|---|
| Standard (named, or numbered 1 to 99) | Source address only | Close to the destination, because it cannot tell destinations apart |
| Extended (named, or numbered 100 to 199) | Protocol, source, destination, and port | Close to the source, so denied traffic is dropped before it crosses the network |

ACLs use wildcard masks, which are the subnet mask inverted: a 0 bit must match and a 1 bit is ignored. Subtract each octet of the subnet mask from 255.

| To match | Subnet mask | Wildcard |
|---|---|---|
| One host | 255.255.255.255 | `0.0.0.0`, or the keyword `host` |
| A /28 | 255.255.255.240 | `0.0.0.15` |
| A /24 | 255.255.255.0 | `0.0.0.255` |
| A /16 | 255.255.0.0 | `0.0.255.255` |

Match the subnet the policy names. A wildcard wider than the subnet admits networks nobody approved, and a list of single hosts needs an edit every time a host is added.

Named ACLs can be edited one entry at a time by sequence number. A common mistake and its fix:

```
ip access-list standard FTP-ACCESS
 deny any                           ! becomes sequence 10
 permit 192.168.2.0 0.0.0.255       ! becomes sequence 20 and is never reached
!
ip access-list standard FTP-ACCESS
 no 10                              ! remove the deny; the implicit deny still blocks everything else
!
interface GigabitEthernet0/1
 ip access-group FTP-ACCESS out
```

An extended ACL that lets one kiosk subnet reach one web server and nothing else:

```
ip access-list extended KIOSK-WEB
 permit tcp 192.168.3.0 0.0.0.255 host 10.1.10.6 eq 80
 permit tcp 192.168.3.0 0.0.0.255 host 10.1.10.6 eq 443
!
interface GigabitEthernet0/0
 ip access-group KIOSK-WEB in
```

Verify with `show access-lists`, which prints each entry with its sequence number and match count, and `show ip interface <name>`, which shows the ACL applied in each direction. Test one flow that should pass and one that should fail, as in K.1.

## K.7 Choosing and Placing an IDS

K.2 says what each IDS component detects. This section is the checklist for choosing between network and host sensors, and between detection and inline prevention, for a specific organization.

Start with two facts about the organization: its attributes (size, sector, what data it holds, risk tolerance) and its constraints (budget, staff numbers and skill, tolerance for outages, time). Then score each candidate against these questions.

| Factor | Question | Why it decides |
|---|---|---|
| Effectiveness | Can it identify every system on the network, and the operating system of each? | Unknown hosts cannot be protected or patched |
| Effectiveness | Can it identify applications from their traffic? | Needed where a few applications carry the regulated data |
| Effectiveness | What does it see in encrypted traffic? | Without TLS inspection, a network sensor has metadata only (K.5) |
| Effectiveness | Does it stay reliable at peak load and under attack? | A sensor that drops packets under load fails when it is needed |
| Effectiveness | Can it cause an outage or slowdown of a host or of the network? | Inline prevention can; a passive sensor on a mirror port cannot |
| Effectiveness | How many alerts will it produce, and who will read them? | A team that cannot triage the volume stops reading it |
| Cost | Software and hardware | Open-source tools move the cost to staff time |
| Cost | Training | A tool the team cannot operate goes untuned |
| Cost | Time and complexity to deploy | Must fit the maintenance windows the organization has |

Detection or prevention:

- An IPS blocks in real time and will sometimes block legitimate traffic. Each false positive is an outage someone has to diagnose.
- For a small team or a network with servers that have no failover, start with detection only. Analysts review alerts and then block with a firewall rule.
- Move a signature to prevention after it has run in detection for a tuning period with no false positives on production traffic.

Automatic bans from log-based tools (CrowdSec, fail2ban, and similar):

- A ban acts on the source address the tool sees. Behind NAT, a forward proxy, or an office or carrier egress, one public address carries many users and hosts, and one ban stops all of them. Before turning bans on, list your own systems that reach the protected service from a shared public address, including any sandboxed host whose proxy sends it out to the internet and back in through the CDN.
- Count-based scenarios also fire on legitimate clients that repeat requests by themselves. A web app that keeps reconnecting after its SSO session expires produces a run of 401 responses. A Git LFS client that downloads a large repository requests many distinct object paths in seconds, which matches a crawler scenario.
- Write the exception for the benign pattern, as narrow as the logs allow: the hostname, the path pattern, and the response status (for example, only 2xx responses to `/info/lfs/objects/` on the Git server). An allow-list entry for the shared address exempts every host behind it, including hosts you meant to treat as untrusted.
- Exclude a whole hostname from a scenario only where another control still covers it, such as SSO with MFA in front of the app or a separate brute-force scenario.
- Test an exception before you rely on it. CrowdSec's `cscli explain --log '<log line>' --type <log type>` runs one sample line through the parsers and scenarios, and shows whether a whitelist dropped it or which scenarios it reached. Test one line that the exception must drop and one that it must still count.

When a user reports a block that may come from an automatic ban:

1. From the user, get the status code, the body, and the page that the browser shows.
    The Traefik CrowdSec bouncer with default settings answers a banned address with 403 and an empty body, before any SSO redirect. Behind a CDN, the response still carries the CDN's server header.
2. Find the user's public address, from the user or from the proxy log.
3. Show the bans for that address with `cscli decisions list -i <address>`.
4. Show the events behind the ban with `cscli alerts inspect <alert ID> -d`.
    The events show the hostname, path, status, and user agent of each request that the scenario counted, which identifies the client that caused the ban.
5. Record the scenario, the requests, and the client before you change the configuration.
6. Delete the ban with `cscli decisions delete --id <decision ID>` only after the owner of the service gives approval.
7. Wait for one bouncer update interval.
    A bouncer in stream mode keeps its own copy of the ban list and fetches changes on a timer (60 seconds by default in the Traefik plugin), so the block continues until the next fetch.
8. Send the request again from the affected client.
9. Add an exception for only the safe HTTP requests.
10. Do a test of the exception with `cscli explain`.

Placement:

- Put network sensors at chokepoints: the internet edge, and between segments of different sensitivity (for example, between the HR or finance VLAN and the rest).
- Feed a passive sensor from a mirror port on the switch. On Cisco IOS: `monitor session 1 source interface <port> both` and `monitor session 1 destination interface <sensor-port>`. Size the destination port for the combined traffic of the sources.
- Remove the mirror session when you remove the sensor. A mirror destination port with no sensor is a passive tap. A device that connects to it gets a copy of all traffic from the source ports. Put the mirror sessions on the sensor removal checklist. Record them in each configuration audit (`show monitor session all` on Cisco IOS) ([15.2](../program/15-specialized-environments.md#152-lab-homelab-security)).
- Put HIDS agents on every server that holds regulated data and on domain controllers. The agent sees file changes, privilege escalation, and activity inside encrypted sessions that the network sensor cannot.
- Send both to one log platform so an analyst can connect a network alert to the host events behind it ([Section 8](../defense/08-monitoring-detection-and-logging.md)).

Operating it: name one owner for rule tuning on a fixed schedule, keep rule files in version control, monitor sensor health (K.5), and set log retention to meet the longest requirement that applies to the data.

## K.8 Switch and Router Configuration (Cisco IOS)

Commands for the tasks that come up when building or checking a segmented network. Each block ends with the `show` command that proves it worked. Addresses are examples.

```
enable
configure terminal
```

**VLANs and access ports**

```
vlan 210
 name Guest
vlan 220
 name Video
!
interface range FastEthernet0/1 - 8
 switchport mode access
 switchport access vlan 210
!
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 210,220
```

Verify: `show vlan brief`, `show interfaces trunk`.

Assign unused ports to a VLAN that routes nowhere and shut them down (`shutdown`). A port that shows as administratively down in a configuration review is a deliberate control. A port with no link does not prove that nothing uses it: a switched-off device and an empty port look the same. Before you shut a port down, check the controller's or switch's client history for that port over a set period (for example 90 days), and save the port settings so that one port can be turned on again. A device plugged into a shut-down port gets no link until someone turns the port on, so put that step in the runbook.

**Router interface**

```
interface GigabitEthernet0/0
 ip address 192.168.210.1 255.255.255.0
 no shutdown
```

Verify: `show ip interface brief`.

**DHCP pool**

```
ip dhcp excluded-address 192.168.210.1 192.168.210.9
ip dhcp pool GUEST
 network 192.168.210.0 255.255.255.0
 default-router 192.168.210.1
 dns-server 192.168.210.1
```

Verify: `show ip dhcp binding`. Give devices that are monitored by address (cameras, printers, servers) static addresses or reservations outside the pool.

**NAT overload (PAT)**

```
access-list 1 permit 192.168.210.0 0.0.0.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
!
interface GigabitEthernet0/0
 ip nat inside
interface GigabitEthernet0/1
 ip nat outside
```

Verify: `show ip nat translations`, `show access-lists`.

**Routing**

```
ip route 172.16.1.0 255.255.255.0 10.0.0.2      ! static route: destination, mask, next hop
!
router rip
 version 2
 no auto-summary
 network 192.168.210.0
 network 10.0.0.0
```

Verify: `show ip route`, `show ip protocols`.

RIP is a lab protocol. A router that accepts unauthenticated routing updates can be told to send traffic anywhere, so enable authentication on whichever routing protocol production uses.

**Layer 2 protections**

A switch trusts every device plugged into it unless told otherwise. These settings stop a device on an access port from posing as a switch, a DHCP server, or another host's gateway.

```
interface range FastEthernet0/1 - 8
 switchport mode access
 switchport nonegotiate
 switchport port-security
 switchport port-security maximum 2
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
!
ip dhcp snooping
ip dhcp snooping vlan 210,220
ip arp inspection vlan 210,220
!
interface GigabitEthernet0/1
 ip dhcp snooping trust
 ip arp inspection trust
 switchport trunk native vlan 999
!
interface range FastEthernet0/20 - 24
 shutdown
```

| Setting | What it stops |
|---|---|
| `switchport mode access` and `switchport nonegotiate` | A device negotiating a trunk (DTP) and reaching every VLAN |
| Port security, maximum 2 | A port flooding the switch with fake MAC addresses until it sends all traffic everywhere; an unknown device replacing an approved one |
| BPDU guard on access ports | A device announcing itself as a switch and becoming the spanning tree root, which can send traffic through it |
| DHCP snooping, trusted only on the uplink | A rogue DHCP server handing out a malicious gateway or DNS server |
| Dynamic ARP inspection | ARP spoofing: a host claiming the gateway's IP address. It checks ARP against the DHCP snooping table, so hosts with static addresses need an ARP access list |
| An unused native VLAN on trunks | VLAN hopping by double-tagged frames |
| Unused ports shut down | A walk-up device getting a live port |

Verify: `show port-security`, `show ip dhcp snooping binding`, `show ip arp inspection`, `show spanning-tree summary`. Turn on DHCP snooping before ARP inspection, and check the binding table fills, or ARP inspection drops legitimate traffic.

**SNMP**

NSA's advisory on reducing SNMP abuse (July 2026 reissue) recommends SNMPv3 only, with both authentication and encryption (authPriv), separate passwords for each, read and write access split between accounts, views that expose only the needed data, and access lists that admit only the monitoring server.

```
access-list 99 permit 10.0.100.0 0.0.0.255
snmp-server view MONITOR-VIEW iso included
snmp-server group NETMON v3 priv read MONITOR-VIEW access 99
snmp-server user monitor NETMON v3 auth sha <auth-password> priv aes 128 <priv-password>
no snmp-server community public
no snmp-server community private
```

Verify: `show snmp user`, `show snmp group`. SNMPv1 and v2c send the community string in clear text, and a read-write community lets anyone who captures it reconfigure the device. Narrow the `iso` view to the parts of the MIB the monitoring tool reads.

**Management access and saving**

```
line vty 0 4
 transport input ssh
 login local
!
end
copy running-config startup-config
```

SSH also needs a hostname, a domain name (`ip domain-name`), an RSA key (`crypto key generate rsa`), and a local user account. `transport input ssh` turns Telnet off on the management lines ([4.2 Retired Protocols](../foundations/04-cryptography-and-data-protection.md#retired-protocols)). A configuration that is not copied to startup is lost at the next reboot.

**Addressing record.** Keep one row per interface: device, device type, interface, IP address, subnet mask, switch port, and default gateway, with a second table per router for its routes and NAT rules. The audit toolkit's inventory file holds the same fields for automated checks (`tools/audit/`).

## K.9 Subnetting

| Prefix | Subnet mask | Wildcard | Addresses | Usable hosts |
|---|---|---|---|---|
| /23 | 255.255.254.0 | 0.0.1.255 | 512 | 510 |
| /24 | 255.255.255.0 | 0.0.0.255 | 256 | 254 |
| /25 | 255.255.255.128 | 0.0.0.127 | 128 | 126 |
| /26 | 255.255.255.192 | 0.0.0.63 | 64 | 62 |
| /27 | 255.255.255.224 | 0.0.0.31 | 32 | 30 |
| /28 | 255.255.255.240 | 0.0.0.15 | 16 | 14 |
| /29 | 255.255.255.248 | 0.0.0.7 | 8 | 6 |
| /30 | 255.255.255.252 | 0.0.0.3 | 4 | 2 |

Usable hosts are the addresses minus two: the network address and the broadcast address.

To find the five values for any address and prefix:

1. Block size = 256 minus the last mask octet that is not 255. For /25 the mask ends in 128, so the block size is 128.
2. Network address = the largest multiple of the block size that is not above the address's value in that octet.
3. Next subnet = network address plus the block size.
4. Broadcast = next subnet minus 1.
5. First host = network plus 1. Last host = broadcast minus 1.

Worked example, 192.168.10.122/25: block size 128; network 192.168.10.0; next subnet 192.168.10.128; broadcast 192.168.10.127; first host 192.168.10.1; last host 192.168.10.126.

Sizing: choose the smallest prefix that holds the expected hosts with room to grow. A guest network planned for 70 clients fits a /25 (126 hosts), and a /24 leaves headroom. Renumbering later costs more than the unused addresses. Smaller subnets also give firewall rules and ACLs (K.6) a narrower thing to match.

## K.10 Assessment Tool Quick Reference

Scan and capture only networks you own or have written authorization to test ([Audit Engagement Runbook, Phase 1](../assessment-audit/audit-engagement.md#phase-1-plan-and-scope)). An unauthorized scan is an attack from the target's point of view.

### Nmap

| Switch | What it does | Use it for |
|---|---|---|
| `-sn` | Host discovery only, no port scan | Finding live hosts on a subnet (Zenmap's "Ping scan" profile) |
| `-sS` | TCP SYN scan; needs root | Default port scan when run as root |
| `-sT` | Full TCP connect scan | Port scanning without root |
| `-sU` | UDP scan | DNS, SNMP, DHCP, and other UDP services; slow |
| `-sO` | IP protocol scan | Listing which IP protocols (ICMP, TCP, UDP, ESP, and others) a host answers |
| `-sV` | Service and version detection | Matching open ports to software versions for vulnerability lookup |
| `-O` | Operating system detection | Asset inventory |
| `-A` | OS detection, version detection, default scripts, and traceroute together | One detailed pass on a small scope |
| `-p` | Port list or range (`-p 22,80,443`, `-p-` for all 65,535) | Limiting or widening the scan |
| `-Pn` | Skip host discovery; treat every target as up | Hosts that drop ping |
| `-T0` to `-T5` | Timing template, slowest to fastest | `-T4` for most internal scans; `-T5` can miss results on slow links |
| `-oA <name>` | Save normal, XML, and grepable output together | Evidence for the audit file and for comparing later scans |

Zenmap is Nmap's graphical front end. Its **Compare Results** view shows the differences between two saved scans: new hosts, new open ports, and changed services. Run the same scan before and after a change, and compare.

Scan only the subnets that exist, and get the list from the router configuration. A scan of a full private range sends its probes for unused subnets out of the default route to the ISP. In one case, a scan of a /16 with nine /24 networks in use took almost 3 hours for its first 3,000 addresses, because each unused address waited for its timeouts. The probes for those addresses went to the ISP (see the black-hole routes in K.4).

### Wireshark

Display filters narrow a capture after it is taken.

| Filter | Shows |
|---|---|
| `ip.addr == 10.1.1.10` | Traffic to or from one host |
| `tcp.port == 445` | SMB traffic (swap in any port) |
| `http.request` | HTTP requests; `http.request.method == "POST"` shows form submissions, where credentials usually travel |
| `ftp` | FTP commands, including `USER` and `PASS` in cleartext |
| `ftp-data` | Files moved over FTP |
| `dns` | DNS queries and answers |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Connection attempts; a burst from one source is a port scan |
| `tcp.stream eq 5` | One TCP conversation by stream number |

To recover what crossed the wire:

- **File > Export Objects > HTTP** lists every object transferred over HTTP (images, documents, scripts) and saves any of them. The same menu covers SMB, TFTP, IMF (email), and other protocols, depending on the Wireshark version.
- **Follow > TCP Stream** on an `ftp` packet shows the whole login and command session as text. For the file itself, follow the `ftp-data` stream, set **Show data as** to **Raw**, and **Save as** with the original file extension.
- Hash every recovered file (`sha256sum`) and record the capture name, stream number, and hash, the same as any other evidence ([Appendix M](m-evidence-handling.md)).

### NetworkMiner

NetworkMiner reads a capture file and sorts what it finds by host: files, images, credentials, sessions, and DNS names. It gets to recovered files and cleartext logins faster than Wireshark, and Wireshark shows the packet-level detail behind them. Open the same capture in both.

### Which Tool Answers Which Question

| Question | Tool |
|---|---|
| What is on the network? | Nmap `-sn`, then `-sV` on the live hosts |
| What changed since last time? | Zenmap Compare Results, or `ndiff` on two XML outputs |
| What known vulnerabilities does it have? | OpenVAS ([J.9](j-application-security-reference.md#j9-reading-a-vulnerability-scan-report)) |
| What is actually crossing the wire? | Wireshark |
| What files and credentials did that traffic carry? | NetworkMiner, then Wireshark Export Objects |

## K.11 Resilient Internal DNS

When the internal DNS servers stop, each service that clients find by name stops too, also when the service itself operates. Plan the DNS service to prevent a stop of name resolution after one failure.

**Secondary zones expire.** A secondary server keeps a copy of each zone from the primary server. If the secondary cannot refresh a zone for longer than the expire value in the SOA record, it stops answering for that zone. Many products set the expire value to 7 days. If the primary can stop for more than 3 days, for example while you wait for replacement hardware, set the expire value to 30 days. When the primary stops, read the expiry date of each zone on each secondary.

**A shared address for two resolvers.** Two resolvers can share one virtual address through VRRP (for example with keepalived). Clients use the shared address first. The health check must send a query for an internal name to the local DNS server and examine the answer. A check that only finds the process does not see a server that operates but does not answer.

**UDP replies from an incorrect address.** Many DNS servers listen on all addresses (`0.0.0.0:53`) and send each UDP reply from the primary address of the host, not from the shared address. The client drops these replies. TCP queries operate correctly, so a TCP test does not show the fault. Send a UDP query and a TCP query to the shared address from a different network. If only TCP gets an answer, use one of these repairs:

- Configure the DNS server to listen on the shared address. The backup node does not have the shared address. Thus its operating system must let the DNS server bind to it (`net.ipv4.ip_nonlocal_bind=1`).
- On each node, add a destination NAT rule. It sends port 53 traffic for the shared address to the address of the node. Connection tracking then sends each reply from the shared address. This repair does not change the DNS server.

**A third resolver on different hardware.** Put a third resolver on hardware that does not share a hypervisor, a power supply, or a network segment with the first two. Make it a member of the same cluster, or a secondary for all zones.

**The sequence of servers on the clients.** Linux uses a maximum of three servers from `/etc/resolv.conf`. Use this sequence: the shared address, the third resolver, then one of the two resolvers. Do not add a public resolver to a list that also has internal servers. A public resolver gives a negative answer for an internal name, and some clients then keep this answer.

**Upgrade of a DNS cluster.** Some DNS clusters operate only when all nodes have the same version. A cluster with two versions can stop at the first configuration synchronization. Read the release information for the upgrade sequence. Then use this procedure. With it, a fault stops one node, not the full service:

1.  Make a backup of the configuration of each node.

2.  Make a snapshot or a full backup of each node.

3.  Upgrade one node that does not hold the shared address.

4.  Before you replace the program files, make sure that the process of the previous version stopped.

    The stop command can complete before the process stops. Program files that change while the previous process operates can cause a subsequent crash.

5.  Start the node, and make sure that it answers a UDP query and a TCP query.

6.  Monitor the node for 15 minutes before you upgrade the next node.

    Some faults occur only after some minutes, for example at the first configuration synchronization.

7.  If the node stops after the upgrade, restore it from its backup, and do not upgrade the other nodes.

8.  Upgrade each subsequent node with steps 4 to 7.

9.  Add a test record on the primary node, and make sure that each secondary node shows it.

10. Delete the test record.

## K.12 Wireless Networks

A wireless network extends the wired network past the walls. NIST SP 800-153 (guidelines for securing wireless local area networks) and SP 800-97 (robust security networks under IEEE 802.11i) are the federal guidance; the rules below apply them to a small office.

| Decision | Choice | Why |
|---|---|---|
| Staff network authentication | WPA3-Enterprise with 802.1X and EAP-TLS (a certificate on each device) | Each device proves itself with its own certificate, and removing one device does not change anything for the rest. A shared password on a staff network has to be changed for everyone when one person leaves |
| Small office with no RADIUS server | WPA3-Personal (SAE) with a long passphrase | SAE resists offline guessing of the passphrase from a captured handshake, which WPA2-Personal does not |
| Management frames | Protected Management Frames (802.11w) required | Stops forged deauthentication frames that knock clients off to force a reconnect to a fake access point. WPA3 requires PMF |
| Network separation | One SSID per trust zone, each mapped to its own VLAN: staff, guest, and IoT | The firewall rules between VLANs ([7.1](../defense/07-network-and-system-protection.md#segmentation-and-vlans)) then apply to wireless clients |
| Guest network | Client isolation on, internet only | A guest device cannot reach other guests or internal systems |
| Wi-Fi Protected Setup (WPS) | Off | The WPS PIN can be guessed in hours on many devices, and it gives the network passphrase |

**Patch the clients as well as the access points.** A strong passphrase protects against guessing. It does nothing against a flaw in the handshake code. The key reinstallation attacks (KRACK), published by Mathy Vanhoef and Frank Piessens at ACM CCS 2017, replay a handshake message so that a device installs a key it already uses, which resets the packet counter tied to that key. Reused counters let an attacker in radio range replay and decrypt traffic, and forge it when the network uses TKIP or GCMP. The attacks did not reveal the passphrase or the session key, and they worked against the four-way handshake, the group key handshake, and the Fast BSS Transition (802.11r) handshake. Every client the authors tested was vulnerable to the group key attack. On Linux and Android 6.0, wpa_supplicant 2.4 and 2.5 installed an all-zero encryption key, which exposed all traffic. The fixes were software updates on each device (wpa_supplicant 2.6 for Linux), so a client that no longer gets updates keeps the flaw. Put such devices on the IoT network or retire them.

**Rogue and look-alike access points.** A rogue access point is an unapproved device plugged into the wired network; a look-alike (evil twin) broadcasts the organization's network name to capture connections.

- Turn on the controller's rogue detection and review its alerts weekly. Record the approved access points by MAC address so that a new one stands out.
- On the wired side, port security and unused ports shut down (K.8) stop a plugged-in access point from getting a working port.
- Configure every device to check the RADIUS server's certificate and name for EAP. A device that skips the check sends its credentials to any look-alike that asks.

The [Rogue or Look-Alike Wireless Access Point](../incident-response/playbooks/network/rogue-wireless-access-point.md) play covers the response when one is found.


## K.13 Network Boot Servers

With a network boot server, a computer can start a program from the network, not from a local disk. Examples are a memory test, a rescue system, a forensic live system, and an operating system installer. The firmware gets an address and a boot file name from DHCP. Then it downloads the file with TFTP and starts it. iPXE is a common second stage. It downloads larger files with HTTP and shows a menu.

**Risks and controls.** TFTP and plain HTTP have no authentication and no integrity check. Each device that can send DHCP answers on the segment can send clients to its own boot server.

- Put the boot server on a management segment. Only hosts on that segment get the boot settings, and only they can connect to the server.
- Enable DHCP snooping or DHCP guard for the segment ([K.8](#k8-switch-and-router-configuration-cisco-ios)).
- Set the router as the only trusted DHCP server for the segment.
- Make "continue with the next boot device" the default menu item. A host that starts from the network by accident then continues to its disk.
- Show an installer that erases disks only during a short window that an administrator opens. Keep its answer file on the server only during that window.
- Get each image from a source with a signature.
- Record the SHA256 value of each file on the server.
- Validate a forensic live system on the network boot path before you use it on evidence ([procedure](../investigations/forensic-methodology.md#validating-a-forensic-boot-environment)).
- Most iPXE builds from distributions have no Secure Boot signature. A host with Secure Boot on refuses them. Do not disable Secure Boot on a host only for convenience.

**The chainload loop.** The DHCP server gives the iPXE file name to each client, also to iPXE. Thus iPXE gets its own file name and loads itself again. The loop continues until a person stops the host. iPXE documents three ways to stop it:

- A DHCP server that gives a different file name to iPXE clients. iPXE sends the DHCP user class "iPXE". Many small-office gateways cannot set a file name by user class.
- A script with the name `autoexec.ipxe` in the same folder as the iPXE file. Not all platforms load it.
- In one test, an iPXE from TFTP did not load the script. It loaded itself again each 10 seconds.
- An embedded script (the `EMBED=` build option). It operates on each platform. Build it from the source package of the distribution, with the build flags of that distribution. The result then has the same patches and options as the packaged file. With an embedded script, iPXE does not show the Ctrl-B prompt.

**Problems during tests.**

- TFTP replies come from a new port on the server. A host firewall that tracks connections on the test client drops these replies, unless it loads the TFTP helper. The test then shows a timeout, but the server log shows "sent". Read the server log first.
- Some builds of `curl` have no TFTP support.
- A configuration reload can be unsatisfactory while the service manager shows success. The previous configuration then stays active.
- In one case, a web server reload changed a listen address from all addresses to one address. The bind was unsatisfactory ("Address already in use").
- The configuration test was satisfactory, and systemd logged "Reloaded". The server continued to give the previous default site on all addresses.
- After a reload that changes a listen address, examine the listening sockets (`ss -ltnp`) and the error log. As an alternative, restart the service.
- An installer can write its own kernel options into the boot settings of the installed system. In one case, an option that helped the installer load (`rootfstype=ramfs`) stopped each installed system at the initramfs shell. Test each change to an installer boot line until the installed system starts and operates.
- Some virtual machine firmware shows no network boot entry, also with the network card first in the boot sequence. A start from an iPXE CD and a `chain` command test the server. Only a physical host can test the boot from the firmware.

To enable network boot on a segment, do these steps:

1.  Put the boot server on the management segment.

2.  Set the host firewall of the server to accept TFTP and HTTP only from that segment.

3.  From a host on the segment, send one DHCP discover, and record each DHCP server that answers.

    A broadcast discover with a test MAC address does not get a lease. DHCP guard stops the answers of each other DHCP server, also a necessary one.

4.  Enable DHCP guard, with the router as the only trusted server.

5.  Make sure that a client on the segment gets an address.

6.  On a test client, load the iPXE file from the server. Make sure that the TFTP log shows one request for it.

7.  Set the boot server and the boot file name in the DHCP settings of the router.

8.  Read the settings back, and make sure that a DHCP offer contains the server address and the file name.

9.  Remove the network entry from the boot sequence of each virtual machine that must not start from the network.

10. Start a test client from the network, and let the menu time out.

11. Make sure that the client starts from its next boot device.

12. If the menu has an installer, install a test client, and make sure that the installed system starts and operates.

13. If a client loads the iPXE file again and again, disable network boot in the router, and correct the loop.

## K.14 Time Synchronization

Many security controls trust the system clock. Kerberos refuses a login when the clocks of the client and the domain controller differ by more than the allowed skew, five minutes by default in Active Directory. One-time codes change every 30 seconds. TLS certificates and SSH user certificates ([P.8](p-operating-system-hardening.md#p8-ssh-user-certificates)) are valid only between two times. Short-lived tokens and leases end after their time to live. In an investigation, log lines from different hosts line up only when their clocks agree. Thus an attacker who can change the clock of a host can make it refuse valid logins, or accept a certificate that expired. Plan time as a security service, like DNS ([K.11](#k11-resilient-internal-dns)).

**Plain NTP has no authentication.** A device on the path between a client and its time server can change the replies. Research also showed off-path attacks that shift the clock of a client or stop its synchronization. NTP has an option with shared symmetric keys, but public servers cannot give a key to each client. Network Time Security (NTS, RFC 8915) adds authentication to NTP. The client first does a TLS key exchange with the server on TCP port 4460. Then each NTP packet carries a cookie and an authentication field. NTS does not hide the time. It proves that the reply came from the server and that nobody changed it.

**Clients differ.** Check the client on each platform before you plan (December 2026 state):

- chrony supports NTS since version 4.0. Ubuntu 25.10 changed its default time client to chrony with NTS on.
- systemd-timesyncd has no NTS in the versions that common distributions ship. Upstream work is in progress.
- Microsoft documents no NTS support for the Windows Time service. In Active Directory, the PDC emulator of the forest root domain is the time source. The other domain controllers and members follow the domain hierarchy. Point only the PDC emulator at outside sources.

**An internal time tier.** Two internal servers get authenticated time from several NTS sources, and all other hosts get time from them. Then there is one place to protect, all clocks agree during an internet outage, and only two hosts need NTP to the internet. Hosts that cannot use NTS still use plain NTP inside the network, so the tier moves the unauthenticated hop from the internet to the internal network.

- Use two servers that do not share a power supply or a switch. If they share one, keep a public fallback on the clients until a second path exists.
- On the servers, use NTS sources only, from three or more operators. Remove the default pool lines. A plain source next to NTS sources can still be selected.
- Let a server change its clock only when two or more sources agree (`minsources 2` in chrony).
- A host without a battery-backed clock can start with a clock that is far from the correct time. Then each NTS certificate looks expired or not yet valid, and the host cannot get time. In chrony, `nocerttimecheck` allows the first clock updates before the certificate time check.
- Answer only internal addresses, close the remote command port (`cmdport 0` in chrony), and limit the request rate. An NTP server that answers the `monlist` query of the classic ntpd is a tool for amplification attacks ([DDoS Attack](../incident-response/playbooks/network/ddos-attack.md)). chrony does not support that query.
- Do not put other services on the time servers. Whoever controls them can change the clock of every host.
- Monitor each host: an alert when it is not synchronized, or when its offset is more than 100 ms. The alert history also shows when a clock was wrong, which matters when you compare log times in an investigation.

Use this procedure to set up an internal time tier:

1.  Make a list of the hosts that keep their own clock, and the time client of each.

    Containers use the clock of their host. It is not necessary to change them.

2.  Select two server hosts that do not share a power supply or a switch.

3.  On each server, add three or more NTS sources from two or more operators.

4.  On each server, remove each plain NTP source, also the default pool lines.

5.  Set each server to change its clock only when two sources agree.

6.  Set each server to answer only internal addresses, and close its remote command port.

7.  On each server, make sure that each source shows NTS authentication and a cookie count.

    In chrony, `chronyc -N authdata` shows the mode and the cookie count for each source.

8.  Restart one server without its saved clock, and make sure that it gets NTS sources again in 5 minutes.

9.  Set each client to use the two servers.

10. Make sure that each client selects one of the two servers.

11. Stop one server, and make sure that the clients stay synchronized through the other server.

12. Add an alert for a host that is not synchronized or that has an offset of more than 100 ms.

13. After two weeks without faults, set the firewall to let only the two servers send NTP to the internet.

14. Make sure that a test client cannot get time from a public server.
