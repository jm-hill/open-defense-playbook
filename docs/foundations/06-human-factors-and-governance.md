# 6. Human Factors & Governance

Human behavior is consistently one of the most exploited attack surfaces in modern cybersecurity. While technical controls reduce exposure, effective security programs must account for how people interact with systems, processes, and policies. Governance provides the structure that aligns human behavior with organizational security objectives.

## 6.1 Human Risk Factors

Human risk factors arise from both malicious intent and unintentional error. Threat actors frequently exploit trust, urgency, and routine behaviors rather than technical vulnerabilities.

### Phishing

- Email, SMS, and voice phishing remain the most common initial access vector.

- Attacks often exploit urgency, authority, or financial pressure.

- Success is driven more by message plausibility than technical sophistication.

### Social Engineering

- Includes impersonation, pretexting, tailgating, and manipulation of trust relationships.

- Often used to bypass technical controls by convincing users to act on the attacker’s behalf.

- Particularly effective against help desks, new employees, and high-privilege users.

### Credential Misuse

- Password reuse across personal and professional systems.

- Weak passwords or shared credentials.

- Abuse of valid credentials by insiders or attackers using stolen credentials.

### Fatigue and Process Gaps

- Alert fatigue leads to ignored warnings or delayed response.

- Overly complex security processes encourage workarounds.

- Inconsistent enforcement creates ambiguity about expected behavior.

> Human risk is not a failure of individuals, but a failure to design systems and processes that account for real-world behavior.

## 6.2 Governance and Culture

Security governance establishes accountability, decision-making authority, and alignment between security objectives and business goals. Culture determines whether governance is effective in practice.

### Security Awareness

- Ongoing education rather than one-time training.

- Focus on real-world scenarios employees are likely to encounter.

- Reinforce reporting of suspicious activity without fear of punishment.

> Awareness programs should be measured by behavior change, not completion rates.

### Executive Buy-In

- Leadership sets the tone for security priorities.

- Security initiatives are more effective when supported by executives.

- Enables funding, policy enforcement, and cross-department cooperation.

### Accountability

- Clear ownership of systems, data, and decisions.

- Defined roles for incident response, escalation, and approval.

- Metrics and reporting to track compliance and improvement.

> Governance transforms security from an IT problem into an organizational responsibility.

## 6.3 Access Control Discipline

Access control is the primary technical mechanism for reducing the impact of human error and credential compromise. Strong access discipline limits what an attacker can do even after initial access.

### Least Privilege

- Users and systems receive only the access required to perform their function.

- Reduces blast radius of compromised accounts.

- Requires periodic review and removal of excess permissions.

### Role-Based Access Control (RBAC)

- Access tied to defined job roles rather than individuals.

- Simplifies provisioning and deprovisioning.

- Supports consistency and auditability.

### Multi-Factor Authentication (MFA) Strategy

- MFA as a baseline for all external access.

- Stronger MFA (hardware keys, app-based) for privileged accounts.

- Resistance to phishing and credential replay attacks.

### RBAC Matrix

An RBAC matrix lists roles down the side and resources across the top. Each cell holds the actions that role may take: View, Create, Modify, Delete, or None. It is the working document for an access review and the first thing to pull when someone is found with access they should not have.

| Role | Customer records | Employee records | Line-of-business application | Backup logs |
|---|---|---|---|---|
| Help desk | None | None | View | None |
| HR staff | None | View, Create, Modify | View | None |
| Service staff | View, Create, Modify | None | View | None |
| IT administrator | None | View | View, Create, Modify, Delete | View |
| Auditor | View | View | View | View |

Review rules:

- Every cell traces to a job duty. "Might need it" is None.

- Delete is granted separately from Modify and to fewer roles.

- No role can both change a record and delete the log of the change. In the example, the administrator can view backup logs and cannot delete them.

- Build the matrix from roles, then compare it with the permissions that exist. The differences are the findings.

- Remove access that has not been used. Where the system logs each use of a permission, a scheduled query can list every permission a user has not used in a set number of days. Yelp's engineering team described such a system in 2018 ("TTL as a Service"): a daily search over access logs found unused permissions, opened a ticket or wrote a revocation list, and a batch job removed them. Access that comes back through a request after removal was needed. Access that nobody asks for again was not.

### Account Change Record

Every change to a person's access gets one record with evidence of the result. It gives an auditor the request, the approval, and the proof in one place ([Audit Readiness](../assessment-audit/audit-readiness.md)).

| System | Current access | Approved change | Approved by | Evidence of result |
|---|---|---|---|---|
| Finance share | Full control | Remove all access | Manager name, date | Screenshot of the permission list without the user |
| HR share | None | Read and write | Manager name, date | Screenshot of the permission list with the user's group |
| Domain account | Old password rules | New password policy applied | IT manager, date | The policy setting, and the error shown when a non-compliant password is tried |

Include a negative test wherever one exists. Proof that the old access no longer works is stronger evidence than a settings screenshot. When someone moves between departments, remove the old access in the same change that grants the new access, so permissions do not accumulate.

> Access control discipline is one of the highest-impact, lowest-cost security improvements an organization can make.

![Human risk control loop: five steps in a clockwise cycle. A risk event (phishing, an error, fatigue) leads to report and detect (a user report or monitoring, highlighted as the step people control), then respond, then lessons learned, then preventive controls (training, MFA, access), which reduce the next event. Reports and findings update the central policy and training record.](../assets/images/human-risk-control-loop.png)

## 6.4 Security Awareness and Training Program

NIST SP 800-50 Rev. 1, *Building a Cybersecurity and Privacy Learning Program* (September 2024), replaced the 2003 SP 800-50 and SP 800-16. It runs awareness, training, and education as one program with a lifecycle, aims at changing behavior, and measures whether it did.

CIS Control 14 breaks the program into nine Safeguards. Each one maps to content this playbook already has:

| Safeguard | Train the workforce on | Content in this playbook |
|---|---|---|
| 14.1 | Establish and maintain the program (at hire, then annually; review content yearly) | This section |
| 14.2 | Recognizing social engineering | 6.1; [Social Engineering](../incident-response/playbooks/social-engineering-email/social-engineering.md), [Employee Phishing](../incident-response/playbooks/social-engineering-email/employee-collaborator-phishing.md) |
| 14.3 | Authentication best practices | 6.3; [13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy) |
| 14.4 | Data handling | [13.1](../program/13-policies-and-organizational-integration.md#131-acceptable-use-policy); [Appendix O.1](../appendices/o-privacy-law-reference.md#o1-fair-information-practice-principles) |
| 14.5 | Causes of unintentional data exposure | [Information Leakage](../incident-response/playbooks/web-data-integrity/information-leakage.md) |
| 14.6 | Recognizing and reporting incidents | [13.3](../program/13-policies-and-organizational-integration.md#133-incident-response-policy) |
| 14.7 | Spotting and reporting missing security updates | [Section 14](../program/14-metrics-governance-continuous-improvement.md) patch SLAs |
| 14.8 | Risks of insecure networks | [13.2](../program/13-policies-and-organizational-integration.md#132-byod-policy) |
| 14.9 | Role-specific training | Administrators, help desk, payment approvers ([BEC](../incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md)), and staff with access to regulated data |

SP 800-50 Rev. 1 separates awareness (short, frequent messages that keep a topic in front of everyone) from training (instruction that builds a skill for a role). Pick the method by the goal:

- **"Who do I call?"** is an awareness problem. People need one number and one rule at the moment something looks wrong. Put the SOC or help desk number on the login banner, the desk phone, and the lock screen, and repeat it in every exercise debrief.
- **Phishing recognition** is a skill. Practice through simulated messages gives each person repetitions and gives the program its two metrics: click rate and report rate. Track the report rate first. Users who report quickly give the SOC the lead on every real campaign.
- **Role-specific content** goes to the roles attackers target by name. A help desk that resets passwords needs drilled identity-verification steps, not a general video.

Do not discipline people for clicking. Punishment lowers the report rate, and reporting catches the messages that get through filtering.

### What Field Studies Found About Phishing Training

Four studies measured phishing training in the field. Two tested embedded training (the page of instruction that a person sees right after a click on a simulated message), one tested training given before the simulations, and one compared embedded training with feedback sent later.

| Study | Setting | Result |
|---|---|---|
| Ho and others, IEEE Symposium on Security and Privacy, 2025 | A randomized controlled experiment at a healthcare organization: 19,789 employees, ten simulated messages in 8 months, four kinds of embedded training, and a control group with no training | How recently a person completed annual awareness training had no significant relationship with failure of a simulation. Embedded training lowered the average failure rate by 1.7 percentage points. Failure rates by message ran from 1.8% to 30.8%, so the choice of lure moved the result far more than training did. More than half of the training sessions ended within 10 seconds, and people completed 24% of them. In 8 months, 56% of employees clicked at least once. |
| Lain and others, ACM Conference on Computer and Communications Security, 2024 | 4,554 employees of one company in nine groups, three simulated messages from August to October 2021, and 25 interviews | A warning of consequences with no training worked about as well as training, so the authors attribute the benefit to the reminder and not to the content. Training sent the next morning worked about as well as training shown at the click. A reward did not improve reports or detection. Mandatory training for people who failed twice gave no significant benefit. In the interviews, almost all participants said they did not go through the training content. |
| Rozema and Davis, ACM Web Conference, 2026 | 12,511 employees of a US financial technology firm: lecture videos, or the videos with interactive exercises, or no training, followed by simulations within three months | Training had no significant effect on click rates or on report rates. The difficulty of the message on the NIST Phish Scale predicted clicks: 7.0% for easy lures, 8.7% for medium lures, and 15.0% for hard lures. For 36% to 55% of the message and group combinations, the first report arrived before the first click. |
| Yin and others, MIS Quarterly, June 2026 | Three randomized experiments with 433, 315, and 2,469 university students, each one semester long | Embedded training reaches only the people who click, and it was not effective in the first experiment. Feedback sent later to all recipients was effective in all three experiments, in the short term and the long term. |

What the results change in a program:

- **Plan for the click.** Training lowered click rates very little or not at all in the three workplace studies. Put the weight on controls that still work after a click: phishing-resistant MFA (6.3), mail filtering, and a report path that takes one action.
- **Keep the simulations for two purposes.** Each simulated message is a reminder, and each campaign measures the report rate. Do not make the training page mandatory for people who click.
- **Record the difficulty of each message.** Rate every simulated message on the NIST Phish Scale and store the rating with the results. A click rate that doubles between an easy lure and a hard lure shows a change in the message, and it does not show a change in the workforce. Do not accept a low click rate as a target: easy lures alone can meet it.
- **Compare against people who got no training.** Without a control group, a lower click rate after training can come from an easier message.
- **Send the debrief to everyone.** After a campaign closes, send all recipients a short note that shows the message and its warning signs. The evidence for this step comes from students, so measure it in your own campaigns.
- **Measure whether a report comes before the first click.** A campaign where the first report arrives before the first click gives the SOC time to remove the message from other mailboxes.

Each of the three workplace studies covers one organization. Read them as evidence against a click-rate target for training, and keep the awareness duties that CIS Control 14 and your regulations require.

## 6.5 Ethical Decisions

Security staff see data and incidents that other people would prefer stayed quiet. The ISC2 Code of Ethics, a condition of every ISC2 certification, has four canons:

1. Protect society, the common good, necessary public trust and confidence, and the infrastructure.
2. Act honorably, honestly, justly, responsibly, and legally.
3. Provide diligent and competent service to principals.
4. Advance and protect the profession.

ISC2's current code text does not rank them. CISSP study material, such as Infosec Institute's guide to the code, teaches them as listed in order of importance, so that when duties conflict, duty to the public comes before duty to an employer.

Two situations recur:

- **Pressure to understate an incident.** A manager wants a confirmed data exposure described as a "possible misconfiguration" while a deal or audit is pending. Write the record as the facts stand, with known and unknown items stated plainly. Send the request and your answer to Legal in writing. Whether and when to notify is Legal's call under the laws in [Appendix O](../appendices/o-privacy-law-reference.md), and that call depends on an accurate record.
- **Function creep.** A team wants to reuse data collected for one purpose for an unrelated one, such as wellness data offered to an insurer, or security telemetry used to score employee productivity. Raise it against Purpose Specification and Use Limitation ([O.1](../appendices/o-privacy-law-reference.md#o1-fair-information-practice-principles)) before the pipeline is built.

The defensible position is the same in both: record the facts accurately, object in writing to the person who has authority to decide, and do not change records or systems to make a problem look smaller.

## 6.6 Authorizing Awareness Tests

Phishing simulations and other awareness tests are run on the organization's own staff, so they need the same authorization discipline as any other security test.

- **Written approval.** An executive sponsor and HR approve the program in writing before the first test. Legal reviews it once, and again whenever the test type changes.
- **Scope.** Each campaign states the audience, dates, message themes, and what counts as a failure. Personal email accounts, personal phones, and family members are out of scope.
- **Notify the SOC.** The SOC knows the campaign's sending infrastructure and dates, so a test is not worked as a real incident. The [Red Team Detection](../incident-response/playbooks/mobile-insider-third-party/red-team-detection.md) play covers the case where it was not told.
- **Collect only what the metric needs.** Record clicks and reports. Any credential field on a simulated landing page discards what is typed.
- **Debrief, do not punish.** People who click see a short explanation right away. Results go to the program owner in aggregate; per-person results go only to people who need them for role-specific training (14.9).
- **Retire themes that cause harm.** Messages built on fake bonuses, layoffs, or personal emergencies damage trust in real announcements. Leave them out.

Tests beyond email, such as phone or physical-entry tests, are penetration test activity and follow the rules of engagement in the [Audit Engagement Runbook](../assessment-audit/audit-engagement.md).
