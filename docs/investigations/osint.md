# Open-Source Investigation

The reference standard for online open-source investigation is the *Berkeley Protocol on Digital Open Source Investigations*, published by the UN Office of the High Commissioner for Human Rights and the Human Rights Center at UC Berkeley School of Law (2022; advance version 2020). It sets standards for gathering, analyzing, and preserving digital information in a professional, legal, and ethical manner. It was written for international criminal and human rights investigations, and its method transfers to cybercrime and fraud cases.

## Principles

The protocol groups its principles in three sets.

| Professional | Methodological | Ethical |
|---|---|---|
| Accountability | Accuracy | Dignity |
| Competency | Data minimization | Humility |
| Objectivity | Preservation | Inclusivity |
| Legality | Security by design | Independence |
| Security awareness | | Transparency |

Data minimization means collecting what answers the investigation's question. A full scrape of a profile or forum collects other people's information that the case does not need, and all of it then has to be preserved, secured, and disclosed.

## Investigation Process

The protocol's investigation chapter runs in this order:

1. Online inquiries
2. Preliminary assessment
3. Collection
4. Preservation
5. Verification
6. Investigative analysis

Reporting on findings has its own chapter after these.

When verification is done, grade each source and each finding before writing them up. [Appendix E](../appendices/e-threat-intelligence-sources.md#grading-sources-and-confidence) gives the two scales the playbook uses: the Admiralty code for sources and information, and the ICD 203 terms for how likely a conclusion is.

## Templates

The protocol's annexes are ready to adapt:

- I. Online investigation plan
- II. Digital threat and risk assessment
- III. Digital landscape assessment
- IV. Online data collection form
- V. Considerations for validating new tools

The protocol states that threat and risk assessments should be done before online investigative work starts. That covers the investigator's own exposure: accounts, devices, and network identity that a subject could detect or trace.

**Tor and network identity.** Tor hides the investigator's IP address from the site under research by relaying traffic through a circuit of relays, each of which knows only the relay before it and the relay after it. The original design paper (Dingledine, Mathewson, and Syverson, *Tor: The Second-Generation Onion Router*, USENIX Security 2004) states two limits that still apply. Tor does not claim to stop an observer who can watch traffic entering and leaving the network and match its timing. It also does not clean up what the browser sends, so cookies, sign-ins, and browser fingerprints still identify the user to the site. Use Tor Browser, never sign in to a personal or agency account in the same session, and record in the investigation plan which identity each account and session uses. The list of Tor exit relays is public, so the operator of a small site can see that a visit came through Tor.

## Capture and Preservation

The protocol requires digital material to be preserved actively in the short and long term. For a capture to work as evidence, record the URL, the date and time with time zone, the tool and version, and a SHA-256 hash of the saved file, and enter it in a custody record. [Appendix M.5](../appendices/m-evidence-handling.md#m5-hashing) and [M.6](../appendices/m-evidence-handling.md#m6-chain-of-custody-record) give the hashing rule and the record format; Annex IV's collection form holds the same fields.

## Data From Unauthorized Access

Investigations meet data that someone else gathered by breaking in: breach dumps, stolen databases posted on forums, and scan results from botnets. In 2012 an anonymous person logged in to hundreds of thousands of internet-connected devices that had default passwords or none, installed a scanner on them, scanned the IPv4 address space between March and December 2012, and published the results as the "Internet Census 2012."

Dittrich, Carpenter, and Karir (*The Internet Census 2012 Dataset: An Ethical Examination*, IEEE Technology and Society Magazine, June 2015) examined that collection and any later use of the data against the Menlo Report. The Menlo Report is the 2012 ethics guidance for information and communication technology research published by the US Department of Homeland Security, built on four principles: respect for persons, beneficence, justice, and respect for law and public interest. One question the authors ask applies to every breach dump: does use of data that could not ethically be collected let researchers get around the ethics rules that would have stopped them from collecting it?

Before data of this kind goes into a case:

- Ask the prosecutor or counsel. Whether the case can use data the investigator did not lawfully collect, and how it must be disclosed, is a legal decision ([Legal Process](legal-process.md)).
- Record where the copy came from, when it was obtained, and its SHA-256 hash, as for any capture ([Appendix M.5](../appendices/m-evidence-handling.md#m5-hashing)).
- Use only the records that answer the case question. A breach dump holds records of many people who are not part of the case, and data minimization applies to them.
