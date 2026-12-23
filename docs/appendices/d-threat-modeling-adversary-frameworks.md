# Appendix D: Threat Modeling & Adversary Frameworks

These frameworks inform detection logic, playbook design, and post-incident analysis.

## D.1 STRIDE

- Used during system design and architecture reviews

- Identifies Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege risks

## D.2 Cyber Kill Chain (Lockheed Martin)

- Models attacker progression from reconnaissance through actions on objectives

- Useful for:

  - Detection planning

  - SOC workflows

  - Disrupting adversary activity mid-attack

## D.3 MITRE ATT&CK

- Reference framework for adversary tactics, techniques, and procedures (TTPs)

- Used for:

  - Threat hunting

  - Detection validation

  - Post-incident mapping

- Each playbook has an ATT&CK Mapping section, and [Appendix L](l-attack-coverage.md) collects them by tactic. Both are generated from `tools/attack/mappings.yml` against ATT&CK v20.

## D.4 Incident Taxonomy (Howard and Longstaff)

- Seven fields that describe one incident: attackers, tools, vulnerability, action, target, unauthorized result, objective

- The fields nest. An action on a target is an **event**. A tool exploiting a vulnerability to cause an event with an unauthorized result is an **attack**. One or more attacks by the same attackers for the same objective is an **incident**.

- Used for:

  - Post-incident reviews ([14.1](../program/14-metrics-governance-continuous-improvement.md#141-lessons-learned-process))

  - Comparing incidents over time

  - Breaking down a published breach to find the control that would have interrupted it

Template, filled in for the 2013 Target breach as analyzed by Shu, Tian, Ciambrone, and Yao:

| Field | Question | Example |
|---|---|---|
| Attackers | Who acted? | A criminal group |
| Tools | What did they use? | Credentials stolen from an HVAC vendor; RAM-scraping point-of-sale malware (BlackPOS); internal servers used to stage stolen data |
| Vulnerability | What weakness let the tools work? | Vendor access that reached the payment network; weak segmentation; malware alerts that were not acted on |
| Action | What was done? | Malware installed on point-of-sale terminals read card data from memory and copied it out |
| Target | What was acted on? | Point-of-sale terminals and the card and customer data passing through them |
| Unauthorized result | What did the attackers gain or cause? | Disclosure of 40 million card numbers and 70 million customer records |
| Objective | Why? | Financial gain from selling the card data |

Read the Vulnerability row as the list of controls to check in your own environment. Here it points to the [Third-Party Compromise](../incident-response/playbooks/mobile-insider-third-party/third-party-compromise.md) play, [7.1 Segmentation and VLANs](../defense/07-network-and-system-protection.md#segmentation-and-vlans), and alert triage in [Section 8](../defense/08-monitoring-detection-and-logging.md).
