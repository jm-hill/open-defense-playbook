# 2. Core Security Principles

The following core security principles form the conceptual foundation for all defensive strategies, technologies, and response procedures described in this playbook. These principles guide system design, operational decisions, and incident response actions across all environments referenced.

## 2.1 CIA Triad

The CIA Triad represents the three primary objectives of information security and serves as a baseline model for evaluating risk and defensive effectiveness.

- **Confidentiality** ensures that information is accessible only to authorized users, processes, or systems. Controls such as access management, encryption, authentication mechanisms, and network segmentation are used to prevent unauthorized disclosure of sensitive data. In practice, confidentiality failures often result from weak access controls, credential compromise, or excessive privilege.

- **Integrity** focuses on maintaining the accuracy, consistency, and trustworthiness of data and systems. This includes preventing unauthorized modification, deletion, or manipulation of information. Integrity is enforced through mechanisms such as hashing, digital signatures, file integrity monitoring, change management processes, and logging. Loss of integrity can undermine operational trust even if data remains confidential.

- **Availability** ensures that systems, services, and data remain accessible and functional when needed. High availability is supported through redundancy, fault tolerance, backup strategies, patch management, and resilience planning. Availability attacks, such as denial-of-service or ransomware incidents, can have immediate operational and business impacts even when confidentiality and integrity are preserved.

## 2.2 Fundamental Security Design Principles (FSDPs)

Fundamental Security Design Principles guide how security controls are implemented and how systems are architected to reduce risk over time. The list below combines two sets: the cybersecurity first principles taught in the NSA-backed GenCyber program, and the design principles Saltzer and Schroeder published in 1975, which most textbooks still teach. Where the two sets use different names for the same idea, the entry gives both.

### Least Privilege

Users, applications, and systems should be granted only the minimum level of access required to perform their intended functions. Limiting privileges reduces the impact of credential compromise and insider threats.

### Defense in Depth (Layering)

Security controls should be layered so that the failure of a single control does not result in total compromise. This includes combining technical, administrative, and physical controls across network, endpoint, application, and data layers.

### Fail-Safe Defaults

Systems should default to a secure state when failures occur. Access should be denied unless explicitly granted, and errors should not expose sensitive functionality or data.

### Separation of Duties (Separation of Privilege)

Critical tasks and privileges should be divided among multiple roles or systems to prevent abuse or accidental misuse. This principle reduces the risk of single points of failure and insider abuse. Saltzer and Schroeder state it for mechanisms: a protection that needs two independent conditions (two keys, two approvals, a password and a hardware token) is stronger than one that needs a single condition.

### Economy of Mechanism (Simplicity)

Security mechanisms should be as simple as possible while still achieving their objectives. Simpler designs are easier to understand, maintain, audit, and secure, reducing the likelihood of configuration errors.

### Complete Mediation

Every access to every object is checked against the access policy, every time. A decision made at login is not reused for the rest of the session. An application firewall that validates each request and an egress filter that inspects each outbound transfer are complete mediation; a network that trusts any traffic already inside the perimeter is its absence.

### Isolation

Processes, systems, and networks run in separate spaces so that a failure or compromise in one cannot reach the others. VLANs, virtual machines, containers, and a dedicated management network are isolation at different layers.

### Minimize Trust Surface

Reduce how much one component depends on the reliability of another. Each trusted device, account, vendor connection, or synchronization path is a place where someone else's failure becomes yours. Allowing cloud storage sync only from managed devices is a smaller trust surface than allowing it from any device a user signs in on.

### Encapsulation

A resource can be used only through the interface it was designed to offer. A database reached only through the application's service account, and data that a DLP agent prevents from being copied outside its approved application, are both encapsulated.

### Modularity

Build systems from small components with defined boundaries, so one component can be restricted, replaced, or patched without changing the rest. Application allowlisting depends on it: execution control is one module with one policy.

### Domain Separation

Keep the parts of a system that enforce security apart from the parts they protect, and keep areas with different trust levels apart from each other. The operating system kernel runs in its own protected memory, so a user program cannot change it. A management network that user devices cannot reach applies the same idea at network scale ([15.2](../program/15-specialized-environments.md#152-lab-homelab-security) is a worked example).

### Abstraction

Give users and programs a simpler view of a resource that hides details they do not need. A user sees a file, not disk blocks; an administrator assigns a role, not hundreds of individual permissions. A smaller view is easier to protect and harder to misuse.

### Data Hiding (Information Hiding)

A component exposes only the data and operations other components need, and keeps the rest out of reach. An API that returns only the fields a caller is entitled to, and error messages that do not reveal internal paths or versions, are data hiding.

### Minimization

Run only what is needed: the fewest services, open ports, installed packages, accounts, and stored records. Each one removed is one fewer thing to patch, monitor, and lose in a breach. Data retention schedules apply minimization to data ([O.1](../appendices/o-privacy-law-reference.md#o1-fair-information-practice-principles)).

### Open Design

Security must not depend on keeping the design secret. Only keys and passwords are secret. Published algorithms such as AES have survived years of public attack; a home-made cipher whose strength depends on nobody reading the code has not. Open design does not require publishing internal network details; it means the controls still hold if an attacker learns them.

### Least Common Mechanism

Minimize the mechanisms that several users or tenants share, because each shared mechanism is a path from one to another. A shared service account, a shared temporary directory, or one database login used by every application lets a compromise of one user become a compromise of all.

### Psychological Acceptability (Least Astonishment)

A control that is hard to use gets bypassed, and a system that behaves unexpectedly leads people into mistakes. Make the secure way the easy way: single sign-on with MFA in place of many passwords, and warnings that appear only when they matter. A control that users work around protects nothing.

### Which CIA Objective Each Principle Protects

Each principle protects one or two objectives most directly. The reason column comes from the principle's definition above.

| Principle | Protects most | Reason |
|---|---|---|
| Least privilege | Confidentiality, integrity | A stolen or misused account can read and change only what its role needs |
| Defense in depth | All three | The failure of one control does not expose, corrupt, or stop the whole system |
| Fail-safe defaults | Confidentiality, integrity | A failure denies access. The cost is availability: a failed check blocks legitimate users too |
| Separation of duties | Integrity | No single person or system can both make and approve a critical change |
| Economy of mechanism | All three | A simple mechanism has fewer configuration errors to exploit or to break |
| Complete mediation | Confidentiality, integrity | Every access is checked, so a cached or skipped check cannot let a request through |
| Isolation | Integrity, availability | A compromise or failure stays inside its own system |
| Minimize trust surface | Confidentiality, availability | Fewer trusted devices, accounts, and connections means fewer places where another party's failure or compromise becomes yours |
| Encapsulation | Confidentiality | Data is reachable only through the interface that enforces the rules for it |
| Modularity | Availability, integrity | One component can be replaced or repaired without changing the others |
| Domain separation | Integrity | User programs and lower-trust networks cannot change the kernel or the management plane that enforce security |
| Abstraction | Integrity | A simpler view, such as a role in place of hundreds of permissions, leaves fewer settings to get wrong or misuse |
| Data hiding | Confidentiality | Callers get only the fields and operations they need, and error messages do not reveal internal paths or versions |
| Minimization | Confidentiality, availability | Fewer services, ports, accounts, and stored records leave less to exploit and less data to lose in a breach |
| Open design | Confidentiality | Only keys and passwords are secret, so the controls still hold when an attacker learns the design |
| Least common mechanism | Confidentiality, integrity | Fewer shared accounts, directories, and logins mean a compromise of one user does not reach the others |
| Psychological acceptability | All three | A control people can use is a control they do not bypass, and a bypassed control protects nothing |

### Mapping Controls to Principles

A control recommendation is easier to defend when it names the principle it applies and the CIA objective it protects. If no principle fits, question the control.

| Control | Principle | CIA objective |
|---|---|---|
| Lock workstation sessions after a period of inactivity | Defense in depth | Confidentiality |
| Allow only authorized software to execute | Fail-safe defaults, modularity | Integrity |
| Inventory administrative accounts with an automated tool | Least privilege | Integrity |
| Reapply configuration baselines on a schedule | Fail-safe defaults | Integrity |
| Encrypt the full disk on every mobile device | Defense in depth | Confidentiality |
| Permit only specific, approved USB storage devices | Least privilege | Integrity |
| Restrict stored information with access control lists based on business need | Least privilege, complete mediation | Confidentiality |
| Require MFA on every account, including those a third party manages | Defense in depth | Confidentiality |
| Block unauthorized outbound transfers at the network perimeter | Complete mediation | Confidentiality |
| Enforce access rules on copied data with host-based DLP | Encapsulation | Confidentiality |
| Run high-risk software on segregated systems | Isolation | Integrity |
| Validate application traffic with an application firewall | Complete mediation | Integrity |
| Allow cloud storage access only from managed devices, with MFA | Minimize trust surface | Confidentiality |

One control can apply two principles, and reasonable reviewers will sometimes pick different ones. The value is in writing the reasoning down. The same principles are applied to a certificate authority in [4.4](04-cryptography-and-data-protection.md#44-public-key-infrastructure-pki).

## 2.3 Systems Thinking

Systems thinking is the primary analytical lens used throughout this playbook to evaluate security design, operational practices, and incident response decisions. Modern environments are composed of interconnected systems, services, and dependencies that must be evaluated holistically rather than in isolation.

### Interdependencies

Systems often rely on shared infrastructure such as identity services, networking, storage, and logging platforms. A weakness, misconfiguration, or compromise in one component can affect multiple dependent systems, expanding the blast radius well beyond the original point of failure.

### Cascading Failures

Security incidents frequently propagate through trust relationships and shared services rather than remaining confined to a single asset. For example, a compromised endpoint may lead to credential theft, lateral movement, and eventual domain-wide or environment-wide impact. These cascading effects are often the result of interactions between otherwise well-functioning components.

Because security failures emerge from interactions between components rather than isolated defects, controls must be designed and evaluated in terms of their systemic impact. Improving one control in isolation can inadvertently increase overall risk if it creates bottlenecks, blind spots, or a false sense of security elsewhere in the system.

### Security as an Ecosystem

Effective security is the result of coordinated people, processes, and technology operating as a cohesive system. Monitoring, response, governance, training, and architectural design must reinforce one another to create resilience. No single tool, control, or policy is sufficient on its own.

Throughout this playbook, architectural choices, threat models, and response actions are assessed based on how they affect the security and resilience of the system as a whole, rather than the performance of any individual control.

![The 17 design principles in Section 2.2 grouped by what they do. Limit who can act: least privilege, complete mediation, fail-safe defaults, separation of duties, and minimize trust surface. Contain a failure: isolation, domain separation, defense in depth, least common mechanism, modularity, and encapsulation. Keep the system understandable: economy of mechanism, abstraction, data hiding, minimization, open design, and psychological acceptability. All 17 protect the CIA triad; the table above names the objective each one protects most.](../assets/images/design-principles.png)
