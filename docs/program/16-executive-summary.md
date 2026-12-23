# 16. Executive Summary

This playbook is the security program for a small organization, written so that it also fits a well-run lab. It covers what to protect, how attacks are detected, what to do in the first 30 minutes of an incident, who decides what, and how the program measures whether it works.

## 16.1 Risk Posture Overview

The most likely incidents for an organization of this size are the ones the sources this playbook cites (Verizon DBIR 2023, FBI IC3 2022) put at the top: stolen passwords, phishing, business email compromise, and ransomware. The playbook is built around those. Every one of them has a written response, an owner, and an escalation path.

The program is strong on response and thinner on detection. When something is found, the team knows what to do. The risk is in how long it takes to find it. In IBM's 2026 breach study, organizations took an average of 247 days to identify and contain a breach; this playbook's target is under 24 hours for serious incidents, and that target has not yet been measured against real incidents.

## 16.2 Defensive Strengths

- **Response is written down before it is needed.** 40 incident playbooks share one six-phase structure, each with step-by-step procedures, detection triggers, escalation rules, and a checklist, and a one-page quick reference matrix tells responders what to do first and whom to call. All 40 plays are written to full depth.
- **Authority is settled in advance.** The Incident Response Policy lets the IR lead isolate systems and disable accounts immediately, without a meeting. Communication templates for executives, staff, customers, regulators, and law enforcement exist with approval chains and deadlines, including state breach notice deadlines.
- **Identity controls follow current guidance.** MFA on every account, phishing-resistant keys for administrators and email, long passwords with no forced expiration, and breached-password screening, matching NIST SP 800-63B-4.
- **Automation is bounded.** Enrichment and ticketing are automated; actions that are hard to undo stay with a person.
- **The program checks itself.** Five metrics have targets and owners, every serious incident gets a blameless review within 10 business days, and policies have annual review dates.

## 16.3 Key Improvement Areas

- **Detection on Linux and container hosts.** Windows endpoints have mature monitoring. Linux servers and container nodes, which run most services in a small environment, often lack audit rules and file integrity monitoring ([11.2](../defense/11-kill-chain-control-mapping.md#112-coverage-gaps)).
- **Encrypted command-and-control traffic.** Attackers hide in normal HTTPS. Catching them needs connection metadata analysis, which is not yet deployed.
- **Slow data theft.** Volume alerts catch large transfers but miss small daily ones.
- **The playbooks are untested.** Every play is written, but none has been run in a tabletop exercise or a real incident. Written procedures that have never been exercised usually fail at the handoffs: who calls whom, and who has the authority to act.
- **Internal networks trust each other by default.** A flat network, or VLANs without zone rules between them, lets one compromised phone, TV, or server reach every management interface.
- **No measured baseline.** The metrics are defined but not yet populated with real data.

## 16.4 Strategic Recommendations

1. **Run a ransomware tabletop exercise this quarter** and a BEC exercise the next, using the exercise to test the communication templates and the IR lead's isolation authority. Feed the findings into the plays through the lessons-learned process in Section 14.
2. **Close the Linux detection gap:** deploy audit rules and file integrity monitoring on every Linux and container host, and send container logs off the host.
3. **Collect connection metadata** at the network edge so encrypted command-and-control and slow exfiltration become visible without decrypting traffic.
4. **Start measuring.** Record detection, containment, and recovery times in every case from now on, so the first quarterly dashboard reports real numbers.
5. **Segment the internal network** with the zone model in [15.2](15-specialized-environments.md#152-lab-homelab-security): untrusted clients and IoT devices in their own zones, every management interface on a management network, storage reachable only from its clients, and internet-facing services in a DMZ. Turn off UPnP on the gateway, and put MFA on every hypervisor and network console.
