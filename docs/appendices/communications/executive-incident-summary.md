# Executive Incident Summary

**Audience:** Executive leadership  
**Approver:** IR lead (content); CISO before distribution  
**Channel:** Email to the executive distribution list, marked privileged and confidential at Legal's direction, and read aloud on the executive bridge call for Critical incidents. Never posted to general chat.

Executives need four things: how bad it is, what it costs the business, what happens next, and what they have to decide. Everything else is in the case record. Keep the summary to one screen and keep the same headings every time, so an executive can find the answer to "do I need to do anything" without reading the rest.

## Template

- **Incident ID / date / severity:** Case number, date and time detected, current severity from [Appendix B](../b-severity-impact-matrix.md), and whether severity changed since the last update.
- **What happened (two to three sentences, no jargon):** What the attacker or failure did, to which systems, and how it was found. Say "an attacker logged in with a stolen password," not "credential-based initial access."
- **Business impact:** Services down or degraded, customers or employees affected, data possibly exposed, and money lost or at risk. Separate what is confirmed from what is suspected.
- **Current status and next update time:** Which lifecycle phase the response is in ([Section 9](../../incident-response/09-incident-response-framework.md)), the main actions taken since the last update, and a fixed time for the next one.
- **Decisions needed from leadership:** Each decision as a question with a recommended answer and a deadline. Examples: approve taking the ordering site offline; approve engaging outside forensics; approve the customer notice text. Write "None at this time" if there are none.

## Notes

**Timing.** First summary within one hour of a High or Critical classification, even if most fields say "under investigation." Updates every four hours for Critical and every business day for High until containment, then at each phase change. A missed update time worries executives more than a short update does.

**Approvals.** The IR lead writes it. The CISO approves it before it goes out. Legal reviews it first if personal data, a regulator, or law enforcement is involved, because the summary may later be discoverable.

**Rules.**

- State facts with their confidence level. "Confirmed," "likely," and "not yet known" are all acceptable. A guess presented as a fact is not.
- Use the same numbers as every other template in [Appendix F](../f-communications-templates.md). The case record is the single source of truth.
- Do not include indicators, IP addresses, or tool names. Executives forward emails.

**Filled-in example (fictional).**

> **Incident ID / date / severity:** IR-2026-014. Detected Tuesday 06:40. Severity High (raised from Medium at 09:15).
>
> **What happened:** An attacker logged into the accounts payable mailbox with a stolen password and set up a rule that hid replies from one vendor. The attacker then sent our AP clerk a request to change that vendor's bank details. The clerk called the vendor to confirm, as the procedure requires, and reported it.
>
> **Business impact:** No payment was sent. No other mailbox shows signs of access. The mailbox holds vendor invoices with bank details for about 60 vendors; we are treating that data as exposed.
>
> **Current status and next update:** Contained. The account password and sessions were reset and the hidden rule removed at 07:30. Investigation of how the password was stolen continues. Next update Wednesday 12:00.
>
> **Decisions needed:** (1) Approve notifying the 60 vendors that their banking details may have been seen. Recommended: yes, by Thursday, using the customer disclosure template adapted for vendors.
