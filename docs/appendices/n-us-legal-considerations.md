# Appendix N: US Legal Considerations for Responders

This appendix covers the federal law that changes what an organization's responders may do during an incident and whether their evidence holds up afterward. It is written for a private organization's SOC in the United States. Legal makes every call described here; the purpose of this appendix is to let the SOC recognize when to stop and ask.

State law adds to everything below and differs by state. Most states have their own interception, stored communications, and computer access laws that track the federal ones, some with heavier penalties or a civil action per interception. Ask Legal which state laws apply before monitoring begins.

## N.1 The Fourth Amendment and Private Responders

The Fourth Amendment limits searches by the government. A private organization examining its own systems is not the government, so a warrant is not required for its SOC to review its own logs, endpoints, and mail servers. Two situations change that.

**When the SOC becomes a government agent.** A private party that searches at law enforcement's direction can be treated as an agent of the government, and then the Fourth Amendment applies to its search. In *United States v. Ackerman* (10th Cir. 2016), the court treated NCMEC as a government entity, and in the alternative as the government's agent, when it opened an email that AOL had flagged. Evidence from an agent's warrantless search can be suppressed.

- Do not run searches that an agent asks for unless Legal approves the request first.
- Keep doing what the organization would do anyway (containment, recovery, its own investigation), and record that those actions were the organization's own decisions.

**The private search doctrine.** When a private party has already searched something and then hands it to police, the police may repeat that search without a warrant. They may not go beyond it.

- In *Ackerman*, AOL's automated filter matched one attachment, but no one at AOL opened the email. The court held that NCMEC "exceeded rather than repeated AOL's private search" when it opened the email and its other attachments.
- In *United States v. Wilson* (9th Cir. 2021), Google's automated hash matching flagged four attachments, and an officer viewed them without a warrant. The court held that the officer exceeded the private search because no person at Google had viewed those files.

The practical rule for a SOC: before a handoff, record exactly which files and messages a person on the team actually opened. That list defines what police can view without a warrant. Files that only an automated tool flagged may need a warrant before anyone opens them. Circuits differ on this point, so Legal confirms it with the prosecutor.

## N.2 Stored Communications and Interception (ECPA)

The Electronic Communications Privacy Act has two parts that matter during an incident. The National Institute of Justice's first-responder guide warns that improperly accessing data on electronic devices may violate ECPA and the Privacy Protection Act of 1980.

**Stored communications (18 U.S.C. § 2701).** Section 2701(a) makes it an offense to intentionally access, without authorization or by exceeding authorization, a facility through which an electronic communication service is provided, and thereby obtain, alter, or prevent access to stored communications. Section 2701(c)(1) exempts conduct authorized "by the person or entity providing a wire or electronic communications service."

- When the organization runs the email system (on-premises or a tenant it administers), the organization is the provider. Searching mailboxes in that system for an investigation falls under the § 2701(c)(1) exception.
- An employee's personal webmail is a service that someone else provides. The exception does not reach it. Saved credentials on a work laptop do not authorize the SOC to log in to a personal account. Do not do it.

**Interception (18 U.S.C. § 2511).** Capturing communications in transit (packet capture, a mail gateway copy, a proxy that records content) is an interception. Two exceptions cover most SOC monitoring:

- **Provider exception, § 2511(2)(a)(i).** A provider's employee may intercept communications "in the normal course of his employment" while engaged in an activity that is "a necessary incident to the rendition of his service or to the protection of the rights or property of the provider." The Department of Justice's Criminal Resource Manual (1053) reads this narrowly: interception, divulgence, or use for other purposes is not permitted.
- **Consent exception, § 2511(2)(d).** Interception is lawful where one of the parties to the communication has given prior consent. The monitoring notice in the Acceptable Use Policy ([13.1](../program/13-policies-and-organizational-integration.md#131-acceptable-use-policy)) and the login banner are how employees give that consent. A visitor on guest Wi-Fi with no captive-portal notice has not.

Full-content packet capture aimed at one named employee, set up at an agent's request, is the case that needs Legal before it starts.

## N.3 The Computer Fraud and Abuse Act

The CFAA (18 U.S.C. § 1030) makes it a crime to access a computer without authorization or to exceed authorized access. Two points matter during an incident.

- **No hacking back.** Logging in to attacker infrastructure, deleting stolen data from an attacker's server, or disrupting a command-and-control host is access without authorization, whatever the motive. The [Law Enforcement Contact](communications/law-enforcement-contact.md) template already forbids it.
- **Insiders and *Van Buren*.** In *Van Buren v. United States* (June 3, 2021, 6-3), the Supreme Court held that a person exceeds authorized access when they access a computer with authorization and then obtain information from areas of it (files, folders, databases) that are off limits to them. Misusing data the person was allowed to open is outside that definition. For the [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) play this means a CFAA referral fits an employee who entered a share or database outside their permissions. An employee who exported records they were entitled to read is usually a trade secret, contract, or employment matter, which Legal handles through other law.

## N.4 Authentication and Admissibility

**Authentication (FRE 901).** Rule 901(a) requires the party offering an item to produce evidence sufficient to support a finding that the item is what the party claims it is. Rule 901(b)(9) allows this for the output of a process or system by showing that the process produces an accurate result. Normally a witness testifies to it.

**Self-authentication (FRE 902(13) and 902(14)).** Since December 1, 2017, two rules let a certification replace the witness:

- 902(13): a record generated by an electronic process or system that produces an accurate result, as shown by a certification of a qualified person (logs, system reports).
- 902(14): data copied from an electronic device, storage medium, or file, authenticated by a process of digital identification (hash values), as shown by a certification of a qualified person.

Both require written notice to the opposing party before trial under Rule 902(11). Both establish authenticity only: the opposing party can still object for hearsay, relevance, or the right to confrontation. The custody record in [Appendix M.6](m-evidence-handling.md#m6-chain-of-custody-record) holds the facts a 902(14) certification needs.

**Expert testimony (FRE 702).** An examiner who gives opinions (what an artifact means, who ran a program) testifies as an expert. As amended December 1, 2023, Rule 702 requires the party offering the expert to show the court that it is more likely than not that the testimony rests on sufficient facts, comes from reliable methods, and applies those methods reliably to the case. The judge decides those questions before the jury hears the testimony. Notes that record tool versions, hash values, and the reason for each step are what the examiner draws on when the method is challenged.

NIST IR 8354 (2022) concludes that digital investigation techniques rest on established computer science methods and are reliable when used appropriately. It also names three limits, which belong in every report as standing caveats:

- Not all evidence at a scene may be found.
- Recovering deleted files can return extraneous material.
- The meaning of an artifact can change as the software that creates it is revised.

## N.5 Preservation and Legal Holds

**Civil litigation (FRCP 37(e)).** When electronically stored information that should have been preserved in anticipation of litigation is lost because a party failed to take reasonable steps, a court may order measures to cure the prejudice. If the party acted with intent to deprive the other side of the information, the court may presume the lost information was unfavorable, instruct the jury to presume it, or enter a default judgment or dismissal.

The duty starts when litigation is reasonably anticipated, which can be the day of the incident. A breach involving customer data is one example.

- Legal decides when a legal hold starts and what it covers.
- When it starts, suspend log rotation, mailbox auto-deletion, and backup expiry for the systems and accounts it names.
- Do not reimage a system under hold until its image is in evidence storage ([Appendix M.7](m-evidence-handling.md#m7-evidence-storage)).

**Provider preservation (18 U.S.C. § 2703(f)).** A provider of electronic communication or remote computing service must preserve records on request of a governmental entity for 90 days, extendable once by another 90 days on a renewed request. A private organization cannot make this request. When the attacker used an outside provider (a webmail account in a BEC, a cloud host for a phishing site), ask the agent in the first call to send a § 2703(f) letter to that provider.

## N.6 Workplace Searches and Seizures

Three cases and one statute decide how far an employer's own search can go, and what a careless seizure costs.

**Public employers: *O'Connor v. Ortega* (1987).** The Fourth Amendment binds government employers. A public employer's search of an employee's office, desk, or files for a noninvestigatory work purpose, or to investigate work-related misconduct, needs no warrant or probable cause. The plurality judged each search on whether it was reasonable. *City of Ontario v. Quon* (2010) applied the same reasoning to a city's review of a police officer's on-duty text message transcripts and upheld it, because the review was justified at its inception by a work-related purpose and was not excessively intrusive. A private organization's SOC is outside the Fourth Amendment ([N.1](#n1-the-fourth-amendment-and-private-responders)), but Legal and a court will ask the same two questions about any internal search: why it started and how far it went.

**The policy sets the privacy expectation: *United States v. Simons* (4th Cir. 2000).** Simons worked for a CIA division whose Internet policy stated that it "will periodically audit, inspect, and/or monitor the user's Internet access as deemed appropriate." A network manager testing a new firewall searched its logs for the keyword "sex," and the contractor that ran the network then searched Simons's computer remotely and copied his hard drive. The court held that the policy left him no reasonable expectation of privacy in his Internet use or the files he downloaded. His office was different. No policy covered it, so he kept an expectation of privacy there, and the warrantless entry to remove his hard drive was upheld only under the *O'Connor* exception.

- A place the policy does not name keeps whatever privacy expectation it had. The monitoring clause in [13.1](../program/13-policies-and-organizational-integration.md#131-acceptable-use-policy) names offices, desks, and storage media for that reason.
- The Simons search started from retained firewall logs. Logs that the retention schedule has already deleted cannot start an investigation.

**Careless seizure: *Steve Jackson Games, Inc. v. United States Secret Service* (W.D. Tex. 1993).** On March 1, 1990, Secret Service agents executing a warrant at a game publisher seized computers, more than 300 disks, a draft book manuscript, business records, and the stored public and private email on the company's bulletin board system. The court held that the seizure violated the Privacy Protection Act of 1980 (42 U.S.C. § 2000aa), which protects material held for publication, and the Stored Communications Act, because the agents seized stored email that the statute required them to obtain through its disclosure process. Reading the stored email was not an interception, so the Wiretap Act claim failed. The company recovered $51,040 under the Privacy Protection Act and each of the five plaintiffs $1,000 under the Stored Communications Act.

- When law enforcement plans to seize servers that hold customer email or material held for publication, Legal raises both statutes before the seizure and asks whether targeted copies would satisfy the warrant.

**Inviting law enforcement in: the computer trespasser exception.** Section 217 of the USA PATRIOT Act added 18 U.S.C. § 2511(2)(i). Law enforcement may intercept a computer trespasser's communications on the victim's system when the owner or operator authorizes it, the interception is part of a lawful investigation, there is reason to believe the communications are relevant, and only the trespasser's communications are captured. Section 2510(21) defines a trespasser as a person who accesses a protected computer without authorization, and excludes anyone the owner knows to have a contractual relationship for access to the computer, such as a customer with an account.

- The owner or operator gives the authorization, so Legal approves it in writing.
- Once law enforcement directs the monitoring, the SOC is acting as its agent, and [N.1](#n1-the-fourth-amendment-and-private-responders) applies.

## N.7 Privilege for Incident Response Work

Two protections can keep parts of an investigation out of a later lawsuit. Attorney-client privilege covers confidential communications with a lawyer for the purpose of legal advice. Work product protection (FRCP 26(b)(3)) covers documents prepared in anticipation of litigation by or for a party or its representative. Neither protects the facts. Logs, images, and the systems themselves stay discoverable; what may be protected is analysis prepared for counsel.

**The case responders cite.** In *In re Capital One Customer Data Security Breach Litigation* (E.D. Va., No. 1:19-md-2915), a magistrate judge ordered Capital One in June 2020 to produce its forensic firm's report on the 2019 breach, and the district judge upheld the order. The company had argued that the firm worked at outside counsel's direction and delivered the report to counsel first. The court found that the report would have been prepared in substantially similar form without the litigation, for these reasons:

- The firm had a statement of work signed in January 2019, before the breach, for incident response services. The letter agreement signed through counsel after the breach covered the same scope.
- The company sent the report to four regulators and to its outside accountant.

**What responders do.** Legal decides each point below; the SOC's job is to raise them early.

- Escalate a suspected breach to Legal at triage, before outside forensics starts work. Counsel decides the investigation's purpose and who receives its results.
- Engage outside forensics for a suspected breach through counsel, under an agreement written for that investigation. A standing business retainer for incident response does not become privileged because counsel signs a letter later.
- Keep two outputs apart: the analysis prepared for counsel, and the operational record (containment steps, remediation, the [post-incident report](communications/post-incident-report.md)) that auditors, insurers, and regulators may need.
- Send privileged material only to the distribution list Legal approves. Each additional recipient, including a regulator, an auditor, or an insurer, can weaken the claim.
- Mark a document privileged only at Legal's direction. The label alone protects nothing.
- Preservation duties ([N.5](#n5-preservation-and-legal-holds)) apply whether or not the work is privileged.
