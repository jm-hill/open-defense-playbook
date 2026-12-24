# Cryptocurrency Tracing

Ransom payments, fraud proceeds, and darknet market sales usually move as cryptocurrency. Most public blockchains record every transaction permanently, so the money can be followed even when the people cannot yet be named. This page covers how investigators use that record and the legal tools around it.

## What the Ledger Gives an Investigator

- **A permanent transaction history.** Every transfer between addresses on a public chain such as Bitcoin is visible to anyone, with amounts and timestamps.
- **Addresses, not names.** An address is a pseudonym. Attribution comes from the points where cryptocurrency meets identity: exchanges and other virtual asset service providers that collect customer identification, merchants, and the subject's own devices and accounts.
- **Control requires the key.** Seizing cryptocurrency means gaining control of the private key for the address that holds it, under legal authority.

Two DOJ cases show the method:

- **Colonial Pipeline (June 2021).** After the May 2021 DarkSide ransomware attack, investigators followed multiple transfers of the ransom on the public ledger to one address whose private key the FBI held. A magistrate judge in the Northern District of California approved a seizure warrant, and DOJ recovered 63.7 bitcoins (over $2.3 million). Deputy Attorney General Lisa Monaco said "following the money remains one of the most basic, yet powerful tools we have" and credited the victim for quickly notifying the FBI.
- **Bitfinex (February 2022).** Two people were arrested for conspiring to launder 119,754 bitcoins stolen from the Bitfinex exchange in 2016. The laundering ran for five years through fictitious identities, darknet market deposits and withdrawals, and conversion to other currencies. Under search warrants, agents accessed online accounts holding the private keys and seized about 94,000 bitcoins, then valued at $3.6 billion and DOJ's largest cryptocurrency seizure.

## What Published Studies Show

Three studies used public blockchain data to follow ransom payments.

- **Paquet-Clouston, Haslhofer, and Dupont** (*Journal of Cybersecurity*, 2019) built a method on GraphSense, an open-source analysis platform, and applied it to 35 ransomware families. From 2013 to mid-2017 the payments they could identify came to at least USD 12,768,536 (22,967.54 bitcoins). That figure is a lower bound. A small number of families received most of the money.
- **Patsakis and others** (*International Journal of Information Security*, 2024) followed 285 Bitcoin addresses of 29 ransomware groups with a public payment data set and two analysis tools, GraphSense and Scorechain. Payments to 27 of the 29 groups reached an exchange, after 2.33 transfers on average. More than a third of the payments moved within half a day, and half moved within two days.
- **Oosthoek, Cable, and Smaragdakis** (*Communications of the ACM*, August 2023) ran a crowdsourced public tracker that collected 13,497 ransom payments to 87 criminal actors, worth more than $101 million. They found two separate markets, commodity ransomware and ransomware as a service, which differ in how fast and through which services the money is laundered. They propose ways to trace the payments of the service groups.

The studies show how far the public ledger alone can take a trace. The preservation list at the end of this page gives investigators the addresses and transaction IDs to start from.

## Legal Framework

DOJ's *Cryptocurrency Enforcement Framework* (Attorney General's Cyber-Digital Task Force, October 2020) sorts illicit use into three categories:

1. Transactions that commit crimes: terrorist financing, illegal goods, extortion.
2. Concealing criminal finances: money laundering, tax evasion, avoiding reporting.
3. Crimes against the cryptocurrency market: hacking, theft, phishing, and fraud.

The tools it describes include the usual fraud, computer crime, and money laundering charges; the Bank Secrecy Act, under which exchanges are money services businesses that register with FinCEN, run anti-money-laundering programs, and file suspicious activity reports; and OFAC sanctions designations that list specific cryptocurrency addresses ([references](../references.md#ransomware) cover OFAC's ransomware advisory).

**Current DOJ priorities.** Deputy Attorney General Todd Blanche's memorandum *Ending Regulation by Prosecution* (April 7, 2025) disbanded the National Cryptocurrency Enforcement Team (created February 2022). DOJ now prioritizes cases where digital assets are used against investors and consumers or to further terrorism, narcotics and human trafficking, organized crime, hacking, and cartel and gang financing. It will no longer target exchanges, mixers, and offline wallets for their users' acts, or charge regulatory violations such as unlicensed money transmitting without willfulness.

## What an Organization Should Preserve

When a case involves cryptocurrency (a ransom demand, a BEC payment converted to crypto, an extortion wallet), the evidence that lets law enforcement trace it is cheap to keep and easy to lose:

- Every wallet address the attacker supplied, copied exactly, with where and when it was supplied.
- Transaction IDs for any payment made, and the exchange or service used to make it.
- The ransom note or demand, the negotiation chat log, and the leak-site page, captured and hashed ([Appendix M](../appendices/m-evidence-handling.md)).
- Report quickly. The [Law Enforcement Contact](../appendices/communications/law-enforcement-contact.md) template already asks for wallet addresses and transaction IDs.
