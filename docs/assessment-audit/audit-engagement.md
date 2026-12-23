# Audit Engagement Runbook

This runbook takes an audit or assessment from the first request to closed findings. It is written for a small team auditing its own environment or a client's, and it scales down to one person reviewing a homelab. The numbered steps use the same short imperative style as the incident plays.

## Before Phase 1: The Annual Audit Plan

A team that audits only what someone asks for leaves its riskiest areas unaudited. A risk-based audit plan decides each year which areas get an audit, in what order. Gelbstein's ISACA column on risk-based audit planning gives the method below.

1. List the audit universe: every area that could be audited. Use the areas the column names as a start: IT governance, IT operations, industrial control systems, external service providers, business applications, mobile devices, security, risk management, data, and IT projects. Split each into units small enough for one engagement (one system, one process, or one provider).
2. Gather what is known about each unit: how much the business depends on it, when it was last audited (look back three to five years), open findings from earlier audits, and its rating in the [risk register](risk-assessment.md).
3. Record gaps as findings in their own right. A unit that has never been audited, a finding that was never fixed, or a risk register with no entry for the unit is already a result.
4. Rank the units by the business risk each one carries and how much that risk depends on IT.
5. Draft the plan from the top of the ranking, within the hours available. Review it with the owner of the audit function, then with the owners of the units in it.

Review the plan when the risk register changes, and after any High or Critical incident. An incident in an unaudited unit moves that unit up the ranking.

**Auditing risk management itself.** Risk management is one unit in the universe. Gelbstein's 2016 column lists what to check: a named framework is in use; risks are quantified where the data allows and tied to the business impact analysis ([17.2](../program/17-business-continuity-and-disaster-recovery.md)); every register entry has a treatment, an owner, and a date; and IT risks are expressed as business risks with business owners. The auditor gives assurance on the process. Business managers own the risks, so the auditor does not take part in rating or treating them.

## Phase 1: Plan and Scope

An audit without written criteria and scope produces opinions. Write both down and get them approved before collecting any evidence.

ISACA defines an audit program as the step-by-step audit procedures and instructions for completing an audit. Its *IS Audit Basics* guidance builds one in five steps, and the steps below follow the same order:

| ISACA step | Question | Steps below |
|---|---|---|
| Determine the audit subject | What is being audited? | 1, 3 |
| Define the audit objective | Why is it being audited? | 1 |
| Set the audit scope | What are the limits? | 3, 4, 5 |
| Perform pre-audit planning | What are the specific risk factors? | 2, 8, 10 |
| Determine audit procedures and data-gathering steps | How will each risk be tested, and what result counts as a pass? | 6, 7, 9, and Phase 2 |

**Choosing criteria.** Use the audited organization's own standards and policies first. If it has none for an area, use an authoritative external standard (Appendix I), and state in the plan and the report which criteria you used and why. When two criteria conflict (a customer contract requires quarterly access reviews and internal policy says annual), name in the engagement letter which one governs before fieldwork starts. Published audit programs from ISACA, the IIA, and others cover common subjects such as PCI DSS. Adapt them to the organization's risks before use: a borrowed program run as a checklist produces recommendations for controls the environment does not need, and misses the custom systems the program never covered.

1. Write the audit objective in one sentence.
2. Name the criteria: the law, standard, framework, contract, or policy you will test against.
3. List the systems, sites, and processes in scope, domain by domain ([scoping by domain](assessment-types.md#scoping-by-domain)).
4. List what is out of scope, and why.
5. Set the audit period for controls tested over time.
6. Get written authorization before any active testing such as scans or penetration tests.
7. Write rules of engagement for active testing: targets, hours, techniques allowed, and a stop contact.
8. Build the RACI matrix and get the sponsor to approve it.
9. Send the evidence request list to control owners with a due date.
10. Confirm the auditors have no responsibility for the controls they will test.

**Scope creep.** New areas of concern always come up mid-audit. Write each one down, tell the sponsor, and either change the scope in writing or put it in the report as an item for a later audit. Testing it quietly makes the audit late and leaves the extra work outside the approved criteria.

### RACI Matrix

R does the work, A owns the outcome and signs off (one A per row), C gives input before, I is told after.

| Task | Sponsor (CIO/CISO) | Audit lead | Auditors | Control owners | Legal / Compliance |
|---|---|---|---|---|---|
| Approve objective, criteria, scope | A | R | I | I | C |
| Authorize active testing | A | R | I | C | C |
| Provide evidence | I | A | C | R | I |
| Test controls and document results | I | A | R | C | I |
| Validate findings for accuracy | I | A | R | C | C |
| Write management responses and action plans | A | C | I | R | C |
| Issue the final report | I | A | R | I | C |
| Verify remediation | I | A | R | C | I |

## Phase 2: Collect Evidence

NIST SP 800-53A defines three assessment methods. Use at least two for every control that matters, because each one has a blind spot.

| Method | What you do | Applied to | Blind spot |
|---|---|---|---|
| **Examine** | Review documents, configs, logs, and physical settings | Policies, system security plans, rule exports, log samples | Paper can say one thing while the system does another |
| **Interview** | Ask the people who run the control how it works | Admins, control owners, users | People describe the process they believe in, including steps they skip |
| **Test** | Exercise the control and compare actual to expected behavior | Mechanisms (MFA prompts, firewall rules, backups) and activities (a restore drill) | Takes time and can disrupt production |

800-53A also sets **depth** (basic, focused, comprehensive: how hard you look at each object) and **coverage** (basic, focused, comprehensive: how many objects you look at). Record both for each control so a reader can tell a spot check from a full test.

11. Log every evidence item with its source, the date collected, and who provided it.
12. Take configs and logs directly from the system where you can, and record the command used.
13. Corroborate every interview answer with an examined or tested item.
14. Sample from the full population, not from a list the control owner picked.
15. Record the population size, sample size, and selection method for every sample.
16. Store workpapers where control owners cannot change them.

**Sampling.** For a control that runs many times (user access reviews, change approvals, backups), pull the full population for the audit period and sample from it. A small random sample suits a control with no history of failure. Increase the sample when the control is high risk or when early samples show exceptions. One exception in a sample is a finding; do not resample to make it go away.

**Lab evidence.** In a lab, `tools/audit/netinventory.py`, `healthcheck.py`, and `baseline.py` produce timestamped, read-only evidence of what is actually running. Save their `--json` output with the workpapers. A rerun after remediation is the test in Phase 4.

### Physical Walkthrough (Suggested Checks)

A scan never sees the building. The checks below are suggestions for the Test method on site. Pick the ones that match the audit's criteria and the site's layout, and tie any finding they produce to a specific criterion (a physical security policy, NIST SP 800-53 PE controls, or a contract term). A check with no criterion behind it goes in the report as an observation.

**Entry and visitors**

- [ ] Badge readers or locks on every exterior door, with no door propped open or with its latch taped
- [ ] Visitor sign-in at reception, with badges issued, worn, and collected on exit
- [ ] Delivery and loading entrances watched or locked when no one is using them
- [ ] Tailgating: one badge swipe lets in one person

**Equipment rooms**

- [ ] Server rooms, network closets, and wiring panels locked, with a key or badge list that matches current staff
- [ ] An access log for those rooms, reviewed by someone
- [ ] No unlabeled devices plugged into network switches
- [ ] Environmental protection (temperature, fire suppression, UPS) present and checked

**Workspaces**

- [ ] Screens locked when unattended; spot-check a few desks at lunch
- [ ] No passwords on sticky notes, whiteboards, or under keyboards
- [ ] Sensitive printouts not left at printers; locked shred bins in use
- [ ] Network jacks in public areas (lobby, conference rooms) disabled or on a guest segment

**Disposal and media**

- [ ] A process for wiping or destroying drives, with records or certificates
- [ ] Removable media handled according to policy

Photograph conditions only with the site owner's permission, and leave people and screens with personal data out of the frame. Record each check as met, not met, or not applicable, with the location and time.

## Phase 3: Evaluate Controls

Evaluate every control on two questions:

- **Design effectiveness:** if it worked as written, would the control meet the criterion? A backup policy that never requires a restore test is a design gap.
- **Operating effectiveness:** did it work as written for the whole audit period? Backups that ran nightly but failed for three weeks without an alert is an operating gap.

A control can pass design and fail operation. A control that fails design cannot pass operation, so test design first.

17. Compare each control's documented design to the criterion.
18. Test operation over the audit period for controls that passed design.
19. Record each gap between criterion and condition as a draft finding.
20. Look for a compensating control before rating a gap.
21. Rate each finding with the impact × likelihood scale in Appendix B.
22. Review each draft finding with its control owner to confirm the facts.

A test that cannot fail proves nothing. Pair each negative test with a positive control: the same test, from the same client and through the same path, with a value that must succeed. A result of "TLS 1.1 refused" is evidence only when TLS 1.3 to the same port from the same client connects. A firewall test that reports "blocked" from a host with no route to the target tests the host, and the rule stays untested. Test each network zone on its own, because a combined result can hide one zone that lets traffic through. A dry run must also take the path of the real use: a test that logs in as a different account from the production job proves only that account's access.

A **compensating control** is a different control that meets the same intent when the required one is missing or impractical. It must be documented, tested, and at least as strong. The control owner claiming one is not the same as the auditor testing it.

Write findings in the five-part format on [Findings & Reporting](findings-and-reporting.md#writing-a-finding). Confirming facts with the owner is accuracy review: the owner can correct a fact, but cannot negotiate a rating down.

### Compliance Assessment Worksheet

When the criteria are a numbered list of requirements (an internal access control standard, the CIS Safeguards in [I.1](../appendices/i-security-control-frameworks.md#controls-5-and-6-account-and-access-control-management)), record the evaluation in a worksheet with one row per observation. The worksheet is the working paper. The five-part findings in the report are written from its "No" rows.

| Observation | Requirement tested | Compliant? | Explanation |
|---|---|---|---|
| What the team saw or was told, in one or two sentences | The requirement number and title | Yes or No | For No: what the requirement says, what is wrong, the risk in plain words, and the fix. For Yes: which requirement the observation meets and why |

Rules for each row:

- Name the specific requirement. "Fails access control" gives the owner nothing to fix; "fails EX-AC-3, MFA for remote access" does.
- Write the risk as what an attacker or a mistake could do, in words a manager can repeat.
- Mark Yes when the requirement is met, even if a better practice exists. Put the better practice in the explanation as a recommendation.
- When the observation does not show whether a requirement is met (for example, whether vendor staff share a login), say so in the explanation and list it for follow-up. Do not assume either answer.
- When one cause produces several No rows, say so in each row and point to the row that holds the fix.

Example rows for a fictional company, Example Co., tested against its own access control standard:

| Observation | Requirement tested | Compliant? | Explanation |
|---|---|---|---|
| Remote staff connect over a VPN that accepts a username and password. | EX-AC-3: MFA for all remote access to sensitive data | No | EX-AC-3 requires a second factor for remote access. The VPN takes a password alone, so one phished or reused password gives an outsider the same network access as an employee. Fix: add MFA to the VPN. |
| The finance application requires a directory login and a one-time code from a phone app. | EX-AC-3; EX-AC-10: directory-based access control | Yes | Meets EX-AC-10 through the directory login and EX-AC-3 through the one-time code. Confirm the application is served only over HTTPS. |
| No single sign-on service exists for internal web applications. | EX-AC-10 | Yes | The standard requires directory-based access control, which each application can meet on its own. Single sign-on would make it easier for users and goes in the report as a recommendation. |

### IT General Controls

General controls are the controls that every application on a system depends on. When they fail, the application controls on top of them cannot be relied on. GAO's Federal Information System Controls Audit Manual (FISCAM) groups them into five categories, with a sixth for the application controls in each business process. Use the categories to check that an audit plan has not skipped one.

| Category | What it covers | Typical evidence |
|---|---|---|
| Security management | The security program: policy, risk assessment, roles, training, and monitoring of the program itself | Approved policies, the risk register, training records |
| Access controls | Who can sign in, with what rights, and how access is granted, reviewed, and removed | Account lists compared with HR records, access review sign-offs, MFA settings |
| Segregation of duties | No one person can both make a change and approve or hide it | Role assignments; who can deploy versus who approves; who administers logs |
| Configuration management | Changes are requested, approved, tested, and recorded; baselines are kept | Change tickets matched to actual changes; baseline scans ([Appendix P](../appendices/p-operating-system-hardening.md)) |
| Contingency planning | Backups, recovery plans, and tests | Backup job history, restore test records ([Section 17](../program/17-business-continuity-and-disaster-recovery.md)) |
| Business process controls | Input, processing, output, and interface checks inside each application | Validation rules, reconciliation reports, error logs |

FISCAM is written for federal financial statement audits and states that its framework is not meant to be used as criteria. Use it as a checklist of categories, and take the criteria from the standard or policy the engagement is measured against.

## Phase 4: Report and Follow Up

23. Issue a draft report to the sponsor and control owners.
24. Collect a management response and action plan for each finding.
25. Record an owner and a due date for every action.
26. Issue the final report with management responses included.
27. Track every open finding until it closes.
28. Retest each fix with the same method that found the gap.
29. Close a finding only after the retest passes.

**Risk acceptance.** Management may decide not to fix a finding. That decision belongs to someone with authority over the risk, in writing, with an expiry date. Record it in the report and in the risk register. An auditor never accepts risk on management's behalf.

**Case: findings that stay open (OPM, 2015).** The US Office of Personnel Management's Inspector General reported a material weakness in OPM's information security governance in every annual FISMA audit from FY 2007 through FY 2013. In FY 2014, 11 of the 21 OPM systems due for authorization were operating without a valid one. None of the agency's 47 major applications required PIV-based multifactor authentication, although OMB had set the start of FY 2012 as the deadline. Attackers stole OPM's personnel records and background investigation files in 2015. The audits found the gaps years ahead of the breach. What failed was Phase 4: no finding was closed, and no one accepted the risk in writing either. Track every open finding to closure or to a signed acceptance with an expiry date, and report findings that repeat from one year to the next to the sponsor as their own item.

## Third-Party Audits: Reviewing a SOC Report

Vendors prove their controls with an independent auditor's report, usually a SOC 2 (see [I.6](../appendices/i-security-control-frameworks.md#i6-aicpa-soc-reports) for the report types). Getting the report is the start of vendor review. Read it with these checks:

- [ ] **Type.** A Type 2 tests operation over a period. A Type 1 only tests design on one date, and it says nothing about whether controls worked.
- [ ] **Period.** Note the end date. If the period ended months ago, ask for a bridge letter (a statement from the vendor's management, not the auditor) covering the gap.
- [ ] **Scope.** Confirm the system described is the service you buy, at the locations that host your data.
- [ ] **Trust Services Categories.** Security is always included. Check that availability, confidentiality, or privacy are included if your contract depends on them.
- [ ] **Opinion.** An unqualified opinion is clean. A qualified opinion means the auditor found a control that did not meet its criterion; read that section first.
- [ ] **Exceptions.** Read every tested control with exceptions and the vendor's response to it.
- [ ] **Subservice organizations.** Under the carve-out method, controls at the vendor's providers (often its cloud host) are excluded, and you need those providers' reports too.
- [ ] **Complementary user entity controls (CUECs).** These are controls the vendor assumes you run, such as reviewing your own user access in their platform. Map each one to an owner on your side; the vendor's controls do not cover you if you skip them.

A vendor that will not provide a report, or provides only a SOC 3, gets a security questionnaire and contract terms instead. The [Third-Party Compromise play](../incident-response/playbooks/mobile-insider-third-party/third-party-compromise.md) covers what happens when vendor controls fail.

### Vendor Remote Access (Suggested Checks)

A SOC report covers the vendor's systems. It says nothing about the access the vendor has to yours. Vendors and contractors who connect remotely (an HVAC monitoring company, a camera service, a consultant) are a common gap, because their accounts are created for one job and outlive it. These checks are suggestions; cite a requirement, such as the [CIS Safeguards in I.1](../appendices/i-security-control-frameworks.md#controls-5-and-6-account-and-access-control-management), for any finding they produce.

- [ ] **Inventory.** Every vendor account is on the account inventory with the vendor name, the person who uses it, the internal sponsor, and the contract it supports (CIS 5.1, 5.5).
- [ ] **One person per account.** Each vendor employee has a named account. A shared login for "the HVAC company" cannot show who connected.
- [ ] **MFA.** Remote access by vendors requires MFA, the same as for staff (CIS 6.4).
- [ ] **Scope.** Firewall rules or access groups limit each vendor to the systems in their contract. A marketing contractor has no route to the server room's control systems.
- [ ] **End date.** Each account has an expiry date that matches the contract and disables the account when it passes (CIS 6.2).
- [ ] **Dormancy.** Vendor accounts with no logon in 45 days are disabled (CIS 5.3).
- [ ] **Logging.** Vendor sessions are logged, and someone reviews them. A vendor connecting outside its maintenance window is a question to ask.
- [ ] **Review at contract end.** When a contract ends or renews, the sponsor confirms which accounts still need to exist.

Compare the firewall or VPN configuration with the vendor list as well as the account inventory. A remote access account that matches no current contract is a finding on its own.

## Auditor Ethics

The IIA Global Internal Audit Standards, effective January 9, 2025, put integrity, objectivity, and confidentiality at the base of the profession. In practice:

- **Independence.** Do not audit a control you designed, run, or managed in the past year. Disclose the conflict and hand the area to someone else.
- **Objectivity.** Report what the evidence shows. A finding does not get softer because the control owner is senior, a friend, or paying the invoice.
- **Confidentiality.** Use audit evidence only for the audit. Credentials, personal data, and vulnerability details seen during fieldwork stay in the workpapers.
- **Scope discipline.** Test only what the authorization covers, even when you see something interesting outside it. Report it as an observation.
- **Fraud and crime.** If evidence suggests fraud or a crime, stop expanding the test, protect the evidence per [Appendix M](../appendices/m-evidence-handling.md), and escalate to Legal. Do not interview a suspect on your own.
