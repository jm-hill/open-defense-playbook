# Appendix A: Universal Incident Response Methodology (IRM) Template

This template is designed to be placed at the beginning of each incident-specific playbook. It provides a consistent structure that supports rapid execution during incidents while remaining flexible enough for different environments.

## A.1 Universal IRM Structure

**Scope & Objectives**

- Systems and environments covered (on-prem, cloud, hybrid, mobile)

- Incident types addressed

- Explicit exclusions (what this play does *not* cover)

**Detection Triggers**

- Alerts (SIEM, EDR, IDS/IPS)

- User reports

- Threat intelligence indicators

- Behavioral anomalies

**Workflow**

1.  Preparation

2.  Identification

3.  Containment

4.  Remediation

5.  Recovery

6.  Lessons Learned

**Checklist**

- [ ] Validate incident

- [ ] Preserve evidence

- [ ] Contain spread

- [ ] Eradicate root cause

- [ ] Restore services

- [ ] Document findings

**Escalation & Communications**

- SOC escalation path

- Executive and legal notification criteria

- External notification (CERT, regulators, law enforcement)

**Business Continuity Considerations**

- Partial vs full isolation

- Rollback options

- Acceptable downtime thresholds

**Automation Opportunities**

- Auto-isolation

- IOC enrichment

- Ticket generation

- Notification workflows

**Real-World Examples**

- One or two major, publicly documented incidents of this type
- For each: what happened, the CVE IDs with their CISA KEV status, the steps of the play that apply, and the after-action reports, advisories, or court records it comes from (full entries in the references)
