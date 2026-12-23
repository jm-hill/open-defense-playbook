# Appendix R: EU Incident Reporting

Several EU laws reach organizations with no office in the EU. This appendix lists the ones that set incident or vulnerability reporting deadlines, the questions that show whether one applies, and where each report goes. GDPR's personal data rules are in [O.4](o-privacy-law-reference.md#o4-international-privacy-laws). GDPR is repeated in R.2 so that every EU deadline is in one table. Legal decides whether a law applies and files the reports. The incident response team gives Legal the facts and the times.

## R.1 Does It Reach Us?

Ask these during Identification, together with the [O.5](o-privacy-law-reference.md#o5-which-laws-does-this-incident-touch) questions. Give every "yes" to Legal with the time it became known.

- **Do we sell software or a connected device in the EU**, directly, through a distributor, or through an app store? The Cyber Resilience Act (CRA) Article 14 applies to the manufacturer from September 11, 2026. It covers products already on the market before the rest of the CRA applies on December 11, 2027 (Article 69(3)). An actively exploited vulnerability in the product, or a severe incident that affects its security, starts a 24-hour clock.
- **Do we provide DNS, a TLD registry, domain registration, cloud computing, a data centre, a content delivery network, managed services, managed security services, an online marketplace, a search engine, or a social network to customers in the EU?** NIS2 covers these providers even when they have no EU establishment. A provider outside the EU must name a representative in one of the member states where it offers the service, and that member state has jurisdiction (NIS2 Article 26(3)). The size threshold below still applies, except to DNS providers and TLD registries, which are covered at any size.
- **Do we have a subsidiary or branch in an EU member state** that works in a NIS2 sector (Annexes I and II: energy, transport, banking, financial market infrastructure, health, drinking water, waste water, digital infrastructure, ICT service management, public administration, space, postal, waste, chemicals, food, manufacturing, digital providers, research)? NIS2 applies to medium-sized enterprises and larger: at least 50 staff, or annual turnover and balance sheet total both above €10 million. Each member state writes its own NIS2 law, so the details and the authority come from that country.
- **Are we, or a customer of ours, an EU financial entity** (bank, insurer, investment firm, payment institution)? The Digital Operational Resilience Act (DORA) applies to the financial entity. A US provider of ICT services to one is reached through the contract: the customer's 4-hour and 24-hour clocks run from when the customer becomes aware, so the contract will demand fast notice from the provider.
- **Personal data of people in the EU?** GDPR ([O.4](o-privacy-law-reference.md#o4-international-privacy-laws)).

If every answer is no, none of these reporting duties applies. The EU vulnerability sources in R.4 are still useful.

## R.2 Reporting Deadlines

Most first-report clocks start when the organization becomes aware. DORA's 4-hour limit starts when the incident is classified as major. Record both times in the case record ([B.3](b-severity-impact-matrix.md#b3-reclassification)).

| Law | What starts the clock | First report | Second report | Final report | Where it goes |
|---|---|---|---|---|---|
| **GDPR** Article 33 | A personal data breach, unless it is unlikely to result in a risk to people | Within 72 hours of becoming aware, where feasible | | | The lead supervisory authority. Article 34 notice to the people affected when the risk to them is high |
| **NIS2** Article 23 | A significant incident: it caused or can cause severe disruption of the service or financial loss to the entity, or considerable material or non-material damage to others | Early warning within 24 hours of becoming aware. Say whether the incident may be malicious and whether it may cross borders | Incident notification within 72 hours of becoming aware, with a first assessment of severity and impact. Intermediate reports when the CSIRT or authority asks | Within one month of the 72-hour notification. If the incident is still open then, send a progress report, and the final report within one month of finishing the response | The national CSIRT or competent authority of the member state with jurisdiction |
| **CRA** Article 14, vulnerability | An actively exploited vulnerability in our product | Early warning within 24 hours of becoming aware, with the member states where the product is sold | Vulnerability notification within 72 hours of becoming aware | No later than 14 days after a fix or mitigation is available | ENISA's Single Reporting Platform, which sends it to the CSIRT coordinator and ENISA at the same time |
| **CRA** Article 14, severe incident | An incident that harms or can harm the product's ability to protect its data or functions, or that led or can lead to malicious code running | Early warning within 24 hours of becoming aware | Incident notification within 72 hours of becoming aware | Within one month of the 72-hour notification | ENISA's Single Reporting Platform |
| **DORA** Article 19, with Delegated Regulation (EU) 2025/301 | A major ICT-related incident, classified with the criteria in Delegated Regulation (EU) 2024/1772 | Initial notification within 4 hours of classifying the incident as major, and no later than 24 hours after becoming aware | Intermediate report within 72 hours of the initial notification. An updated one when normal operations resume | No later than one month after the latest intermediate report | The financial entity's competent authority. Some entities may file by noon on the next working day when a deadline falls on a weekend or public holiday |

The CRA also requires the manufacturer to tell the users of the product about the vulnerability or incident, and about the fixes and mitigations, in a machine-readable format where that helps (Article 14(8)).

**Maximum fines.**

| Law | Maximum |
|---|---|
| NIS2, essential entities | Member states must allow at least €10 million or 2% of worldwide annual turnover, whichever is higher |
| NIS2, important entities | At least €7 million or 1.4% of worldwide annual turnover, whichever is higher |
| CRA (essential requirements, Articles 13 and 14) | €15 million or 2.5% of worldwide annual turnover, whichever is higher. Micro and small manufacturers are not fined for a late 24-hour early warning, and open-source software stewards are not fined at all |
| GDPR | See [O.4](o-privacy-law-reference.md#o4-international-privacy-laws) |

## R.3 Several Clocks at Once

One incident can start several EU clocks, each with its own recipient. Example: an attacker uses a managed service provider's remote management tool to push ransomware to its clients. The provider has a NIS2 report (managed service provider) and, if the attacker reached personal data of people in the EU, a GDPR notification. Each EU bank among its clients has a DORA clock that started when the bank found out, so the provider's notice to the bank decides how much time the bank has.

- Send the 24-hour early warning with what is known at the time. NIS2 asks only whether the incident may be malicious and whether it may cross borders. Details go in the 72-hour report.
- Keep one timeline for all the reports. Each report must agree with the case record and with the reports sent before it.
- NIS2 is a directive, so each member state's law sets the forms and portals. By July 18, 2026, 22 of the 27 member states had a NIS2 law in force. Check the law of the member state with jurisdiction.
- **Pending change.** The Commission's Digital Omnibus proposal (COM(2025) 837, November 19, 2025) would change GDPR Article 33 to 96 hours, and to breaches likely to cause high risk only. It would also add one entry point for incident reports. The Council agreed its negotiating position on October 21, 2026, and proposed national entry points in place of one EU entry point. The Parliament has not adopted a position. Until the change becomes law, use 72 hours.

## R.4 EU Vulnerability and Incident Sources

- **European Vulnerability Database (EUVD)**, at euvd.enisa.europa.eu. ENISA runs it under NIS2. It collects CVE records, vendor and CSIRT advisories, and exploitation data, including CISA's KEV catalog. It has three dashboards: critical vulnerabilities, exploited vulnerabilities, and vulnerabilities coordinated by EU CSIRTs.
- **EU KEV Catalogue.** ENISA's list of vulnerabilities known to have been exploited in attacks on entities in the EU. Use it as a second list next to CISA's KEV in [10.7](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md).
- **Single Reporting Platform** (portal.cra-srp.enisa.europa.eu). The CRA reporting portal, in operation since September 11, 2026. Register before the first report: registration during a 24-hour clock wastes time.
- **Incident categories.** The [B.4](b-severity-impact-matrix.md#b4-incident-classification) categories come from the Reference Security Incident Taxonomy, which TF-CSIRT and ENISA set up for the CSIRT community.
