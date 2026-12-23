# <Incident Type> Response

**Category:** <10.x category name> (playbook section 10.x)  
**Lifecycle:** follows the six-phase model in [Section 9](../../09-incident-response-framework.md). Preparation is covered program-wide and is not repeated per play.

<!--
Copy this file to docs/incident-response/playbooks/<category>/<slug>.md.
Structure follows Appendix A (Universal IRM Template). Delete any comment blocks before committing.
Numbered steps in Identification, Containment, Remediation, and Recovery use Simplified Technical
English (ASD-STE100) structure: imperative, one instruction per step, 20 words or fewer. A reason or
detail goes in an indented note under the step (4 spaces), which the checker does not count:

1. Suspend the VM to disk.
    The hypervisor keeps the memory as evidence.

Run `python tools/check_playbook.py --verbose` to list steps that break the rule. Approved
STE terms (for example RUN for scripts and tools) are in tools/ste_glossary.json.
-->

## At a Glance

| Trigger / Indicator | First Response | Escalation Contact |
|---|---|---|
| <what tips you off> | <first action in the first 15–30 minutes> | <who gets the call> |

## Scope & Objectives

- Systems and environments covered (on-prem, cloud, hybrid, mobile)
- Explicit exclusions (what this play does *not* cover)

## Detection Triggers

- Alerts (SIEM, EDR, IDS/IPS)
- User reports
- Threat intelligence indicators
- Behavioral anomalies

## ATT&CK Mapping

<!-- Add the play to tools/attack/mappings.yml and run `python tools/attack_map.py`; it writes this section. -->

## Identification

- <validate, scope, classify, assess impact>
- Rate severity with [Appendix B](../../../appendices/b-severity-impact-matrix.md)

## Containment

- <short-term actions>
- <long-term actions>

## Remediation

- <remove artifacts, patch, correct root cause>

## Recovery

- <restore, validate, monitor>

## Lessons Learned

- <document IOCs, update detections and controls>

## Checklist

- [ ] Validate incident
- [ ] Preserve evidence
- [ ] Contain spread
- [ ] Eradicate root cause
- [ ] Restore services
- [ ] Document findings

## Escalation & Communications

- SOC escalation path
- Executive and legal notification criteria
- External notification (CERT, regulators, law enforcement)

## Business Continuity Considerations

- Partial vs full isolation
- Rollback options
- Acceptable downtime thresholds

## Automation Opportunities

- Auto-isolation
- IOC enrichment
- Ticket generation
- Notification workflows

## Real-World Examples

<!--
One or two major, publicly documented incidents of this type. For each:

**<Incident name> (<Month Year>).** Two or three sentences on what happened, from the sources.

- **CVE / KEV:** CVE-YYYY-NNNNN (CISA KEV, added YYYY-MM-DD; known ransomware use: Known/Unknown), or "No CVE".
- **Where this play applies:** the steps that match what responders did or needed.
- **Sources:** publisher and title of each after-action report, advisory, or court record. Add the full entry to docs/references.md under "Real-World Incident Sources".

Use only facts from sources you have read. Check KEV status in the current catalog.
-->

## Related

- [Quick Reference Matrix](../../10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix)
- [Appendix A: Universal IRM Template](../../../appendices/a-universal-irm-template.md)
- [Appendix B: Severity & Impact Matrix](../../../appendices/b-severity-impact-matrix.md)
