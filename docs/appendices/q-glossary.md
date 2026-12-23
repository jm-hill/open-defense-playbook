# Appendix Q: Glossary

General terms used across the playbook, grouped by area. Audit and compliance terms are in the [Audit & Compliance Glossary](../assessment-audit/glossary.md), and evidence and examination terms are in the [Forensics Glossary](../investigations/glossary.md). Where a definition comes from a standard, the standard is named in the entry and listed in [References](../references.md).

Some definitions that circulate in course materials and encyclopedias are wrong or out of date. Entries with a **Common error** note say what to discard.

## Detection & Monitoring

| Term | Definition |
|---|---|
| **Anomaly-based detection** | Detection that learns a baseline of normal behavior for users, hosts, or traffic and alerts on departures from it. It can catch a technique that has no signature, and it raises more false positives until the baseline is tuned. See [K.2](k-network-defense-reference.md#k2-ids-components-and-cia-impact). |
| **Correlation** | Linking events from several sources (logs, alerts, threat intelligence) to find one activity that no single source shows, such as failed logons on three hosts from one account. SIEM correlation rules do this ([8.2](../defense/08-monitoring-detection-and-logging.md#82-detection-capabilities)). |
| **Deep packet inspection (DPI)** | Inspection of a packet's payload up to the application layer (Layer 7), in addition to its headers. DPI identifies the application and content of unencrypted traffic. Encrypted payloads are visible only after TLS inspection. Next-generation firewalls, IPSs, and WAFs use it. |
| **Distributed IDS** | Many network sensors and host agents reporting to one management server. One sensor that fails or is blinded leaves the rest of the network watched. |
| **File integrity monitoring (FIM)** | Software that stores a hash of each watched file and alerts when the file changes. It detects modified system binaries and configuration files, and it is a core HIDS function ([K.2](k-network-defense-reference.md#k2-ids-components-and-cia-impact)). |
| **Hierarchical IDS** | Sensors arranged in tiers: local sensors report to aggregators, which correlate events and pass the significant ones to a central console. |
| **Honeynet** | A network of honeypots. A virtual honeynet runs on one host and imitates several systems. |
| **Honeypot** | A decoy system with no production role. No legitimate user has a reason to connect to it, so its alerts have very few false positives. Isolate it from production systems so an attacker cannot use it as a foothold. |
| **Indicator of compromise (IOC)** | An observable artifact that points to malicious activity: a file hash, an IP address, a domain, a registry key, a mutex name. Feeds share IOCs in STIX ([Appendix E](e-threat-intelligence-sources.md#stix-indicator-patterns)). |
| **Intrusion detection system (IDS)** | A system that watches traffic (network IDS, NIDS) or activity on a host (host IDS, HIDS) and raises alerts. An IDS does not stop the activity it reports. See [7.1](../defense/07-network-and-system-protection.md#71-network-protection-technologies) and [K.7](k-network-defense-reference.md#k7-choosing-and-placing-an-ids). |
| **Intrusion prevention system (IPS)** | An IDS placed inline, so all traffic passes through it and it can drop or reset a connection when it detects an attack. A false positive stops legitimate traffic, so run new rules in detection mode first ([K.7](k-network-defense-reference.md#k7-choosing-and-placing-an-ids)). |
| **Log aggregation** | Collecting logs from many sources and formats into one store, where they can be searched and correlated. It is one step of log management, which also covers retention, rotation, analysis, and reporting ([8.1](../defense/08-monitoring-detection-and-logging.md#81-logging-strategy)). |
| **Network analyzer (packet sniffer)** | Hardware or software that captures packets and decodes their protocols into readable form. Wireshark is the common software example ([K.10](k-network-defense-reference.md#k10-assessment-tool-quick-reference)). |
| **Session interruption** | An IPS or firewall response that ends a suspicious connection, for example by sending a TCP reset to both endpoints. |
| **Signature-based detection** | Detection that matches traffic or files against patterns of known attacks or malware. It produces few false positives for known threats and misses anything without a signature. See [K.2](k-network-defense-reference.md#k2-ids-components-and-cia-impact). |
| **SNMP trap** | An unsolicited message that an SNMP-managed device (switch, router, UPS) sends to its management station when an event occurs, such as a link going down or a power failure. **Common error:** a trap does not capture or isolate network traffic. |
| **Specification-based detection** | Detection that compares activity to a written specification of what a protocol or program is allowed to do and alerts on any violation. Its network form, stateful protocol analysis, is one of the three detection methods in NIST SP 800-94. |
| **STIX and TAXII** | STIX is the OASIS format for threat intelligence objects such as indicators, malware, and threat actors. TAXII is the OASIS protocol that moves STIX content between servers and clients. See [Appendix E](e-threat-intelligence-sources.md#stix-indicator-patterns). |

## Network Architecture

| Term | Definition |
|---|---|
| **Attack surface** | Every point where an attacker can try to enter a system, affect it, or take data from it: open ports, running services, interfaces, accounts, and the people who use them. Hardening makes it smaller. |
| **Attack vector** | The path or method an attacker uses to reach a target, such as a phishing email, an exposed service, a stolen credential, or a malicious USB drive. |
| **Defense in depth** | Layered controls, so the failure of one control does not expose the asset. See [2.2](../foundations/02-core-security-principles.md#22-fundamental-security-design-principles-fsdps). |
| **Demilitarized zone (DMZ)** | A subnet between the internal network and an untrusted network, for servers that outside users must reach (web, mail, VPN). The firewall controls DMZ-to-internal traffic, so a compromised DMZ server does not give direct access to the internal network. |
| **Firewall** | A device or software that allows or denies traffic according to rules. See [7.1](../defense/07-network-and-system-protection.md#71-network-protection-technologies) and [K.4](k-network-defense-reference.md#k4-edge-firewall-rule-design). |
| **Hardening** | Making a system smaller as a target: remove unneeded services and software, apply secure settings, close unused ports, and patch. See [7.2](../defense/07-network-and-system-protection.md#72-endpoint-server-protection), [12.1](../defense/12-automation-and-soar.md#121-baseline-configuration-automation), and [Appendix P](p-operating-system-hardening.md). |
| **Network access control (NAC)** | Controls that authenticate a device or user before it joins the network. NAC can also check device health (patch level, endpoint agent) and put a noncompliant device on a restricted VLAN. IEEE 802.1X is the common standard for port-based NAC. |
| **Proxy server** | A server that makes requests on behalf of clients, so the client and the destination do not connect directly. A forward proxy filters and logs users' outbound web traffic. A reverse proxy sits in front of servers and receives requests from outside. |
| **Trusted computing base (TCB)** | All the hardware, firmware, and software that enforce a system's security policy. A flaw anywhere in the TCB can defeat the policy, so designers keep it as small as possible. **Common error:** the TCB is the set of enforcing components, not a state of being free of malware. |
| **Virtual private network (VPN)** | An encrypted tunnel across an untrusted network that connects a remote user or a site to a private network. Common protocols are IPsec, WireGuard, and TLS-based VPNs such as OpenVPN. |

## Application Security

| Term | Definition |
|---|---|
| **Application allowlisting** | A control that lets only listed applications run, identified by path, publisher signature, or hash. Any program not on the list is stopped. |
| **Application programming interface (API)** | A defined set of calls one program uses to request data or actions from another. A web API needs the same server-side access checks as the pages of the site ([J.1](j-application-security-reference.md#j1-owasp-top-10-2021), A01). |
| **Back-channel communication** | Server-to-server messages that do not pass through the user's browser, for example an identity provider and an application exchanging tokens directly. Front-channel messages pass through the browser by redirects, where the user or malware on the device can see and change them. |
| **Blind SQL injection** | SQL injection where the application shows no query results or database errors. The attacker asks true-or-false questions and reads the answer from differences in the page or in response time. The fix is the same as for SQL injection. |
| **Client-side controls** | Checks that run in the user's browser or app, such as JavaScript form validation or hidden form fields. The user controls the client and can skip them, so repeat every client-side check on the server. |
| **Common Vulnerabilities and Exposures (CVE)** | The public list of IDs for disclosed vulnerabilities, one ID per flaw in a product. See [J.3](j-application-security-reference.md#j3-common-vulnerabilities-and-exposures-cve-and-cvss). |
| **Cookie** | A small value a web server sets in the browser, which the browser returns with each later request to that site. Session cookies need the Secure, HttpOnly, and SameSite attributes ([J.6](j-application-security-reference.md#j6-cookie-security-checklist)). |
| **Cross-site request forgery (CSRF)** | An attack where a malicious page makes a logged-in user's browser send an unwanted request to a site where the user has a session. Anti-CSRF tokens and SameSite cookies stop it. CWE-352. |
| **Cross-site scripting (XSS)** | An attack where a site includes attacker-supplied input in a page without encoding it, so the attacker's script runs in other users' browsers with the site's permissions. Output encoding and a Content Security Policy stop it. CWE-79. |
| **Fuzz testing** | Sending large numbers of malformed or random inputs to a program to find crashes and unhandled errors. A fuzzer is the tool that generates and sends the inputs. |
| **Input validation** | Checking that input has the expected type, length, format, and range before the program uses it. Bounds checking (confirming that an index or length stays inside its buffer) is one part of it. Validate against a list of allowed values where one exists. |
| **JSON** | JavaScript Object Notation: a text format of name-value pairs and arrays. Most web APIs send and receive JSON. |
| **PCI DSS** | The Payment Card Industry Data Security Standard, maintained by the PCI Security Standards Council. The card brands require it of every organization that stores, processes, or transmits cardholder data. |
| **REST** | An architectural style for web APIs: resources at URLs, acted on with HTTP methods (GET, POST, PUT, DELETE). |
| **Sandbox** | A restricted environment that limits what code can reach: files, network, and system calls. Use one to run untrusted code or to detonate a suspicious file ([12.2](../defense/12-automation-and-soar.md#122-external-script-vetting-checklist)). |
| **Session** | The authenticated state between a client and a server, tracked by a session ID that the client presents with each request. |
| **Session hijacking** | Taking over another user's session by stealing or predicting the session ID, for example by stealing a cookie through XSS or by capturing unencrypted traffic. |
| **Shared hosting vulnerabilities** | Risks of many websites or customers on one server: one customer's compromised site or loose file permissions can expose the others' files and data. **Common error:** the term does not refer to file-sharing protocols between PCs. |
| **Software development lifecycle (SDLC)** | The phases of building and maintaining software, from requirements through retirement. See [J.8](j-application-security-reference.md#j8-secure-development-lifecycle). |
| **SQL injection** | A flaw where input reaches a SQL query as code. An attacker can read, change, or delete data and, on some database servers, run operating system commands. Parameterized queries stop it. CWE-89. |
| **Static and dynamic analysis** | Static analysis examines source code or a binary without running it. Dynamic analysis observes the program while it runs, in a test environment or a sandbox. Application security testing (SAST and DAST) and malware analysis both use the two methods. |
| **XML** | Extensible Markup Language: a tagged text format for structured data. XML parsers that resolve external entities are open to XXE attacks. |

## Cryptography

| Term | Definition |
|---|---|
| **AES** | The Advanced Encryption Standard (FIPS 197): a symmetric block cipher with a 128-bit block and 128-, 192-, or 256-bit keys. It replaced DES as the US standard in 2001. |
| **Block cipher and mode of operation** | A block cipher encrypts fixed-size blocks. The mode sets how it handles data longer than one block. ECB encrypts each block separately and leaks patterns, so do not use it. GCM encrypts and authenticates, and TLS 1.3 uses it. |
| **Brute force** | Trying every possible key or password until one works. Key length, rate limits, and account lockout are the defenses. |
| **Chosen-plaintext attack** | The attacker can have chosen plaintexts encrypted and studies the ciphertexts to recover the key. Modern ciphers are designed to resist it. |
| **Collision resistance** | The property that finding two different inputs with the same hash is computationally infeasible. MD5 and SHA-1 have lost it, so do not use them for signatures or certificates. **Common error:** it is a property of the hash function, not a process for resolving collisions. |
| **DES** | The Data Encryption Standard: a block cipher with a 56-bit key, short enough to brute force. Replaced by AES; NIST withdrew the DES standard (FIPS 46-3) in 2005. Do not use DES or Triple DES in new systems. |
| **Differential and linear cryptanalysis** | Two attacks on block ciphers. Differential cryptanalysis studies how differences between plaintext pairs carry through to differences in the ciphertexts. Linear cryptanalysis looks for linear relationships between plaintext, ciphertext, and key bits. AES was designed to resist both. |
| **Diffie-Hellman** | A key exchange in which each party combines its own private value with the other party's public value, and both arrive at the same shared secret without sending it. Unauthenticated Diffie-Hellman is open to a man-in-the-middle, so the public values must be authenticated (certificates, signatures, or pairing confirmation). ECDH is the elliptic curve form. |
| **Digital certificate** | A signed file (X.509) that binds a public key to an identity, issued by a certificate authority. See [4.4](../foundations/04-cryptography-and-data-protection.md#44-public-key-infrastructure-pki). |
| **Digital signature** | A hash of the data, signed with the sender's private key. Anyone with the public key can verify that the data is unchanged and came from the key holder. |
| **DSA** | The Digital Signature Algorithm, based on discrete logarithms and specified in FIPS 186 through revision 4. FIPS 186-5 (2023) no longer approves DSA for generating signatures; it may only verify signatures made before. Use ECDSA, EdDSA, or RSA for new signatures. |
| **ECC** | Elliptic curve cryptography: public key cryptography based on elliptic curves, with much shorter keys than RSA at the same strength. Per NIST SP 800-57 Part 1, a 256-bit ECC key matches a 3072-bit RSA key. **Common error:** the 163-bit and 1024-bit equivalence in older references describes keys below current minimums. |
| **ElGamal** | A public key encryption and signature system based on discrete logarithms, named for its designer, Taher ElGamal. |
| **FIPS 140** | The US standard for cryptographic modules. NIST's Cryptographic Module Validation Program (CMVP) tests modules against it. FIPS 140-3 (2019) is the current version. The CMVP stopped issuing new FIPS 140-2 certificates in 2021, and after September 21, 2026 FIPS 140-2 modules are on the Historical list: acceptable for existing systems only. |
| **Hash function** | A function that turns input of any length into a fixed-length digest. A cryptographic hash is one-way and collision resistant. See also *message digest* in the [Forensics Glossary](../investigations/glossary.md). |
| **Key management** | Generating, distributing, storing, rotating, revoking, and destroying keys. See [4.4](../foundations/04-cryptography-and-data-protection.md#44-public-key-infrastructure-pki). |
| **Known-plaintext attack** | The attacker has some plaintexts and their ciphertexts and uses them to recover the key or decrypt other messages. |
| **MD5** | A 128-bit hash function by Ronald Rivest. Practical collisions were published in 2004. Use it only as a non-security checksum. MD4, its predecessor, is also broken. |
| **Non-repudiation** | Proof that a party performed an action, such as signing a message, that the party cannot credibly deny. Digital signatures provide it when only the signer holds the private key. |
| **Public key cryptography** | Encryption with a key pair: data encrypted with the public key opens only with the private key, and a signature made with the private key verifies with the public key. |
| **Public key infrastructure (PKI)** | The CAs, certificates, policies, and revocation services that make public keys trustworthy at scale. See [4.4](../foundations/04-cryptography-and-data-protection.md#44-public-key-infrastructure-pki). |
| **RSA** | A public key algorithm based on the difficulty of factoring the product of two large primes. In practice RSA signs a hash or encrypts a small value such as a symmetric session key, and a symmetric cipher such as AES encrypts the data (hybrid encryption). TLS 1.3 uses RSA only for signatures. |
| **SHA-1, SHA-2, SHA-3** | Hash function families. SHA-1 (160-bit) has published collisions. NIST deprecated it for new digital signatures in 2011 (SP 800-131A) and ends all use by December 31, 2030. SHA-2 (SHA-224 to SHA-512, FIPS 180-4) is the current default. SHA-3 (FIPS 202, 2015) is built on the Keccak algorithm and offers the same output lengths as SHA-2. |
| **Symmetric cryptography** | Encryption where the same secret key encrypts and decrypts. It is fast, and the hard part is getting the key to the other party securely, which is why key exchange uses public key methods. |
| **Twofish** | A 128-bit block cipher by Bruce Schneier and colleagues. It was one of the five AES finalists (with MARS, RC6, Rijndael, and Serpent); NIST selected Rijndael in 2000. |
| **XOR** | Exclusive OR: outputs 1 when its two input bits differ and 0 when they match. Stream ciphers XOR the plaintext with a keystream, and XOR with the same keystream restores the plaintext. RAID 5 parity also uses XOR. |

## Scripting

| Term | Definition |
|---|---|
| **Bash** | The default command shell on most Linux distributions. The baseline scripts in [12.1](../defense/12-automation-and-soar.md#121-baseline-configuration-automation) are Bash. |
| **PowerShell** | Microsoft's object-based shell and scripting language. Windows PowerShell 5.1 ships with Windows. PowerShell 7 also runs on Linux and macOS. Attackers use it heavily, so turn on script block logging (event 4104). |
| **Python** | A general-purpose scripting language. The checks and audit tools in this repository's `tools/` folder are Python. |
| **Regular expression** | A pattern language for matching text, used in log searches, SIEM rules, and input validation. |
