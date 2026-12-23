# Forensic Methodology & Quality

How a forensic examination is structured, what the science supports, and how labs show their results can be trusted. Collection and acquisition steps are in [Appendix M](../appendices/m-evidence-handling.md); this page picks up where they stop.

## Process Models

NIST SP 800-86 (2006) divides the forensic process into four phases:

1. **Collection:** identifying, labeling, recording, and acquiring data from possible sources, with procedures that protect its integrity.
2. **Examination:** processing the collected data with automated and manual methods to extract the data of interest, without altering it.
3. **Analysis:** analyzing the results of the examination, using legally justifiable methods, to answer the questions that started the work.
4. **Reporting:** reporting the results, which can include the actions taken and recommended improvements.

SP 800-86 is written from an IT perspective and states that it is not legal advice or a step-by-step investigation guide.

The ISO/IEC 27037-27043 family covers the same ground with international vocabulary (all paywalled):

| Standard | Covers |
|---|---|
| ISO/IEC 27037:2012 | Identification, collection, acquisition, and preservation of digital evidence; Annex A lists competencies for the people doing it, Annex B the minimum documentation for transferring evidence |
| ISO/IEC 27041:2015 | Assuring that investigative methods are suitable and adequate |
| ISO/IEC 27042:2015 | Analysis and interpretation of digital evidence |
| ISO/IEC 27043:2015 | Principles and processes for incident investigation as a whole |

## Scientific Basis and Limits

NIST IR 8354 (2022) reviewed the scientific foundations of digital investigation. It concludes that the techniques are based on established computer science methods and are reliable when used appropriately. It notes that examining a drive does not create information that was not there before the examination.

The same review names three limits:

- As at any crime scene, not all evidence may be discovered.
- Recovering deleted files can return extraneous material.
- The meaning and significance of an artifact can change as the software that creates it is revised.

The third limit is the one cross-examination targets. An examiner who interprets a Windows or browser artifact needs to state which software version produced it and show that the interpretation holds for that version.

## Live and Dead-Box Acquisition

SWGDE 17-F-002 (v2.1, 2025) describes both approaches and when each fits.

- **Dead-box** (powered-off disk through a write blocker) changes the source least and is repeatable.
- **Live acquisition** collects from a running system. SWGDE states it may be the only opportunity to obtain data from an encrypted system. Tools should run trusted binaries from controlled media, at the least privilege that collects the data, and the examiner should expect changes to system dates, process conflicts, and memory smear.

Full-disk encryption on by default has moved the decision earlier. Pulling the plug on a running laptop with BitLocker or FileVault can leave an image that cannot be read.

## Anti-Forensic Techniques and Their Traces

Conlan, Baggili, and Breitinger group anti-forensics into data hiding, artifact wiping, trail obfuscation, and attacks against forensic tools ([Forensics Glossary](glossary.md)). Most of the common Windows techniques leave a record of their own use. The table lists five and where an examiner finds the trace.

| Technique | Category | What the attacker changes | Trace it leaves | Where to look |
|---|---|---|---|---|
| Clearing event logs | Artifact wiping | Empties the Security log | Event ID 1102 ("The audit log was cleared"), and a gap in any copies forwarded off the host | The SIEM or log collector, which keeps the forwarded copy. The [Windows Intrusion](../incident-response/playbooks/endpoint-host/windows-intrusion.md) play alerts on 1102 |
| Timestomping | Trail obfuscation | Rewrites a file's NTFS `$STANDARD_INFORMATION` timestamps so it looks older | The `$FILE_NAME` timestamps in the same MFT record usually keep their real values. A `$STANDARD_INFORMATION` created time earlier than the `$FILE_NAME` created time, or one with zero sub-second values, marks the file | Parse `$MFT` (for example with MFTECmd) and compare the two sets of timestamps |
| Secure deletion with SDelete | Artifact wiping | Overwrites the file's contents, then renames it 26 times, from `AAA.AAA` through the alphabet, to scrub the name | The run of renames in the NTFS change journal (`$UsnJrnl`), and an SDelete entry in Prefetch where Prefetch is enabled | Parse `$UsnJrnl:$J` and the Prefetch folder. The content is gone, but the deliberate destruction is documented |
| Alternate data streams | Data hiding | Stores content in a named stream attached to an ordinary file | Explorer and `dir` report only the main stream's size. The named stream stays in the file's MFT record | `dir /r`, Sysinternals Streams, or the stream listing in a forensic suite |
| Malicious USB implant (O.MG-class cable or adapter) | Attacks against forensic tools; artifact wiping | Poses as an ordinary cable, injects keystrokes as a USB keyboard, can spoof any USB vendor and product ID, and can self-destruct or geofence its payloads | The host records the Plug and Play install of a keyboard at the moment someone connected what looked like a charging cable. The implant's own Wi-Fi radio stays on while it is in use | `SetupAPI.dev.log` in `%SystemRoot%\inf` for device install times, the registry's HID device entries for a second keyboard, and an RF survey for an unknown access point inside the building. A recovered cable may hold nothing |

On an SSD, zeroed unallocated space does not show wiping by itself. When the operating system deletes a file, it sends TRIM, and drives that support Deterministic Read After TRIM (DRAT) or Deterministic Zeroes After TRIM (DZAT, also called RZAT) return a fixed value, usually zeros, for trimmed blocks even while the data is still in the NAND cells. Older drives may have undefined TRIM behavior. A normal SSD can therefore look wiped in unallocated space with no wiping tool involved. On SSDs, rely on evidence that a wiping tool ran (Prefetch, the change journal rename pattern) and treat zeros alone as inconclusive. TRIM also means two images of the same running SSD can hash differently, so record when each image was taken.

Proof of deliberate destruction is evidence on its own. Record it in the report with the same care as recovered content ([Reporting & Testimony](reporting-and-testimony.md)).

## How the Last Windows Shutdown Ended

The System log shows whether Windows closed down in order or was cut off. The difference matters when a host restarted during an incident, or when a suspect computer was found powered off.

| Event ID | Source | Recorded | Meaning |
|---|---|---|---|
| 1074 | User32 | Before the shutdown | A process asked for the shutdown or restart. The event names the process, the account, and the reason |
| 6006 | EventLog | During the shutdown | The Event Log service stopped. An orderly shutdown reaches this point |
| 13 | Kernel-General | During the shutdown | The operating system is shutting down, with the system time |
| 41 | Kernel-Power | At the next start | Windows restarted without a clean shutdown |
| 6008 | EventLog | At the next start | The previous shutdown was unexpected, with its approximate time |
| 1001 | WER-SystemErrorReporting | At the next start | The restart followed a bug check (blue screen). The event gives the code and the dump file |

- **Orderly shutdown:** 1074, then 6006 and 13. The account in 1074 is the lead to follow. `NT AUTHORITY\SYSTEM` there means that a service or a management agent made the request, so look in that product's own log for the person.
- **Cut off:** 41 and 6008 after the next start, usually with no 1074 before them. A 1074 followed by 41 fits a shutdown that started and did not finish.
- **Cut off and never started again:** 41 and 6008 do not exist yet, because Windows writes them at the next start. On a disk image, the log ends with no 6006 or 13. Do not start the original system to get these events: a start changes the disk.

These events do not say why the power went away. A crash, a power failure, a held power button, and a forced stop by a hypervisor administrator can all leave 41 and 6008. Event 41 can also be missing after a power loss. Compare the time with the UPS log, the hypervisor's task log, door records, and the last logons before you call a cutoff deliberate.

An attacker has two counters. Pulling the plug leaves no 1074 and no account name, and it destroys the contents of memory. Clearing the System log removes the whole table, so use the copy that was forwarded off the host.

To list the events on a running Windows host, in an elevated PowerShell window:

```powershell
Get-WinEvent -FilterHashtable @{LogName='System'; Id=13,41,1001,1074,6006,6008; StartTime=(Get-Date).AddDays(-30)} |
  Sort-Object TimeCreated |
  Format-Table TimeCreated, Id, ProviderName, Message -Wrap
```

Read the `ProviderName` column. Other sources use the same event ID numbers for unrelated events.

On a virtual machine, the hypervisor's result is a weak source for this question. A shutdown task can report success after its time limit ran out and it stopped the virtual machine by force. The guest's own log shows which one happened.

## Examining a Memory Image

The intrusion plays capture memory first ([Windows Intrusion](../incident-response/playbooks/endpoint-host/windows-intrusion.md) step 3, [Unix / Linux Intrusion](../incident-response/playbooks/endpoint-host/unix-linux-intrusion.md) step 3). Volatility 3 is the open-source framework most examiners use to read the image. Its plugins are named by operating system and purpose (`windows.pslist`, `linux.bash`), and `vol <plugin> -h` lists each plugin's options. Plugin names change between releases: `vol -h` lists the names in the installed version.

1. Hash the image and work on a copy. Record every command and its output file in the case notes ([M.4](../appendices/m-evidence-handling.md)).
2. Confirm that Volatility can read the image: `vol -f mem.raw windows.info`. For a Windows image, Volatility downloads the matching symbols from Microsoft's symbol server the first time and caches them. A lab with no internet access needs the symbol pack staged in advance. A Linux image needs a symbol table built for that exact kernel (with `dwarf2json`), so capture the kernel version and, if possible, its debug symbols at collection time.
3. List processes two ways: `windows.pslist` reads the kernel's list of running processes, and `windows.psscan` searches the whole image for process structures. A process that `psscan` finds and `pslist` does not has ended or has been unlinked to hide it.
4. Read the parent and child relationships with `windows.pstree`. Look for an office application or browser that started a shell, a system process with the wrong parent, a name that imitates a system binary, and a process that runs from a user's temporary folder.
5. For each suspicious process, read its command line (`windows.cmdline`) and loaded modules (`windows.dlllist --pid <PID>`).
6. List network connections and listeners with `windows.netscan`. Match each remote address and its time against firewall, proxy, and DNS logs.
7. Look for injected code with `windows.malfind`, listed as `windows.malware.malfind` in newer releases. It reports memory that is both writable and executable and has no file behind it. Programs that compile code at run time (browsers, .NET, Java) produce harmless hits, so treat each hit as a lead to check.
8. Extract files or process memory for analysis: `vol -f mem.raw -o <outdir> windows.dumpfiles --pid <PID>`. Hash each extracted file, and handle it as live malware ([Appendix M](../appendices/m-evidence-handling.md)).
9. Write down each finding with the plugin and the output that show it, so that another examiner can run the same command and get the same result.

The image shows one moment. A process that ended before capture is gone, and a connection that closed is usually gone. Combine the memory findings with the logs and the disk in a timeline.

## Building a Timeline

A timeline puts events from every source in one list ordered by time, so that the order of the attacker's actions becomes visible. Plaso (Apache 2.0 license) extracts time-stamped events from a disk image or a set of files, and Timesketch (Apache 2.0) is a shared web interface to search, filter, and tag them.

1. Put every source in UTC, and record each source's clock offset. Section 9.3 requires synchronized clocks; record the offset found on any host that drifted.
2. Extract events from the image into a Plaso storage file: `log2timeline.py --storage-file case.plaso image.raw`.
3. Write the events out for review: `psort.py -o dynamic -w timeline.csv case.plaso`, or load `case.plaso` into Timesketch. `psteal.py --source image.raw -o dynamic -w timeline.csv` does both steps in one command with default settings.
4. Add the sources outside the image: EDR telemetry, firewall and proxy logs, authentication logs, and the memory findings.
5. Start from one event you are sure of (the first alert, or the first logon from the attacker's address) and work outward in short windows, earlier and later.
6. Tag each event as confirmed (two sources agree, or one reliable source shows it directly) or inferred, and record the source of each.
7. Keep a short timeline of the key events for the report. The full timeline stays in the case file.

A full disk produces millions of events. Filter by time window and by event type before reading line by line.

## Artifacts That Show a Program Ran

On Windows, several artifacts record programs that ran. None proves execution alone, so look for two that agree.

| Artifact | Location | What it records | Limits |
|---|---|---|---|
| Prefetch | `C:\Windows\Prefetch\*.pf` | Program name, path, run count, and recent run times | Turned off by default on Windows Server |
| Amcache | `C:\Windows\AppCompat\Programs\Amcache.hve` | Program path, SHA-1 hash, and first-seen information | An entry can come from installation or a scan, so it does not prove a run alone |
| ShimCache (AppCompatCache) | `SYSTEM` registry hive | Programs the compatibility engine checked, with file modification times | Written at shutdown; on Windows 10 and later an entry does not prove the program ran |
| BAM | `SYSTEM\CurrentControlSet\Services\bam\State\UserSettings` | Last run time of programs, per user | Windows 10 version 1709 and later; recent activity only |
| SRUM | `C:\Windows\System32\sru\SRUDB.dat` | Per-application resource and network use, per user | About a month of history; updated about once an hour |
| Process creation events | Security event 4688; Sysmon event 1 | Each program start with its command line | Only if process auditing or Sysmon was turned on before the incident |

Eric Zimmerman's free parsers (`PECmd`, `AmcacheParser`, `AppCompatCacheParser`, `SrumECmd`) read these artifacts into CSV files for the timeline.

## Free Triage Tools for Windows Samples

CERT.at, Austria's national CERT, publishes two triage tools by Christian Wojner. Both have Windows and Linux builds.

**DensityScout** (ISC license) gives every file in a path a density score, a measure similar to entropy, and lists the files in score order. Packed or encrypted executables score low. The documentation gives these thresholds for the ABS mode: under 0.1 for a typical packed file, above 0.9 for a normal file. It calls 0.1 "a fairly good threshold". This command checks only PE files in System32, prints each file under 0.1 as it is found, and writes the full list to `results.txt`. Add `-r` to include subfolders.

```text
densityscout -pe -p 0.1 -o results.txt c:\Windows\System32
```

A low score marks a file for examination and proves nothing alone. Legitimate installers and self-extracting archives are compressed too. Hash each flagged file and compare it against the vendor's published hashes or a known-good image of the same build.

**ProcDOT** (free, released as donationware with its own license file) reads a Process Monitor log exported to CSV, plus an optional packet capture from the same run. It draws the process, file, registry, and network activity as a graph that can be explored by clicking. It needs Graphviz and WinDump (tcpdump on Linux) installed. Run it on a lab or sandbox run of a sample: the graph shows which process wrote each dropped file and which process opened each network connection. That is the information step 8 of [Windows Malware Detection](../incident-response/playbooks/endpoint-host/windows-malware-detection.md) takes from the EDR timeline, for hosts that have no EDR.

## Decoding and Rule-Based Scanning

**CyberChef** (GCHQ, Apache 2.0) decodes and transforms data in a web browser: base64, hex, URL encoding, XOR, gzip and zlib, character sets, and many more. Operations chain into a recipe, so a script that was base64-encoded, then compressed, then encoded again comes apart one step at a time. The Magic operation tries common decodings and suggests the ones that produce readable output. All processing happens in the browser, and the project's own documentation states that no input is sent to its web server. For evidence, download the standalone copy (the link at the top left of the page) and run it on the analysis workstation with no network access. Record the recipe with the result, so another examiner can repeat the decoding.

A typical use: a Security event 4688 or a PowerShell event 4104 shows `powershell -enc <long string>`. The string is base64 of UTF-16LE text, so the recipe is From Base64, then Decode text (UTF-16LE). The output often holds a second encoded layer or a download address, which goes into the timeline as an indicator.

**YARA** (VirusTotal, BSD-3-Clause) matches files, or the memory of a process, against rules made of text strings, hex byte patterns, and a condition that combines them. A rule written for one malware family finds every copy of it on a disk or an evidence image, including renamed copies whose hash differs.

```yara
rule Example_Dropper_Strings
{
    meta:
        description = "Strings from the dropper found on host A, case 2026-014"
    strings:
        $url = "http://update-check.example/payload" ascii wide
        $mz  = { 4D 5A }
    condition:
        $mz at 0 and $url
}
```

```bash
yara -r -s rules.yar /mnt/evidence     # -r: search subfolders; -s: print the matching strings
```

Rules from others are a starting point: the InQuest awesome-yara list collects public rule sets and tools. Test every rule against a folder of clean files from the same systems before a sweep, because a rule that matches a common string flags every host. Run YARA against a mounted copy of the evidence, never the original, and record the rule file's hash with the results.

## Forensic Tool Reference

The tools this playbook names, by the phase of the examination where each one is used. Free and open-source tools cover every phase; commercial suites add speed and support, and a lab that buys one still validates it ([Tool Validation](#tool-validation)).

| Phase | Tool | Type and license | What it does | Where this playbook uses it |
|---|---|---|---|---|
| Disk acquisition | Tableau Forensic Universal Bridge (OpenText) | Hardware write blocker, commercial | Mounts in a drive bay of the forensic workstation and connects the source disk read-only. Takes SATA, USB 3.0, SAS, FireWire 800, and IDE disks, and PCIe SSDs through a Tableau adapter. An LED shows Write Block or Read/Write mode | [Appendix M](../appendices/m-evidence-handling.md) step 17 |
| Disk acquisition | FTK Imager (Exterro) | Software, free | Makes a forensic image of a disk, volume, or removable media, previews files before acquisition, and writes a hash report. Also captures memory on a live Windows host | Appendix M steps 17 to 25, with the write blocker |
| Memory acquisition | WinPmem (Velocidex) | Software, Apache 2.0 | Copies physical memory on Windows to a file. Linpmem is the Linux version | [Windows Intrusion](../incident-response/playbooks/endpoint-host/windows-intrusion.md) step 3 |
| Triage collection | Velociraptor offline collector (Velocidex) | Software, AGPL 3.0 | One executable, built before the incident, that collects the artifacts you choose into a ZIP file | Windows Intrusion step 4 |
| Triage collection | KAPE (Kroll) | Software, free only on systems your own organization owns or controls | Collects and parses artifacts from a live system or mounted image | Windows Intrusion step 4 (MSPs need the commercial license) |
| Memory analysis | Volatility 3 (Volatility Foundation) | Software, Volatility Software License 1.0 | Reads processes, network connections, and loaded modules from a memory image | [Examining a Memory Image](#examining-a-memory-image) |
| Disk analysis | Autopsy 4, with The Sleuth Kit | Software, Apache 2.0 (Autopsy); The Sleuth Kit's command-line tools under their own open-source licenses | Graphical case tool over The Sleuth Kit: timeline analysis, keyword search, and extraction of browser history, downloads, and other web artifacts from a disk image | General disk examination; the free choice for a one-off internal case |
| Artifact parsing | Eric Zimmerman's tools (`PECmd`, `AmcacheParser`, `AppCompatCacheParser`, `SrumECmd`, `MFTECmd`, Timeline Explorer) | Software, free | Parse single Windows artifacts (Prefetch, Amcache, ShimCache, SRUM, `$MFT`) into CSV files | [Artifacts That Show a Program Ran](#artifacts-that-show-a-program-ran); the timestomping row of the anti-forensics table |
| Timeline | Plaso and Timesketch | Software, Apache 2.0 | Plaso extracts timestamps from an image into one super timeline; Timesketch is a web interface to search and tag it | [Building a Timeline](#building-a-timeline) |
| Sample triage | DensityScout and ProcDOT (CERT.at) | Software, free | Flag packed executables by density score; graph a Process Monitor capture | [Free Triage Tools for Windows Samples](#free-triage-tools-for-windows-samples) |
| Decoding | CyberChef (GCHQ) | Software, Apache 2.0 | Decodes and transforms data in the browser, with no upload | [Decoding and Rule-Based Scanning](#decoding-and-rule-based-scanning) |

## Tool Validation

SWGDE 17-F-002 directs labs to validate tools according to organizational policy, using SWGDE or NIST testing guidance, and to know and mitigate the known issues in their tools. A validated tool is still a tool version: revalidate after updates, and record the version used in every report.

### Validating a Forensic Boot Environment

A forensic live system (for example the "forensic mode" of Kali Linux) must not mount the internal disks of the subject computer, use them for swap space, or write to them. Boot options and settings inside the image give this behavior. A new release, a different boot path (a network boot as an alternative to a USB drive), or a changed boot option can stop it. Thus, validate each release on each boot path before you use it on evidence.

1.  Prepare a test computer or virtual machine with two test disks.

2.  Put a file system with a known file on the first test disk.

3.  Format the second test disk as swap.

4.  Calculate a SHA-256 hash of each complete test disk.

5.  Start the forensic boot environment on the test computer with the boot path that you will use on evidence.

6.  Wait until the desktop or the login prompt shows. Then wait 5 more minutes.

    The system can mount a disk or start to use swap space after the desktop shows.

7.  Make sure that no partition on a test disk has a mount point (`lsblk -o NAME,FSTYPE,MOUNTPOINTS`).

    A disk icon on the desktop does not show a mount. Desktops also show disks that are not mounted.

8.  Make sure that no swap is active (`swapon --show`).

9.  Record the kernel command line (`cat /proc/cmdline`).

10. Stop the test computer.

11. Calculate the SHA-256 hash of each test disk again, and compare it with the first hash.

12. If a hash changed, do not use that boot environment on evidence.

13. Record the release, the boot path, the boot options, and the hashes in the tool validation record.

A virtual machine tests the image and the boot options. It does not test hardware that the virtual machine does not have, for example a RAID controller.

## Quality and Accreditation

- **ISO/IEC 17025:2017** is the general competence standard for testing laboratories, and the one forensic labs are accredited against.
- **England and Wales** made quality standards statutory. The Forensic Science Regulator's Code of Practice, made under the Forensic Science Regulator Act 2021, came into force at 00:01 on October 2, 2023. The United Kingdom Accreditation Service assesses compliance against ISO/IEC 17025:2017.
- **United States.** Digital forensic practice rests on consensus documents: SWGDE best practices, some of which are listed on the NIST Organization of Scientific Area Committees (OSAC) Registry, and accreditation that labs seek.


## Competencies

SWGDE 12-F-006, *Core Competencies for Digital Forensics*, lists the competency areas an examiner needs, including acquisition and examination and analysis. It is a usable checklist for planning training toward an examiner role.
