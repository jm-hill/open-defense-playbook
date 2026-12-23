# Appendix E: Threat Intelligence Sources

Threat intelligence adds outside context to detection and prioritization: which addresses, files, and vulnerabilities attackers are using now.

**Strategic Intelligence**

- Industry reports

- Government advisories

- Vendor whitepapers

**Operational Intelligence**

- ISACs

- National CERT advisories (CISA, ACSC, SingCERT)

- Vendor threat feeds

**Tactical Intelligence**

- IP/domain reputation feeds

- Malware hashes

- Phishing indicators

**Use Cases**

- Alert enrichment

- CTI-driven vulnerability prioritization

- Threat hunting hypothesis development

Information from ISACs, CERTs, and vendors often carries a TLP label that limits how far you may pass it on. The labels and rules are in [Appendix F](f-communications-templates.md#marking-shared-information-traffic-light-protocol-tlp). STIX 2.1 objects carry TLP as a marking, but the STIX 2.1 standard defines only the older TLP 1.0 labels: `TLP:WHITE` where TLP 2.0 says `TLP:CLEAR`, and no `TLP:AMBER+STRICT`. Read a STIX `TLP:WHITE` marking as `TLP:CLEAR`.

## STIX Indicator Patterns

STIX (Structured Threat Information Expression) is the OASIS standard format for exchanging threat intelligence, and TAXII is the OASIS protocol that carries it between servers and clients. An Indicator object carries the match logic in its `pattern` property, with `pattern_type` set to `stix`. Read a pattern from a feed with this table, or write one to share an indicator from your own incident.

How a pattern is built:

- A comparison is `object-type:property = 'value'`, for example `ipv4-addr:value = '203.0.113.45'`.
- Square brackets hold one observation. Comparisons inside one pair of brackets join with `AND` or `OR`. Comparisons joined with `AND` must all match the same object.
- Observations join with `AND`, `OR`, or `FOLLOWEDBY` (order matters), and take qualifiers such as `WITHIN 300 SECONDS` or `REPEATS 5 TIMES`.
- Inside a quoted string, write a backslash as `\\` and a single quote as `\'`. A Windows path with single backslashes fails validation.
- Binary values use a binary literal: `b'...'` holding base64.

| Object type | Matches | Example pattern (STIX 2.1) |
|---|---|---|
| `file` | A file by hash or name | `[file:hashes.'SHA-256' = 'aec070645fe53ee3b3763059376134f058cc337247c978add178b6ccdfb0019f' AND file:name = 'invoice.exe']` |
| `ipv4-addr` | An IPv4 address | `[ipv4-addr:value = '203.0.113.45']` |
| `ipv6-addr` | An IPv6 address | `[ipv6-addr:value = '2001:db8::8a2e:370:7334']` |
| `domain-name` | A domain | `[domain-name:value = 'login-portal.example.com']` |
| `url` | A full URL, common in phishing indicators | `[url:value = 'http://login-portal.example.com/verify']` |
| `email-addr` | A sender or recipient address | `[email-addr:value = 'support@example.net']` |
| `email-message` | Fields of a message, such as the subject | `[email-message:subject = 'Urgent: Please Review']` |
| `mutex` | A named mutex that malware creates to avoid running twice | `[mutex:name = 'Global\\example_mutex_123']` |
| `process` | A running process. STIX 2.1 has no `process:name`; match the executable file through `image_ref` | `[process:image_ref.name = 'cmd.exe' AND process:pid = 1234]` |
| `network-traffic` | A connection, by port and endpoint | `[network-traffic:dst_port = 443 AND network-traffic:dst_ref.value = '203.0.113.45']` |
| `artifact` | Raw bytes, such as a payload | `[artifact:payload_bin = b'dGVzdC5wYXlsb2FkCg==']` |
| `autonomous-system` | An AS number from routing data | `[autonomous-system:number = 64500]` |
| `directory` | A directory path | `[directory:path = 'C:\\Users\\Public\\staging']` |
| `mac-addr` | A MAC address, lowercase with colons | `[mac-addr:value = '00:1b:44:11:3a:b7']` |
| `windows-registry-key` | A registry key, often a persistence location | `[windows-registry-key:key = 'HKEY_LOCAL_MACHINE\\Software\\Microsoft\\Windows\\CurrentVersion\\Run']` |
| `x509-certificate` | A certificate by hash | `[x509-certificate:hashes.'SHA-1' = '...']` |

A sequence example: an address followed by a lookup of a domain within five minutes.

```text
[ipv4-addr:value = '198.51.100.7'] FOLLOWEDBY [domain-name:value = 'login-portal.example.com'] WITHIN 300 SECONDS
```

Check a pattern before sharing it. The OASIS `stix2-patterns` Python package validates the syntax:

```bash
pip install stix2-patterns
validate-patterns -v 2.1 -f patterns.txt   # one pattern per line
```

The addresses, domains, and AS number above are from the ranges reserved for documentation (RFC 5737, RFC 3849, RFC 2606, RFC 5398). They match nothing real.

## Grading Sources and Confidence

A finding handed to someone else carries two separate judgments: how far the source can be trusted, and how likely the conclusion is. Write both down, each on its own scale, so the reader does not have to guess either one.

**Source and information: the Admiralty code.** The NATO grading system in AJP-2.1, also called the Admiralty code or the 6x6 system, rates the source with a letter and the information with a number. Rate them independently: a reliable source can pass on doubtful information.

| Source reliability | Information credibility |
|---|---|
| A: Completely reliable | 1: Confirmed by other sources |
| B: Usually reliable | 2: Probably true |
| C: Fairly reliable | 3: Possibly true |
| D: Not usually reliable | 4: Doubtful |
| E: Unreliable | 5: Improbable |
| F: Reliability cannot be judged | 6: Truth cannot be judged |

- Give F to any source with no track record with you, such as a feed you have not used before or an account you do not know. F means "no basis to judge," not "unreliable."
- "Confirmed" (1) needs an independent source. Two feeds that both copy the same upstream list count as one source.
- Write the pair next to each indicator or claim in the case notes, for example "B2." MISP includes an `admiralty-scale` taxonomy for tagging events with these values.

**Conclusions: the ICD 203 likelihood terms.** US Intelligence Community Directive 203 fixes seven terms, each with a probability range. Use these words, and only these, when a report says how likely something is.

| Term | Probability |
|---|---|
| Almost no chance | 1 to 5% |
| Very unlikely | 5 to 20% |
| Unlikely | 20 to 45% |
| Roughly even chance | 45 to 55% |
| Likely | 55 to 80% |
| Very likely | 80 to 95% |
| Almost certain | 95 to 99% |

Readers give these words different meanings when they see them alone. A 2019 study of the ICD 203 terms found that readers matched the intended ranges much more closely only when the range was written in brackets next to the word, for example "very likely (80 to 95%)." Put the range in the text the first time each term appears in a report.

**Example.** A user reports a phishing email. Its link domain resolves to 203.0.113.10. A passive DNS service the team has used for two years, with records that have checked out, shows four look-alike login domains on that address, all registered the same week: B2. A post on a paste site from an unknown account names a criminal group for the address: F3. The conclusion: "The domain is very likely (80 to 95%) part of a credential phishing campaign. No evidence ties it to a named group."

Before trusting a pattern, run the same enrichment on something known to be harmless, such as a real login domain or a content delivery network address. Shared hosting, new TLS certificates, and many domains on one address also show up on legitimate sites. A signal that both the suspect and the harmless sample show does not separate them.
