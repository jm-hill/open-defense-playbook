# Appendix F: Communications & Notification Templates

Standardized communication reduces confusion and legal risk during incidents.

**Templates Include**

- [Executive incident summary](communications/executive-incident-summary.md)

- [Regulator notification](communications/regulator-notification.md)

- [Customer disclosure](communications/customer-disclosure.md)

- [Law enforcement contact](communications/law-enforcement-contact.md)

- [Internal stakeholder updates](communications/internal-stakeholder-update.md)

- [Post-incident report](communications/post-incident-report.md)

**Who Sends What, and When**

| Template | Owner | First send |
|---|---|---|
| Executive incident summary | IR lead, CISO approves | Within 1 hour of High or Critical classification |
| Internal stakeholder update | IR lead, Communications or HR approves | Within 2 hours if staff are affected |
| Law enforcement contact | Legal | Within hours for wire fraud, ransomware, or extortion |
| Regulator notification | Legal | By the deadline in the governing law, counted from discovery |
| Customer disclosure | Legal, Communications, executive signer | When affected people and data types are known, inside the legal deadline |
| Post-incident report | IR lead, CISO approves | Draft within five business days of the post-incident review |

**Key Principles**

- Accuracy over speed

- Single source of truth

- Legal review before external release

## Marking Shared Information: Traffic Light Protocol (TLP)

TLP tells the people who receive information how far they may share it. It is the FIRST standard, and version 2.0 has been current since August 2022. CISA, ISACs, and vendor advisories use it. TLP is not a classification scheme, and it does not replace a nondisclosure agreement.

| Label | Who the recipient may share it with | Use it for |
|---|---|---|
| `TLP:RED` | No one. Only the individual recipients (in a meeting, only the people present) | Details that create real risk to privacy, reputation, or operations if they spread, such as the identity of a compromised partner |
| `TLP:AMBER+STRICT` | Their own organization only, on a need-to-know basis | Indicators and details another organization needs to act on, with no further sharing |
| `TLP:AMBER` | Their own organization and its clients, on a need-to-know basis | The same, where the recipient's clients also need to protect themselves |
| `TLP:GREEN` | Peers and partner organizations in their community, never through public channels | Lessons and indicators useful to the wider defender community |
| `TLP:CLEAR` | Anyone | Information with little or no risk of misuse, such as a published advisory |

How to apply it:

- Write the label in capitals with no space, exactly as above. Do not translate it.
- Before you attach logs, HAR files, or screenshots, remove live secrets and end the sessions they recorded ([M.11](m-evidence-handling.md#m11-sharing-evidence-outside-the-response-team)).
- In email or chat, put the label in the subject line and directly before the information. Mark where the labeled text ends if the message holds more than one level.
- In a document, put the label in the header and footer of every page.
- When you receive TLP-labeled information, do not share it more widely than the label allows. To go wider, get permission from the source.
- Label information when you share it outward during an incident, for example indicators sent to an ISAC or a partner ([Appendix E](e-threat-intelligence-sources.md)). The templates above that go to regulators, customers, or the public are not TLP-labeled.
