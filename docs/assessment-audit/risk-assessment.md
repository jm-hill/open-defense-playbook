# Risk Assessment & Risk Register

A risk assessment rates what could go wrong before it happens, so the organization can decide which risks to fix, which to live with, and who owns each decision. The method here is NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*, and the risk responses come from NIST SP 800-39. Both are free.

[Appendix B](../appendices/b-severity-impact-matrix.md) also combines impact and likelihood, but it rates an incident in progress so responders know who to call. This page rates possible events in advance so leadership can decide where to spend money and effort. Use Appendix B during an incident and this page between incidents.

## The Four Steps

SP 800-30 divides an assessment into four steps:

1. **Prepare.** Write down the purpose (which decision the assessment supports), the scope (systems, sites, time frame), assumptions and constraints, the information sources, and the risk model. Decide the scales before anyone rates anything, so two assessors rate the same way.
2. **Conduct.** Identify threat sources and the threat events they could cause. Identify vulnerabilities and predisposing conditions, such as a flat network or a single site. Rate the likelihood and the impact, then combine them into a risk level with the tables below.
3. **Communicate.** Give the results to the people who decide the response, and share risk information with the teams that act on it.
4. **Maintain.** Monitor the risk factors and update the assessment when they change: a new KEV entry for a product you run, a new site, a merger, a finding from an audit.

## Rating Scales

SP 800-30 uses five qualitative levels: Very Low, Low, Moderate, High, and Very High. Each level also has a semi-quantitative range (0 to 4, 5 to 20, 21 to 79, 80 to 95, and 96 to 100), so tools can sort results.

**Likelihood** has two parts. Rate how likely the threat event is to start: for an attacker, how likely they are to try (from capability, intent, and targeting); for an accident or natural event, how often it occurs (Moderate is 1 to 10 times a year, Low is less than once a year but more than once every 10 years). Then rate how likely the event is to cause harm once it starts. Combine the two with SP 800-30 Table G-5:

| Event starts ↓ / Causes harm → | Very Low | Low | Moderate | High | Very High |
|---|---|---|---|---|---|
| **Very High** | Low | Moderate | High | Very High | Very High |
| **High** | Low | Moderate | Moderate | High | Very High |
| **Moderate** | Low | Low | Moderate | Moderate | High |
| **Low** | Very Low | Low | Low | Moderate | Moderate |
| **Very Low** | Very Low | Very Low | Low | Low | Low |

**Impact** (SP 800-30 Table H-3), condensed:

| Impact | The event would be expected to cause |
|---|---|
| Very High | Multiple severe or catastrophic effects |
| High | A severe or catastrophic effect: the organization cannot perform one or more primary functions, major damage to assets, major financial loss, or loss of life |
| Moderate | A serious effect: primary functions still run but significantly less effectively, significant damage or financial loss, or significant harm to individuals |
| Low | A limited effect: functions noticeably less effective, minor damage, minor financial loss, or minor harm |
| Very Low | A negligible effect |

The impact ratings from a business impact analysis ([17.2](../program/17-business-continuity-and-disaster-recovery.md#172-business-impact-analysis)) feed this column directly: a service whose loss stops a primary function is High.

**Risk** combines the overall likelihood and the impact (SP 800-30 Table I-2):

| Likelihood ↓ / Impact → | Very Low | Low | Moderate | High | Very High |
|---|---|---|---|---|---|
| **Very High** | Very Low | Low | Moderate | High | Very High |
| **High** | Very Low | Low | Moderate | High | Very High |
| **Moderate** | Very Low | Low | Moderate | Moderate | High |
| **Low** | Very Low | Low | Low | Low | Moderate |
| **Very Low** | Very Low | Very Low | Very Low | Low | Low |

## Quantitative Risk

The scales above are qualitative: they rank risks. When a decision needs money (whether a control is worth buying, or how large an insurance limit to carry), turn the estimate into dollars. These terms are the ones the Security+ exam objectives use:

| Term | Meaning | Formula |
|---|---|---|
| Asset value (AV) | What the asset is worth to the organization: replacement cost, lost revenue, recovery labor, and penalties | Estimated |
| Exposure factor (EF) | The share of the asset's value one event destroys, from 0 to 1 | Estimated |
| Single loss expectancy (SLE) | The cost of one event | AV × EF |
| Annualized rate of occurrence (ARO) | How many times a year the event is expected. Once in ten years is 0.1 | Estimated from incident history and threat data |
| Annualized loss expectancy (ALE) | The expected cost per year | SLE × ARO |

A control is worth its price when the loss it prevents is larger than its cost: (ALE before the control − ALE after the control) − the annual cost of the control > 0.

**Example (fictional figures).** Example Co.'s file server holds data worth $200,000 in recovery labor and lost work. A ransomware event would destroy 60% of it (EF 0.6), so SLE = $120,000. Incident history suggests one event every five years (ARO 0.2), so ALE = $24,000. Immutable backups and EDR would cut the ARO to 0.05 and the EF to 0.1: the new SLE is $20,000 and the new ALE is $1,000. The controls cost $9,000 a year. Value: ($24,000 − $1,000) − $9,000 = $14,000 a year, so the controls pay for themselves.

The result is only as good as the estimates. ARO is the weakest one: most small organizations have too little incident history to measure it. State the source of every figure, use a range where the data is thin (an ARO between 0.1 and 0.3), and show the decision at both ends of the range. When the decision is the same at both ends, it does not depend on the uncertain estimate.

## Risk Responses

SP 800-39 names the ways an organization can respond to a risk:

| Response | When it fits | What it looks like |
|---|---|---|
| **Accept** | The risk is within the organization's risk tolerance | A written decision by someone with authority over the risk, with an expiry or review date |
| **Avoid** | The risk exceeds tolerance and no practical control brings it down | Stop the activity or remove the technology: take the service off the internet, retire the system |
| **Mitigate** | The part of the risk that cannot be accepted, avoided, shared, or transferred | Controls: patch, add MFA, segment, monitor |
| **Share** | Another party is better placed to handle part of the risk | A managed service provider takes on part of the responsibility |
| **Transfer** | The organization wants to shift the liability | Cyber insurance. Transfer moves the cost, but it lowers neither the likelihood nor the harm |

A response can combine these: mitigate part of a risk, insure part, and accept what remains.

## Risk Register

The register is the list of assessed risks and the decision on each. The [audit runbook](audit-engagement.md#phase-4-report-and-follow-up) records risk acceptances here, and [10.7](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) records patch exceptions here.

The columns follow SP 800-30's risk table (Table I-5), shortened for a small organization, with response and ownership added:

| Column | Content |
|---|---|
| ID | A unique number, never reused |
| Threat event | What could happen, in one sentence |
| Threat source | Who or what causes it: an attacker type, an employee error, a power failure |
| Vulnerability or predisposing condition | What makes it possible or worse |
| Likelihood | Overall likelihood from Table G-5 |
| Impact | From Table H-3 |
| Risk | From Table I-2 |
| Response | Accept, avoid, mitigate, share, transfer, or a combination |
| Action and due date | What will be done, and by when |
| Owner | The person with authority over the risk. Only the owner accepts it |
| Residual risk | The risk level expected after the response |
| Review date | When the entry is next checked |

Copyable template:

```text
| ID | Threat event | Threat source | Vulnerability / condition | Likelihood | Impact | Risk | Response | Action and due date | Owner | Residual risk | Review date |
|----|--------------|---------------|---------------------------|------------|--------|------|----------|---------------------|-------|---------------|-------------|
|    |              |               |                           |            |        |      |          |                     |       |               |             |
```

### Worked Example

Example Co. has one site in Anytown, USA, an internet-facing VPN appliance, and its virtual servers on one hypervisor cluster.

| ID | Threat event | Threat source | Vulnerability / condition | Likelihood | Impact | Risk | Response | Owner | Residual risk | Review date |
|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | Ransomware operators exploit the VPN appliance and encrypt the hypervisors | Cybercriminal group | VPN firmware has a KEV-listed flaw; no MFA on VPN logins | High | High | **High** | Mitigate: patch within 7 days under 10.7; require MFA on the VPN | IT manager | Moderate | Next quarterly review |
| R-002 | Utility power loss stops the server room | Act of nature | One site; UPS runtime 20 minutes | Low | Moderate | **Low** | Accept until the next budget cycle | Operations director | Low | Next budget cycle |

How R-001 was rated: attackers actively exploit the flaw and scan for it, so the event is highly likely to start (High). With no MFA and no patch, an attempt is highly likely to succeed (High). Table G-5 gives High overall likelihood. Encrypted hypervisors stop primary functions, so impact is High, and Table I-2 gives High risk. After the patch and MFA, an attempt is unlikely to succeed (Low). Table G-5 then gives Moderate overall likelihood, and Table I-2 gives Moderate residual risk at High impact.

How R-002 was rated: power cuts happen a few times a year (Moderate), and the UPS covers most of them, so a cut is unlikely to stop the server room (Low). Table G-5 gives Low overall likelihood. A few hours offline reduces the business noticeably but does not stop it (Moderate). Table I-2 gives Low risk, inside Example Co.'s tolerance, so the owner accepts it in writing with a review date.

## Where It Connects

- [Findings & Reporting](findings-and-reporting.md): an audit finding becomes a register entry when management decides not to fix it right away.
- [17.2 Business Impact Analysis](../program/17-business-continuity-and-disaster-recovery.md#172-business-impact-analysis): the BIA's impact values set the register's impact ratings, and each maximum tolerable downtime is an Accept entry with the system owner's name on it.
- [Appendix I](../appendices/i-security-control-frameworks.md): the SP 800-53 Risk Assessment (RA) and Program Management (PM) control families require a risk assessment and a risk management strategy.
- [Section 16](../program/16-executive-summary.md): the register's High and Very High entries are the risk posture that leadership sees.
- Federal systems track each open weakness in a plan of action and milestones (POA&M), with the planned fix and a completion date, under the Risk Management Framework (NIST SP 800-37 Rev. 2). The register's response, owner, and due date columns hold the same information; a small organization can use the register as its POA&M. NIST SP 1314, the RMF Small Enterprise Quick Start Guide, is the shorter introduction.
