# 7. Network & System Protection

Network and system protection controls form the technical backbone of an organization’s defensive posture. These controls are designed to prevent unauthorized access, detect malicious activity, and limit the impact of successful compromises. Effective protection relies on layering multiple controls rather than depending on any single technology.

## 7.1 Network Protection Technologies

Network protections focus on controlling and monitoring traffic as it moves between systems, networks, and trust zones.

### Firewalls (Stateful and Next-Generation)

Firewalls enforce security policy by allowing or denying traffic based on defined rules. Stateful firewalls track connection state to make more informed decisions, while next-generation firewalls (NGFWs) extend this capability with application awareness, deep packet inspection, and integrated threat intelligence. Firewalls serve as the primary boundary defense between trusted and untrusted networks.

### Intrusion Detection and Prevention Systems (IDS/IPS)

IDS solutions monitor network traffic for suspicious patterns and known attack signatures, generating alerts for investigation. IPS systems extend this capability by actively blocking or mitigating detected threats. These tools are most effective when tuned to the environment to reduce false positives and integrated with logging and monitoring platforms.

### Segmentation and VLANs

Network segmentation limits lateral movement by separating systems into logical zones based on function, sensitivity, or trust level. VLANs and routing controls reduce the attack surface by ensuring that compromise of one segment does not automatically expose others. Segmentation is especially critical for isolating management networks, sensitive data stores, and infrastructure services.

## 7.2 Endpoint & Server Protection

Endpoints and servers are frequent targets for attackers and must be protected even when network defenses are bypassed.

### Host-Based Firewalls

Host-based firewalls enforce traffic rules directly on endpoints and servers, providing protection regardless of network location. These controls help prevent unauthorized inbound connections and limit outbound communication from compromised hosts.

### Endpoint Detection and Response (EDR)

EDR solutions provide visibility into endpoint behavior, enabling detection of malicious activity such as privilege escalation, persistence mechanisms, and lateral movement. EDR tools support rapid containment actions, such as isolating a host from the network, which is critical during incident response.

### Hardening and Patching

System hardening reduces the attack surface by disabling unnecessary services, enforcing secure configurations, and applying baseline security settings. Regular patching addresses known vulnerabilities and remains one of the most effective defenses against exploitation. Configuration management and change control are essential to ensure consistency and prevent drift.

## 7.3 Mobile & Emerging Technology Protection

Mobile devices and emerging technologies introduce additional risk due to their mobility, diversity, and often limited visibility.

### Mobile Device Management (MDM)

MDM platforms enforce security policies on mobile devices, including encryption requirements, application controls, remote wipe capabilities, and compliance monitoring. These tools are essential for maintaining visibility and control over mobile endpoints. When a device is lost or stolen, the [Lost or Stolen Device play](../incident-response/playbooks/mobile-insider-third-party/lost-stolen-device.md) gives the order of MDM actions, including why a BitLocker laptop gets a wipe and never a retire.

### Bring Your Own Device (BYOD) Controls

BYOD environments require clear policy enforcement to balance usability and security. Controls may include device registration, conditional access, data separation, and restrictions on access to sensitive systems. BYOD policies should assume partial trust and limit exposure accordingly. Network placement is part of that: personal devices join a separate wireless network with no route to internal servers, and reach organization data only through managed applications ([13.2](../program/13-policies-and-organizational-integration.md#132-byod-policy)).

### Bluetooth and IoT Risks

Bluetooth-enabled devices and IoT systems often lack strong security controls and are frequent targets for exploitation. Risks include unauthorized pairing, weak authentication, and unpatched firmware. Network isolation, inventory tracking, and continuous monitoring are key strategies for managing these technologies safely.

![Layered network defense: traffic between the internet and the organization passes a perimeter firewall that denies inbound traffic by default and filters outbound traffic, then an IDS/IPS that inspects what the firewall allows. Only the DMZ (public web, mail relay) accepts inbound connections, for published services. The guest and BYOD network and the IoT network have outbound internet access only. The internal zones accept no inbound connections from the internet; inside them, internal firewall rules and VLANs separate the user network (managed devices), the management network (admin interfaces only), and the server network (host firewall, EDR, hardening, patching), and users reach servers on allowed ports only.](../assets/images/layered-network-defense.png)
