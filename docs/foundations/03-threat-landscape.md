# 3. Threat Landscape Overview

Understanding the threat landscape is essential for effective defensive planning and incident response. Different threat actors vary significantly in motivation, capability, resources, and persistence. This section provides a structured overview of common threat actor types and the motivations that drive their behavior.

## 3.1 Threat Actor Types

- **Script Kiddies** are low-skill attackers who rely on publicly available tools, exploits, and tutorials rather than developing their own capabilities. While generally unsophisticated, they can still cause meaningful disruption by exploiting unpatched vulnerabilities or misconfigured systems. Their attacks are often opportunistic rather than targeted.

- **Cybercriminals** are financially motivated actors who engage in activities such as ransomware deployment, fraud, data theft, and extortion. These actors range from loosely organized individuals to highly structured criminal enterprises. They often leverage phishing, credential theft, and malware-as-a-service platforms to scale their operations.

- **Hacktivists** conduct attacks to promote political, ideological, or social causes. Their activities may include website defacement, data leaks, denial-of-service attacks, and doxxing. While technical sophistication varies, hacktivist attacks often aim for public visibility and reputational damage rather than long-term persistence.

- **Insider Threats** originate from individuals with legitimate access to systems, such as employees, contractors, or partners. These threats may be malicious (intentional abuse) or unintentional (accidental exposure or misconfiguration). Insider threats are particularly dangerous because they bypass many perimeter-based controls.

- **Nation-State / Advanced Persistent Threats (APTs)** are highly skilled, well-funded, and persistent adversaries typically motivated by espionage, strategic advantage, or geopolitical objectives. APTs employ advanced techniques such as zero-day exploits, supply chain compromise, and long-term stealthy persistence. Their operations often span months or years.

## 3.2 Motivation and Capability Matrix

Threat actors can be further analyzed by examining their primary motivations and technical capabilities. Understanding this relationship helps prioritize defensive controls and response strategies. Most real-world incidents involve hybrid motivations, reinforcing the need for layered controls rather than single-scenario defenses.

### Financial Motivation

Common among cybercriminals, financial motivation drives attacks such as ransomware, fraud, and data resale. These attacks prioritize speed, scalability, and monetization.

### Political Motivation

Hacktivists and some nation-state actors engage in politically motivated attacks to influence public opinion, disrupt adversaries, or promote ideological goals.

### Espionage Motivation

Espionage-driven attacks focus on long-term access and data exfiltration rather than immediate disruption. Nation-state actors commonly pursue intellectual property, strategic intelligence, or sensitive communications.

### Disruption Motivation

Disruption-oriented attacks aim to degrade availability, trust, or operational continuity. These may include denial-of-service attacks, destructive malware, or infrastructure sabotage.

By correlating motivation with capability, defenders can better predict likely attack paths and align controls with realistic threat scenarios rather than theoretical extremes.

### Threat Actors at a Glance

The rows run from the lowest to the highest sophistication. The motivations and the sophistication ranking come from the Canadian Centre for Cyber Security's *An Introduction to the Cyber Threat Environment*, which also lists terrorist groups (ideological violence, low sophistication) as a sixth type.

| Actor | Primary motivation | Sophistication | Typical activity | Plays to start from |
|---|---|---|---|---|
| Script kiddies (the Cyber Centre's "thrill-seekers") | Satisfaction | Low: widely available tools that need little skill | Opportunistic scans and public exploits against unpatched or misconfigured systems | [Critical Vulnerability Prioritization](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md), [Malicious Network Behavior](../incident-response/playbooks/network/malicious-network-behavior.md) |
| Hacktivists | Ideology | Generally low: widely available tools | Defacement, data leaks, denial of service, doxxing, for public visibility | [Website Defacement](../incident-response/playbooks/web-data-integrity/website-defacement.md), [DDoS](../incident-response/playbooks/network/ddos-attack.md), [Information Leakage](../incident-response/playbooks/web-data-integrity/information-leakage.md) |
| Insider threats | Discontent, or none (an accident) | Varies; the danger is access inside the perimeter | Abuse of legitimate access, data theft, accidental exposure | [Insider Abuse](../incident-response/playbooks/mobile-insider-third-party/insider-abuse.md), [Information Leakage](../incident-response/playbooks/web-data-integrity/information-leakage.md) |
| Cybercriminals | Financial gain | Low to high; organized groups have planning and support functions | Ransomware, fraud, business email compromise, data theft and extortion | [Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md), [BEC](../incident-response/playbooks/social-engineering-email/business-email-compromise-bec.md), [Identity Provider Compromise](../incident-response/playbooks/identity-access/identity-provider-compromise.md) |
| Nation-state / APT | Geopolitical advantage | Highest: dedicated resources and campaigns that last months or years | Espionage, prepositioning on critical systems, supply chain compromise | [Large-Scale Compromise](../incident-response/playbooks/network/large-scale-compromise.md), [Third-Party Compromise](../incident-response/playbooks/mobile-insider-third-party/third-party-compromise.md) |
