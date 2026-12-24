# Investigations: Overview

This section is reference material on how digital investigations and forensic examinations work: the legal process for getting evidence, examination method and quality, reporting and testimony, open-source investigation, child exploitation cases, and investigator wellness. It is written from the investigator's and examiner's side, including law enforcement.

Nothing in this section changes the incident response process. The plays in [Section 10](../incident-response/10-incident-response-playbooks.md), the policies in [Section 13](../program/13-policies-and-organizational-integration.md), and Appendices [M](../appendices/m-evidence-handling.md) and [N](../appendices/n-us-legal-considerations.md) say what an organization's responders do. Where this section and an operational page cover the same ground, the operational page governs.

## Why the Two Are Separate

The legal position of a private responder and a government investigator is different. The Fourth Amendment does not constrain a company's SOC searching its own systems; it does constrain police, who need warrants and court orders that a company cannot get. Mixing the two in one procedure produces advice that is wrong for one audience or the other.

## Pages

| Page | Covers |
|---|---|
| [Legal Process (US)](legal-process.md) | Warrants for digital devices, Stored Communications Act process tiers, preservation and nondisclosure orders, remote access warrants (Rule 41(b)(6)), compelled unlocking and the Fifth Amendment, the DOJ search and seizure manual |
| [Forensic Methodology & Quality](forensic-methodology.md) | Process models, scientific basis and limits, anti-forensic techniques and their traces, how the last Windows shutdown ended, examining a memory image, building a timeline, Windows artifacts that show a program ran, a forensic tool reference by phase, decoding with CyberChef and scanning with YARA, free Windows triage tools (DensityScout, ProcDOT), tool validation, accreditation |
| [Reporting & Testimony](reporting-and-testimony.md) | Examination report contents, expert testimony under FRE 702, self-authentication |
| [Open-Source Investigation](osint.md) | The Berkeley Protocol's principles, process, and templates; grading sources and findings with Appendix E; Tor's limits for the investigator's network identity; data from unauthorized access (breach dumps, the Internet Census 2012) |
| [Child Exploitation Investigations](child-exploitation.md) | Reporting pipeline, case law, task forces, victim identification (law and process only) |
| [Cryptocurrency Tracing](cryptocurrency-tracing.md) | Following funds on public ledgers, DOJ's enforcement framework and 2025 priorities, published tracing studies, what to preserve |
| [Ransomware Investigations](ransomware-investigations.md) | IC3 figures, the Hive and LockBit takedowns, research on payment decisions, what investigators need from victims, reporting |
| [Mobile Device Acquisition](mobile-acquisition.md) | BFU and AFU states, iOS and Android encryption, SWGDE handling rules, acquisition types |
| [International Cooperation](international-cooperation.md) | MLATs, the Budapest Convention and Second Protocol, CLOUD Act agreements, the UN convention, Europol EC3 |
| [Investigator Wellness](investigator-wellness.md) | Secondary traumatic stress, exposure controls, and peer-reviewed findings on what protects staff |
| [Forensics Glossary](glossary.md) | Process, acquisition, file system, and evidence terms, each with its source |

## Source Standard

Statements in this section come from government agencies, courts, statutes, standards bodies, and university programs, and from peer-reviewed studies, which are named with their journal or conference and year. Community wikis and personal playbooks are used for layout ideas only, never as the source of a fact. Figures that change every year carry the date of the source.

