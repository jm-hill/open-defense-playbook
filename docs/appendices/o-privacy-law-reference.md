# Appendix O: Privacy Law Reference

The laws below decide what an organization may collect, how it must protect it, and who has to be told when it leaks. The SOC does not interpret them; Legal does. The SOC needs to recognize which ones a given system or incident touches, so Legal hears about it while the deadlines can still be met.

Breach notice deadlines for the most common cases are in the [Regulator Notification](communications/regulator-notification.md) template. The legal rules for evidence and monitoring are in [Appendix N](n-us-legal-considerations.md). This appendix covers the privacy laws themselves.

## O.1 Fair Information Practice Principles

Most privacy laws, US and foreign, are built on the same eight principles. The OECD adopted them in its *Guidelines on the Protection of Privacy and Transborder Flows of Personal Data* on September 23, 1980, and revised the Guidelines on July 11, 2013.

| Principle | What it requires | What it means for a security team |
|---|---|---|
| Collection Limitation | Collect personal data lawfully and fairly, with the person's knowledge or consent where appropriate | Data the organization never collected cannot be breached. Challenge logging and telemetry that captures more personal data than detection needs |
| Data Quality | Keep data relevant to its purpose, accurate, complete, and current | Stale records extend the blast radius of a breach. Retention schedules are a security control |
| Purpose Specification | State the purpose no later than collection; later use stays within it | A dataset collected for one purpose and copied to an analytics or AI tool needs Legal review first ([Appendix H.6](h-generative-ai-in-cybersecurity.md#h6-governance-and-policy-considerations)) |
| Use Limitation | No disclosure or use for other purposes without consent or legal authority | Covers internal misuse as well as outside sharing. The [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md) play enforces it |
| Security Safeguards | Protect data with reasonable measures against loss, unauthorized access, and misuse | The principle the rest of this playbook implements |
| Openness | Be transparent about what data exists, why, and who controls it | The privacy notice has to match what systems actually collect |
| Individual Participation | People can learn what is held about them, challenge it, and have it corrected or erased | Access and deletion requests need a verified identity. An attacker who passes a weak check gets the whole record |
| Accountability | A named controller is responsible for compliance | Each dataset needs an owner who answers for it |

Function creep is the usual failure: data collected for one purpose drifts into another (wellness tracking data offered to an insurer for underwriting, say) without a new notice or consent. It breaks Purpose Specification and Use Limitation at once.

## O.2 US Laws That Change Incident Response

Each of these can add a duty to protect data, a deadline to notify, or both. "Owner" is the role that usually holds compliance; organizations name their own.

| Law | Applies to | Protects | Owner | Security and breach duties |
|---|---|---|---|---|
| **HIPAA** (Privacy, Security, and Breach Notification Rules) as amended by the **HITECH Act** (2009) | Health plans, clearinghouses, and providers that bill electronically (covered entities), and their business associates | Patients' protected health information (PHI) | Privacy Officer and Security Officer (HIPAA requires both roles) | Security Rule administrative, physical, and technical safeguards. HITECH extended the Security Rule to business associates directly and created the breach notification duty: individuals within 60 days of discovery; HHS within 60 days for breaches of 500 or more (annually for smaller ones); prominent media outlets when more than 500 residents of one state or jurisdiction are affected. A business associate notifies the covered entity |
| **Gramm-Leach-Bliley Act (GLBA)** and the FTC **Safeguards Rule** (16 CFR 314) | Financial institutions, broadly defined, including tax preparers, auto dealers that finance, and mortgage brokers | Customers' nonpublic personal financial information | Qualified Individual named under the Safeguards Rule; Chief Privacy Officer | Written information security program. Since May 13, 2024, notify the FTC as soon as possible and no later than 30 days after discovering unauthorized acquisition of unencrypted customer information of 500 or more consumers. Encrypted data counts as unencrypted if the key was also accessed |
| **FTC Red Flags Rule** (16 CFR 681) | Financial institutions and creditors with covered accounts | Consumers at risk of identity theft | Board of directors approves the program; compliance runs it | Written Identity Theft Prevention Program that identifies, detects, and responds to red flags, and is updated as risks change |
| **FERPA** (34 CFR Part 99) | Schools and colleges that receive Department of Education funds | Students' education records (parents' rights until the student turns 18 or enters college) | Registrar and institutional administration | Disclosure generally requires written consent. Exceptions include school officials with a legitimate educational interest and health or safety emergencies. A breach of records is a FERPA question for counsel and a state breach law question at once |
| **COPPA** and the FTC COPPA Rule (16 CFR 312) | Operators of websites and online services directed to children under 13, or with actual knowledge they collect from them | Children under 13 | Legal and product teams | Verifiable parental consent before collection. Amendments effective June 23, 2025 (compliance generally by April 22, 2026) add biometric identifiers and government-issued identifiers to "personal information" and tighten security, retention, and deletion obligations |
| **CIPA** | Schools and libraries that receive E-rate discounts | Minors using the institution's internet access | School or library administration | A technology protection measure that blocks obscene images and child sexual abuse material ("child pornography" in the statute) for all users and material harmful to minors for minors, a written internet safety policy adopted after public notice and a hearing, and (for schools) monitoring of minors' online activity and education on online behavior. Filter and proxy logs are therefore compliance records |
| **FISMA** (2002, amended by the Federal Information Security Modernization Act of 2014) | Federal agencies and contractors operating systems for them | Federal information and information systems | Agency CIO and CISO | Risk-based security programs on NIST standards (SP 800-53, [Appendix I.3](i-security-control-frameworks.md#i3-nist-sp-800-53-revision-5)). OMB sets policy and DHS administers operations. Agencies notify Congress of a major incident within seven days |
| **Sarbanes-Oxley Act (SOX)** | Publicly traded companies | Investors, through accurate financial reporting | CFO, internal audit, and the audit committee | Section 404 internal controls over financial reporting, which include IT general controls on access, change management, and operations for financial systems. Material cyber incidents go to the SEC under Form 8-K Item 1.05 |
| **PCI DSS** v4.0.1 (an industry standard enforced by contract, not a law) | Any organization that stores, processes, or transmits payment card data | Cardholders | Compliance owner named in the merchant agreement | Twelve requirement areas. The future-dated requirements became mandatory on March 31, 2025, including 6.4.3 (authorize and integrity-check every script on payment pages) and 11.6.1 (detect unauthorized changes to payment pages), both aimed at e-skimming |
| **State breach notification laws** | Any organization holding residents' personal information; every state has one | State residents | Legal | Deadlines and attorney general thresholds vary by state. Worked example (Texas): [Regulator Notification](communications/regulator-notification.md) |
| **California Consumer Privacy Act (CCPA)**, as amended by the **California Privacy Rights Act (CPRA)** | For-profit businesses that do business in California and meet a revenue or data-volume threshold, wherever they are based | California residents, including employees and business contacts | Privacy Officer or Legal | Effective January 1, 2020; CPRA amendments from January 1, 2023. Enforced by the California Privacy Protection Agency (CPPA) and the Attorney General. Consumers may sue for statutory damages when nonencrypted, nonredacted personal information is breached because the business did not keep reasonable security (Cal. Civ. Code § 1798.150). CPPA regulations effective January 1, 2026 require annual independent cybersecurity audits from businesses whose processing presents significant risk, with the first certifications due April 1, 2028 for businesses with more than $100 million in revenue |
| **Other state comprehensive privacy laws** | Thresholds differ by state | Residents of each state | Privacy Officer or Legal | 24 states had a comprehensive consumer privacy law as of October 28, 2026, by MultiState's count (counts differ on whether Florida's narrower law is included). Many follow the Virginia model: access, correction, deletion, and opt-out rights; consent for sensitive data; data protection assessments; Attorney General enforcement. Check the IAPP state tracker before relying on the list; laws are being added every year |

## O.3 Other US Privacy Laws

These rarely change what a SOC does during an incident. They are here so a reference to one of them in a contract, audit, or legal question can be placed quickly.

| Law | What it does | Protects | Owner |
|---|---|---|---|
| U.S. Constitution | The Fourth Amendment limits government searches; the Constitution states no general right to privacy against private parties ([N.1](n-us-legal-considerations.md#n1-the-fourth-amendment-and-private-responders)) | People, against the government | Legal |
| Privacy Act (1974), 5 U.S.C. § 552a | Controls how federal agencies collect, keep, use, and share records in a system of records. Disclosure generally needs the individual's written request or prior written consent (§ 552a(b)); individuals can see and request amendment of their records (§ 552a(d)) | U.S. citizens and lawful permanent residents with federal records | Agency privacy officer |
| E-Government Act (2002), signed December 17, 2002 | Section 208 requires a privacy impact assessment before an agency develops or buys IT that collects, maintains, or disseminates identifiable information, and PIAs are generally made public. Title III is the Federal Information Security Management Act of 2002 | People using federal online services | Agency CIO and privacy officer |
| Computer Security Act of 1987, Pub. L. 100-235 (approved January 8, 1988) | Required agencies to identify every federal system holding sensitive information, write a security and privacy plan for each, and give periodic security training to everyone who manages, uses, or operates those systems. Superseded by FISMA in 2002 | Federal information | Historical |
| Wiretap Act (1968, Pub. L. 90-351) and ECPA (1986, Pub. L. 99-508) | Prohibit interception and unauthorized access to stored communications ([N.2](n-us-legal-considerations.md#n2-stored-communications-and-interception-ecpa)) | People communicating by wire or electronically | Legal and the SOC |
| Mail privacy statute, 39 U.S.C. § 404(c) | The Postal Service must keep a class of mail sealed against inspection. A sealed domestic letter may be opened only under a search warrant, by postal staff solely to find an address, or with the addressee's authorization. (Older references cite the predecessor, § 3623(d)) | Mail senders and recipients | Legal |
| Cable Communications Policy Act (1984, Pub. L. 98-549), 47 U.S.C. § 551 | Cable operators give subscribers written notice of their data practices at sign-up and annually, need prior written or electronic consent to collect or disclose personally identifiable information beyond service needs, give subscribers access to their records, and destroy data once no longer needed. Civil remedy of at least $100 per day of violation or $1,000 | Cable subscribers | Privacy Officer |
| Driver's Privacy Protection Act (1994, Pub. L. 103-322), 18 U.S.C. § 2721 | State DMVs may not knowingly disclose personal information from motor vehicle records except for listed permissible uses, such as government functions, vehicle safety, legal proceedings, insurance, and uses with the driver's written consent | Drivers | Legal; state DMV |
| Census confidentiality, 13 U.S.C. § 9 | Bars Commerce Department staff from using census responses for anything other than their statistical purpose, from publishing data that identifies a person or business, and from letting anyone but sworn staff see individual reports | Census respondents | Census Bureau |
| Freedom of Information Act (1966), 5 U.S.C. § 552 | Gives the public access to federal agency records. Exemption 6 withholds personnel, medical, and similar files whose release would be a clearly unwarranted invasion of personal privacy; Exemption 7(C) protects personal privacy in records compiled for law enforcement purposes | The public; the exemptions protect individuals named in records | Agency FOIA officer |
| USA PATRIOT Act (2001) | Expanded government authority to obtain records and conduct surveillance for terrorism investigations. Section 215 (business records) and the roving wiretap and lone wolf authorities lapsed on March 15, 2020, except for investigations already under way, when Congress did not pass an extension | Government investigative authority | Legal handles requests |
| Section 508, Rehabilitation Act (added 1998), 29 U.S.C. § 794d | Requires federal agencies' electronic and information technology to give people with disabilities access comparable to others. The Revised 508 Standards took effect January 18, 2018. An accessibility law, often taught alongside privacy laws | People with disabilities | Agency Section 508 coordinator |


## O.4 International Privacy Laws

| Law | Scope | Breach and enforcement | Notes |
|---|---|---|---|
| **EU General Data Protection Regulation (GDPR)**, applies from May 25, 2018 | Processing of personal data of people in the EU, including by organizations outside the EU that offer them goods or services or monitor their behavior | Supervisory authority notice within 72 hours of becoming aware, where feasible (Article 33). Notice to the people affected when the breach is likely to cause high risk to their rights (Article 34). Fines up to €20 million or 4% of worldwide annual turnover, whichever is higher (Article 83(5)), with a lower €10 million or 2% tier for other violations | The model most other comprehensive laws follow |
| **China Personal Information Protection Law (PIPL)**, effective November 1, 2021 | Processing in China, and processing abroad aimed at providing products or services to people in China or analyzing their behavior; offshore processors appoint a representative in China | Fines up to RMB 50 million or 5% of the prior year's revenue (Article 66), plus correction orders, suspension, and social credit records | Transfers out of China need separate consent and, depending on the processor, a CAC security assessment, CAC standard contract, or certification. Critical information infrastructure operators store data locally |
| **India Digital Personal Data Protection Act (DPDPA)**, 2023; DPDP Rules notified November 13, 2025 | Digital personal data processed in India, and processing abroad connected to offering goods or services to people in India | Report a breach to the Data Protection Board without undue delay, with a detailed report within 72 hours, and notify affected people without delay. Maximum penalties include ₹250 crore for failing to take reasonable security safeguards and ₹200 crore for failing to report a breach | Phased: core obligations (consent, fiduciary duties, breach reporting) apply from May 13, 2027; consent manager rules from November 13, 2026. Until then the IT Act's Section 43A rules stay in force |

A breach that touches people in several countries means several clocks. Start each one from the moment the organization became aware, and give Legal the count of affected people per country as early as possible.

## O.5 Which Laws Does This Incident Touch?

Ask these during Identification, and pass every "yes" to Legal with the time it became known.

- Health information of patients or plan members? HIPAA and HITECH.
- Customer financial information at a financial institution (including a tax preparer or dealer)? GLBA Safeguards Rule; FTC notice if 500 or more customers.
- Payment card numbers? PCI DSS, through the acquiring bank and card brands, plus state breach laws.
- Student records? FERPA, plus state breach laws.
- Data from children under 13 collected online? COPPA.
- Any state resident's name with a Social Security number, driver's license number, or financial account number? That state's breach law. Example: Texas residents, § 521.053.
- California residents' personal information exposed through a security failure? The CCPA private right of action for breaches (§ 1798.150), in addition to California's breach notice law.
- A public company and the incident may be material? SEC Form 8-K Item 1.05.
- People in the EU, China, or India? GDPR, PIPL, or DPDPA.
- Software or connected devices sold in the EU, digital infrastructure or managed services for EU customers, an EU subsidiary, or EU financial clients? The EU cybersecurity reporting laws in [Appendix R](r-eu-incident-reporting.md).
- A federal system or contract? FISMA and the agency's reporting requirements.
- Data the owner calls anonymized or de-identified? Do not count it out. Check it against [O.6](#o6-de-identified-and-pseudonymized-data) first.

## O.6 De-identified and Pseudonymized Data

A dataset with names and account numbers removed can still identify people. When a file described as "anonymized" leaks, the question for Legal is whether it is still personal data under the laws in O.2 to O.4. Treat it as personal data until Legal decides otherwise.

Three sources show why:

- Latanya Sweeney's 2002 paper *k-Anonymity: A Model for Protecting Privacy* describes a Massachusetts Group Insurance Commission release of medical records for about 135,000 state employees, which the agency believed was anonymous. She bought the Cambridge voter list for $20 and linked the two on ZIP code, birth date, and sex, which identified the governor's record. The paper cites earlier work estimating that about 87% of the US population was likely unique on those three fields alone. Her fix, k-anonymity, coarsens the linkable fields until each combination appears in at least k records.
- Arvind Narayanan and Vitaly Shmatikov (*Robust De-anonymization of Large Sparse Datasets*, IEEE Symposium on Security and Privacy 2008) matched the Netflix Prize dataset, movie ratings of 500,000 subscribers with names removed, against public IMDb ratings. Eight ratings with dates identified 99% of records uniquely, even with two of the ratings wrong and the dates off by up to 14 days. Their 2019 retrospective notes that coarsening a few fields fails for data with hundreds or thousands of observations per person: purchases, browsing history, and locations.
- Paul Ohm (*Broken Promises of Privacy*, 57 UCLA Law Review 1701, 2010) argues that privacy law was built on the belief that removing identifiers protects people, and that research like the two above shows the belief is mistaken.

Two laws draw the line in writing:

| Rule | Outside the rule | Still covered |
|---|---|---|
| HIPAA Privacy Rule, 45 CFR 164.514(b) | Health information de-identified by one of two methods. Expert Determination: a qualified expert's formal determination that the risk of identification is very small. Safe Harbor: removal of 18 categories of identifiers, with no actual knowledge that the rest can identify someone. Safe Harbor keeps only the first three digits of a ZIP code, and only where that area holds more than 20,000 people, and only the year of dates tied to the person, such as birth or admission | A re-identification code, if disclosed, is PHI. Health information that meets neither method stays PHI |
| GDPR Recital 26 | Anonymous information: data that no longer relates to an identifiable person, judged by all the means reasonably likely to be used, including singling out | Pseudonymized data, which can be linked back to a person with additional information such as a key or a mapping table, is personal data |

During an incident that involves such data:

- Ask the data owner which method made the data de-identified, and record the answer. "We removed the names" is neither HIPAA method.
- Find where the key or mapping table is stored. A leak of the dataset and the key together is a leak of personal data under both rules.
- Count the fields per record. Many fields per person (transactions, locations, timestamps) is the pattern that the research above re-identified.
- Pass the answers to Legal with the O.5 questions.
