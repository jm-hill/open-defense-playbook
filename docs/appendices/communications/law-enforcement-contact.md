# Law Enforcement Contact

**Audience:** Law enforcement (FBI IC3, local agency)  
**Approver:** Legal (required before first contact); IR lead for technical content  
**Channel:** FBI Internet Crime Complaint Center at ic3.gov for the formal complaint; phone call to the local FBI field office for ransomware, extortion, or an active wire fraud; U.S. Secret Service field office for financial and payment card fraud; local police when a report number is needed for insurance or when there is a physical element. CISA accepts incident reports at report.cisa.gov.

The goal of first contact is a case number and a named agent, and in wire fraud cases, a chance to freeze the money. Law enforcement does not take over the response. The organization keeps running its own containment and recovery.

## Template

- **Reporting organization and point of contact:** Legal name, address, and one point of contact (usually Legal or the IR lead) with a phone number answered around the clock during the incident.
- **Incident type and timeline:** What kind of crime (ransomware, BEC, extortion, intrusion, data theft), when it started, when it was discovered, and what the attacker did, in time order with time zone.
- **Indicators and evidence preserved (chain of custody):** Attacker email addresses, domains, IP addresses, cryptocurrency wallet addresses, ransom notes, and malware hashes. A list of the evidence collected (disk images, memory captures, logs) with who holds each item and its hash.
- **Financial loss (if any):** Amount, date, sending bank and account, receiving bank, account number, and routing number. For cryptocurrency, the wallet address and transaction ID.
- **Case or reference number:** The IC3 complaint ID, the agent's name and field office, and any local police report number.

## Notes

**Timing.** For a wire transfer, contact the sending bank and file with IC3 within hours, not days. The FBI's Recovery Asset Team works with banks to freeze domestic transfers, and its chance of success drops quickly after the first few days. For ransomware and extortion, contact the FBI before deciding anything about payment. For other intrusions, report once the incident is contained and Legal agrees.

**Approvals.** Legal approves the decision to contact law enforcement and is present on calls when possible. The IR lead supplies the technical details. Executives are informed before the first call.

**Rules.**

- Preserve evidence before remediation wherever doing so does not prolong active harm ([13.3](../../program/13-policies-and-organizational-integration.md#133-incident-response-policy)). Record hash, collector, date, and storage location for every item in the custody record ([Appendix M](../m-evidence-handling.md#m6-chain-of-custody-record)).
- Do not contact the attacker, try to recover stolen data from attacker infrastructure, or "hack back." It is illegal and destroys the case.
- Ask the agent what information can be shared with customers and regulators before releasing details of the investigation.
- Ask the agent to send a preservation request under 18 U.S.C. § 2703(f) to each outside provider the attacker used ([N.5](../n-us-legal-considerations.md#n5-preservation-and-legal-holds)). The organization cannot make that request itself.
- Do not run searches at the agent's request until Legal approves them ([N.1](../n-us-legal-considerations.md#n1-the-fourth-amendment-and-private-responders)).

**Filled-in example (fictional, IC3 complaint narrative for BEC).**

> **Reporting organization:** Example Co., 100 Main St., Anytown, USA. Contact: Jane Doe, General Counsel, (555) 010-0000.
>
> **Incident type and timeline (Central Time):** Business email compromise. On May 4 at 14:12, our accounts payable clerk received an email that appeared to come from vendor Acme Supply, asking to update its bank details. The sender was invoices@acme-suppIy.com (capital I in place of lowercase l). The clerk updated the details. On May 5 at 10:03, we wired $48,250.00 for invoice 7731. Acme reported non-payment on May 7 at 09:30.
>
> **Indicators:** Sender address and domain above; reply-to address payments.acme@outlook.com; message headers attached.
>
> **Financial loss:** $48,250.00 wired May 5 from First Example Bank account ending 4417 to Second Example Bank, routing 000000000, account ending 9902. Our bank was notified May 7 at 09:45 and has requested a recall.
>
> **Reference numbers:** First Example Bank fraud case 55-1234. IC3 complaint ID pending.
