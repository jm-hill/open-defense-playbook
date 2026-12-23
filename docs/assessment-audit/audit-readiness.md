# Audit Readiness

The [Audit Engagement Runbook](audit-engagement.md) is written for the auditor. This page is for the other side of the table: the security analyst at an organization that an outside party is about to audit. The auditor will follow an audit program built on the five ISACA steps in [Phase 1](audit-engagement.md#phase-1-plan-and-scope). Preparation works through the same steps from the auditee's side, so nothing in the auditor's program comes as a surprise.

## Before Fieldwork

### Subject, Objective, and Criteria

The engagement letter or audit plan usually sets the subject and objective. Read it for the criteria.

1. Get the engagement letter and read the subject, objective, and criteria.
2. Ask the auditor for their audit program or request list if they will share it.
3. Map each criterion to the internal policy or control that meets it.
4. Record every criterion with no internal policy behind it. Those are the first likely findings.

### Scope

Most small organizations cannot say what is inside the audit's limits. The auditor will find out during fieldwork; find out first.

1. Update the asset inventory: hosts, applications, cloud accounts, and data stores.
2. Update the network diagram to match the current firewall rules.
3. Mark each system that stores, processes, or transmits data the criteria cover.
4. Trace connections from in-scope systems to everything else. A shared file server or admin workstation that touches an in-scope system is in scope.
5. Write the out-of-scope list with one reason per item, and agree it with the auditor before fieldwork.

### Self-Assessment and Known Issues

Run the auditor's likely tests before the auditor does. For access control criteria, the CIS Control 5 and 6 table in [Appendix I.1](../appendices/i-security-control-frameworks.md#controls-5-and-6-account-and-access-control-management) lists the evidence to check.

1. Test each mapped control against its criterion, with the same methods an auditor uses ([examine, interview, test](audit-engagement.md#phase-2-collect-evidence)).
2. Fix gaps that take less time than documenting them, such as disabling dormant accounts.
3. Log every gap you cannot fix before fieldwork on a known-issues list.
4. Give each known issue an owner, a planned fix, and a target date.
5. Get management to approve the known-issues list.

A gap the organization already found, rated, and scheduled shows a working control process. The auditor still reports it, but the management response is already written and the finding does not suggest the organization was unaware.

### Evidence Package

Pull standard evidence ahead of time, dated and labeled with the criterion it supports. Take it straight from the system and record how it was produced, so the auditor can trust it or reproduce it.

| Evidence | Source | Supports |
|---|---|---|
| Asset inventory and network diagram | Inventory tool, diagram file | Scope; CIS 1, 2 |
| Account export with last logon dates and group memberships | Directory or identity provider | CIS 5.1, 5.3, 5.4 |
| Service account inventory with owners | Directory, service account register | CIS 5.5 |
| MFA enforcement settings and enrollment report | Identity provider, VPN, admin consoles | CIS 6.3, 6.4, 6.5 |
| Joiner, mover, and leaver tickets for the audit period | Ticketing system, HR records | CIS 6.1, 6.2 |
| Firewall rule export and last rule review | Firewall management console | Network segmentation criteria |
| Patch and vulnerability scan reports | Patch management tool, scanner | Vulnerability management criteria |
| Change tickets for the audit period | Ticketing or change system | Change management criteria |
| Policies with owner, approval date, and review date | Policy library ([Section 13](../program/13-policies-and-organizational-integration.md)) | Every criterion that cites a policy |
| Backup job history and the last restore test | Backup system | Recovery criteria; CIS 11 |
| Prior audit findings and their status | Last audit report, finding tracker | Follow-up on earlier findings |

### People and Access

1. Name one audit coordinator to receive every request and track every response.
2. List the control owners the auditor will interview, and tell each one the date and topic.
3. Brief interviewees to describe the process as it runs, and to say "I don't know, I'll find out" when that is true.
4. Create auditor accounts that are read-only, require MFA, and expire when fieldwork ends.
5. Log auditor account activity like any other privileged access.
6. Agree on how evidence moves: an access-controlled share, never email attachments with sensitive data.

## During Fieldwork

- Route every request through the coordinator and log it with the date asked, date answered, and what was provided. The log settles any later dispute about what the auditor received.
- Answer the question asked, accurately. Do not guess; a wrong answer corrected later costs more credibility than a delayed answer.
- Never change a control's configuration during fieldwork to hide a gap. That is misrepresentation, and the change log shows it.
- Ask the auditor to raise suspected findings as they come up. A finding discussed early can be checked for factual errors before it reaches the draft report.

## After Fieldwork

1. Check every draft finding for factual accuracy and send corrections with evidence.
2. Write a management response for each finding: agree or disagree, the planned action, the owner, and the date.
3. For each finding, search the whole environment for other systems with the same cause.
    > Suggested practice. An auditor tests a sample, so a finding shows one place a cause appears. In a published case study of a failed audit, the auditor reported three issues (an IIS flaw exposing database credentials, default SNMP community strings, and local administrator accounts with no password). The internal team's search for the same causes found anonymous FTP with write access, users with local administrator rights, stale accounts, and a share open to everyone that held student records protected under FERPA. Add each new instance to the same finding.
4. Add every finding to the finding tracker and the risk register.
5. Close each finding with evidence the next auditor can verify ([Phase 4](audit-engagement.md#phase-4-report-and-follow-up)).
