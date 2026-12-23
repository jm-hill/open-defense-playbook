# Regulator Notification

**Audience:** Regulators  
**Approver:** General counsel or outside privacy counsel; executive sign-off for filings that will be public  
**Channel:** The regulator's own submission method. Most require a specific web form or portal. Keep a copy of the exact submission and the confirmation receipt in the case record.

A regulator notice is a legal filing. Whether one is required, to whom, and by when depends on the data involved, the organization's sector, and where the affected people live. The SOC's job is to give Legal accurate facts fast enough to meet the deadline. Legal decides whether to file and owns the wording.

## Template

- **Applicable regulation and notification deadline:** The law or rule that requires notice, the triggering event (usually the date the organization determined a breach occurred), and the calculated due date.
- **Reporting entity and contact:** Legal name of the organization, address, and the name, title, phone, and email of the person the regulator should contact. Use Legal, not the SOC.
- **Nature of the incident and data involved:** How the incident happened in plain terms, when it started, when it was discovered, and the categories of personal data involved (names, Social Security numbers, account numbers, health information, and so on).
- **Number of affected individuals (estimated):** Total, and the count for the regulator's jurisdiction. State whether the number is final or an estimate and how it was derived.
- **Containment and remediation measures:** What was done to stop the incident and prevent recurrence, and whether and when affected individuals were or will be notified.

## Notes

**Timing.** The clock in most breach laws starts at discovery or determination, not at the end of the investigation. Common deadlines that a U.S. organization may face (confirm with counsel for each incident):

| Requirement | Who it applies to | Deadline |
|---|---|---|
| State breach law, example state Texas: Business & Commerce Code § 521.053 | Breach of sensitive personal information of Texas residents | Individuals: no later than 60 days after determining the breach occurred. Texas Attorney General: no later than 30 days after that determination if 250 or more Texans are affected, through the AG's online form |
| SEC Form 8-K, Item 1.05 | Public companies, for a cybersecurity incident determined to be material | Four business days after the materiality determination |
| HIPAA Breach Notification Rule | Covered entities and business associates, for unsecured protected health information | Individuals: without unreasonable delay and no later than 60 days after discovery. HHS: within the same 60 days if 500 or more people are affected, otherwise annually |
| GDPR Article 33 | Organizations processing personal data of people in the EU | Supervisory authority: within 72 hours of becoming aware, where feasible |
| NIS2 Article 23 | Entities in NIS2 sectors under an EU member state's jurisdiction | National CSIRT or authority: early warning within 24 hours, notification within 72 hours, final report within one month ([Appendix R](../r-eu-incident-reporting.md)) |
| Cyber Resilience Act Article 14 | Manufacturers of software or connected devices sold in the EU | ENISA Single Reporting Platform: early warning within 24 hours, notification within 72 hours, final report within 14 days of a fix (vulnerability) or one month (severe incident) |
| CIRCIA (pending final rule) | Covered critical infrastructure entities | Statute sets 72 hours for covered incidents and 24 hours for ransom payments to CISA, once CISA's final rule takes effect |

Other states have their own laws and deadlines. A breach affecting residents of several states means several filings. [Appendix O.5](../o-privacy-law-reference.md#o5-which-laws-does-this-incident-touch) lists the questions that identify which laws apply.

**Approvals.** The IR lead supplies facts from the case record. Legal drafts and files. An executive signs off when the filing will be public, as SEC filings and many state AG postings are.

**Rules.**

- File what is known by the deadline and supplement later. Most regulators accept updated filings. A late filing is a violation; an incomplete one usually is not.
- Never estimate the affected count low to look better. Raising a number later damages credibility; lowering one does not.
- The numbers and dates must match the customer disclosure and the executive summary.

**Filled-in example (fictional, Texas Attorney General form fields).**

> **Entity:** Example Co., 100 Main St., Anytown, USA. Contact: Jane Doe, General Counsel, (555) 010-0000, legal@example.com
>
> **Determination date:** March 3. **Due date:** April 2.
>
> **Nature of the breach:** An attacker exploited an unpatched vulnerability in the customer support portal between February 20 and March 2 and downloaded a database export. Discovered March 2 from an outbound data alert; breach determined March 3.
>
> **Information involved:** Names, mailing addresses, and driver's license numbers.
>
> **Texans affected:** 1,412 (final, from the exported database row count).
>
> **Measures taken:** Portal taken offline March 2, patched and rebuilt March 4, all portal credentials reset. Individuals notified by mail on March 20 with an offer of 12 months of credit monitoring.
