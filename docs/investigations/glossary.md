# Forensics Glossary

Terms used in digital investigation and forensic examination, with the source of each definition. Collection and handling terms point to [Appendix M](../appendices/m-evidence-handling.md), where the procedure using them is written out. Audit and compliance terms are in the [Audit & Compliance Glossary](../assessment-audit/glossary.md), and general security terms are in [Appendix Q](../appendices/q-glossary.md).

## Process

| Term | Definition | Source |
|---|---|---|
| **Digital forensics** | Applying science to identify, collect, examine, and analyze data while preserving its integrity and keeping a strict chain of custody | NIST SP 800-86 |
| **Collection** | Identifying, labeling, recording, and acquiring data from possible sources, with procedures that protect its integrity | NIST SP 800-86 |
| **Examination** | Processing collected data with automated and manual methods to extract the data of interest without altering it | NIST SP 800-86 |
| **Analysis** | Using legally justifiable methods to derive useful information from the examination results that answers the questions that started the work | NIST SP 800-86 |
| **Reporting** | Presenting the results of the analysis, including the actions taken and any recommended improvements | NIST SP 800-86 |
| **Chain of custody** | A process that tracks the movement of evidence through its collection, safeguarding, and analysis lifecycle by documenting each person who handled the evidence, the date and time it was collected or transferred, and the purpose for any transfers. SWGDE adds that the record is written at the time of each action | NIST SP 800-72; NIST SP 800-101 Rev. 1; SWGDE 18-F-002; [M.6](../appendices/m-evidence-handling.md#m6-chain-of-custody-record) |
| **Order of volatility** | Collecting the data that disappears soonest (registers, memory, network state) before data that lasts longer (disk, logs, backups) | RFC 3227; [M.3](../appendices/m-evidence-handling.md#m3-order-of-volatility) |

## Acquisition and Integrity

| Term | Definition | Source |
|---|---|---|
| **Bit-stream image (disk image)** | A bit-for-bit copy of the original media, including free space and slack space. Also known as disk imaging | NIST SP 800-86 |
| **Logical backup** | A copy of the directories and files of a logical volume. It does not capture deleted files or residual data | NIST SP 800-86 |
| **Disk-to-file copy** | Copying the contents of media to a single logical data file | NIST SP 800-86 |
| **Volatile data** | Data on a live system that is lost after a computer is powered down | NIST SP 800-86; [M.3](../appendices/m-evidence-handling.md#m3-order-of-volatility) |
| **Non-volatile data** | Data that persists even after a computer is powered down | NIST SP 800-86 |
| **Live acquisition** | A physical or logical acquisition from a running system. It may be the only chance to get data from an encrypted system | SWGDE 17-F-002 |
| **Write blocker** | A device that allows investigators to examine media while preventing data writes from occurring on the subject media. SP 800-86 defines it as a tool that prevents all storage media connected to a computer from being written to or modified, and allows hardware or software implementations | NIST SP 800-101 Rev. 1; NIST SP 800-72; NIST SP 800-86 |
| **Message digest (hash)** | A value that uniquely identifies data. Changing one bit of the data produces a completely different digest | NIST SP 800-86 |
| **Verification** | Comparing the hash of the acquired data with the hash of the source to show the copy matches what the tool read | SWGDE 17-F-002; [M.5](../appendices/m-evidence-handling.md#m5-hashing) |
| **Working copy** | A verified copy of an image made for examination, so the original and archive copies are never opened | SWGDE 17-F-002 |
| **Forensically clean** | Media completely wiped of all data, including nonessential and residual data, scanned for malicious code, and verified before use. Evidence copies go only onto forensically clean media, so nothing on it predates the case | NIST SP 800-86 (CSRC Glossary) |
| **Wiping** | Overwriting media or portions of media with random or constant values to hinder the collection of data | NIST SP 800-86 |

## File System Artifacts

| Term | Definition | Source |
|---|---|---|
| **Logical volume** | A partition or a collection of partitions acting as a single entity that has been formatted with a filesystem | NIST SP 800-86 |
| **Filesystem** | A method for naming, storing, organizing, and accessing files on logical volumes | NIST SP 800-86 |
| **File header** | Data within a file that contains identifying information about the file and possibly metadata with information about the file contents | NIST SP 800-86 |
| **Metadata** | Data about data. For file systems, data that provides information about a file's contents, such as its timestamps | NIST SP 800-86 |
| **MAC times** | A file's modification, access, and creation times. Creation time can change when a file is copied to another system, so it does not always show when the content was made | NIST SP 800-86 |
| **Slack space (file slack)** | The unused space in a file allocation block or memory page that may hold residual data. On disk, it is the gap between the end of a file and the end of the last cluster allocated to it | NIST SP 800-86 |
| **Free space** | An area on media or within memory that is not allocated. On disk this includes space outside any partition and unallocated clusters or blocks, which can hold remnants of deleted data | NIST SP 800-86 |
| **File carving** | Reconstructing deleted files from unallocated storage, or extracting embedded files from a container file, based on file content. File system metadata may be a secondary consideration or ignored entirely. NIST IR 8354 notes that deleted-file recovery can return extraneous material | NIST CFTT, *Forensic File Carving Tool Specification* (draft v1.0, 2014); NIST IR 8354 |

## Evidence and Courts

| Term | Definition | Source |
|---|---|---|
| **Inculpatory evidence** | Evidence that tends to increase the likelihood of fault or guilt | NIST SP 800-101 Rev. 1; NIST SP 800-72 |
| **Exculpatory evidence** | Evidence that may be favorable to the accused, impeach the prosecution's evidence, or mitigate the offense. Under *Brady v. Maryland* (1963), prosecutors must disclose material exculpatory evidence to the defense. An examiner reports it as fully as inculpatory findings | NIST OSAC Lexicon (ANSI/ASB Standard 154, 2024); *Brady v. Maryland*, 373 U.S. 83 (1963) |
| **Anti-forensics** | A technique for concealing or destroying data so that others cannot access it. Conlan, Baggili, and Breitinger define it more broadly as tools and techniques used to invalidate the digital forensic process, grouped as data hiding (encryption, steganography), artifact wiping, trail obfuscation, and attacks against forensic tools and processes | NIST SP 800-86; Conlan, Baggili & Breitinger, DFRWS USA 2016 |
| **Steganography** | Embedding data within other data to conceal it. CNSSI 4009 defines it more broadly as communicating in a way that hides the existence of the communication | NIST SP 800-86; CNSSI 4009-2022 |
| **Self-authentication** | Admission of a record or copy on a qualified person's certification without a live witness, under FRE 902(13) and 902(14) | [N.4](../appendices/n-us-legal-considerations.md#n4-authentication-and-admissibility) |
