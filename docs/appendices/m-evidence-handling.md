# Appendix M: Evidence Handling & Chain of Custody

The plays tell responders to "preserve evidence," "copy it to evidence storage," and "keep chain of custody." This appendix defines all three. It covers the first stages of the forensic process: identification, collection, acquisition, and preservation in ISO/IEC 27037:2012, which NIST SP 800-86 groups as its collection phase ahead of examination, analysis, and reporting. Section M.10 replaces the normal procedure when the evidence may include child sexual abuse material. The rest follows SWGDE's *Best Practices for Digital Evidence Collection* (18-F-002) and *Best Practices for Computer Forensic Acquisitions* (17-F-002, v2.1), with the order of volatility from RFC 3227 and the custody record built to support a certification under Federal Rule of Evidence 902(14).

## M.1 When to Use the Full Procedure

Use the full procedure for any incident that could reach law enforcement, a court, a cyber insurance claim, or an HR action against a named person. Insider Abuse, Blackmail / Extortion, BEC with a wire transfer, and Ransomware meet that test at the first alert.

When the outcome is unknown, use the full procedure anyway. A custody record started on day one can be ignored later. One reconstructed from memory on day ten cannot be trusted, and a defense examiner will ask when each entry was written.

For incidents that will stay internal (a commodity malware detection cleaned by EDR, a blocked phishing email), hash and log what was collected and skip the custody form.

## M.2 Authority Before Collection

SWGDE 18-F-002 puts legal authority first: the collector confirms what the authority covers before touching anything. For an organization, authority comes from three places. [Appendix N](n-us-legal-considerations.md) covers the federal law behind them.

- **Ownership and notice.** Organization-owned systems are covered by the monitoring notice in the Acceptable Use Policy ([13.1](../program/13-policies-and-organizational-integration.md#131-acceptable-use-policy)).
- **Approval for a named person.** An investigation of a specific employee needs written approval from HR and Legal before anyone examines that person's activity, as in the [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) play.
- **Personal devices.** Under the BYOD Policy ([13.2](../program/13-policies-and-organizational-integration.md#132-byod-policy)), IT manages only the work profile. Collecting anything else from a personal device takes the owner's written consent or a legal process that Legal obtains. Do not image a personal phone because it was handed over during an HR meeting.

## M.3 Order of Volatility

Collect the data that disappears first before the data that lasts. RFC 3227 gives the order. Shutting down or rebooting a system destroys the first three rows.

| Order | Data | Lost when |
|---|---|---|
| 1 | CPU registers and cache | Any further activity |
| 2 | Routing table, ARP cache, process table, kernel statistics, memory | Shutdown, reboot, or time |
| 3 | Temporary file systems (`/tmp` mounted as tmpfs) | Reboot |
| 4 | Disk | Overwrite, wipe, reimaging |
| 5 | Remote logging and monitoring data | Retention period ends |
| 6 | Physical configuration and network topology | Changes to cabling or configuration |
| 7 | Archival media (backups, offline copies) | Rotation policy |

Row 5 is the most common loss in small environments. Log retention windows are short, and a firewall or IdP that keeps seven days of history can erase the attacker's first week before anyone asks for it. Export those logs during Identification.

## M.4 Collection and Acquisition Procedure

1. Get approval to collect from the IR lead.
2. For a named person, get written approval from HR and Legal first.
3. Start the custody record before you touch the device.
4. Photograph the screen, the device, its cables, and its labels.
5. Record the device state: on, off, sleep, or locked.
6. If the device is on, do not shut it down.
7. If the device is off, do not turn it on.
8. If destructive activity is in progress, remove power and record the time.
9. Isolate the device from the network with the method that the play specifies.
10. Keep a seized phone powered on and isolated in airplane mode or a Faraday bag.
11. On a running system, capture memory before any other collection step.
12. Run live response tools from controlled media, not from the subject system.
    Most live collection still depends on the subject system in part. Your own static tool still asks the running kernel for processes and files, and some collectors (UAC, for example) call the system's own commands. Software that has root or kernel access can change what these sources report.
13. Record each tool, its version, its hash, and each subject-system program that it started.
14. Make sure of important findings about memory, processes, and connections from a source that the subject system does not control.
    Examples are a memory image, a hypervisor snapshot, and network or firewall logs.
15. Run live response tools with the least privilege that collects the data.
16. Write down each command that you run and the time that you run it.
17. Connect each disk through a hardware or software write blocker.
    A forensic live system is a software write blocker only after a test of that release on that boot path ([Validating a Forensic Boot Environment](../investigations/forensic-methodology.md#validating-a-forensic-boot-environment)).
18. Acquire to raw format or to a widely used forensic container, such as E01.
19. Calculate a SHA-256 hash of the source.
20. Calculate a SHA-256 hash of the acquired image.
21. Compare the two hashes and record the result.
22. If the hashes do not match, record the mismatch and the errors in the acquisition log.
23. Keep the image after a mismatch. Do not delete it.
24. Make a working copy of the image. Examine only the working copy.
25. Put the original image and the archive copy in evidence storage.
26. Record each transfer of an item in the custody record when it occurs.

![Disk acquisition chain for steps 17 to 25. The source disk connects to the acquisition host only through a hardware or tested software write blocker. The host writes a raw or E01 image and calculates SHA-256 hashes of the source and the image, then compares them. If they match, the original image and an archive copy go to evidence storage, and a working copy is made; only the working copy is examined. If they do not match, the mismatch and the errors are recorded in the acquisition log and the image is kept.](../assets/images/acquisition-chain.png)

**Why step 10 matters.** A phone that restarts goes back to its locked, before-first-unlock state, and many acquisition methods do not work in that state. Losing power is a restart.

**Suspected wipe triggers.** A subject who expects a search may set a hotkey or script that destroys evidence on command. Max Ray Butler, convicted in 2009 of running the Cardersmarket card theft operation, had rigged his computers so he could wipe incriminating evidence with two keystrokes (Computerworld, June 30, 2009). When a trigger is possible, keep the subject away from every keyboard, mouse, and phone before any other step, and do not touch the input devices yourself until the screens are photographed (step 4). Capture memory first (step 11). If a wipe starts, step 8 applies.

**Phone guidance.** NIST SP 800-101 Rev. 1 (2014) is NIST's guide to mobile device forensics, from preservation through reporting. Use it for terms and process. Its acquisition methods predate current iOS and Android versions.

**Why steps 12 and 13 matter.** An attacker with administrator access can replace system binaries, so output from the subject's own tools proves nothing. Every command run on a live system also changes it. SWGDE 17-F-002 accepts that change when the collector documents it in enough detail to account for each artifact the collection created.

**Mounting a Linux image for examination.** A plain read-only mount of an ext3 or ext4 file system still replays its journal when the file system was not cleanly unmounted, which writes to the image. Mount a working copy with `ro,noload,noexec`: `noload` skips the journal replay, and `noexec` stops a planted binary from running on the examiner's host.

**Cloud evidence.** The AWS procedure in [15.1](../program/15-specialized-environments.md#151-cloud-incident-response) (snapshots copied to a separate forensic account, analysis only on copies) is this procedure with snapshots in place of disk images. The custody record is the same.

For SaaS data (mailboxes, file shares, chat), SWGDE 23-F-004 (v1.1, 2025) recommends the provider's native export tools when available, while warning that native exports may be less complete than the provider's own records. Hash each export when it arrives and verify any hash or signature the provider supplies. Treat creation and modification dates on exported files with suspicion: they can show the download or sync time instead of the original event.

## M.5 Hashing

- **Algorithm.** Use SHA-256. SWGDE 17-F-002 requires a NIST-approved hash algorithm, and SHA-256 is specified in NIST FIPS 180-4. MD5 and SHA-1 are not acceptable as the only hash. Record them in addition to SHA-256 when an older tool or a recipient needs them.
- **Not a checksum.** A CRC or simple checksum is built for accidental changes: the NIST glossary (from RFC 4949) describes a cyclic redundancy check as "not a cryptographic hash" and used "where accidental changes to data are expected." Someone who edits evidence on purpose can adjust other bytes so a simple sum stays the same. A cryptographic hash is designed so that changing one bit produces a completely different digest (NIST SP 800-86, message digest). Never accept a CRC or checksum, including the ones some file formats and transfer tools report, as proof that evidence is unaltered.
- **What to hash.** Hash the source and the image at acquisition. Hash each exported file (log export, email export, screenshot) when it goes into evidence storage. Hash the working copy before analysis starts.
- **Limits.** SWGDE 17-F-002 states that verification might not cover all data on the source. Damaged sectors and hidden areas such as a Host Protected Area can be unreadable. A matching hash proves the image matches what the tool read. Record every read error so the gap is visible.
- **Re-verify.** Hash the archive copy again before it leaves evidence storage for law enforcement, outside counsel, or a forensics firm. Record both values in the transfer entry.

## M.6 Chain of Custody Record

The custody record shows who held each item, when, and why, from collection to final disposition. SWGDE 18-F-002 requires it to be contemporaneous: written at the time of each action.

Federal Rule of Evidence 902(14) lets a copy of electronic data be self-authenticating when a qualified person certifies that it was "authenticated by a process of digital identification." The 2017 Advisory Committee Note identifies the hash value as the ordinary process. The fields below hold everything that a certification needs: what was copied, by whom, when, with which tool, and the matching hash values. The party offering the evidence must also give the other side written notice under Rule 902(11).

A 902(14) certification establishes authenticity only ([N.4](n-us-legal-considerations.md#n4-authentication-and-admissibility)). The Advisory Committee Note states that the opposing party can still object to the evidence for hearsay, relevance, or (in criminal cases) the right to confrontation.

### Item fields

| Field | Example | Source of requirement |
|---|---|---|
| Case number | IR-2026-014 | Ties the item to the case record |
| Item number | IR-2026-014-03 | One number per physical item or export |
| Description | Dell Latitude 5440, S/N 7XK2Q93, asset tag 00412 | SWGDE 17-F-002: make, model, serial number, asset tag |
| Source location | Finance office, desk 4; user jdoe | SWGDE 17-F-002 |
| Collected by | Name and title | SWGDE 17-F-002 |
| Date and time collected | 2026-05-05 14:32 CDT | SWGDE 17-F-002: date and time with time zone |
| Device state at collection | On, screen locked, network cable connected | SWGDE 18-F-002 |
| Acquisition type | Physical image through write blocker | SWGDE 17-F-002 |
| Tool and version | Name and exact version number | SWGDE 17-F-002 |
| Hash algorithm | SHA-256 | FRE 902(14) Advisory Committee Note |
| Source hash | 64-character hex value | FRE 902(14) |
| Image hash | 64-character hex value | FRE 902(14) |
| Verification result | Match / mismatch | SWGDE 17-F-002 |
| Errors during acquisition | "3 unreadable sectors, logged" or "None" | SWGDE 17-F-002 |
| Photographs | File names of photos taken at collection | SWGDE 17-F-002 |
| Storage location | Evidence store path or locker number | M.7 |

### Transfer log

| Date and time (with time zone) | Released by | Received by | Purpose | Hash re-verified |
|---|---|---|---|---|
| 2026-05-05 16:10 CDT | A. Analyst, SOC | B. Lead, IR lead | Into evidence storage | Match |
| 2026-05-09 10:00 CDT | B. Lead, IR lead | Agent name, FBI field office | Law enforcement request, case number | Match |

### Copyable template

```text
CASE:                 ITEM:
DESCRIPTION (make/model/serial/asset tag):
SOURCE LOCATION / USER:
COLLECTED BY (name, title):
DATE/TIME (with time zone):
DEVICE STATE:
ACQUISITION TYPE:              TOOL + VERSION:
HASH ALGORITHM:
SOURCE HASH:
IMAGE HASH:
VERIFICATION: MATCH / MISMATCH
ERRORS:
PHOTOS:
STORAGE LOCATION:

TRANSFERS
DATE/TIME | RELEASED BY | RECEIVED BY | PURPOSE | HASH RE-VERIFIED
```

## M.7 Evidence Storage

"Evidence storage" in the plays means a location that meets all of these requirements:

- Only the IR lead and named custodians can write to it, using accounts that are not in the production directory. An attacker with domain administrator rights must not be able to reach it.
- Every access is logged, and the logs are kept outside the store.
- Data is encrypted at rest, and the custodian holds the key.
- It holds two copies of each image: an archive copy that is never opened for analysis, and the source for working copies.
- Nothing is deleted when the case closes. Retention follows the records policy, and Legal releases any legal hold before disposal.

A shared network drive fails the first requirement. So does a folder on the SOC analyst's workstation.

**Sensitive data in evidence.** A database snapshot, mailbox export, or log export holds the same customer records, personal data, and credentials as the system it came from. Put it in evidence storage even when no incident has been declared, such as logs saved during a vulnerability triage. Record every person who opens it in the custody record. When a data inventory or a breach assessment asks where that data lives, list the evidence store too.

**Small labs.** Shared storage that every cluster node mounts cannot be evidence storage, because a container escape on any node can reach it. Use an encrypted external disk kept offline, or a storage target that no cluster node mounts, and record which one in the IR plan.

## M.8 Who "Forensics" Is

The Quick Reference Matrix lists "Forensics" as an escalation contact for several plays. In a small team that is one of two people:

- An analyst whom the IR lead names as evidence custodian for the case. That person runs M.4, keeps the custody record, and controls evidence storage access. The custodian should not also be the person remediating the same systems, because remediation changes the evidence.
- An outside forensics firm. The [Large-Scale Compromise](../incident-response/playbooks/network/large-scale-compromise.md) play already requires a retainer arranged through the cyber insurer before an incident. Give the firm this appendix and the custody records at engagement, and record the handoff in the transfer log.

## M.9 Mistakes That Ruin Evidence

- Running an antivirus scan, cleanup tool, or patch before imaging. Each one changes the disk.
- Rebooting "to see if it fixes it." Memory and temporary file systems are gone after that.
- Examining the original image instead of a working copy.
- Filling in the custody record afterward from memory.
- Copying evidence to a shared drive or emailing it to a colleague.
- Naming a device from a network tool's label. A router's flow view can file a flow under the name of the device at the other end: a PC's traffic to a domain controller can be listed under the controller's name. Identify devices by IP address and MAC address, matched to the DHCP lease or reservation for that time, and treat names as leads to check.
- Removing the old line from `known_hosts` when an SSH client reports a changed host key. The line is often the only record of the old key ([M.12](#m12-a-changed-ssh-host-key)).
- Logging in to the subject's account to look around. The login overwrites last-access data and is itself an event that someone must explain.

## M.10 Suspected Child Sexual Abuse Material

This section overrides M.4. The normal evidence steps (copy to evidence storage, make a working copy, examine it) are wrong for child sexual abuse material (CSAM). Under 18 U.S.C. § 2252A(a)(5)(B), knowingly possessing CSAM, or knowingly accessing it with intent to view, is a federal crime. Every copy the SOC makes, every forward, and every extra file opened "to confirm" adds to that exposure and spreads the material to more people.

Suspicion can come from an analyst who sees an image during an investigation, from a DLP or cloud-provider hash match, or from a coworker's report. The procedure is the same for all three.

1. Stop work on the item as soon as you suspect CSAM.
2. Do not open, preview, or play any more files.
3. Do not copy, move, download, print, or screenshot the files.
4. Do not send the files, thumbnails, or links to anyone. This includes HR, Legal, and the IR lead.
5. Do not delete the files.
6. Do not change the power state of the device.
7. Disconnect the device from the network if you can do it without opening more files.
8. Write down the device, the path, the time, and who saw the material.
9. Describe what you saw in general terms only.
10. Tell the IR lead and Legal by phone. Do not put the details in email, chat, or a ticket.
11. Stop any automated sample submission for the case, such as sandbox uploads.
12. Give the device and the custody record to law enforcement. Do not analyze it.

**Who reports, and to whom.** Legal makes the report to law enforcement. NCMEC's CyberTipline accepts reports at report.cybertip.org and 1-800-843-5678, 24 hours a day. 18 U.S.C. § 2258A requires electronic communication service and remote computing service providers that obtain actual knowledge of apparent CSAM on their services to report it to the CyberTipline. Since the REPORT Act (Pub. L. 118-59, May 7, 2024), a provider that reports must preserve the report's contents for one year, up from 90 days. Whether the organization is a provider for its own employees' accounts is a question for Legal.

**Do not open files to confirm.** Under the private search doctrine in [N.1](n-us-legal-considerations.md#n1-the-fourth-amendment-and-private-responders), police can view without a warrant only what a person at the organization already viewed. A file that only a hash match flagged needs a warrant first, and law enforcement can get one. Opening it to confirm the match gains the case nothing and exposes another staff member.

**What the statute's defense does and does not cover.** Section 2252A(d) gives an affirmative defense to a person who possessed fewer than three images and, promptly and in good faith, without letting anyone other than law enforcement access them, either took reasonable steps to destroy them or reported to law enforcement and gave it access. The organization takes the reporting branch. Destroying files also destroys the evidence, and the three-image limit means the defense does not cover a device with more.

**The staff who saw it.** The Department of Justice's 2023 report *Wellness Challenges for Law Enforcement Personnel* documents secondary traumatic stress in people exposed to this material, including unwanted recall of images and sleep disturbance. Offer every staff member who saw the material the employee assistance program the same day, and keep their names out of the general lessons-learned record.

## M.11 Sharing Evidence Outside the Response Team

Responders send evidence to people outside the team: a vendor's support desk, a bug bounty program, an insurer, a forensics firm, or law enforcement. The files that support desks ask for most often are the ones that hold live secrets:

- A **HAR file** (HTTP Archive, saved from the browser's developer tools) records every request and response in a browser session. It holds the `Cookie`, `Set-Cookie`, and `Authorization` headers, tokens in URLs, form fields such as passwords, and response bodies such as OAuth token responses. A session cookie in a HAR file lets anyone who reads the file use that session until it expires, without the password and without MFA.
- A **screenshot** of developer tools, a proxy, or an admin console shows cookies, tokens, and other users' records.
- A **log export** can hold bearer tokens, API keys, and query strings with personal data.

In September and October 2023, an attacker used a stolen credential for a service account in Okta's customer support system to read files that customers had attached to support cases. Some were HAR files with valid session tokens, and the attacker used them to take over sessions at five customers. One customer reported attacker activity about 30 minutes after its engineer uploaded a HAR file. The upload was routine. The tokens in it were still valid.

1. Send only the files that are necessary to answer the question.
2. Before you send a file, end all sessions that the file recorded.
    Log out, or revoke the sessions in the identity provider. A token from an ended session does not work, even if the redaction misses it.
3. Replace the values of the `Cookie`, `Set-Cookie`, `Authorization`, and CSRF token headers with the text `REDACTED`.
4. Search the URLs, the request bodies, and the response bodies in the file for tokens.
    Header redaction alone does not find these. Search for `token`, `password`, `secret`, `key`, `code=`, and the account names in the session.
5. Remove the personal data of other users if it is not necessary to answer the question.
    In a screenshot, cover the data with a solid box.
6. Open the redacted copy and make sure that it contains no secrets that an attacker can use.
7. Record what you sent, to whom, when, and the SHA-256 hash of the sent copy in the custody record.
8. Mark the message with a TLP label ([Appendix F](f-communications-templates.md#marking-shared-information-traffic-light-protocol-tlp)).

Keep the unredacted original in evidence storage (M.7). The redacted copy is a derivative: its hash differs from the original, so record both.

## M.12 A Changed SSH Host Key

An SSH client stops with "REMOTE HOST IDENTIFICATION HAS CHANGED" when a server presents a host key that differs from the key in the client's `known_hosts` file. Three causes are common:

- The host was installed again, or its host keys were made again.
- A different host now uses the address.
- A device on the network path answers for the host and reads the session (interception).

The message tells you to remove the old line. In many cases that line is the only record of the old key. Without it, you cannot tell the three causes apart. On a host that is reachable from the internet or from a less trusted network, treat a changed key as an incident trigger until the console of the host shows the cause.

1.  Do not log in to the host.

    A password that you type, or a key that you forward, goes to the device that answers. If that device intercepts, it gets them.

2.  Keep the line for the host in `known_hosts`.

3.  Copy the `known_hosts` file to the evidence storage (M.7).

4.  Record the SHA-256 hash of the copy.

5.  Record the fingerprint of the key in `known_hosts`: `ssh-keygen -l -F <host> -f <known_hosts file>`.

6.  Record the fingerprint of the key that the host sends: `ssh-keyscan <host> | ssh-keygen -lf -`.

    `ssh-keyscan` reads only the public host key. It sends no user name, password, or key.

7.  Record the date, the time, the client host, and the destination address for each fingerprint.

8.  On the console of the host, show the fingerprint of each host key.

    Use the hypervisor console or a local screen. An SSH session can go through the same path as the changed key. The command is `for f in /etc/ssh/ssh_host_*_key.pub; do ssh-keygen -lf "$f"; done`.

9.  If the console shows the new key, find why the host made new keys.

    Look at the modification times of the `/etc/ssh/ssh_host_*` files, the install logs, and the change records. A new installation with no change record is a finding.

10. If the console shows the key from `known_hosts`, start the [Malicious Network Behavior](../incident-response/playbooks/network/malicious-network-behavior.md) play.

    A device on the path answers for the host. The gateway's ARP table and the switch's MAC table show which port the answers come from.

11. If a different host has the address, identify it by its MAC address and the DHCP lease (M.9).

12. When you know the cause, remove the line for the host: `ssh-keygen -R <host>`.

13. Connect again.

14. Compare the fingerprint that the client shows with the fingerprint on the console.
