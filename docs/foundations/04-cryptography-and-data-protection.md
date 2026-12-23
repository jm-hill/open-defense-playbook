# 4. Cryptography & Data Protection

Cryptography is a foundational control for protecting data confidentiality, integrity, and authenticity. Effective use of cryptography requires understanding not only the available techniques, but also *when* and *why* each should be applied. This section outlines how data exists in different states, the cryptographic techniques used to protect it, and a practical decision guide for real-world application.

## 4.1 Data States

### Data at Rest

Data at rest refers to information stored on disk or other persistent storage media, such as databases, file servers, backups, or mobile devices. This data is vulnerable to unauthorized access through device theft, improper access controls, or compromise of the underlying system. Encryption at rest ensures that even if storage media is accessed directly, the data remains unreadable without the proper cryptographic keys.

### Data in Transit

Data in transit is information actively moving between systems, such as network traffic between clients and servers or communications between services. This data is vulnerable to interception, man-in-the-middle attacks, and traffic analysis. Cryptographic protections for data in transit focus on securing communication channels and authenticating endpoints.

### Data in Use

Data in use refers to information actively being processed in memory by applications or operating systems. This state is the most difficult to protect because data often must be decrypted to be used. Protections here rely more heavily on system hardening, access controls, secure execution environments, and monitoring rather than encryption alone.

## 4.2 Cryptographic Techniques

- **Symmetric Encryption (AES)** uses a single shared key for both encryption and decryption. Algorithms such as AES are highly efficient and well-suited for encrypting large volumes of data, making them ideal for data at rest and bulk data protection. The primary challenge with symmetric encryption is secure key management and distribution.

- **Asymmetric Encryption (RSA, ECC)** uses a key pair consisting of a public key and a private key. This approach is commonly used for secure key exchange, identity verification, and establishing encrypted sessions. While more computationally expensive than symmetric encryption, asymmetric cryptography enables secure communication without pre-shared secrets.

- **Hashing Algorithms (SHA-2 / SHA-3)** produce a fixed-length output from arbitrary input data and are designed to be one-way functions. A plain hash detects accidental changes when it is compared with a trusted copy. It does not stop deliberate tampering, because an attacker who changes the data can compute a new hash: that needs a keyed MAC (HMAC) or a digital signature. A plain hash is also wrong for stored passwords, because SHA-2 is fast by design, which lets an attacker who copies the hash file test guesses quickly offline: passwords need a password hashing scheme with a salt and a cost factor (4.3).

- **Digital Signatures** combine hashing and asymmetric cryptography to provide authenticity, integrity, and non-repudiation. They allow recipients to verify that data originated from a specific sender and has not been altered. Digital signatures are commonly used in software distribution, secure email, and identity verification processes.

### Retired Protocols

Finding one of these in service is a reportable finding. Most were retired for a weakness in the protocol, which configuration cannot fix.

| Retired | Why | Use |
|---|---|---|
| SSL 2.0 and SSL 3.0 | Broken ciphers and handshake flaws that allow downgrade and padding-oracle attacks. The IETF prohibited SSL 2.0 in RFC 6176 and SSL 3.0 in RFC 7568. | TLS 1.2 or TLS 1.3 |
| TLS 1.0 and TLS 1.1 | Depend on SHA-1 and MD5 in the handshake and lack modern authenticated ciphers. Deprecated by RFC 8996 (March 2021). | TLS 1.2 or TLS 1.3 |
| WEP | Key recovery from captured traffic in minutes because of how RC4 keys and initialization vectors are combined | WPA2 with AES-CCMP, or WPA3 |
| WPA with TKIP | TKIP kept RC4 so that WEP hardware could be upgraded in place, and inherited weaknesses from it | WPA2 with AES-CCMP, or WPA3 |
| WPA2-Personal with a weak passphrase | The four-way handshake can be captured and the passphrase guessed offline. Separately, unpatched WPA2 clients of any passphrase strength are open to key reinstallation (KRACK, 2017); see [K.12](../appendices/k-network-defense-reference.md#k12-wireless-networks) | WPA3-Personal, whose SAE handshake resists offline guessing, or WPA2/WPA3-Enterprise with per-user credentials, on clients that receive updates |
| Telnet | Sends credentials and session data in cleartext | SSH |
| FTP | Sends credentials and files in cleartext | SFTP or FTPS |

> **Note:** Cryptography does not protect against misuse of authorized access or compromised endpoints.

## 4.3 Practical Crypto Decision Guide

In practice, cryptographic decisions should be driven by the specific security objective rather than the technology itself. The following guidelines provide a simple decision framework.

- **IF data is at rest** → Encrypt with an authenticated mode such as AES-GCM (NIST SP 800-38D), which also detects changes to the ciphertext. Store the keys apart from the data, in a key management service or HSM, with their own access controls.

- **IF data is in transit** → Protect it with TLS 1.2 or 1.3, and validate the server certificate.

- **IF data must not change by accident** (backup or download corruption) → Compare a SHA-256 or SHA-3 checksum with a copy from a trusted source.

- **IF a client connects to an internal service over TLS** → Make the client verify the server certificate and its name (for PostgreSQL clients, `sslmode=verify-full` with the CA file). Encryption without verification (`sslmode=require`, or a `skip_verify` option) stops passive capture, but not an attacker in the path who presents a different certificate. A default self-signed certificate, such as the Debian `ssl-cert-snakeoil` that PostgreSQL packages use, permits only this weaker mode. A certificate for the service name from an internal CA ([4.4](#44-public-key-infrastructure-pki)) removes the limit.

- **IF identity verification is required** → Use asymmetric cryptography (RSA or ECC) with digital certificates.

- **IF data must not change by an attacker** → Use HMAC-SHA-256 (FIPS 198-1) when only parties that share the key need to verify it.

- **IF others must verify who made the data** (non-repudiation, software releases, certificates) → Use a digital signature (ECDSA, EdDSA, or RSA-PSS under FIPS 186-5) with a certificate that ties the key to an identity.

- **IF you store passwords** → Use a password hashing scheme with a unique salt and a cost factor. NIST SP 800-63B-4 requires a salted password hashing scheme. The OWASP Password Storage Cheat Sheet recommends Argon2id, then scrypt, and PBKDF2 with HMAC-SHA-256 where FIPS 140 compliance is required.

This decision-based approach helps avoid misapplication of cryptography and ensures that controls align with real-world threat models and operational requirements.

![Crypto decision tree: the first question is what the cryptography must do. To keep data secret, the next question is where the data is: in transit leads to TLS 1.2 or 1.3 with the server certificate validated, at rest leads to AES-GCM with keys stored apart from the data. To detect changes, the next question is whether an attacker can change the data: if not, a SHA-256 or SHA-3 checksum compared with a trusted copy; if yes, whether others must verify who made it: no leads to HMAC-SHA-256 with a shared key, yes leads to a digital signature (ECDSA, EdDSA, or RSA-PSS) with a certificate. To store passwords, use a password hashing scheme with a salt and a cost factor: Argon2id, or PBKDF2 where FIPS is required.](../assets/images/crypto-decision-tree.png)

## 4.4 Public Key Infrastructure (PKI)

PKI is the trust framework that makes certificate-based authentication and encrypted communication scalable. Rather than every system pre-trusting every other system, all parties trust a certificate authority (CA), and the CA vouches for individual identities by signing their certificates. Trust becomes transitive and manageable.

### Trust Architecture

The root CA is the anchor for the entire trust chain and the single point of total failure. If the root private key is compromised, every certificate it ever signed is worthless and the hierarchy must be rebuilt from nothing. Standard practice keeps the root CA offline and issues certificates through subordinate CAs, so a compromised issuing CA can be revoked and replaced without collapsing the trust chain. Separation by function or location further contains failures.

### Certificate Lifecycle

Every certificate follows the same arc: key generation, signing request, issuance, renewal, and revocation. The security-critical property is that private keys are generated locally and never leave the requesting system. Only the certificate signing request (CSR), containing the public key and identity information, travels to the CA. The CA verification step before signing is the control point of the entire system: confirm the requester is authorized, the subject information is accurate, and the requested key usage matches the system role.

OpenSSL quick reference (root CA meeting a SHA-256 / AES-256 / 4096-bit / one-year requirement set):

```bash
# Root CA key: AES-256 encrypted, 4096-bit
openssl genrsa -aes256 -out rootCA.key 4096

# Self-signed root certificate: SHA-256, one-year validity
openssl req -x509 -new -key rootCA.key -sha256 -days 365 \
    -out rootCA.crt -subj "/CN=Org Root/C=US/ST=XX/O=Org-Name"

# Server-side: key, then CSR
openssl genrsa -out server.key 2048
openssl req -new -key server.key -out server.csr

# CA-side: sign the CSR
openssl x509 -req -in server.csr -CA rootCA.crt -CAkey rootCA.key \
    -CAcreateserial -out server.crt -days 365 -sha256

# Verify the chain
openssl verify -CAfile rootCA.crt server.crt
```

Key protection applies at every tier: passphrase-protected and encrypted at rest at minimum, restrictive file permissions (`chmod 600`), and hardware security modules where the environment justifies them.

### Revocation Infrastructure

A CA without reachable revocation infrastructure creates its own outage class. Revocation status publishes through certificate revocation lists (CRLs) at defined intervals and OCSP responders for real-time checks, and that infrastructure needs the same availability treatment as the CA itself. A revoked certificate nobody checks is still a working credential. A compromised CA key, or an outage from expired certificates or an expired CRL, follows the [Certificate Authority Compromise or Certificate Expiry Outage play](../incident-response/playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md).

### Failure-Mode Decision Guide

- **IF the environment is IT / enterprise** → Fail closed. A client that cannot validate a certificate refuses the connection. Availability is the acceptable cost of refusing unverified identity.

- **IF the environment is OT / safety-critical** → Soft-fail with alarm. A controller that stops accepting commands because an OCSP responder is unreachable is not secure; it is a process with nobody at the wheel. Keep operating, alarm loudly, log for investigation, and rely on locally cached CRLs so validation never depends on reaching a network service mid-process. Safety instrumented systems carry no certificate dependency at all.

- **IF issuing to short-lived workloads (containers, service mesh)** → Automate issuance against runtime attestation (SPIFFE/SPIRE pattern) with validity measured in minutes or hours. Short lifetimes largely replace revocation.

### CA Hardening Checklist

Checklist entries for a CA server in the NIST SP 800-70 format: the requirement, then how the control meets it. The parameter values are an example policy; set them for the environment.

| Area | Requirement | Control overview |
|---|---|---|
| Automatic revocation | Revoke certificates on account termination, confirmed or suspected key compromise, and system decommission. Publish status by CRL and OCSP | Revocation is tied to identity lifecycle events, so offboarding a user or retiring a host revokes its certificates without a separate request. The CRL distribution point and OCSP responder get the same availability target as the CA |
| Cryptographic standards | RSA keys of at least 2048 bits or ECC P-256 or stronger, SHA-256 or stronger signatures, keys generated in FIPS 140-validated modules. MD5, SHA-1, and RSA 1024 are prohibited | Certificate templates enforce the minimums, so a weaker request fails at the CA. CA signing keys live in an HSM where the environment justifies one |
| Validity periods | A maximum lifetime per certificate type, with renewal before expiry | Example internal policy: root CA up to 20 years, subordinate CAs up to 5 years, internal end-entity certificates up to 1 year, renewal starting 30 days before expiry. Publicly trusted TLS certificates follow the CA/Browser Forum limits below |

**Public TLS limits.** CA/Browser Forum Ballot SC-081v3 (approved April 2025) shortens the maximum validity of publicly trusted TLS certificates in steps: 200 days for certificates issued from March 15, 2026, 100 days from March 15, 2027, and 47 days from March 15, 2029. At 47 days, manual renewal stops being practical, so every public certificate needs automated issuance and renewal (ACME) before 2027.

**Algorithm transition.** NIST's draft SP 800-131A Rev. 3 would deprecate SHA-1 for all uses and raise the minimum security strength from 112 to 128 bits by the end of 2030. NIST IR 8547 (final, October 27, 2026) deprecates every quantum-vulnerable public-key algorithm, RSA and ECDSA included at every key size, after 2030 and disallows them after 2035, in favor of post-quantum signatures such as ML-DSA ([4.5](#post-quantum-transition)). Build a new CA so its signature algorithm can change without rebuilding the hierarchy.

### Design Principles Applied to PKI

How the design principles in [2.2](02-core-security-principles.md#22-fundamental-security-design-principles-fsdps) show up in a PKI, and which part of the CIA triad each protects.

| Principle | PKI mechanism | CIA effect |
|---|---|---|
| Isolation | Root CA kept offline; subordinate CAs handle daily issuance | Confidentiality and integrity of the root key, which all trust depends on |
| Modularity | Issuance, revocation (CRL, OCSP), and enrollment run as separate components | Availability: a failed OCSP responder is replaced without touching the CA |
| Minimization of implementation | The CA server runs CA services and nothing else | Integrity: less code on the host that signs identities |
| Layering | Certificate authentication sits on top of segmentation and host hardening | All three: reaching the CA takes defeating several controls |
| Least privilege | Templates limit who can enroll for what; a web server certificate carries no code-signing usage, and a contractor's certificate expires with the contract | Confidentiality and integrity: a stolen certificate can do only what its usage allows |
| Fail-safe defaults | A client that cannot check revocation refuses the connection, except as the failure-mode guide above allows | Gives up availability to protect confidentiality and integrity, on purpose |
| Trust relations | Every handshake validates the full chain to a trusted root | Integrity: identity is proven on every connection |

## 4.5 Key Management and Everyday Choices

The algorithms in 4.2 are rarely what fails. Keys stored next to the data they protect, a mode used wrongly, and passwords stored with a fast hash are what fail. This section covers those choices for a small team.

### Key Lifecycle

NIST SP 800-57 Part 1 Rev. 5 describes the stages every key passes through: generation, registration, distribution, storage, use, rotation at the end of its cryptoperiod, revocation, archiving where old data must still be read, and destruction.

- **Keep a key inventory.** For each key or certificate: what it protects, where it is stored, who owns it, the algorithm and length, when it was created, and when it must be replaced. The inventory is also the first step of the post-quantum transition below.
- **Store keys apart from the data.** A disk encryption key in a file on the same disk, or an API key in the repository it unlocks, protects nothing. Use a hardware security module, a TPM, a cloud key management service, or a secrets manager.
- **Set a cryptoperiod for each key type.** SP 800-57 Part 1 Table 1 suggests periods by key type. Shorten them for keys on systems exposed to the internet.
- **Separate keys by purpose.** One key per purpose (encryption, signing, authentication) and per environment, so that the compromise of one does not expose the others.

When a key outside the PKI is exposed (an API key in a public repository, a disk key found on a stolen laptop):

1. List everything the key protected or could unlock, from the inventory.
2. Make a new key, and change each system to use it.
3. Re-encrypt data that the old key protected, if the old key or the data may be in an attacker's hands.
4. Revoke or delete the old key at the provider or in the key store.
5. Search the logs for any use of the old key since the time of exposure.
6. Record the times, the systems changed, and the result of the log search in the case record.

For certificates and CA keys, follow [Revocation Infrastructure](#revocation-infrastructure) and the [Certificate Authority Compromise](../incident-response/playbooks/cloud-infrastructure/certificate-authority-compromise-expiry.md) play.

### Modes of Operation

A block cipher such as AES encrypts one 16-byte block. The mode decides how it handles longer data, and the mode is where most implementation mistakes happen.

| Mode | What it gives | Rule |
|---|---|---|
| ECB | Confidentiality of single blocks only; identical blocks encrypt to identical output, so patterns in the data stay visible | Do not use |
| CBC | Confidentiality, with an unpredictable IV per message | Needs a separate MAC; without one, error messages can reveal the plaintext (padding oracle attacks) |
| CTR | Confidentiality; turns the block cipher into a stream | Never reuse a counter value with the same key |
| GCM (AES-GCM) | Authenticated encryption (AEAD): confidentiality and integrity in one operation | Never reuse a nonce with the same key: one reuse exposes the XOR of the two plaintexts and lets an attacker forge messages |

Choose an AEAD mode: AES-GCM (NIST SP 800-38D) or ChaCha20-Poly1305 (RFC 8439). Use the library's high-level authenticated encryption interface, which generates nonces correctly, in preference to assembling a mode by hand. NIST SP 800-38A defines the older modes.

### Hashes, MACs, and Passwords

| Need | Use | Why a plain hash is not enough |
|---|---|---|
| Detect accidental change, or compare a file with a known-good copy | A hash (SHA-256, SHA-3) | Enough, if the known-good hash is kept where an attacker cannot change it |
| Detect deliberate tampering by someone who could also change a stored hash | A MAC: HMAC with a secret key (FIPS 198-1) | An attacker who changes the data recomputes a plain hash; without the key they cannot recompute the MAC |
| Prove who signed it, to a third party | A digital signature | A MAC proves only that someone with the shared key made it |
| Store passwords | A salted, deliberately slow password hashing function | A fast hash lets an attacker with the stored hashes try billions of guesses per second |

NIST SP 800-63B-4 (July 2025) requires stored passwords to be salted and hashed with a one-way key derivation function that takes a cost factor, such as PBKDF2 (NIST SP 800-132) or Balloon, and recommends a memory-hard function, which raises the cost of guessing on graphics cards. Outside FIPS-validated environments, Argon2id (RFC 9106, memory-hard) and bcrypt are common choices. Raise the cost factor as hardware gets faster, and re-hash each password at the user's next sign-in.

### Forward Secrecy

With forward secrecy, each session uses a temporary key agreed by ephemeral Diffie-Hellman (ECDHE). Stealing the server's private key later does not decrypt sessions that were recorded earlier. TLS 1.3 removed the key exchange methods without it (RFC 8446). For TLS 1.2, allow only ECDHE cipher suites, and follow NIST SP 800-52 Rev. 2 (2019) for the rest of the server configuration. NIST announced in November 2026 that it will revise SP 800-52 to align with TLS 1.3; check for the new revision before a configuration review.

### Post-Quantum Transition

A large quantum computer would break RSA and elliptic curve cryptography. NIST published the replacement standards in August 2024: ML-KEM for key establishment (FIPS 203), and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for signatures. NIST IR 8547 (final, October 27, 2026) deprecates every quantum-vulnerable public-key algorithm after 2030 and disallows it after 2035.

1. Use the key inventory to list every system that uses RSA, ECDSA, ECDH, or Diffie-Hellman.
2. Rank them by how long the data they protect must stay secret. Traffic recorded today can be decrypted once the attack exists, so long-lived secrets and key establishment come first.
3. Ask each vendor for its post-quantum support date, and record it in the inventory.
4. Choose products and protocols that can change algorithms through configuration (crypto agility), so that the switch does not require a rebuild.

