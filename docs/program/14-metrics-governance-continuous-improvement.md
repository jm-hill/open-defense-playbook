# 14. Metrics, Governance, and Continuous Improvement

Section 14 owns the metric definitions, targets, and data sources for this playbook. [Appendix G](../appendices/g-continuous-improvement-metrics.md) is a one-page quick reference that points back here, so a target changes in one place only.

The metrics are deliberately few. Each one has to answer a question someone will act on: are we finding intrusions fast enough, are we stopping them fast enough, are we closing the holes they use, and do we still know how to run the plays. IBM's 2026 *Cost of a Data Breach Report* puts the average time to identify and contain a breach at 247 days, with an average cost of $11.5 million in the United States. Those figures are the baseline these targets are set against.

## Key Metrics

Times are measured per incident and reported as the median for the quarter, with the worst case listed beside it. A mean lets one long-dwell incident hide behind ten quick ones, or the reverse.

| Metric | Definition | Target | Data Source | Owner |
|---|---|---|---|---|
| MTTD (Mean Time to Detect) | Time from the earliest attacker activity found during investigation to the first alert or report that opened the case | High/Critical: under 24 hours. All incidents: under 7 days | Case record: "first malicious activity" timestamp from the forensic timeline, and case-open timestamp from the ticketing system | SOC lead |
| MTTC (Mean Time to Contain) | Time from case open to the containment action that stopped spread or exposure (host isolated, account disabled, traffic blocked) | Critical: under 4 hours. High: under 24 hours | Case record: containment timestamp logged by the analyst or the SOAR action log | IR lead |
| MTTR (Mean Time to Recover) | Time from containment to affected services restored and validated under enhanced monitoring | Within the recovery time objective set for each service in the business continuity plan | Case record and change tickets for the restore | IT operations manager |
| Patch SLAs | Percentage of vulnerabilities remediated within their deadline. Deadlines: CISA KEV entries on internet-facing systems, 7 days; other KEV entries and CVSS Critical, 15 days; CVSS High, 30 days; Medium, 90 days | 95% of Critical and KEV within deadline; 90% of High | Vulnerability scanner (OpenVAS, Nessus) compared with patch management records | Vulnerability management lead |
| Playbook exercise cadence | Number of plays exercised in a tabletop or live drill during the year, and percentage of exercise findings closed within 90 days | Every play in the [Quick Reference Matrix](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix) at least once every two years; Ransomware, BEC, and Large-Scale Compromise every year; 80% of findings closed | Exercise after-action reports and the findings tracker | CISO |

The 7-day KEV deadline was set to be tighter than CISA Binding Operational Directive 22-01, which gave federal civilian agencies two weeks for catalog entries with a CVE ID assigned in 2021 or later and six months for older ones. Since June 2026, new KEV entries cite BOD 26-04 and most carry a due date 3 days after they are added ([J.13](../appendices/j-application-security-reference.md#the-kev-catalog)).

> **Note:** Decide for your organization whether the Emergency SLA should follow the BOD 26-04 due dates (see J.13). A small organization's internet-facing systems are few enough that a week is achievable, and KEV entries are by definition already being exploited.

## 14.1 Lessons Learned Process

- Post-incident review
- Control refinement
- Training updates

The IR lead schedules a post-incident review within 10 business days of closing every High or Critical incident and every incident that missed an MTTD or MTTC target. Medium incidents are reviewed in a monthly batch. Low incidents are counted but not reviewed unless the same category ([Appendix B.4](../appendices/b-severity-impact-matrix.md#b4-incident-classification)) recurs three times in a quarter.

Attendance: the IR lead (facilitator), the analysts who worked the case, the owner of each affected system, and Legal or HR if they were involved. Executives get the written output (the [post-incident report](../appendices/communications/post-incident-report.md)), not a seat, so that people describe what happened and not what sounds good.

The review is blameless and works from the case timeline. It answers five questions in writing:

1. What happened, in order, with timestamps?
2. Where did detection first have a chance to fire, and did it?
3. What slowed containment?
4. What would have prevented the incident entirely?
5. What did the playbook say to do, and was it right?

The answer to question 4 sets the incident's root cause in [Appendix B.4](../appendices/b-severity-impact-matrix.md#b4-incident-classification). Correct the category there too if the review changed it.

Each finding becomes a tracked action with an owner and a due date, filed in one of three places:

- **Control refinement:** a detection rule, firewall change, or configuration fix goes to the change management queue. Detection gaps also update the [11.2 coverage gaps](../defense/11-kill-chain-control-mapping.md#112-coverage-gaps) list.
- **Playbook update:** a wrong or missing step is corrected in the relevant play in Section 10, and the change is noted in the play's commit history.
- **Training update:** a gap in what staff knew goes to the security awareness owner for the next quarterly training cycle, or sooner if the gap was exploited.

Open actions are reviewed monthly until closed. The percentage closed within 90 days is reported on the dashboard below.

## 14.2 Metrics Dashboard

The quarterly view fits on one page so that it can go to leadership unchanged. The mockup below uses illustrative values to show the layout; it does not report real data.

![KPI dashboard mockup with illustrative values: tiles for median MTTD, MTTC, and MTTR against target, a bar chart of patch SLA compliance by severity against the target line, a quarterly trend of incidents by severity, and a gauge of playbook exercise coverage and lessons-learned actions closed.](../assets/images/kpi-dashboard.png)
