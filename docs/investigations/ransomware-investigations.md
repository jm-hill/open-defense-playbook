# Ransomware Investigations

The [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) play covers what the victim organization does. This page covers what law enforcement does with the case, and why the victim's early report and preserved evidence matter to it.

## Scale

The FBI's Internet Crime Complaint Center received 3,611 ransomware complaints in 2025, tied to more than $32 million in reported losses, up from 3,156 complaints and just over $12 million in 2024 (IC3 2025 report, released April 2026). Ransomware hit 14 of the 16 U.S. critical infrastructure sectors that year, IC3 identified 63 new variants, and the FBI reported investigating more than 200 ransomware variants, actors, and enablers.

## How Cases Are Worked

Ransomware groups run as services: developers build and host the platform, and affiliates break in and deploy it for a share of the ransom. Investigations target the shared infrastructure as well as individual affiliates, and they are usually international.

**Hive (announced January 26, 2023).** The FBI gained access to Hive's network in July 2022. Over the following months it gave more than 300 decryption keys to victims under attack and more than 1,000 to earlier victims, which DOJ said prevented about $130 million in ransom payments. With German and Dutch police, it then seized Hive's infrastructure. Deputy Attorney General Lisa Monaco: "it pays to come forward and work with us."

**LockBit, Operation Cronos (February 20, 2024).** Led by the UK's National Crime Agency with the FBI and coordinated by Europol, with nine other countries supporting. The operation took control of LockBit's administration environment, its leak site, and its source code, took down 28 affiliate servers, obtained more than 1,000 decryption keys, and froze more than 200 cryptocurrency accounts. Two people were arrested in Poland and Ukraine, and U.S. indictments were unsealed against two Russian nationals.

The pattern in both: decryption keys reach victims who reported, because the agencies know who they are.

## What Investigators Need from the Victim

Most of this is already in the [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md) play and [Appendix M](../appendices/m-evidence-handling.md). From the investigator's side, the items that move a case are:

- The ransom note, the variant name if known, and a sample encrypted file.
- Memory captures and disk images from a sample of affected hosts, taken before rebuilding.
- The attacker's contact channel, the negotiation chat if any, and the leak-site listing.
- Wallet addresses and, if a payment was made, the transaction ID ([Cryptocurrency Tracing](cryptocurrency-tracing.md)).
- Initial access evidence: VPN, RDP, and identity provider logs for the attacker's window.
- Indicators: IP addresses, domains, file hashes, and tools found.

## Reporting

- **FBI.** Report through IC3 (ic3.gov) and call the local FBI field office during an active ransomware incident, before any payment decision ([Law Enforcement Contact](../appendices/communications/law-enforcement-contact.md)).
- **CISA.** Accepts incident reports at report.cisa.gov.
- **Sanctions.** A payment to a sanctioned actor can violate OFAC sanctions; prompt reporting to law enforcement is a mitigating factor in OFAC's enforcement ([references](../references.md#ransomware)).

DOJ coordinates ransomware cases across its components through the Ransomware and Digital Extortion Task Force, which ran the Colonial Pipeline seizure.
