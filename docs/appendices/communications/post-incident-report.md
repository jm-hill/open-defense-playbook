# Post-Incident Report

**Audience:** Executives, the owners of the affected systems, and the auditors or insurers who ask for it later  
**Approver:** IR lead (content); CISO before distribution; Legal first when [N.7](../n-us-legal-considerations.md#n7-privilege-for-incident-response-work) applies  
**Channel:** One document in the case record, sent to a named distribution list. Marked privileged and confidential at Legal's direction.

The executive summary reports an incident while it is open. This report closes it. It is written after the post-incident review in [14.1](../../program/14-metrics-governance-continuous-improvement.md#141-lessons-learned-process), from the review's written answers and the case timeline, and it is the document people read a year later to learn what happened. NIST SP 800-61 Rev. 3 asks for lessons learned to feed improvement across every CSF Function; this outline is the playbook's own.

## Template

1. **Summary (five sentences or fewer):** What happened, when it was detected and contained, what it affected, what it cost, and whether anything is still open. Write it for a reader who reads nothing else.
2. **Classification:** Category, root cause, and final severity from [Appendix B.4](../b-severity-impact-matrix.md#b4-incident-classification), and any change in severity during the incident with the reason.
3. **Timeline:** The key events in UTC with local time beside them: first attacker activity, first detection opportunity, detection, escalation, containment, eradication, recovery, and closure. The full timeline stays in the case file.
4. **Scope and impact:** Systems, accounts, and data affected; people affected and how many; service downtime; direct cost and estimated total cost. Mark each figure confirmed or estimated.
5. **Response:** What was done in each phase, what worked, and what slowed the response. Use the review's answers to questions 2 and 3 in 14.1.
6. **Notifications:** Each notice sent (regulator, customers, law enforcement, insurer), with the deadline and the date sent.
7. **Actions:** Each finding as an action with an owner, a due date, and where it is tracked (change queue, playbook update, training). Include the controls that would have prevented the incident (review question 4).
8. **Technical appendix:** Indicators, affected hosts, tools found, and the detection rules added. Keep it separate so the report body can go to readers who should not receive indicators.

## Notes

**Timing.** Draft within five business days of the review; final within ten. For incidents with a legal or regulatory track, Legal sets the timing and the distribution.

**Rules.**

- Use the same figures as the notifications sent during the incident. Where a figure changed, say what changed and why.
- Name roles, not people, in the response narrative. The review is blameless, and the report repeats it.
- Write "confirmed," "likely," or "not known" next to every finding that is less than confirmed. [Appendix E](../e-threat-intelligence-sources.md#grading-sources-and-confidence) gives the likelihood terms.
- Do not put indicators in the body. Executives and insurers forward reports.
