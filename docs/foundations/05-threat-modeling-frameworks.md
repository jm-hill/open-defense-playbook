# 5. Threat Modeling Frameworks

Threat modeling is a structured approach used to identify, analyze, and prioritize potential security threats before they are exploited. Rather than reacting to incidents after damage has occurred, threat modeling enables proactive defense by identifying likely attack paths, system weaknesses, and high-value targets early in the system lifecycle. It puts the defense-in-depth and systems-thinking principles from Section 2 into practice.

Threat modeling also supports risk-based decision-making. Not all threats carry the same likelihood or impact, and limited resources require organizations to focus defensive efforts where they matter most. By applying formal threat models, security practitioners can validate system designs, guide control selection, and ensure security measures align with real-world attacker behavior rather than hypothetical risks.

## 5.1 Purpose of Threat Modeling

### Proactive Defense

Threat modeling allows defenders to think like attackers and predict how systems might be abused. This helps identify vulnerabilities before they are exploited and enables security controls to be designed into systems rather than bolted on afterward.

### Risk Prioritization

By identifying assets, attack vectors, and potential impacts, threat modeling helps rank threats based on likelihood and severity. This supports informed decisions about where to apply controls, monitoring, and resources.

### Design Validation

Threat models are often used during system design or architectural reviews to validate assumptions. They help answer questions such as:

- What could go wrong?

- How could this system be misused?

- Are existing controls sufficient to mitigate realistic threats?

## 5.2 Models Used

- **STRIDE** is a classification-based threat modeling framework that focuses on identifying threats against system components. It categorizes threats into six types: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege. STRIDE is especially useful during system design and application architecture reviews, where components, data flows, and trust boundaries can be analyzed methodically.

- **Cyber Kill Chain** models attacks as a sequence of stages, from reconnaissance through actions on objectives. It is particularly valuable for incident response and detection engineering because it highlights where defenders can interrupt an attack. By mapping controls and tools to each phase, organizations can identify detection gaps and improve response capabilities.

- **MITRE ATT&CK (Reference Use)** is a comprehensive, behavior-based framework that catalogs real-world adversary tactics, techniques, and procedures (TTPs). While not a traditional “threat modeling” framework, it is used as a reference for understanding attacker behavior, building detection logic, and aligning defensive controls. ATT&CK is especially useful for threat hunting, SOC operations, and mapping incidents to known adversary behaviors.

- **Incident Taxonomy (Howard and Longstaff)** describes one incident as a sentence with seven parts: attackers use tools to exploit a vulnerability, performing an action on a target, to produce an unauthorized result that serves an objective. It was published in 1998 by Sandia National Laboratories with the CERT Coordination Center as a common vocabulary for incident records. It does not predict threats. Its use is describing an incident that already happened, your own or a published one, in a form that can be compared with others. [Appendix D.4](../appendices/d-threat-modeling-adversary-frameworks.md#d4-incident-taxonomy-howard-and-longstaff) has the template and a worked example.

## 5.3 Model Selection Guidance

- **When to Use STRIDE**

  - STRIDE is best used during system design, application development, or architecture reviews. It is effective when you have clear diagrams of system components, data flows, and trust boundaries, and need to systematically identify what could go wrong at each point.

- **When to Use the Cyber Kill Chain**

  - The Cyber Kill Chain is most effective for incident response, detection planning, and security operations. It helps defenders understand attacker progression and identify where controls can detect, disrupt, or stop an attack already in motion.

- **When to Use the Incident Taxonomy**

  - Use it in the lessons-learned phase and when studying a published breach. Filling in the seven fields forces a statement of which vulnerability was exploited and what the attacker was after, and a set of completed rows shows which vulnerabilities and targets recur.

- **When to Combine Models**

  - In practice, combining models provides the strongest coverage. STRIDE can be used to identify design-level weaknesses, while the Cyber Kill Chain helps evaluate how those weaknesses might be exploited over time. MITRE ATT&CK can then be used to map real-world adversary behaviors to those weaknesses and validate detection and response capabilities.

### Model Selection at a Glance

| Model | Use it when | What you need first | What you get |
|---|---|---|---|
| STRIDE | Designing a system or reviewing its architecture | A data flow diagram with components, data flows, and trust boundaries | A list of threats per component, by type |
| Cyber Kill Chain | Planning detection or responding to an attack in progress | The stages of the attack that you can see | The stage where each control can detect or stop the attacker |
| MITRE ATT&CK | Building detections, hunting, or mapping what an attacker did | Logs or a report of attacker behavior | Techniques with known detections and mitigations |
| Incident Taxonomy | Writing the lessons learned or studying a published breach | The facts of one incident | Seven fields that show which vulnerability was used and what the attacker wanted |
