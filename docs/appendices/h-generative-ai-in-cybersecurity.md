# Appendix H: Use and Misuse of Generative AI in Cybersecurity

## H.1 Purpose and Scope

This appendix documents the legitimate use, misuse, and emerging risks associated with Generative Artificial Intelligence (GenAI), including Large Language Models (LLMs), within cybersecurity operations.

It is intended as a **reference and risk-awareness section**, not a primary operational dependency. GenAI tools may augment analyst workflows but must not replace human judgment, verification, or established security controls.

## H.2 Legitimate Uses of GenAI in Cybersecurity

When used responsibly, GenAI can provide value in the following areas:

- **Documentation assistance**

  - Drafting policies, playbooks, and procedural templates

- **Analyst augmentation**

  - Summarizing alerts, logs, or threat reports for human review

- **Education and training**

  - Explaining technical concepts and attack patterns

- **Code and configuration review**

  - Identifying potential logic errors or insecure patterns (with validation)

**Key principle:**  
GenAI output should be treated as *untrusted input* until verified.

## H.3 Indicators of AI Involvement in Attacks or Artifacts

GenAI usage may leave subtle indicators in both benign and malicious contexts.

Possible Indicators:

- Unnaturally consistent grammar and tone across phishing or scam campaigns

- Overly verbose or generic technical explanations lacking contextual nuance

- Repetition of common LLM phrasing patterns

- Hallucinated references or incorrect technical details presented confidently

- Code samples that compile but contain logical or security flaws

These indicators alone are not proof but may warrant additional scrutiny.

## H.4 GenAI-Enabled Threats and Abuse Scenarios

### H.4.1 AI-Assisted Social Engineering

- High-quality phishing, spear phishing, and BEC messaging

- Rapid generation of tailored pretext narratives

- Multilingual attacks with minimal effort

### H.4.2 LLM Prompt Injection and Poisoning

- Malicious inputs designed to alter model behavior

- Injection of hostile instructions via user input or documents

- Poisoned training data influencing model outputs

**Indirect prompt injection.** The attacker does not need access to the chat. Greshake, Abdelnabi, Mishra, and others (ACM Workshop on Artificial Intelligence and Security, 2023) showed that an attacker can put instructions into data that an application is likely to retrieve later, for example a web page or a document. When the model reads that data, it can treat the instructions as commands. The paper demonstrated the attack against Bing Chat and against code-completion engines. The authors compare the effect to arbitrary code execution, because the injected text can change what the application does and decide whether and how it calls other APIs. The impacts in their taxonomy include data theft, worming (an injection that spreads itself), and contamination of the information ecosystem. The paper reported that no effective mitigation existed when it was written. Treat every document, page, and tool result that an agent reads as untrusted input, and set the agent's permissions for the case where an injection succeeds (H.6). The [GenAI Tool Incident play](../incident-response/playbooks/web-data-integrity/genai-tool-incident.md) has the response steps.

### H.4.3 Data Leakage and Insecure Model Usage

- Submission of sensitive data to external LLM services

- Retention of prompts or outputs by third-party providers

- Accidental disclosure through shared prompt histories

- An AI agent with read access to logs or telemetry, which sends what it reads to the model provider

**Agents that query telemetry.** An operations agent that writes its own queries can read every data stream that its credential reaches, also streams that were added after the agent and were never meant for it. Put the limit in the tool code, not in the prompt. Refuse a query that names a private stream, and add an exclusion matcher to every stream selector, because a broad selector (for example `{job=~".+"}` in LogQL) matches the private stream without naming it. Text in quotes and in templates is not a selector, so the rewrite must skip it. Test the guard with a broad selector against the real log store, and check the agent's access each time a sensitive stream is added.

### H.4.4 Vector Memory and Embedding Risks

- Long-term storage of sensitive embeddings

- Correlation or reconstruction of sensitive data

- Poorly secured vector databases becoming exfiltration targets

## H.5 GenAI Risks in Defensive Use

Organizations must recognize that GenAI can introduce new attack surfaces:

- Hallucinated security advice leading to misconfigurations

- Overreliance on AI-generated analysis

- False confidence in AI-produced incident summaries

- Model bias or outdated training data impacting decisions

**Control recommendation:**  
GenAI outputs must never bypass change management, peer review, or validation workflows.

## H.6 Governance and Policy Considerations

Recommended policy controls include:

- Explicit rules on what data may or may not be submitted to GenAI tools

- Prohibition of sensitive, regulated, or proprietary data in public models

- Mandatory human review of AI-assisted outputs

- Logging and transparency for AI-assisted decisions

- Training staff to recognize AI limitations and risks

GenAI usage should align with existing Acceptable Use, Data Handling, and Incident Response policies.

An AI agent that runs commands on infrastructure is a privileged account and needs the controls of one: its own host, credentials unique to it, network limits on where it can connect from and to, an audit trail it cannot change, and alerts a human reads. Approval rules (read-only by default, writes only when a person approves the specific change) cover what the agent intends; the host controls cover what happens if the agent or its host is compromised. [Appendix P](p-operating-system-hardening.md) has the host controls.

Write the approval rules down as a list. List the routine actions that need no approval when the request comes from the owner's own session (read-only checks are the usual first entry), and keep that list short. Changes to the firewall and other edge controls, deletions, credentials, and the identity stack need the owner's direct approval. A request relayed by another agent is information for the agent and never counts as approval.

Some agent platforms add an approval layer that reads each command and refuses one that matches a denied action, also when the command is written differently. In one deployment, the layer refused a command that rewrote the SSH `known_hosts` file, because the result was the same as a denied `ssh-keygen -R`. Treat a refusal as a stop. The agent reports what is blocked and why, and the owner decides. Another tool, a script, or a second agent that does the same action goes around the control, and the agent must not use one.

An always-on operations agent holds the keys to most systems, because that access is what makes it useful. If you remove its access by reflex, the work goes back to the owner, who then often does not do it. Sort each proposed restriction by its cost to the owner: free (no loss of function), insurance (protects something that cannot be recovered, at a small cost), or costs the owner work (done only when the owner decides that it is worth it). Keep a firm line on actions that cannot be undone. For example, an agent can keep write access to most systems but hold no key that can delete the off-site backup copies and no domain administrator rights. Put the remaining effort into the agent's host: an audit trail that the agent cannot change, and alerts that a person reads.

An agent can also leak a secret through its own output. A redaction filter that printed the first nine characters of an admin token turned a format check into a partial disclosure. Treat any printed fragment of a secret as a disclosure and rotate the secret, and have the agent check secrets by pattern, length, or hash comparison on the host, printing only the result.

A secret in a command's arguments leaks even when nothing is printed. While a program runs, any local user can read its arguments in `/proc/<pid>/cmdline` or `ps`. An auditd rule that records every program run stores the full argument list in the audit log, and values with spaces are only hex-encoded (`ausearch -i` decodes them). An agent that put a token in a `curl -H "Authorization: token ..."` argument wrote that token into the audit log and the encrypted log archive. Pass secrets to programs through a file (`curl -H @<file>`), standard input (`sudo -S`), or a credential helper. A `$(cat <file>)` inside an argument still puts the value in the argument list. A hash check of a secret with the value typed in the command (`printf '<value>' | sha256sum`) also puts it in the list. Before a script sends a sudo password on standard input, run `sudo -n true`. On a host where sudo needs no password, sudo does not read standard input, and a shell that reads the rest of the input runs the password as a command and prints it in the error message. An agent has leaked a sudo password this way after a guest reset its sudo rule. The same records are evidence in an investigation: an intruder's passwords and tokens typed on the command line appear in the EXECVE records, which is why careful intruders pass them through environment variables, files, or standard input.

A secret in a log line reaches everyone who can read the log, and an agent that reads logs copies the line into its own session. Some HTTP libraries log each request URL at the information level, and some APIs put the credential in the URL: a chat bot API puts the bot token in the path. In one case an alert bot wrote its token into the container log on every request, the log shipper copied it into the log store, and an agent printed it while it checked the bot. Read logs through a filter that replaces credential patterns, and set such libraries to log warnings and errors only.

After a credential leaks, find each system that holds it before you revoke it, by comparing SHA-256 hashes so that no value is printed. Include the secrets of the container orchestrator: Docker Swarm and Kubernetes secrets do not show their values through the usual inspect commands, so a search of files and environment variables misses them. Read each one inside a container that mounts it, and compare only its hash. Also list every service that uses the same bot or account, because each one can hold its own copy. Revoking stops the leaked copy, and it also stops every holder that still uses it, and a holder that sends alerts then fails without a message. Then make a new credential, put it in each holder, and correct the cause of the leak. If the credential is in active misuse, revoke it at once and find the holders afterwards.

A secret pasted into a hosted AI chat goes to the provider, and the account's data export keeps it as plain text. An export from a few years of infrastructure questions can hold cloud access keys, bot tokens, API keys, DNS provider tokens, and private keys, long after any system stopped using them. An access key stays active at its provider until someone removes it there, also when no system uses it. Put a placeholder in the chat, and keep the secret value out of the conversation.

To examine an AI chat export for credentials:

1. Copy the export to one administrator host. Set its permissions to let only your account read it.
2. Search the export for known credential formats, for example `AKIA` access key IDs, `ghp_` tokens, and private key headers. Do not print the values.
3. Calculate the SHA-256 hash of each value that you find.
4. On each host that holds credentials, compare the hashes with the hashes of the credentials in use. Send only the hashes to the host.
5. Revoke each credential that you found at its provider, also if no system uses it.
6. Delete the export and the hash list when the review is complete.

## H.7 Detection and Monitoring Considerations

Security teams should consider:

- Monitoring for AI-generated phishing patterns

- Tracking unusual prompt-based behavior in internal tools

- Reviewing logs for accidental data submission

- Threat intelligence related to AI-enabled attack campaigns

GenAI misuse should be treated as a threat vector, not merely a productivity issue.

## H.8 Incident Response Considerations for GenAI-Related Events

The [GenAI Tool Incident play](../incident-response/playbooks/web-data-integrity/genai-tool-incident.md) turns this section into steps for data entered into an AI tool and for prompt injection against an AI assistant or agent.

GenAI-related incidents may include:

- Accidental data leakage via prompts

- Prompt injection affecting internal tools

- Poisoned models or compromised vector stores

Response actions may involve:

- Prompt and data auditing

- Model retraining or isolation

- Credential and access reviews

- Policy updates and user re-training

## H.9 Key Takeaways

- GenAI is a force multiplier for defenders *and* attackers

- AI output is not authoritative and must be validated

- Sensitive data and GenAI must be carefully separated

- Governance, transparency, and human oversight are essential

- This appendix will evolve as GenAI risks and capabilities mature
