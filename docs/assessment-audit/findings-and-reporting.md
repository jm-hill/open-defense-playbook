# Findings & Reporting

A finding is the unit of work an audit produces. Management decides what to fund and fix from the findings, so each one has to stand on its own: someone who reads only that finding should know what is wrong, how we know, why it matters, and what to do.

## Writing a Finding

Use five parts, in this order. The IIA Global Internal Audit Standards (Standard 14.3, Evaluation of Findings) require internal auditors to establish the first four; the recommendation follows from them.

| Part | Question | Write it as |
|---|---|---|
| **Criteria** | What should be? | The specific requirement, with its source and section number |
| **Condition** | What is? | What you observed, with the evidence reference. Facts only |
| **Cause** | Why is there a gap? | The root cause: a missing process, unclear ownership, a design flaw, no resources. "Not configured" is a condition; why it was not configured is the cause |
| **Effect** | So what? | The risk or impact in business terms, and the rating from [Appendix B](../appendices/b-severity-impact-matrix.md) |
| **Recommendation** | What now? | An action that fixes the cause, assigned to a role. Fixing only the condition leaves the next instance in place |

Rules for every finding:

- One gap per finding. Two gaps with different owners are two findings.
- The condition must be reproducible. Another auditor with your evidence reference reaches the same observation.
- Quantify the condition where you can: "4 of 25 sampled changes had no approval," not "some changes lacked approval."
- Separate confirmed facts from inference. "No MFA is configured" is a fact from the config. "An attacker could reach the login" is an inference; say what it rests on.
- No blame. Name roles and processes, not people.

### Worked Example

Finding 2 from a configuration review of a fictional small environment, Example Co., written in five-part form as it stood at the time of the review. The follow-up after it shows what the retest in [Phase 4](audit-engagement.md#phase-4-report-and-follow-up) found.

> **Finding 2: Proxmox administrative login does not require MFA. Rating: High.**
>
> **Criteria.** The Password Management Policy ([13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy)) requires MFA on every account.
>
> **Condition.** The Proxmox web interface accepts password-only login for realm users, including `root@pam`. Recorded as finding 2 of the configuration review.
>
> **Cause.** The review did not record one. Before closing this finding, establish whether MFA was never part of the host build checklist, or was planned and not done. The answer decides whether the fix is one setting or a change to how hosts are built.
>
> **Effect.** The hypervisor controls every VM in the cluster. Finding 1 lets any device on the Wi-Fi network reach the management network, so one compromised phone or TV can reach a password prompt for the whole cluster. Impact High; likelihood Unlikely, because an attacker needs both a compromised internal device and the password. Appendix B rates High × Unlikely as High.
>
> **Recommendation.** The administrator enables TOTP or WebAuthn for every Proxmox realm user, starting with `root@pam`, and adds the MFA check to the host build checklist and to `tools/audit/baseline.py`, so a rebuilt host cannot come back without it.

> **Follow-up (one month later). Status: Reduced, still open.**
>
> The administrator turned on TOTP for `root@pam` on every Proxmox host. The retest found two ways around it. The automation account, which had an admin role and no second factor, still got a full login ticket with its Linux password. The dashboard's API token ran as root without privilege separation, and tokens skip the second factor by design. The token was replaced with a privilege-separated auditor token, and a PAM allow-list ([P.5](../appendices/p-operating-system-hardening.md#p5-linux-accounts-quotas-firewall-and-logs)) now limits console logins to root on every Proxmox host. The finding stays open until every other realm user has a second factor before getting console access.

The follow-up shows why a fix is retested with the method that found the gap, and why the retest checks every account the criterion covers. The recommendation named every realm user; the first fix covered one account, and only the retest showed the difference.

The cause line is the weak spot in most findings, including this one. Without it the recommendation can only say "turn on MFA," and the next host built the same way has the same gap.

## Deficiency, Significant Deficiency, Material Weakness

Audits of internal control over financial reporting (SOX audits, and federal financial audits that use FISCAM) classify each control gap on a separate, three-level scale. These definitions come from the SEC and auditing standards:

| Term | Meaning |
|---|---|
| Deficiency | The design or operation of a control does not let staff, in the normal course of their work, prevent or detect and correct misstatements on time |
| Significant deficiency | A deficiency, or a combination of deficiencies, less severe than a material weakness, yet important enough to merit the attention of those responsible for oversight |
| Material weakness | A deficiency, or a combination of deficiencies, such that there is a reasonable possibility that a material misstatement of the financial statements will not be prevented, or detected and corrected, on time |

The scale measures the effect on financial reporting. The Appendix B rating measures security impact and likelihood. One finding can be High on Appendix B and only a deficiency for financial reporting (an unpatched web server with no financial data), or Moderate on Appendix B and a material weakness (shared administrator accounts on the general ledger system). When an engagement uses both, report both ratings, and let the financial auditor make the deficiency call.

Several deficiencies together can make a significant deficiency or a material weakness. Before rating, group findings that affect the same system or the same control objective.

## Report Structure

1. **Executive summary** (one page; template below).
2. **Objective, scope, and criteria**, copied from the approved plan, including what was out of scope.
3. **Method:** methods used (examine, interview, test), audit period, sample sizes, tools.
4. **Findings**, highest rating first, each in five-part form with its management response, owner, and due date.
5. **Observations:** items below the finding threshold, or out of scope, that management should know about.
6. **Appendices:** evidence index, RACI, list of people interviewed by role.

## Executive Summary Template

Leadership reads this page and maybe nothing else. It has to answer three questions: are we OK, what is the worst problem, and what do you need from me.

- **Overall conclusion (one or two sentences):** whether the controls in scope meet the criteria, in plain words. "The lab's network segmentation does not yet meet its own policy; two gaps give a compromised Wi-Fi device a path to the hypervisor."
- **What was audited:** scope and criteria in one sentence each, and the period.
- **Results at a glance:** count of findings by rating (Critical, High, Medium, Low) and how many already have an agreed fix.
- **Top findings (three at most):** one sentence each on the problem and its business effect. No jargon, no IP addresses, no tool names.
- **Decisions needed:** each as a question with a recommended answer and a deadline, such as funding, a risk acceptance, or a policy change. "None" is a valid answer.
- **What happens next:** the follow-up date and who verifies the fixes.

The incident-side version of this page is the [Executive Incident Summary](../appendices/communications/executive-incident-summary.md). Keep the two consistent: same rating scale, same "decisions needed" format.

### Suggested Visual: Results by Cause

This chart is a suggestion for the "Results at a glance" line when a scan produced many results from a few causes. A count of findings by rating tells leadership how many problems there are. Grouping the results by cause shows how much work the fixes take, and which fix removes the most risk soonest.

![Horizontal bar chart titled "One setting fixes most of the problem." Example: 39 scan results on one server, grouped by cause. One account setting: 27 results, one afternoon, shown in blue. Software updates: 6 results, one week. Configuration changes: 3 results, one month. Upgrade and encryption projects: 3 results, two months. The last three bars are gray.](../assets/images/results-by-cause.png)

To build one:

1. Group the scan results by cause with steps 4 and 5 of the [J.9 triage order](../appendices/j-application-security-reference.md#triage-order).
2. Name each group in plain words that leadership knows, such as "Software updates."
3. Count the results in each group.
4. Make a horizontal bar chart with one bar for each group, longest bar at the top.
5. Write the count and the time to fix at the end of each bar.
6. Color the bar you recommend first, and make the other bars gray.
7. Write a slide title that states the conclusion in 10 words or fewer.

Use it only when one or two causes account for most of the results. When the results are spread evenly across many causes, the count by rating is clearer.

## Presenting to Non-Technical Audiences

The technical findings are already in the report. A briefing translates them into decisions, so say what the listener has to act on first.

- **Test whether they can retell it.** Communication worked when the listener can pass the message to someone else. Before the briefing, check that the main decision-maker could explain the top finding to their own boss in two sentences. If you cannot write those two sentences yourself, the finding is not ready to present.
- **Lead with the conclusion and the ask.** Open with the overall result and the decisions needed, then support it. Do not build up to it.
- **Translate the effect, not the mechanism.** "Anyone on the guest Wi-Fi could reach the login page for every server" lands. "VLAN 1 lacks an inter-VLAN block rule to VLAN 10" does not, and it belongs in the appendix.
- **Use their units.** Money, downtime hours, customers affected, regulatory exposure, or days to fix. If you cannot estimate a number, give the range and say what it depends on.
- **One idea per slide or paragraph.** Each top finding gets its own slide: the problem in one sentence, the effect, the fix, the cost, and the owner.
- **Show ratings visually and consistently.** A single heat map or count of findings by rating beats a table of 30 rows. Use the Appendix B labels (Critical, High, Medium, Low) everywhere.
- **Put the rating in words as well as color.** A red, amber, and green table means nothing in a grayscale printout or to a colorblind board member. Write the label (Critical, High) in the cell or on the bar, per WCAG 2.2 Success Criterion 1.4.1, Use of Color.
- **Replace jargon or define it once.** If a term has to stay (MFA, ransomware), define it the first time in one plain sentence.
- **Use an analogy only if it holds.** "The building has a badge reader on the front door but the loading dock is propped open" works for a segmentation gap. Drop any analogy that needs explaining.
- **Bring the detail, do not present it.** Keep the evidence and technical findings in backup slides or the report for the person who asks.
- **Rehearse the questions.** Expect "how bad is this," "what does it cost," "why wasn't this caught," "how long to fix," and "has anyone already gotten in?" Have a one-sentence answer for each. For the last one, a scan shows conditions an attacker could use and is not evidence of a compromise: say which one you have, and what it would take to answer the question.

Match the format to the audience:

| Audience | Format | Length | Focus |
|---|---|---|---|
| Board or executives | Slides or one-page memo, live briefing | 10 to 15 minutes | Conclusion, top risks, decisions, cost |
| Department managers | Short report section per area, meeting | 30 minutes | Their findings, their owners, due dates |
| Technical teams | Full report and evidence, working session | As long as needed | Conditions, evidence, retest criteria |
| Regulators or external auditors | Formal report in the format they require | As specified | Criteria, evidence, management responses |
