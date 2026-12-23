# Assessment & Audit: Overview

This section covers how to assess or audit an environment against a set of requirements and how to report what you find. It applies to an internal review of your own systems, an external audit of an organization, and a review of a vendor's audit report. The incident plays in [Section 10](../incident-response/10-incident-response-playbooks.md) answer "something is wrong, what do we do now." This section answers "do our controls meet the requirement, and how do we prove it."

## Where It Connects

- **Control sets** come from [Appendix I](../appendices/i-security-control-frameworks.md). An audit needs criteria, and those frameworks are where most criteria come from. For access control assessments, I.1 lists every CIS Control 5 and 6 Safeguard with the evidence to request.
- **Finding severity** uses the same impact × likelihood scale as incidents, from [Appendix B](../appendices/b-severity-impact-matrix.md), so a finding and an incident rated High mean the same thing to leadership.
- **Risk decisions** go in the [risk register](risk-assessment.md#risk-register): a finding management chooses not to fix becomes an accepted risk with an owner and a review date.
- **Policies** in [Section 13](../program/13-policies-and-organizational-integration.md) are the internal criteria. A policy that nobody audits is a statement of intent.
- **Evidence collection** in the lab uses the read-only scripts in `tools/audit/` (see the Self-Audit Toolkit README in that folder). The worked example in [Findings & Reporting](findings-and-reporting.md#writing-a-finding) shows a finding written from that evidence.
- **Evidence for court** follows [Appendix M](../appendices/m-evidence-handling.md). Audit evidence has a lower bar, but an audit that uncovers fraud or a crime turns into an investigation, and the evidence has to survive that change.

## Pages

| Page | Covers |
|---|---|
| [Audits, Assessments & Tests](assessment-types.md) | Audit vs. assessment vs. scan vs. penetration test; standards, frameworks, and the policy hierarchy; internal and external compliance; the seven domains as a scoping model |
| [Audit Engagement Runbook](audit-engagement.md) | The annual risk-based audit plan, planning and scope, RACI, evidence methods and sampling, a suggested physical walkthrough checklist, control evaluation (including positive controls for negative tests), a compliance assessment worksheet, IT general controls, follow-up, third-party (SOC) report review, suggested vendor remote access checks, auditor ethics |
| [Audit Readiness](audit-readiness.md) | The auditee side: criteria mapping, scope, self-assessment and known-issues list, evidence package, auditor access, fieldwork and follow-up |
| [Findings & Reporting](findings-and-reporting.md) | The five-part finding, a worked example, deficiency, significant deficiency, and material weakness, report structure, executive summary template, a suggested results-by-cause chart, presenting to non-technical audiences |
| [Risk Assessment & Risk Register](risk-assessment.md) | NIST SP 800-30 four-step method and rating tables, SP 800-39 risk responses, quantitative risk (SLE, ARO, ALE, control value), a risk register template, and a worked example |
| [Audit & Compliance Glossary](glossary.md) | Terms used in this section, with definitions checked against the source standards |
