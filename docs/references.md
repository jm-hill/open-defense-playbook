# References

## Foundational Frameworks & Governance

- **National Institute of Standards and Technology (NIST).**  
  *Cybersecurity Framework (CSF) 2.0.*  
  Provides a governance-first, outcome-oriented framework for managing cybersecurity risk across organizations of all sizes and sectors. Emphasizes adaptability, accountability, and integration with enterprise risk management.

- **International Organization for Standardization (ISO).**  
  *ISO/IEC 27001:2022 – Information Security Management Systems.* *(Paywalled)*  
  International standard for establishing, implementing, and maintaining an information security management system (ISMS). Useful for aligning governance, risk assessment, and control selection with global best practices.

- **Cybersecurity and Infrastructure Security Agency (CISA).**  
  *Federal Government Cybersecurity Incident & Vulnerability Response Playbooks, November 16, 2021.*  
  Issued under Section 6 of Executive Order 14028 for Federal Civilian Executive Branch agencies. Two playbooks, incident response and vulnerability response, each built from illustrated decision trees and checklists. Mapped in Appendix C.2.

- **Australian Cyber Security Centre (ACSC), Australian Signals Directorate.**  
  *Cyber Incident Response Plan: Guidance and Template, 2022.*  
  Fourteen-section plan template with appendices for a readiness checklist, triage questions, situation report, incident log, evidence register, post-incident review, role cards, and the ACSC Incident Categorisation Matrix 2022. Mapped in Appendix C.3.

- **SingCERT, Cyber Security Agency of Singapore.**  
  *Incident Response Checklist; Incident Response Playbooks: Playbook for Malware Infection, Ransomware Response Checklist, Playbook for Business Email Compromise, Playbook for Distributed Denial-of-Service, AWS Cloud IR Playbook (page last updated June 12, 2026).*  
  National CERT guidance on preparation, response, and recovery, plus incident-specific playbooks and advisories. Discussed in Appendix C.4.

- **Western Australia Office of Digital Government – Security Operations Centre (SOC).**  
  *Cyber Security Incident Response Playbooks.*  
  A collection of government-authored, scenario-driven playbooks covering general incident response and specific threats such as ransomware, malware, denial-of-service attacks, and data breaches. These playbooks emphasize coordination, escalation discipline, service continuity, and post-incident learning, providing practical operational guidance aligned with real-world SOC workflows.

## Threat Landscape & Empirical Risk Data

- **Verizon.**  
  *Data Breach Investigations Report (DBIR), 2023.*  
  Empirical analysis of thousands of real-world security incidents and breaches. Provides data-driven insights into threat actors, attack vectors, and the dominant role of credential theft, phishing, and human factors.

- **European Union Agency for Cybersecurity (ENISA).**  
  *ENISA Threat Landscape, 2023.*  
  Strategic overview of major cyber threats affecting organizations globally, including ransomware, DDoS, social engineering, and supply chain attacks, with geopolitical and systemic context.

- **Federal Bureau of Investigation (FBI).**  
  *Internet Crime Report (IC3), 2022.*  
  Annual report summarizing reported cybercrime incidents and financial losses. Highlights business email compromise, investment fraud, ransomware, and large-scale social engineering trends.

- **Riepl, A., CERT.at.**  
  *Increased fraud attempts through BEC*, August 26, 2026 (CERT.at blog).  
  Executive impersonation, invoice fraud, thread hijacking from mailboxes opened with infostealer credentials, and requests to HR for payroll and employee data; warning signs include urgency with secrecy, a requester who cannot be reached by phone, and amounts just below approval thresholds. Source for the added detection trigger in the BEC play.

- **Canadian Centre for Cyber Security.**  
  *An Introduction to the Cyber Threat Environment*, 2022.  
  Classifies cyber threat actors by primary motivation (nation-states geopolitical, cybercriminals financial, hacktivists ideological, terrorist groups ideological violence, thrill-seekers satisfaction, insiders discontent) and ranks their sophistication. Source for the threat actor table in Section 3.

## Ransomware

- **Cybersecurity and Infrastructure Security Agency (CISA) & Multi-State Information Sharing and Analysis Center (MS-ISAC).**  
  *#StopRansomware Guide: Ransomware Response Checklist.*  
  Orders the first response: isolate, power down only if isolation is impossible (to keep memory evidence), triage by critical asset list, capture images and memory, consult federal law enforcement on decryptors, and do not pay. Source for the Ransomware play. Its backup guidance (that actors collect credentials to reach backup solutions) is the source for the backup account rule in 17.3.

- **U.S. Department of the Treasury, Office of Foreign Assets Control (OFAC).**  
  *Updated Advisory on Potential Sanctions Risks for Facilitating Ransomware Payments (September 21, 2021).*  
  Payments to sanctioned actors can violate U.S. sanctions on a strict liability basis; prompt reporting to law enforcement or CISA and cooperation are significant mitigating factors.

- **MITRE Corporation.**  
  *ATT&CK software entries S0368 NotPetya, S0689 WhisperGate, and S0697 HermeticWiper* (ATT&CK v20.1).  
  NotPetya appears as ransomware, but its attackers never intended the data to be recoverable; WhisperGate is a multi-stage wiper designed to look like ransomware. Source for the Destructive Attack (Wiper) play.

## Threat Modeling & Adversary Behavior

- **MITRE Corporation.**  
  *MITRE ATT&CK Framework.*  
  A globally adopted knowledge base of adversary tactics, techniques, and procedures (TTPs) derived from real-world observations. Used for detection engineering, threat hunting, and incident analysis. Playbook mappings and Appendix L use Enterprise and Mobile v20.0, loaded from MITRE's `attack-stix-data` repository.

- **NIST.**  
  *SP 800-61 Rev. 2 – Computer Security Incident Handling Guide, 2012.*  
  Defines the incident response lifecycle (Preparation; Detection & Analysis; Containment, Eradication & Recovery; Post-Incident Activity) and best practices for response coordination and documentation. Superseded by Rev. 3 (2025, listed under Network Defense); retained as the source of this playbook's phase model.

- **OASIS Cyber Threat Intelligence Technical Committee.**  
  *STIX Version 2.1.* OASIS Standard, 2021.  
  The STIX data model, cyber-observable objects, and patterning language behind the indicator pattern table in Appendix E. The examples there were checked with OASIS's `stix2` and `stix2-patterns` Python libraries.

- **IETF.**  
  *RFC 2606, RFC 3849, RFC 5398, and RFC 5737: reserved domain names, IPv6 documentation prefix, AS numbers for documentation, and IPv4 documentation address blocks.*  
  Address and name ranges set aside for examples. Appendix E's sample indicators use them so they match nothing real.

- **Howard, J. D., & Longstaff, T. A.**  
  *A Common Language for Computer Security Incidents (SAND98-8667).* Sandia National Laboratories, 1998.  
  The seven-part incident taxonomy (attackers, tools, vulnerability, action, target, unauthorized result, objectives) in Section 5.2 and Appendix D.4, developed with the CERT Coordination Center.

- **Shu, X., Tian, K., Ciambrone, A., & Yao, D.**  
  *Breaking the Target: An Analysis of Target Data Breach and Lessons Learned.* arXiv:1701.04940, 2017.  
  Step-by-step account of the 2013 breach. Source for the worked example in Appendix D.4.

- **Johansen, G.**  
  *Digital Forensics and Incident Response: Incident Response Techniques and Procedures to Respond to Modern Cyber Threats*, 2nd ed. Packt Publishing, 2020.  
  Chapter 1's incident classification schema (high, moderate, and low-level incidents) is the source of the Low, Moderate, and High impact definitions in Appendix B.1.

## Identity, Access Management & Human Factors

- **Microsoft.**  
  *Microsoft Entra documentation: Revoke-MgUserSignInSession; Continuous access evaluation; Token Protection in Conditional Access; What are risk detections? (ID Protection); Remediate risks and unblock users.*  
  Session and refresh token revocation (including browser session cookies), the 60 to 90 minute access token lifetime and CAE near-real-time revocation, device-bound token protection and its platforms, the Anomalous token, Token issuer anomaly, Attacker in the Middle, and PRT access detections, and the end of automatic remediation for token theft detections. Used in the Session Token Theft and Lost or Stolen Device plays.

- **Microsoft.**  
  *Microsoft Intune documentation: Device actions; Retire; BitLocker key rotation; Encrypt Windows devices with BitLocker.*  
  Wipe, retire, remote lock, lost mode, and locate actions, their priority and check-in behavior, the BitLocker suspension when an Entra joined device is retired or deleted, and the audit log entry for each recovery key view. Used in the Lost or Stolen Device play.


- **Merritt, M., Hansche, S., Ellis, B., Sanchez-Cherry, K., Snyder, J. N., & Walden, D.**  
  *Building a Cybersecurity and Privacy Learning Program (NIST SP 800-50 Rev. 1), September 2024.*  
  Lifecycle approach to awareness, training, and education; supersedes SP 800-50 (2003) and SP 800-16 (1998). Source for 6.4.

- **NIST.**  
  *Digital Identity Guidelines (SP 800-63 series).*  
  Provides modern guidance on authentication, password management, identity proofing, and multi-factor authentication, including the deprecation of forced periodic password changes.

- **Cloudflare.**  
  *Independent MFA (Cloudflare One documentation).* <https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/independent-mfa/>  
  States that the App Launcher is exempt from the MFA requirement so users can enroll authenticators, and that adding an authenticator needs an existing one once one is enrolled. Source for the proxy MFA enrollment rule in 13.4 and the break-glass lesson in 15.2.

- **UK National Cyber Security Centre (NCSC).**  
  *Password and Authentication Guidance.*  
  Recommends long passphrases, elimination of routine password rotation, and broad adoption of MFA as more effective defenses against credential compromise.

- **FBI & U.S. Department of Health and Human Services (HHS).**  
  *Joint Cybersecurity Advisories on Social Engineering and MFA.*  
  Highlights real-world exploitation of helpdesk processes and strongly recommends MFA for all user accounts as a baseline defense.

- **Chang, L.**  
  Active Directory password blacklisting post, Yelp Engineering Blog (engineeringblog.yelp.com/2018/04/ad-password-blacklisting.html), April 16, 2018.  
  OpenPasswordFilter on domain controllers with about one million breached and common passwords; fail-open design. Used in 13.4.

- **Microsoft.**  
  *Enforce on-premises Microsoft Entra Password Protection for Active Directory Domain Services* (learn.microsoft.com).  
  DC agent password filter, global and custom banned lists, enforcement only on DCs with the agent and only for new passwords. Used in 13.4.

- **Microsoft.**  
  *OpenSSH Server configuration for Windows Server and Windows* (learn.microsoft.com/windows-server/administration/openssh/openssh-server-configuration).  
  `AuthorizedKeysFile` default `.ssh/authorized_keys` in the user's home folder; a member of the administrator group uses `%programdata%/ssh/administrators_authorized_keys` instead; that file allows only SYSTEM and Administrators. Used in P.3.

- **Microsoft.**  
  *Key-based authentication in OpenSSH for Windows* (learn.microsoft.com/windows-server/administration/openssh/openssh_keymanagement).  
  Where a standard user's and an administrative user's public keys go, and the ACL of the administrators file. Used in P.3.

- **Microsoft.**  
  *How permissions are handled when you copy and move files and folders*, KB 310316 (learn.microsoft.com/troubleshoot/windows-client/windows-security/permissions-on-copying-moving-files).  
  An object inherits the permissions of its new parent folder, except when it is moved to another folder on the same volume: then it keeps its original permissions. Used in P.3.

- **Microsoft.**  
  *Inherited permissions are not automatically updated when you move folders*, KB 320246 (learn.microsoft.com/troubleshoot/windows-server/windows-security/inherited-permissions-not-automatically-update).  
  A move keeps the ACL; since Windows Vista and Windows Server 2008 a moved file or folder can also inherit the ACL of the target folder. Used in P.3.

- **Loo, A.**  
  "TTL as a Service," Yelp Engineering Blog (engineeringblog.yelp.com/2018/11/ttl-as-a-service.html), November 19, 2018.  
  Daily detection of unused permissions from access logs, with tickets or automatic revocation. Used in 6.3.

- **Microsoft.**  
  *Microsoft Entra security operations guide for applications*; *Microsoft Entra audit log categories and activities*; *Add and manage application credentials in Microsoft Entra ID.*  
  Audit activities for added application credentials and owners, and federated credentials. Used in the Identity Provider Compromise play.

## Cryptography & Security Design Principles

- **CA/Browser Forum.**  
  *Ballot SC-081v3: Introduce Schedule of Reducing Validity and Data Reuse Periods, approved April 2025.*  
  Maximum public TLS certificate validity of 200 days from March 15, 2026, 100 days from March 15, 2027, and 47 days from March 15, 2029.

- **NIST.**  
  *Transitioning the Use of Cryptographic Algorithms and Key Lengths (SP 800-131A Rev. 3, initial public draft).*  
  Proposed deprecation of SHA-1 and move to 128-bit minimum security strength by 2030.

- **NIST.**  
  *National Checklist Program for IT Products: Guidelines for Checklist Users and Developers (SP 800-70 Rev. 5),* May 8, 2026 (supersedes Rev. 4).  
  Checklist format used for the CA hardening checklist in 4.4.

- **NIST.**  
  *FIPS 197 (Advanced Encryption Standard, 2001, updated 2023), FIPS 180-4 and FIPS 202 (SHA-2, and SHA-3 from 2015), FIPS 186-5 (Digital Signature Standard, 2023), and FIPS 140-3 (Security Requirements for Cryptographic Modules, 2019).*  
  The algorithm and module standards named in the cryptography entries of the Appendix Q glossary. FIPS 186-5 drops DSA for signature generation. The CMVP page records the FIPS 140-2 sunset (Historical list after September 21, 2026).

- **NIST.**  
  *SP 800-38D, Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*, 2007, and *FIPS 198-1, The Keyed-Hash Message Authentication Code (HMAC)*, 2008.  
  The authenticated encryption mode and the keyed MAC named in the 4.3 decision guide and the crypto decision tree.

- **OWASP.**  
  *Password Storage Cheat Sheet*, accessed December 2026.  
  Recommends Argon2id (minimum 19 MiB memory, 2 iterations, parallelism 1), then scrypt, bcrypt only for legacy systems, and PBKDF2 with HMAC-SHA-256 at 600,000 or more iterations where FIPS 140 compliance is required. Source for the password row in 4.3.

- **NIST.**  
  *SP 800-131A (Transitioning the Use of Cryptographic Algorithms and Key Lengths) and "NIST Transitioning Away from SHA-1 for All Applications," 2022.*  
  SHA-1 deprecated for new digital signatures in 2011; all SHA-1 use to end by December 31, 2030.

- **IETF.**  
  *RFC 6151 (Updated Security Considerations for the MD5 Message-Digest and the HMAC-MD5 Algorithms) and RFC 8446 (TLS 1.3).*  
  MD5 collision history (first collision pairs published 2004); TLS 1.3 removal of static RSA key exchange and its mandatory AES-128-GCM cipher suite.

- **NIST.**  
  *SP 800-57 Part 1 Rev. 5 – Recommendation for Key Management: Part 1 – General, 2020.*  
  Security strength comparison between symmetric, RSA, and elliptic curve key sizes; source of the ECC and RSA equivalence in Appendix Q.

- **NIST.**  
  *SP 800-38A, Recommendation for Block Cipher Modes of Operation* (2001), and *SP 800-38D, Galois/Counter Mode (GCM) and GMAC* (2007; a revision was opened for comment in June 2026).  
  Modes of operation and the GCM nonce requirement. Source for the modes table in 4.5.

- **IETF.**  
  *RFC 8439 (ChaCha20 and Poly1305 for IETF Protocols)* and *RFC 9106 (Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications).*  
  The alternative AEAD and the memory-hard password hash named in 4.5.

- **NIST.**  
  *SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management,* July 2025 (supersedes SP 800-63B, 2020); *SP 800-132, Recommendation for Password-Based Key Derivation* (2010); *FIPS 198-1, The Keyed-Hash Message Authentication Code (HMAC)* (2008).  
  Password storage with a salt, a cost factor, and a one-way key derivation function, with memory-hard functions recommended; PBKDF2; HMAC. Source for the hashes and passwords table in 4.5. Section 3.1.1.2 requires verifiers to compare new passwords against a blocklist that may include passwords from earlier breaches, and Section 3.2.2 limits consecutive failed attempts on one account to 100: the basis for the Customer Account Takeover play's remediation steps.

- **NIST.**  
  *SP 800-52 Rev. 2, Guidelines for the Selection, Configuration, and Use of TLS Implementations* (2019), and the CSRC notice "NIST Will Revise TLS Guidelines" (November 2026).  
  TLS server configuration; the planned revision. Cited in 4.5.

- **NIST.**  
  *FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA),* August 2024; *NIST IR 8547, Transition to Post-Quantum Cryptography Standards,* final, October 27, 2026.  
  The post-quantum replacement standards; quantum-vulnerable public-key algorithms deprecated after 2030 and disallowed after 2035 at every key size. Source for the post-quantum transition in 4.4 and 4.5.

- **Tjaden, B. C.**  
  *Cybersecurity First Principles.* James Madison University, 2015.  
  Short definitions of isolation, encapsulation, modularity, layering, and least privilege used in Section 2.2.

- **Moriarty, K., & Farrell, S.**  
  *Deprecating TLS 1.0 and TLS 1.1 (RFC 8996, BCP 195).* IETF, March 2021.  
  Moves TLS 1.0, TLS 1.1, and DTLS 1.0 to Historic status. With RFC 6176 (*Prohibiting Secure Sockets Layer (SSL) Version 2.0*, 2011) and RFC 7568 (*Deprecating Secure Sockets Layer Version 3.0*, 2015), the basis for the retired protocols table in 4.2.

- **Kim, D., & Solomon, M. G.**  
  *Fundamentals of Information Systems Security,* 4th ed. Jones & Bartlett Learning, 2023.  
  Foundational text defining the CIA Triad and its application to information systems security.

- **Bishop, M.**  
  *Computer Security: Art and Science,* 2nd ed. Addison-Wesley, 2018.  
  Treatment of the Saltzer and Schroeder design principles (least privilege, fail-safe defaults, economy of mechanism, complete mediation, open design, separation of privilege, least common mechanism, least astonishment). Source for those entries in 2.2.

- **Saltzer, J. H., & Schroeder, M. D.**  
  "The Protection of Information in Computer Systems," *Proceedings of the IEEE* 63(9), September 1975.  
  The original eight design principles (economy of mechanism, fail-safe defaults, complete mediation, open design, separation of privilege, least privilege, least common mechanism, psychological acceptability). Source for those entries in 2.2.

- **Gandhi, R., et al.**  
  *Introduction to Cybersecurity First Principles,* Nebraska GenCyber modules, 2018. CC BY-NC-SA 4.0; cited, not copied.  
  The ten GenCyber first principles (domain separation, process isolation, resource encapsulation, least privilege, layering, abstraction, data hiding, modularity, simplicity, minimization). The definitions in 2.2 are written for this playbook.

- **Sons, S., Russell, S., & Jackson, C.**  
  *Security from First Principles.*  
  Modern articulation of enduring security design principles that remain applicable across technologies and architectures.

- **IEEE.**  
  *IEEE 802.1X – Port-Based Network Access Control.*  
  The authentication standard behind network access control, named in Appendix Q.

- **Vanhoef, M., & Piessens, F.**  
  "Key Reinstallation Attacks: Forcing Nonce Reuse in WPA2," *Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security (CCS '17)*, Dallas, October 30 to November 3, 2017.  
  Key reinstallation in the four-way, group key, and Fast BSS Transition handshakes; the all-zero key in wpa_supplicant 2.4 and 2.5; client-side fixes. Used in the Section 4 retired-protocols table and K.12.

## Secure Software Development & Supply Chain Security

- **NIST.**  
  *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations (SP 800-161 Rev. 1)*, May 2022, with updates as of November 1, 2024.  
  Supply chain risk management practices behind the Malicious Software Update or Package play.


- **NIST.**  
  *SP 800-218 – Secure Software Development Framework (SSDF), Version 1.1, February 2022; Version 1.2 initial public draft, December 2025.*  
  High-level practices for integrating security throughout the software development lifecycle, including threat modeling, code review, dependency management, and vulnerability remediation.

- **Cybersecurity and Infrastructure Security Agency (CISA).**  
  *Software Bill of Materials (SBOM) Guidance.*  
  Federal guidance on improving software supply chain transparency and managing risk associated with third-party and open-source software components.

- **MITRE Corporation.**  
  *Common Weakness Enumeration (CWE) Top 25.*  
  Data-driven list of the most prevalent and dangerous software weaknesses observed in real-world vulnerabilities.

- **OWASP Foundation.**  
  *OWASP Top 10 CI/CD Security Risks.*  
  Ten pipeline risk classes, including Poisoned Pipeline Execution (CICD-SEC-4) and Insufficient Credential Hygiene (CICD-SEC-6). Background for the Source Code Repository or CI/CD Pipeline Compromise play.

- **GitHub.**  
  *GitHub Docs: events that trigger workflows (`pull_request_target`) and secret scanning push protection;* GitHub Advisory GHSA-mrrh-fwg8-r2c3 and CVE-2025-30066 (tj-actions/changed-files, March 14 to 15, 2025).  
  `pull_request_target` runs in the context of the base repository's default branch, and GitHub advises against building or running pull request code under it. In the tj-actions incident, a changed third-party action printed runner secrets into build logs, the case for pinning actions to a reviewed commit hash.

- **Birsan, A.**  
  *Dependency Confusion: How I Hacked Into Apple, Microsoft and Dozens of Other Companies*, February 2021.  
  Published packages with internal names to npm, PyPI, and RubyGems and reached more than 35 organizations through their builds. Source for the dependency confusion example in Appendix J.8.

- **Python Packaging Authority.**  
  *pip install* documentation, `--extra-index-url` option, accessed December 2026.  
  States that using `--extra-index-url` to search for private packages is unsafe because of dependency confusion. Source for the pip guidance in Appendix J.8.

- **NSA and Australian Signals Directorate.**  
  *Detect and Prevent Web Shell Malware* (Cybersecurity Information Sheet), April 2020.  
  Detection and prevention of web shells. NSA's companion repository (github.com/nsacyber/Mitigating-Web-Shells) calls a comparison of the server's files with a known-good copy of the application the most effective way to find most web shells, and adds web log anomalies, unexpected network flows, and process monitoring. Source for the web shell triggers and Identification step 7 in the Web Application Compromise play.

- **Amazon Web Services.**  
  *Add defense in depth against open firewalls, reverse proxies, and SSRF vulnerabilities with enhancements to the EC2 Instance Metadata Service* (AWS Security Blog), November 2019.  
  IMDSv2 requires a session token obtained with a PUT request, which most SSRF flaws cannot send. Source for the metadata step in the Web Application Compromise play.

- **Thompson, K.**  
  "Reflections on Trusting Trust," *Communications of the ACM* 27(8), August 1984, pp. 761–763 (Turing Award lecture).  
  The self-reinserting compiler Trojan, and the conclusion that source-level verification does not protect against untrusted build tools. Used in J.8 Build Integrity.

- **CrowdStrike Intelligence Team.**  
  *SUNSPOT: An Implant in the Build Process.* CrowdStrike blog, January 11, 2021.  
  The build-server implant that swapped an Orion source file for one carrying SUNBURST during compilation. Used in J.8 Build Integrity.

- **Wheeler, D. A.**  
  *Fully Countering Trusting Trust through Diverse Double-Compiling.* PhD dissertation, George Mason University, 2009.  
  Comparison of compiler builds from independent toolchains as a test for a self-reinserting compiler Trojan. Used in J.8 Build Integrity.

- **GitHub.**  
  *Events that trigger workflows: `pull_request` and `pull_request_target`* (docs.github.com).  
  Secrets and token permissions for fork pull requests, and the warning against building pull request code under `pull_request_target`. Used in J.8 Build Integrity.

- **GitHub.**  
  *Self-hosted runners: security* (docs.github.com).  
  Private-repository use and ephemeral runners. Used in J.8 Build Integrity.

- **Gitea.**  
  *act_runner* documentation and the `--ephemeral` registration option (gitea.com/gitea/act_runner, pull request 649, March 2025).  
  Registration tokens and one-job runners. Used in J.8 Build Integrity.

## Cloud Security

- **Amazon Web Services.**  
  *How AWS responds to exposed credentials and how you can protect your account* (AWS re:Post); *How do I securely manage IAM access keys?*; *GuardDuty S3 Protection finding types*; *Blocking public access to your Amazon S3 storage*.  
  The automatic AWSCompromisedKeyQuarantineV3 policy, notification channels, and concession note; deactivate before delete; the S3 policy finding names and severities; the four Block Public Access settings. Used in the Cloud Account or Storage Exposure play.


- **Cloud Security Alliance (CSA).**  
  *Top Threats to Cloud Computing, 2024.*  
  Industry consensus report identifying the most significant risks in cloud environments, including misconfiguration, IAM failures, insecure APIs, and supply chain exposure.

- **NIST.**  
  *SP 800-207 – Zero Trust Architecture.*  
  Defines the principles and components of zero trust security models, emphasizing identity-centric access control, continuous verification, and assumption of breach.

- **OWASP Foundation.**  
  *OWASP API Security Top 10, 2023.*  
  Ranked list of API-specific risks, led by Broken Object Level Authorization (API1:2023). Used in 15.1 API abuse.

- **Amazon Web Services.**  
  *GuardDuty IAM finding types: InstanceCredentialExfiltration.OutsideAWS and InsideAWS* (docs.aws.amazon.com/guardduty).  
  Triggers, default severity, and remediation. Used in the Cloud Account or Storage Exposure play.

- **Bengtson, W.**  
  *Detecting Credential Compromise in AWS.* Black Hat USA, August 8, 2018 (white paper and slides).  
  First-use source address tracking for instance role sessions. Used in the Cloud Account or Storage Exposure play.

- **Amazon Web Services.**  
  *GuardDuty IAM finding types: DefenseEvasion:IAMUser/AnomalousBehavior*; CloudTrail, GuardDuty, Config, and CloudWatch API references.  
  The logging and detection API calls listed as triggers. Used in the Cloud Account or Storage Exposure play.

## Monitoring, Detection & Incident Economics

- **Cybersecurity and Infrastructure Security Agency (CISA).**  
  *Binding Operational Directive 22-01: Reducing the Significant Risk of Known Exploited Vulnerabilities, 2021.*  
  Creates the Known Exploited Vulnerabilities (KEV) catalog and requires federal civilian agencies to remediate entries within two weeks (CVE IDs from 2021 on) or six months (older CVE IDs). Its FAQ gives the three criteria for adding an entry: a CVE ID, reliable evidence of active exploitation, and a clear remediation action. Read from the `cisagov/cyber.dhs.gov` repository copy. Source for the patch SLA comparison in Section 14 and the KEV criteria in J.13. KEV entries added since June 2026 cite BOD 26-04, *Prioritizing Security Updates Based on Risk*, which was not reachable for review.

- **Lendl, O., CERT.at.**  
  *A quick note on incident classification*, October 13, 2026 (CERT.at blog).  
  An incident has independent dimensions (category, root cause, impact), and packing them into one attribute is a mistake; allow a single value for category and for root cause so counts add up to the number of incidents; RSIT is "a good starting point"; example root causes. Source for Appendix B.4.

- **TF-CSIRT Reference Security Incident Taxonomy Working Group.**  
  *Reference Security Incident Taxonomy (RSIT)*, working copy version 1003, in the `enisaeu/Reference-Security-Incident-Taxonomy-Task-Force` GitHub repository, released under CC0 1.0.  
  The working group was set up by ENISA and TF-CSIRT. Source for the classes, types, and type descriptions in the Appendix B.4 category table.

- **CISA.**  
  *Known Exploited Vulnerabilities Catalog* (JSON and CSV feeds, also published in the `cisagov/kev-data` GitHub repository, with its `_schema.json`). Catalog version 2026.11.30 had 1,810 entries; version 2026.12.11 had 1,826.  
  Each entry carries a `knownRansomwareCampaignUse` field ("Known" or "Unknown"); 362 entries were "Known" in version 2026.11.30 and 364 in 2026.12.11. The `forensicTriage` field ("Yes" if forensic triage is required per BOD 26-04) had 136 "Yes" entries in 2026.12.11, and the 209 entries added from June 11, 2026 cite BOD 26-04 with due dates 3 or 14 days after they were added. Used in the 10.7 Identification inputs and priority rule and in J.13.

- **CERT Coordination Center (Carnegie Mellon University) and CISA.**  
  *Stakeholder-Specific Vulnerability Categorization (SSVC)*, published as the `certcc-ssvc` Python package (version 2026.10.0), including the CISA Coordinator decision table, version 2.0.3.  
  Source for the decision points, values, the 36-row outcome table, and the Track, Track*, Attend, and Act definitions in the 10.7 SSVC Cross-Check.

- **CISA.**  
  *Federal Government Cybersecurity Incident and Vulnerability Response Playbooks*, November 2021 (TLP:CLEAR).  
  The vulnerability response playbook's Not Affected, Susceptible, and Compromised host classes and the immediate hand-off from a compromised host to incident response (10.7 Containment). Its Appendix C, Incident Response Preparation Checklist, is the federal counterpart of 9.3. Written for federal civilian agencies under SP 800-61 Rev. 2 and OMB M-20-04.

- **IBM.**  
  *Cost of a Data Breach Report, 2026* (July 2026), as reported by eSecurity Planet, *IBM 2026 Cost of a Data Breach Report: Key Findings* (July 30, 2026).  
  Global average breach cost of $4.99 million and United States average of $11.5 million; organizations took an average of 247 days to identify and contain a breach. Baseline for the detection targets in Sections 14 and 16. Replaces the 2023 edition (204 days to identify, 73 to contain).

- **Red Canary.**  
  *Atomic Red Team* (MIT license) and the *Invoke-AtomicRedTeam* wiki pages "Execute Atomic Tests (Local)," "Check or Get Prerequisites for Atomic Tests," and "Cleanup After Executing Atomic Tests," GitHub.  
  `Invoke-AtomicTest` syntax for `-TestNumbers`, `-CheckPrereqs`, `-GetPrereqs`, `-ShowDetails`, and `-Cleanup`; the wiki recommends running cleanup after every test. Source for 8.4.

- **NATO.**  
  *AJP-2.1, Allied Joint Doctrine for Intelligence Procedures* (the Admiralty code, source reliability A to F and information credibility 1 to 6), as reproduced in the MISP `admiralty-scale` taxonomy (misp-taxonomies, GitHub).  
  Source for the grading table in Appendix E.

- **Office of the Director of National Intelligence.**  
  *Intelligence Community Directive 203: Analytic Standards*, January 2, 2015.  
  The seven likelihood terms and their probability ranges. Source for Appendix E.

- **Wintle, B. C., Fraser, H., Wills, B. C., Nicholson, A. E., and Fidler, F.**  
  "Verbal probabilities: Very likely to be somewhat more confusing than numbers," *PLoS ONE* 14(4): e0213522, 2019. doi:10.1371/journal.pone.0213522.  
  Readers' interpretations of the ICD 203 terms matched the intended ranges substantially better only when the numbers were bracketed in the text. Source for Appendix E.

- **CISA, NSA, FBI, NCSC-UK, ACSC, CCCS, and NCSC-NZ.**  
  *Protecting Against Cyber Threats to Managed Service Providers and their Customers*, joint Cybersecurity Advisory AA22-131A, May 11, 2022.  
  A compromised MSP enables follow-on attacks across its customers; contracts should state who owns each security responsibility; disable unused accounts; MFA; monitoring and logging. Source for 15.3.

- **Yuan, D., Luo, Y., Zhuang, X., Rodrigues, G. R., Zhao, X., Zhang, Y., Jain, P. U., & Stumm, M.**  
  "Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems," *11th USENIX Symposium on Operating Systems Design and Implementation (OSDI '14)*, 2014.  
  198 failures in Cassandra, HBase, HDFS, Hadoop MapReduce, and Redis; 92% of catastrophic failures from mishandled non-fatal errors, 35% from three trivial handler patterns. Used in the 12.2 error-handling item.

- **SigmaHQ.**  
  *Sigma rule repository, Sigma specification, and sigma-cli* (github.com/SigmaHQ). Rules under the Detection Rule License 1.1; specification public domain.  
  Rule format, conversion with backends and processing pipelines. Used in 8.2 and 8.4.

- **Thinkst Applied Research.**  
  *Canarytokens* (canarytokens.org; self-hosted server thinkst/canarytokens-docker, BSD-3-Clause) and *OpenCanary* (thinkst/opencanary, BSD-3-Clause).  
  Token types and the self-hosting requirements. Used in the 8.2 deception subsection.

- **LOLBAS Project.**  
  *Living Off The Land Binaries, Scripts and Libraries* (lolbas-project.github.io; GPL-3.0).  
  Microsoft-signed programs with abuse and detection notes. Used in 8.3 and the Windows Intrusion play.

- **GTFOBins.**  
  *GTFOBins* (gtfobins.org; GPL-3.0).  
  Unix programs that bypass local restrictions, marked by sudo and SUID context. Used in 8.3, P.4, and the Unix / Linux Intrusion play.

- **Ewaschuk, R. (B. Beyer, ed.).**  
  "Monitoring Distributed Systems," chapter 6 of *Site Reliability Engineering: How Google Runs Production Systems.* O'Reilly, 2016 (free online at sre.google).  
  Symptoms versus causes, the four golden signals, and paging rules. Used in 8.3.

- **Open Threat Research Forge (OTRF).**  
  *Threat Hunter Playbook* (threathunterplaybook.com; MIT license).  
  Hunt notes by ATT&CK technique with pre-recorded data sets. Used in 8.4.

- **Grafana Labs.**  
  "Grafana 8.3.1, 8.2.7, 8.1.8, and 8.0.7 released with high severity security fix," December 7, 2021 (CVE-2021-43798); Grafana configuration documentation for `[auth.anonymous]`.  
  Affected and fixed versions of the plugin path traversal. Used in 8.1.

- **Prometheus.**  
  *Security model* and *HTTPS and authentication* (`--web.config.file`) documentation (prometheus.io).  
  The default trust model and TLS and basic authentication since 2.24.0. Used in 8.1.

- **IETF.**  
  *RFC 5425: Transport Layer Security (TLS) Transport Mapping for Syslog*, 2009.  
  Syslog over TLS. Used in 8.1.

- **Cyber Library.**  
  cyberlibrary.com, community-maintained knowledge base (CC BY-NC-SA 4.0). Pages consulted December 10, 2026: Active Directory authentication and managed accounts, Proxmox VE management plane and disk and backup theft, AWS logging and detection, Entra ID applications, GitHub self-hosted runner takeover, and Grafana.  
  Used as a map of attack surfaces for P.3, P.7, 8.1, J.8, and the cloud and identity plays. Each fact was checked against the primary source listed above; no text is reproduced.

- **Microsoft Sysinternals.**  
  *Sysmon v15.3* (learn.microsoft.com/sysinternals/downloads/sysmon), December 9, 2026.  
  Event ID 15 FileCreateStreamHash: hashes of the file and the named stream, aimed at downloads that carry a `Zone.Identifier` stream. Used in 8.1 and the Windows Intrusion play.

## Human Behavior, Culture & Organizational Risk

- **ISC2.**  
  *Code of Ethics: Preamble and Canons.*  
  The four canons in 6.5.

- **Infosec Institute.**  
  *The ISC2 Code of Ethics: A Binding Requirement for Certification.*  
  CISSP study guidance that treats the canons as ranked by importance for resolving conflicts.

- **Suler, J.**  
  *The Online Disinhibition Effect.*  
  Foundational work explaining how anonymity and reduced accountability alter behavior in digital environments, relevant to insider risk and online misconduct.

- **Pew Research Center.**  
  *Anonymity, Privacy, and Security Online.*  
  Empirical research on public attitudes toward online anonymity, privacy, and trust.

- **Gallup; Pfeffer, J.; Grant, A.; Beer, M.**  
  *Organizational behavior and workforce engagement research.*  
  Demonstrates the relationship between engagement, meaning, accountability, and organizational performance—relevant to governance, insider risk, and security culture.

- **Ho, G., Mirian, A., Luo, E., et al.**  
  "Understanding the Efficacy of Phishing Training in Practice," *2025 IEEE Symposium on Security and Privacy (SP)*, May 2025, pp. 37–54.  
  An 8-month randomized controlled experiment with ten simulated messages and 19,789 employees of a healthcare organization: no significant relationship between recent annual awareness training and simulation failure, a 1.7 percentage point lower average failure rate with embedded training, and failure rates by lure from 1.8% to 30.8%. DOI 10.1109/SP61157.2025.00076. Used in 6.4.

- **Lain, D., Jost, T., Matetic, S., Kostiainen, K., & Capkun, S.**  
  "Content, Nudges and Incentives: A Study on the Effectiveness and Perception of Embedded Phishing Training," *Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security (CCS '24)*, December 2024, pp. 4182–4196.  
  A field experiment with 4,554 employees in nine groups, and 25 interviews: the benefit of embedded training comes from the reminder and not from its content; delayed training works about as well as immediate training; rewards do not improve behavior. An extended version is on arXiv (2409.01378). Used in 6.4.

- **Rozema, A. T., & Davis, J. C.**  
  "Anti-Phishing Training (Still) Does Not Work: A Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale," *Proceedings of the ACM Web Conference 2026*, April 2026, pp. 3147–3158.  
  Reproduction with 12,511 employees of a US financial technology firm, with training given before the simulations: no significant effect of training on click rates (p=0.450) or report rates (p=0.417); click rates of 7.0%, 8.7%, and 15.0% for easy, medium, and hard lures; a report before the first click in 36% to 55% of template and group combinations. Read in the arXiv version (2506.19899v3). Used in 6.4.

- **Yin, D., Mullarkey, M., de Vreede, G.-J., & Limayem, M.**  
  "Learning by Phishing via Post-Simulation Feedback: From Embedded to Non-Embedded Training," *MIS Quarterly* 50(2), June 2026, pp. 767–783.  
  Research note. Three randomized field experiments with 433, 315, and 2,469 business school students; embedded training has limited reach, and delayed feedback sent to all recipients is the more promising intervention. Used in 6.4.

## Application Security

- **NIST.**  
  *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)*, July 2024.  
  The 12 GenAI risks, including Data Privacy and Information Security, used for risk register entries in the GenAI Tool Incident play.

- **OWASP Foundation.**  
  *OWASP Top 10 for Large Language Model Applications.*  
  Prompt injection, sensitive information disclosure, and excessive agency as named risks for LLM applications. Background for the GenAI Tool Incident play.


- **Greenbone AG.**  
  *Greenbone Cloud Service Manual, "Reports and Vulnerability Management"; Greenbone Enterprise Appliance Manual (GOS 25.0), "Managing SecInfo" and "Glossary"; OPENVAS REPORT Manual, "Analyzing Data."* <https://docs.greenbone.net/>  
  Severity classes and CVSS bands, Quality of Detection values by detection method and the 70% default filter, solution type definitions, overrides, and report exports. Source for Appendix J.9.

- **OWASP Foundation.**  
  *OWASP Top 10:2021.*  
  Ranked list of the ten most critical web application security risk categories, with prevention guidance for each.

- **OWASP Foundation.**  
  *OWASP Top 10 Proactive Controls (2024).*  
  Ten developer-side security controls, from access control to server-side request forgery, that map onto the Top 10 risks.

- **CVE Program.**  
  *CVE.*; glossary and partner list (`CVEProject/cve-website`, December 2026); *CVE Record Format* version 5 (`CVEProject/cve-schema`); records in `CVEProject/cvelistV5`.  
  Program that assigns CVE IDs to publicly disclosed vulnerabilities. Source for the CNA, CNA of Last Resort, ADP, record state, and tag definitions and the CNA count in J.13.

- **CISA.**  
  *Vulnrichment* (`cisagov/vulnrichment` README).  
  CISA's ADP enrichment of CVE records with SSVC decision points, and for some records CVSS and CWE; no CPE strings after December 10, 2024. Source for J.13.

- **FIRST.**  
  *Common Vulnerability Scoring System v4.0: Specification Document* (version 1.2, June 18, 2024; first published November 1, 2023) and *CVSS v4.0 FAQ*.  
  Metric groups, the CVSS-B, BT, BE, and BTE names, the severity bands, and the FAQ's statement that base scores are not risk. Source for J.13.

- **FIRST.**  
  *Exploit Prediction Scoring System (EPSS)*: overview, data page, and FAQ.  
  30-day exploitation probability, daily scores and percentiles, model versions (v4 from March 17, 2025; v5 from June 15, 2026), and the API's lookup purpose. Source for J.13 and the EPSS input in 10.7.

- **NIST.**  
  *NISTIR 7695, Common Platform Enumeration: Naming Specification Version 2.3* (2011).  
  The CPE 2.3 formatted string and its example. Source for J.13.

- **GitHub; OpenSSF.**  
  *GitHub Advisory Database* (`github/advisory-database` README); *OSV Schema* (`ossf/osv-schema`).  
  GHSA ID form, curator review, OSV format and its ecosystems. Source for J.13.

- **National Institute of Standards and Technology (NIST).**  
  *National Vulnerability Database (NVD).*  
  U.S. government repository of CVE records with CVSS scores, affected products, and references.

- **Forum of Incident Response and Security Teams (FIRST).**  
  *Common Vulnerability Scoring System version 3.1: Specification Document.*  
  Defines CVSS scoring and the Low, Medium, High, and Critical severity bands.

- **Barth, A.**  
  *HTTP State Management Mechanism (RFC 6265).*  
  Internet Engineering Task Force specification that defines cookies and the Secure and HttpOnly attributes.

- **Help Net Security.**  
  *To counter cookie theft, Chrome ships device-bound session credentials (April 10, 2026).*  
  Reports that Chrome 146 for Windows binds sessions to a TPM-held key and issues short-lived cookies.

- **Evans, C.**  
  *Alert: vsftpd download backdoored (July 3, 2011).*  
  Disclosure by vsftpd's author that the 2.3.4 download had been replaced with a backdoored copy.

- **Ji, Y., Fitzgerald, J., Chen, Y., & Xiao, C.**  
  *PGMiner: New cryptocurrency mining botnet delivered via PostgreSQL (December 10, 2020).*  
  Unit 42 analysis of a botnet that guesses PostgreSQL passwords and then runs commands through COPY FROM PROGRAM.

- **IETF.**  
  *RFC 9112, HTTP/1.1*, June 2022 (Sec. 6.3, message body length); *RFC 9700, Best Current Practice for OAuth 2.0 Security*, January 2025 (Sec. 2.1, exact redirect URI matching); *RFC 8725, JSON Web Token Best Current Practices*, February 2020 (Sec. 2.1 attacks, Sec. 3.1 algorithm verification).  
  Sources for the request smuggling, OAuth redirect, and JWT rows in Appendix J.11.

- **OWASP.**  
  *SAML Security Cheat Sheet*, accessed December 2026.  
  Signature validation guidance written in response to the 2012 signature wrapping research: schema validation with local schemas, absolute XPath for security elements. Source for the SAML row in Appendix J.11.

- **Duo Security.**  
  *Duo Finds SAML Vulnerabilities Affecting Multiple Implementations* (DUO-PSA-2017-003), February 27, 2018.  
  XML comments inside a signed `NameID` truncated the identity in six libraries and products (CVE-2017-11427 to 11430, CVE-2018-0489, CVE-2018-7340). Source for the comment injection example in Appendix J.11.

- **PortSwigger.**  
  *Web Security Academy: web cache poisoning, web cache deception, HTTP Host header attacks*, accessed December 2026.  
  Mechanisms and defenses for the cache and Host header rows in Appendix J.11.

- **Birgisson, A., Politz, J. G., Erlingsson, Ú., Taly, A., Vrable, M., & Lentczner, M.**  
  "Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud," *Network and Distributed System Security Symposium (NDSS)*, 2014.  
  Bearer credentials with chained-HMAC caveats that a holder can add and cannot remove. Used in J.6.

- **Szekeres, L., Payer, M., Wei, T., & Song, D.**  
  "SoK: Eternal War in Memory," *IEEE Symposium on Security and Privacy*, 2013.  
  The memory-exploitation model, how stack cookies, DEP, and ASLR are bypassed, and the roughly 10% overhead limit on adopted protections. Used in J.12.

- **National Security Agency & Cybersecurity and Infrastructure Security Agency.**  
  *Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development.* Cybersecurity Information Sheet, June 24, 2025.  
  Recommendation of memory-safe languages for new code, adoption without full rewrites, and hardening of existing C and C++. Used in J.12.

- **LibreChat.**  
  *Source code, version 0.8.9* (OpenID Connect strategy, account creation, and registration service). <https://github.com/danny-avila/LibreChat>  
  Shows which login methods read the registration setting and which ones apply the first-user administrator rule. Source for the example in J.14.

- **Traefik Labs.**  
  *Headers with Aliasing Names*; *EntryPoints* (option `aliasHeadersStrategy`); *Migration: v3.7.12*. Traefik documentation, accessed December 2026. <https://doc.traefik.io/traefik/security/header-aliases/>  
  Why header names with punctuation alias each other in CGI, WSGI, and PHP backends, which middlewares rely on the option, and the `keep`, `delete`, and `reject` values. Used in J.15.

- **Traefik Labs.**  
  *ForwardAuth identity spoofing via dot-form header alias*, GitHub security advisory GHSA-rf44-j88r-hh8c, August 2026. <https://github.com/traefik/traefik/security/advisories/GHSA-rf44-j88r-hh8c>  
  Affected versions, the dot-form bypass of the earlier underscore fix, and the statement that unmaintained lines get no patch of their own. Used in J.13 and J.15.

- **Traefik Labs.**  
  *Releases* (versions, active support, and security support dates). Traefik documentation, accessed December 2026. <https://doc.traefik.io/traefik/deprecation/releases/>  
  Example of a vendor support table with separate end dates for bug fixes and security fixes. Used in J.13.

- **PostgreSQL Global Development Group.**  
  *Predefined Roles* (`pg_read_all_data`); *pg_dump* (`--enable-row-security`); *pg_dumpall* (`--no-role-passwords`). PostgreSQL 17 documentation.  
  What the read-all role grants and does not grant, the row-security error during a dump, and dumps of role definitions without `pg_authid`. Used in J.7.

## Network Defense

- **IETF.**  
  *RFC 5731 (EPP Domain Name Mapping), RFC 8659 (DNS Certification Authority Authorization), RFC 9162 (Certificate Transparency Version 2.0, Experimental; obsoletes RFC 6962), and RFC 8555 (ACME).*  
  Client and server domain status codes behind registrar and registry locks, CAA checks before issuance, Certificate Transparency logs, and automated certificate issuance. Used in the Domain or DNS Hijack and Certificate Authority Compromise or Certificate Expiry Outage plays.


- **Ptacek, T. H., & Newsham, T. N.**  
  *Insertion, Evasion, and Denial of Service: Eluding Network Intrusion Detection.* Secure Networks, Inc., 1998.  
  The three failure classes in Appendix K.5.

- **Scarfone, K., & Hoffman, P.**  
  *Guidelines on Firewalls and Firewall Policy (NIST SP 800-41 Rev. 1), 2009.*  
  Default-deny firewall policy, ruleset specificity and ordering, and management of firewalls over their life cycle.

- **Scarfone, K., & Mell, P.**  
  *Guide to Intrusion Detection and Prevention Systems (IDPS) (NIST SP 800-94), 2007.*  
  Defines IDPS components (sensors and agents, management servers, database servers, consoles) and the signature-based, anomaly-based, and stateful protocol analysis detection methods.

- **Nelson, A., Rekhi, S., Souppaya, M., & Scarfone, K.**  
  *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile (NIST SP 800-61 Rev. 3), 2025.*  
  Places incident response inside CSF 2.0 risk management. Supersedes SP 800-61 Rev. 2, listed above.

- **NSA.**  
  *Reducing the Risk of Simple Network Management Protocol (SNMP) Abuse,* Cybersecurity Information Sheet U/OO/6042135-26, version 1.1, July 2026.  
  SNMPv3 with authPriv, separate passwords, read and write separation, views, access lists, and a separate management network. Source for the SNMP block in K.8.

- **NIST.**  
  *SP 800-153, Guidelines for Securing Wireless Local Area Networks (WLANs)* (2012), and *SP 800-97, Establishing Wireless Robust Security Networks: A Guide to IEEE 802.11i* (2007).  
  Federal wireless guidance applied in K.12. SP 800-153 Section 3.3 recommends continuous WLAN monitoring that detects rogue access points and unauthorized clients, with assessments at least quarterly where that monitoring is absent; cited in the Rogue or Look-Alike Wireless Access Point play.

- **iPXE project.**  
  *Chainloading iPXE* (https://ipxe.org/howto/chainloading) and *Embedded scripts* (https://ipxe.org/embed), accessed December 8, 2026.  
  The chainload loop and the three ways to stop it: a DHCP rule for iPXE clients, `autoexec.ipxe`, and an embedded script. Source for K.13.

- **Kali Linux.**  
  *Kali Linux Forensics Mode* (https://www.kali.org/docs/general-use/kali-linux-forensics-mode/), accessed December 8, 2026.  
  The vendor's statement that forensic mode does not touch the internal disk, use swap, or automount media. The validation procedure in Investigations tests that statement.

- **Claise, B. (Ed.), Trammell, B. (Ed.), & Aitken, P.**  
  *Specification of the IP Flow Information Export (IPFIX) Protocol for the Exchange of Flow Information (RFC 7011)*, IETF, September 2013.  
  The flow record export format that gateways and routers use, with NetFlow v9 as its predecessor. Source for the flow records subsection in 8.1.

- **Franke, D., Sibold, D., Teichel, K., Dansarie, M., & Sundblad, R.**  
  *Network Time Security for the Network Time Protocol (RFC 8915)*, IETF, September 2020.  
  The NTS key exchange over TLS (TCP port 4460), cookies, and the authentication of each NTP packet. Source for K.14.

- **Malhotra, A., Cohen, I. E., Brakke, E., & Goldberg, S.**  
  *Attacking the Network Time Protocol*, Network and Distributed System Security Symposium (NDSS), 2016.  
  On-path and off-path attacks that shift the clock of an NTP client or stop its synchronization. Source for K.14.

- **chrony project.**  
  *chrony.conf(5)* and *chronyc(1)* manual pages (version 4.2, checked December 14, 2026).  
  The `nts`, `minsources`, `nocerttimecheck`, `cmdport`, and `ratelimit` directives, and the `authdata` command. Source for K.14.

- **Microsoft.**  
  *Windows Time service tools and settings*, Microsoft Learn (checked December 14, 2026).  
  The domain time hierarchy with the PDC emulator of the forest root domain as the source, and the `w32tm` settings. No NTS setting is documented. Source for K.14.

- **systemd project.**  
  *timesyncd: add NTS support*, pull request #39010, github.com/systemd/systemd (checked December 14, 2026).  
  NTS for systemd-timesyncd is upstream work, not in the versions that common distributions ship. Ubuntu changed its default client to chrony with NTS in 25.10 (Launchpad bug 2111342). Source for K.14.

- **Cloudflare.**  
  *Cache documentation: Default cache behavior; Cache responses; Origin cache control; Cache Rules order and priority; Purge cache.* <https://developers.cloudflare.com/cache/>  
  The file extensions that Cloudflare stores by default, the effect of `private`, `no-store`, and `no-cache`, the edge time setting that ignores the origin's header, and the rule that the last matching cache rule wins. Source for "Private files in a CDN cache" in K.3.

- **Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M.**  
  "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection," *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security (AISec '23)*, November 2023, pp. 79–90.  
  Indirect prompt injection through data that an application retrieves at inference time, a taxonomy of impacts, and demonstrations against Bing Chat and code-completion engines. Read in the arXiv version (2302.12173v2). Used in H.4.2.

## Digital Evidence & Forensics

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Best Practices for Digital Evidence Collection (18-F-002), Version 1.0, 2018.*  
  Collection at the scene: review legal authority first, determine the operational state of each device, consider capturing RAM and other volatile data, and keep chain of custody documentation contemporaneous with collection. Source for Appendix M.2 through M.4 and M.6.

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Best Practices for Computer Forensic Acquisitions (17-F-002), Version 2.1, 2025.*  
  Minimize changes to the source and document the ones that cannot be avoided, use write blockers, acquire to raw format or a widely used forensic container, verify with a NIST-approved hash algorithm, run live tools from controlled media, and record the documentation fields used in the Appendix M.6 custody record. Version 2.1 corrected formatting only; the content matches Version 2.0 (2023).

- **Brezinski, D., & Killalea, T.**  
  *Guidelines for Evidence Collection and Archiving (RFC 3227), IETF, 2002.*  
  Defines the order of volatility used in Appendix M.3.

- **NIST.**  
  *Secure Hash Standard (FIPS 180-4), 2015.*  
  Specifies SHA-256 and the other SHA-2 algorithms.

- **Federal Rules of Evidence (28 U.S.C. App.).**  
  *Rules 902(11), 902(13), and 902(14), as amended December 1, 2017, with Advisory Committee Notes.*  
  Rule 902(14) makes data copied from an electronic device self-authenticating when a qualified person certifies it was authenticated by a process of digital identification; the Advisory Committee Note names the hash value as the ordinary process and states that the certification establishes authenticity only. Rule 902(11) supplies the written notice requirement.

- **Kent, K., Chevalier, S., Grance, T., & Dang, H.**  
  *Guide to Integrating Forensic Techniques into Incident Response (NIST SP 800-86), 2006.*  
  Defines the forensic process for IT staff as collection, examination, analysis, and reporting, written from an IT perspective and not as legal advice. Appendix M covers its collection phase.

- **Lyle, J., et al.**  
  *Digital Investigation Techniques: A NIST Scientific Foundation Review (NIST IR 8354), 2022.*  
  Finds digital investigation techniques reliable when used appropriately and names three limits: incomplete discovery, extraneous material in deleted-file recovery, and artifact meaning that changes across software versions. Cited in Appendix N.4.

- **International Organization for Standardization (ISO) / IEC.**  
  *ISO/IEC 27037:2012, Guidelines for identification, collection, acquisition and preservation of digital evidence; ISO/IEC 27041:2015 (assurance of investigative methods), 27042:2015 (analysis and interpretation), 27043:2015 (incident investigation principles and processes).* *(Paywalled)*  
  International vocabulary for evidence handling. 27037 Annex B lists the minimum documentation for transferring evidence.

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Best Practices for Digital Evidence Acquisition, Preservation, and Analysis from Cloud Service Providers (23-F-004), Version 1.1, January 13, 2025.*  
  Legal process to the provider when compulsory process is needed, native export tools when available (with a warning that they may be incomplete), client and API access as a fallback, preservation requests citing 18 U.S.C. § 2703(f), MFA obstacles, hashing of acquired data, and timestamp distortion in exports. Cited in Appendix M.4.

- **Lahr, T.**  
  *UAC (Unix-like Artifacts Collector), version 3.4.0, September 2026.*  
  Live response collection script for AIX, ESXi, FreeBSD, Linux, macOS, NetBSD, NetScaler, OpenBSD, and Solaris. Artifacts are defined in YAML and grouped in profiles (`ir_triage`, `full`, and `offline` for a mounted image). It runs from the responder's copy but calls the host's own commands, and it skips network file systems by default. Cited in the Unix / Linux Intrusion play.

- **Microsoft.**  
  *AVML (Acquire Volatile Memory for Linux), version 0.21.0, October 2026.*  
  Static userland memory capture for Linux on x86_64 and arm64. It reads `/proc/kcore`, `/dev/crash`, or `/dev/mem`, writes LiME format, can write to standard output or upload to storage, and cannot read memory when kernel lockdown is on. Cited in the Unix / Linux Intrusion play.

- **Ayers, R., Brothers, S., & Jansen, W.**  
  *Guidelines on Mobile Device Forensics (NIST SP 800-101 Rev. 1), May 2014.*  
  Preservation, acquisition, examination, analysis, and reporting of data from mobile devices. Supersedes the 2007 edition; acquisition methods predate current phone operating systems.

- **CISA, with the FBI, UK NCSC, Australian Cyber Security Centre, and other partners.**  
  *Threat Actors Exploit Multiple Vulnerabilities in Ivanti Connect Secure and Policy Secure Gateways (AA24-060B)*, February 29, 2024.  
  Found that attackers deceived both the internal and external Ivanti Integrity Checker Tools, and that in CISA's tests an attacker kept root-level persistence after a factory reset. Source for the edge-device section of the Critical Vulnerability Prioritization play and the Edge Device or VPN Appliance Compromise play.

- **CISA, with the Australian Cyber Security Centre, Canadian Centre for Cyber Security, New Zealand NCSC, and UK NCSC.**  
  *Technical Approaches to Uncovering and Remediating Malicious Activity (AA20-245A)*, September 1, 2020.  
  Its "common mistakes in incident handling" section lists actions that warn the attacker: touching attacker infrastructure, blocking attacker infrastructure before scoping, and credential resets before scoping. It also lists remediation that loses volatile data and fixing symptoms without the root cause. Source for Section 9.4.

- **Okta Security.**  
  *Tracking Unauthorized Access to Okta's Support System*, October 20, 2023, and *Unauthorized Access to Okta's Support Case Management System: Root Cause and Remediation*, November 3, 2023.  
  From September 28 to October 17, 2023, an attacker read files attached to support cases for 134 customers. Some were HAR files with session tokens, used to take over sessions at five customers. Okta's remediation included advice to sanitize HAR files before sharing them. Source for Appendix M.11.

- **BeyondTrust.**  
  *Okta Support Unit Breach*, October 2023.  
  Reports attacker activity about 30 minutes after a BeyondTrust engineer shared a HAR file with Okta support. Source for the timing in Appendix M.11.

- **Sharma, S. (elementalsouls), and contributors.**  
  *Claude-BugHunter*, commit d7fd6ce, December 2026. Documentation and skill content licensed CC BY 4.0; code MIT.  
  A bug-bounty methodology bundle written from the tester's side. Its evidence-hygiene guidance (cookie, token, and HAR redaction) was adapted for defenders in Appendix M.11, its notes on what testers watch for during an engagement in Section 9.4, its notes on where testers find internal package names in Appendix J.8, its MFA bypass patterns, turned into the checklist in Appendix J.10, its vulnerability-class skills, summarized as controls and detection signals in Appendix J.11, its notes on edge-device targeting, used for the edge-device section of the Critical Vulnerability Prioritization play, its identity-provider attack notes, used in the Identity Provider Compromise play, and its web vulnerability skills, used in the Web Application Compromise play.

- **Volatility Foundation.**  
  *Volatility 3* documentation and README (Volatility Software License 1.0, which covers the documentation as well as the code).  
  Plugin naming, `windows.info` as the first check, automatic Windows symbol download, and Linux symbol tables built with `dwarf2json`. Paraphrased for Examining a Memory Image; plugin names may change between releases.

- **log2timeline project.**  
  *Plaso documentation, "Creating a timeline"* (Apache 2.0), and *Timesketch* (Google, Apache 2.0).  
  The `log2timeline.py`, `psort.py`, and `psteal.py` commands. Source for Building a Timeline.

- **OpenText.**  
  *Tableau Forensic Universal Bridge T356789iu* product page.  
  Drive-bay write blocker; SATA, USB 3.0, PCIe (with a Tableau adapter), SAS, FireWire 800, and IDE; Write Block and Read/Write LED. Source for the Forensic Tool Reference table.

- **Exterro.**  
  *FTK Imager* product page and product brief.  
  Free imaging and preview tool: forensic images without changes to the original, file preview, hash reports, and memory capture. Source for the Forensic Tool Reference table.

- **Velocidex.**  
  *WinPmem* README (github.com/Velocidex/WinPmem; Apache 2.0).  
  Open-source physical memory acquisition for Windows; Linpmem is the Linux version. Source for the Forensic Tool Reference table.

- **Basis Technology (The Sleuth Kit).**  
  *Autopsy analysis features* and *Autopsy licenses* pages, sleuthkit.org.  
  Timeline analysis, keyword search, and web artifact extraction; Autopsy 3 and 4 under Apache 2.0. Source for the Forensic Tool Reference table.

- **Velocidex.**  
  *Velociraptor documentation, "collector" command* (Velociraptor is AGPL 3.0).  
  Building an offline collector from a spec file. Source for the triage collector step in the Windows Intrusion play.

- **Kroll.**  
  *KAPE end user license agreement.*  
  The free license covers use on systems the licensee owns or controls, for internal business use only. Source for the MSP caution in the Windows Intrusion play.

- **GCHQ.**  
  *CyberChef* (github.com/gchq/CyberChef; Apache 2.0).  
  Client-side decoding recipes, the Magic operation, and the downloadable standalone copy. Used in Forensic Methodology and the Employee / Collaborator Phishing play.

- **VirusTotal.**  
  *YARA documentation: Writing YARA rules; Running YARA from the command line* (yara.readthedocs.io).  
  Rule syntax and the `-r` and `-s` options. Used in Forensic Methodology.

- **InQuest.**  
  *awesome-yara* (github.com/InQuest/awesome-yara).  
  Index of public YARA rule sets and tools. Used in Forensic Methodology.

- **Microsoft Sysinternals.**  
  *Autoruns for Windows v14.3* (learn.microsoft.com/sysinternals/downloads/autoruns), June 2026.  
  Autorunsc options for autostart categories, CSV output, hashes, and signature checks. Used in the Windows Intrusion play.

- **Karneades.**  
  *Awesome Malware Persistence* (github.com/Karneades/awesome-malware-persistence; CC0).  
  Persistence locations by platform, including kernel modules and eBPF on Linux. Used in the Windows and Unix / Linux Intrusion plays.

## US Law for Incident Responders

- **United States Code.**  
  *47 U.S.C. § 333, Willful or malicious interference.*  
  "No person shall willfully or maliciously interfere with or cause interference to any radio communications of any station licensed or authorized by or under this chapter or operated by the United States Government." Basis for the caution on wireless containment in the Rogue or Look-Alike Wireless Access Point play.

- **U.S. Court of Appeals for the Tenth Circuit.**  
  *United States v. Ackerman, 831 F.3d 1292 (10th Cir. 2016).*  
  Treated NCMEC as a government entity, and in the alternative as the government's agent, and held that opening an email AOL's filter had flagged but no AOL employee had opened exceeded AOL's private search. On remand, suppression was denied under the good-faith exception, affirmed in 2020. Source for Appendix N.1.

- **U.S. Court of Appeals for the Ninth Circuit.**  
  *United States v. Wilson, No. 18-50440 (9th Cir. Sept. 21, 2021).*  
  An officer who viewed email attachments flagged by Google's automated hash matching, which no Google employee had viewed, exceeded the private search. Source for Appendix N.1.

- **U.S. Supreme Court.**  
  *O'Connor v. Ortega, 480 U.S. 709 (1987); City of Ontario v. Quon, 560 U.S. 746 (2010).*  
  A public employer's work-related search of an employee's office, desk, or files needs no warrant or probable cause and is judged on reasonableness; *Quon* upheld a city's review of an officer's on-duty text transcripts as justified at inception and not excessively intrusive. Source for Appendix N.6.

- **U.S. Court of Appeals for the Fourth Circuit.**  
  *United States v. Simons, 206 F.3d 392 (4th Cir. 2000).*  
  An Internet policy stating the employer would audit, inspect, and monitor use left the employee no reasonable expectation of privacy in his Internet activity or downloaded files; the warrantless office entry was upheld under *O'Connor*. Source for Appendix N.6.

- **U.S. District Court for the Western District of Texas.**  
  *Steve Jackson Games, Inc. v. United States Secret Service, 816 F. Supp. 432 (W.D. Tex. 1993).*  
  The seizure violated the Privacy Protection Act and the Stored Communications Act; reading stored email was not an interception under the Wiretap Act. Damages of $51,040 under the PPA and $1,000 per plaintiff under the SCA. Source for Appendix N.6.

- **U.S. Congress.**  
  *Privacy Protection Act of 1980, 42 U.S.C. § 2000aa; USA PATRIOT Act § 217, codified at 18 U.S.C. § 2511(2)(i), with the definition of computer trespasser at § 2510(21).*  
  The trespasser exception requires the owner or operator's authorization, a lawful investigation, reason to believe the communications are relevant, and capture of only the trespasser's communications. Source for Appendix N.6.

- **U.S. Supreme Court.**  
  *Van Buren v. United States, 593 U.S. 374 (2021).*  
  A person exceeds authorized access under the CFAA when they obtain information from areas of a computer that are off limits to them; misuse of information they may access is outside the statute. Source for Appendix N.3.

- **U.S. Congress.**  
  *Electronic Communications Privacy Act: 18 U.S.C. § 2511 (interception), § 2701 (stored communications), § 2703(f) (preservation requests).*  
  Section 2511(2)(a)(i) provider exception and (2)(d) consent exception; § 2701(c)(1) exception for conduct authorized by the service provider; § 2703(f) 90-day provider preservation on governmental request, renewable once. Source for Appendix N.2 and N.5.

- **U.S. Congress.**  
  *Computer Fraud and Abuse Act, 18 U.S.C. § 1030.*  
  Federal offense of accessing a computer without authorization or exceeding authorized access.

- **U.S. Department of Justice.**  
  *Criminal Resource Manual 1053: Exceptions to the Prohibitions: Interceptions by Providers of Wire or Electronic Communications Service.*  
  DOJ's narrow reading of the § 2511(2)(a)(i) provider exception.

- **National Institute of Justice.**  
  *Electronic Crime Scene Investigation: A Guide for First Responders, 2nd ed. (NCJ 219941), 2008.*  
  Warns that improperly accessing data on electronic devices may violate ECPA and the Privacy Protection Act of 1980.

- **Federal Rules of Evidence 901 and 702 (28 U.S.C. App.).**  
  *Rule 901 (authenticating evidence); Rule 702 (expert testimony), as amended December 1, 2023.*  
  Rule 702 now requires the proponent to show the court that it is more likely than not that expert testimony meets each reliability requirement. Rules 902(11), (13), and (14) are listed under Digital Evidence & Forensics.

- **Federal Rules of Civil Procedure.**  
  *Rule 37(e), Failure to Preserve Electronically Stored Information.*  
  Curative measures for prejudice from lost ESI; adverse inference, jury instruction, dismissal, or default only on a finding of intent to deprive. Source for Appendix N.5.

- **U.S. Congress.**  
  *18 U.S.C. § 2252A (possession and access offense, (a)(5)(B); affirmative defense, (d)) and § 2258A (provider reporting to NCMEC), as amended by the REPORT Act, Pub. L. 118-59 (May 7, 2024).*  
  Source for Appendix M.10. The REPORT Act extended provider preservation of reported content from 90 days to one year.

- **U.S. Department of Justice.**  
  *Wellness Challenges for Law Enforcement Personnel, June 2023 (part of the 2023 National Strategy for Child Exploitation Prevention and Interdiction).*  
  Documents secondary traumatic stress among personnel exposed to child sexual abuse material; recommendations on training, leadership, staffing, and funding; NCMEC's Safeguard program.

- **National Center for Missing & Exploited Children (NCMEC).**  
  *CyberTipline.*  
  Reporting channel for apparent child sexual exploitation: report.cybertip.org and 1-800-843-5678.

- **United States District Court, Eastern District of Virginia.**  
  *In re Capital One Customer Data Security Breach Litigation,* No. 1:19-md-2915, order of the magistrate judge (June 2020), affirmed by the district judge, as reported by Hunton Andrews Kurth ("Forensic Report Deemed Not Privileged; Capital One Ordered to Release Report," July 2020) and Kelley Drye.  
  The pre-breach statement of work, the same-scope letter agreement through counsel, distribution to four regulators and the accountant, and the "substantially similar form" reasoning. Source for N.7. Federal Rule of Civil Procedure 26(b)(3) (work product) is the rule applied.

## Investigations (Reference Section)

- **Microsoft (Sysinternals and Windows documentation), Microsoft Learn.**  
  *SDelete v2.06* (how SDelete renames a file 26 times before deletion); *Streams v1.6* and the `dir` command reference (`/r` displays alternate data streams); *Locate and correct disk space problems on NTFS volumes* (Explorer and `dir` report only the primary data stream); Azure Monitor *SecurityEvent* queries (Event ID 1102, audit log cleared). Sources for the anti-forensics table in Forensic Methodology.

- **Microsoft.**  
  *Troubleshoot unexpected reboots using system event logs*; *Advanced troubleshooting for Event ID 41: "The system has rebooted without cleanly shutting down first."* Microsoft Learn.  
  Meaning and source of events 13, 41, 1001, 1074, 6006, and 6008, and the cases where event 41 is missing. Used in How the Last Windows Shutdown Ended in Forensic Methodology.

- **Afonin, O., ElcomSoft.**  
  *What TRIM, DRAT, and DZAT Really Mean for SSD Forensics*, June 2, 2025.  
  After TRIM, drives with DRAT return the same value (usually zeros) and drives with DZAT guarantee zeros for trimmed blocks, even when the data remains in NAND; older drives may be undefined; repeated images of the same SSD can produce different hashes. Source for the SSD note in Forensic Methodology.

- **Hak5; Bastille Networks.**  
  Hak5, *O.MG Cable tier comparison* (product specifications); Bastille, *O.MG Cable* (research page).  
  Hak5 lists self-destruct and geofencing on its O.MG devices and spoofing of any USB VID/PID and network MAC address. Bastille notes a recovered cable may contain nothing and that detection works against the implant's radio. Microsoft Learn, *SetupAPI Device Installation Log Entries*, documents SetupAPI.dev.log in %SystemRoot%\inf. Sources for the USB implant row.

- **Wojner, C., CERT.at.**  
  *DensityScout* (Build 45, ISC license) and *ProcDOT* (version 1.2, Build 55, donationware), software pages at cert.at/en/downloads/software.  
  DensityScout's ABS-mode thresholds (under 0.1 packed, above 0.9 normal), the `-pe -p 0.1 -o` example, and ProcDOT's inputs (Procmon CSV and PCAP) and dependencies (Graphviz, WinDump or tcpdump). Source for Free Triage Tools in Forensic Methodology.

- **NIST Computer Security Resource Center Glossary.**  
  *Cyclic redundancy check* (from IETF RFC 4949), *checksum*, and *message digest* (from NIST SP 800-86).  
  A CRC is not a cryptographic hash and is used where accidental changes are expected; changing one bit of data yields a completely different message digest. Source for the checksum note in Appendix M.5.

- **Vijayan, J., Computerworld.**  
  *'Iceman' Pleads Guilty to Massive Computer Hacking*, June 30, 2009.  
  Max Ray Butler rigged his computers to wipe incriminating evidence with two keystrokes and used rented apartments and a high-powered antenna to hide his location. Source for the wipe-trigger note in Appendix M.4.

- **Rathbun, A., Kroll.**  
  *Detecting and Analyzing Timestomping Using KAPE and Timeline Explorer* (`$MFT`), June 13, 2022.  
  Compares `$STANDARD_INFORMATION` (0x10) and `$FILE_NAME` (0x30) created timestamps and flags zero sub-second values. Source for the timestomping row.

- **U.S. Department of Justice, Computer Crime and Intellectual Property Section (CCIPS).**  
  *Searching and Seizing Computers and Obtaining Electronic Evidence in Criminal Investigations, 3rd ed., 2009; Prosecuting Computer Crimes, 2010; policies on 18 U.S.C. § 2705(b) nondisclosure orders, 2017, supplemented May 27, 2022.*  
  Fourth Amendment and statutory (Wiretap Act, SCA, Pen/Trap) process for digital evidence. Predates *Riley* and *Carpenter*.

- **U.S. Supreme Court.**  
  *Riley v. California, 573 U.S. 373 (2014); Carpenter v. United States, 585 U.S. 296 (2018).*  
  Warrant generally required to search a seized phone's data (*Riley*, unanimous) and to obtain historical cell-site location information (*Carpenter*, 5-4).

- **U.S. Congress.**  
  *Stored Communications Act, 18 U.S.C. § 2703 (required disclosure) and § 2705 (delayed notice).*  
  Process tiers for subscriber information, non-content records, and content; the § 2703(d) "specific and articulable facts" standard.

- **UN Office of the High Commissioner for Human Rights & Human Rights Center, UC Berkeley School of Law.**  
  *Berkeley Protocol on Digital Open Source Investigations, 2022 (advance version 2020).*  
  Professional, methodological, and ethical principles; online inquiry through investigative analysis; annex templates for investigation plans, threat and risk assessment, digital landscape assessment, data collection, and tool validation.

- **International Organization for Standardization (ISO) / IEC.**  
  *ISO/IEC 17025:2017, General requirements for the competence of testing and calibration laboratories.* *(Paywalled)*  
  The accreditation standard for forensic laboratories.

- **Forensic Science Regulator (England and Wales).**  
  *Forensic Science Regulator Code of Practice, Version 1, 2023.*  
  Statutory code under the Forensic Science Regulator Act 2021, in force from October 2, 2023, assessed by UKAS against ISO/IEC 17025:2017.

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Core Competencies for Digital Forensics (12-F-006); Best Practices for Personnel Presenting Digital Evidence in Legal Proceedings (23-Q-001), February 2, 2024.*  
  Examiner competency areas and testimony guidance.

- **National Center for Missing & Exploited Children (NCMEC).**  
  *CyberTipline Data, 2025; testimony of Yiota Souras before the House Energy and Commerce Committee, March 26, 2025.*  
  2025 report, file, referral, escalation, and international distribution figures; 36.2 million reports in 2023 and the report-bundling feature.

- **Office of Juvenile Justice and Delinquency Prevention (OJJDP).**  
  *Internet Crimes Against Children Task Force Program.*  
  61 task forces, more than 6,200 agencies, FY 2025 funding, and 2025 investigation and arrest totals.

- **U.S. Department of Justice.**  
  *2023 National Strategy for Child Exploitation Prevention and Interdiction, June 2023.*  
  Whole-of-society strategy built on 14 subject-matter reports.

- **Congressional Research Service.**  
  *IF12688, June 2024.*  
  Reports GAO's finding that the 2023 National Strategy did not fully include 9 of 19 required elements, and that it has not been issued biennially.

- **INTERPOL.**  
  *International Child Sexual Exploitation (ICSE) database; news release of September 7, 2026.*  
  Victim and offender identification totals since 2011.

- **Brown, R., Oldenburg, E., and Cole, J.**  
  *"Project VIC: Helping to Identify and Rescue Children from Sexual Exploitation," Police Chief, June 6, 2018.*  
  Project VIC's 2011 origin, shared categorized hash sets, the VICS data format, and exposure reduction.

- **Internet Watch Foundation (IWF).**  
  *Annual Data and Insights Report 2025.*  
  2025 report totals, hashing method and all-time Hash List totals, Member subscriptions, and CAID upload.

- **The Brussels Times.**  
  *"European police identify 18 child victims of sexual abuse," September 18, 2026.*  
  Results of Europol's 19th Victim Identification Taskforce, September 7 to 18, 2026.

- **Australian Centre to Counter Child Exploitation (ACCCE).**  
  *About Stop Child Abuse, Trace an Object.*  
  Europol's 2017 start, the Australian launch in 2021, and public report totals.

- **Office of Juvenile Justice and Delinquency Prevention (OJJDP).**  
  *SHIFT: Supporting Heroes in Mental Health Foundational Training (training provider page, The Innocent Justice Foundation).*  
  Audience and components of the SHIFT program.

- **Thorn; Orrick, Herrington & Sutcliffe.**  
  *Summaries of the REPORT Act, 2024.*  
  Secondary summaries of the Act's expanded reporting categories, self-reporting immunity, and NCMEC vendor liability.

- **Covington & Burling, Inside Privacy.**  
  *Commentary on United States v. Wilson, 2021.*  
  Describes growing tension among the circuits on the private search doctrine and hash matching.

- **Dingledine, R., Mathewson, N., & Syverson, P.**  
  "Tor: The Second-Generation Onion Router," *13th USENIX Security Symposium*, 2004.  
  Circuit design, and the stated limits on end-to-end timing attacks and protocol normalization. Used in the OSINT network identity note.

- **Dittrich, D., Carpenter, K., & Karir, M.**  
  "The Internet Census 2012 Dataset: An Ethical Examination," *IEEE Technology and Society Magazine* 34(2), June 2015, pp. 40–46.  
  The Carna botnet scan examined against the Menlo Report principles, and the use of data that could not ethically be collected. Used in the OSINT section on data from unauthorized access.

- **US Department of Homeland Security, Science and Technology Directorate.**  
  *The Menlo Report: Ethical Principles Guiding Information and Communication Technology Research,* August 2012.  
  The four principles: respect for persons, beneficence, justice, and respect for law and public interest. Used in the OSINT section on data from unauthorized access.

- **Conway, P., Redmond, T., Lundrigan, S., et al.**  
  "Protecting the Protectors: Moral Injury, Coping Styles, and Mental Health of UK Police Officers and Staff Investigating Child Sexual Abuse Material," *Depression and Anxiety*, vol. 2024, November 23, 2024.  
  Survey of 661 investigators: elevated depression and anxiety, no elevated PTSD; success and support protect; moral injury and institutional betrayal predict worse outcomes; exposure effects much smaller. Used in Investigator Wellness.

- **Burruss, G. W., Holt, T. J., & Wall-Parker, A.**  
  "The Hazards of Investigating Internet Crimes Against Children: Digital Evidence Handlers' Experiences with Vicarious Trauma and Coping Behaviors," *American Journal of Criminal Justice* 43(3), September 2018, pp. 433–447.  
  Survey of 360 US officers trained in cybercrime and digital evidence work: exposure to material that involves crimes against children raises secondary trauma and, through it, coping behaviors. Used in Investigator Wellness.

- **Lundmark, R., Lindholm, A., Lindberg, O., & Rantatalo, O.**  
  "Wellbeing Among Police Personnel Investigating Online Child Sexual Abuse: A Scoping Review," *Trauma, Violence & Abuse* 27(4), October 2026, pp. 1734–1747.  
  Scoping review of 33 empirical studies; open access, DOI 10.1177/15248380251358228. Used in Investigator Wellness.

- **Paquet-Clouston, M., Haslhofer, B., & Dupont, B.**  
  "Ransomware payments in the Bitcoin ecosystem," *Journal of Cybersecurity* 5(1), 2019.  
  A method on the GraphSense platform applied to 35 ransomware families; a lower bound of USD 12,768,536 (22,967.54 BTC) in payments from 2013 to mid-2017; a market concentrated in a few families. Used in Cryptocurrency Tracing.

- **Patsakis, C., Politou, E., Alepis, E., & Hernandez-Castro, J.**  
  "Cashing out crypto: state of practice in ransom payments," *International Journal of Information Security* 23(2), 2024, pp. 699–712.  
  Traces 285 addresses of 29 ransomware groups to exchanges with GraphSense and Scorechain; open access under CC BY 4.0, DOI 10.1007/s10207-023-00766-z. Used in Cryptocurrency Tracing.

- **Oosthoek, K., Cable, J., & Smaragdakis, G.**  
  "A Tale of Two Markets: Investigating the Ransomware Payments Economy," *Communications of the ACM* 66(8), August 2023, pp. 74–83.  
  The Ransomwhere crowdsourced tracker: 13,497 ransom payments to 87 actors, worth more than $101 million; commodity ransomware and ransomware as a service as two markets. Used in Cryptocurrency Tracing.

- **Meurs, T., Cartwright, E., Cartwright, A., et al.**  
  "You Can't Talk Your Way Out of Cyber Extortion: An Empirical Study of Ransomware Negotiations," *Proceedings of the 2026 ACM SIGSAC Conference on Computer and Communications Security (CCS '26)*, November 2026, pp. 3699–3713.  
  Payment outcomes follow the victim's early conditions, above all recoverable backups; no evidence that cyber insurance directly increases payment. The conference text was not available; the findings were checked against the authors' working paper, *The Ransomware Pricing Paradox: An Empirical Study of the Six Stages of Ransomware Negotiations* (Tinbergen Institute Discussion Paper TI 2025-052/VII, with H. Houba and D. Woods). Used in Ransomware Investigations.

- **Matthijsse, S. R., Moneva, A., van 't Hoff-de Goede, M. S., & Leukfeldt, E. R.**  
  "Examining ransomware payment decision-making among small- and medium-sized enterprises," *European Journal of Criminology* 22(4), July 2025, pp. 625–645.  
  Vignette experiment with 445 Dutch owners and managers; no backup and advice to pay from a cybersecurity company raise the likelihood of payment; affordability does not. Used in Ransomware Investigations.

- **Voce, I., & Morgan, A.**  
  "Victim decision-making during ransomware attacks," *Trends & Issues in Crime and Criminal Justice*, no. 731, Australian Institute of Criminology, July 2026.  
  Interviews with 33 victims; rare negotiation; most refused to pay because they distrusted the offenders. Used in Ransomware Investigations.

## Privacy Law (Appendix O)

- **U.S. Department of Health and Human Services.**  
  *45 CFR 164.402, definition of unsecured protected health information.*  
  PHI made unusable, unreadable, or indecipherable by the methods in HHS guidance is not unsecured, so its loss is not a reportable breach. Used in the Lost or Stolen Device play.


- **Organisation for Economic Co-operation and Development (OECD).**  
  *Recommendation of the Council concerning Guidelines Governing the Protection of Privacy and Transborder Flows of Personal Data, adopted September 23, 1980, revised July 11, 2013.*  
  The eight principles in Appendix O.1.

- **U.S. Department of Health and Human Services.**  
  *HITECH Act (2009), Subtitle D; HIPAA Breach Notification Rule, 45 CFR §§ 164.400–414.*  
  Business associate obligations and the 500-person HHS and media notice thresholds.

- **Federal Trade Commission.**  
  *Standards for Safeguarding Customer Information (Safeguards Rule), 16 CFR Part 314, notification amendment, 88 Fed. Reg. 77499 (November 13, 2023), effective May 13, 2024.*  
  FTC notice within 30 days of discovering unauthorized acquisition of unencrypted customer information of 500 or more consumers.

- **Federal Trade Commission.**  
  *Identity Theft Red Flags Rule, 16 CFR Part 681.*  
  Written Identity Theft Prevention Program for financial institutions and creditors with covered accounts, approved by the board.

- **Federal Trade Commission.**  
  *Children's Online Privacy Protection Rule, 16 CFR Part 312, amendments published April 22, 2025, effective June 23, 2025.*  
  Adds biometric and government-issued identifiers to personal information; compliance generally required by April 22, 2026.

- **Universal Service Administrative Company / FCC.**  
  *Children's Internet Protection Act (CIPA) requirements for E-rate.*  
  Technology protection measure, internet safety policy, public notice and hearing, and school monitoring and education requirements.

- **U.S. Department of Education.**  
  *Family Educational Rights and Privacy Act, 34 CFR Part 99.*

- **U.S. Congress.**  
  *Federal Information Security Modernization Act of 2014.*  
  OMB policy authority, DHS operational authority, and seven-day notice to Congress of major incidents.

- **PCI Security Standards Council.**  
  *PCI DSS v4.0.1; guidance on e-commerce requirements effective after March 31, 2025.*  
  Requirements 6.4.3 and 11.6.1 for payment page scripts and tampering detection.

- **U.S. Code.**  
  *5 U.S.C. § 552 (FOIA) and § 552a (Privacy Act); 13 U.S.C. § 9 (census confidentiality); 18 U.S.C. § 2721 (Driver's Privacy Protection Act); 29 U.S.C. § 794d (Section 508); 39 U.S.C. § 404(c) (sealed mail); 47 U.S.C. § 551 (cable subscriber privacy); E-Government Act of 2002, Pub. L. 107-347, § 208; Computer Security Act of 1987, Pub. L. 100-235.*  
  Statute text behind the Appendix O.3 table.

- **Electronic Frontier Foundation.**  
  *Section 215 Expired: Year in Review 2020, December 29, 2020.*  
  Section 215, roving wiretap, and lone wolf authorities lapsed March 15, 2020, with the sunset exception for ongoing investigations.

- **European Parliament and Council.**  
  *General Data Protection Regulation (EU) 2016/679, Articles 3, 33, 34, and 83.*

- **National People's Congress of China.**  
  *Personal Information Protection Law, effective November 1, 2021.*  
  Extraterritorial scope (Article 3), cross-border transfer mechanisms (Articles 38–40), and penalties (Article 66).

- **Government of India, Ministry of Electronics and Information Technology.**  
  *Digital Personal Data Protection Act, 2023, and Digital Personal Data Protection Rules, 2025 (notified November 13, 2025).*  
  Phased commencement, 72-hour detailed breach report to the Data Protection Board, and the penalty schedule.

- **California Privacy Protection Agency.**  
  *California Finalizes Regulations to Strengthen Consumers' Privacy,* September 23, 2025; California Civil Code § 1798.150.  
  Regulations effective January 1, 2026, with cybersecurity audit certifications due from April 1, 2028 for businesses over $100 million in revenue; the private right of action for breaches caused by unreasonable security. Source for the CCPA row in O.2.

- **MultiState.**  
  *Twenty-Four States Now Have Comprehensive Consumer Privacy Laws,* October 28, 2026.  
  The state count used in O.2, with the note that counts differ on Florida.

- **Sweeney, L.**  
  "k-Anonymity: A Model for Protecting Privacy," *International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems* 10(5), 2002, pp. 557–570.  
  Re-identification of the Massachusetts GIC medical records by linking a voter list on ZIP code, birth date, and sex; the k-anonymity definition. Used in O.6.

- **Narayanan, A., & Shmatikov, V.**  
  "Robust De-anonymization of Large Sparse Datasets," *IEEE Symposium on Security and Privacy*, 2008, pp. 111–125; and "Robust De-anonymization of Large Sparse Datasets: A Decade Later," May 21, 2019.  
  Netflix Prize records matched to IMDb ratings; 99% unique with eight ratings and dates. Used in O.6.

- **Ohm, P.**  
  "Broken Promises of Privacy: Responding to the Surprising Failure of Anonymization," 57 *UCLA Law Review* 1701 (2010).  
  The argument that privacy law rests on a mistaken belief in anonymization. Used in O.6.

- **US Department of Health and Human Services.**  
  *Guidance Regarding Methods for De-identification of Protected Health Information in Accordance with the HIPAA Privacy Rule;* 45 CFR 164.514(b).  
  Expert Determination and Safe Harbor, the 18 identifier categories, ZIP code and date rules. Used in O.6.

- **Regulation (EU) 2016/679 (GDPR), Recital 26.**  
  Pseudonymized data as personal data; anonymous information outside the Regulation; the "means reasonably likely to be used" test. Used in O.6.

## Continuity & Recovery (Section 17)

- **National Cybersecurity Center of Excellence (NIST).**  
  *Protecting Data from Ransomware and Other Data Loss Events: A Guide for Managed Service Providers to Conduct, Maintain and Test Backup Files* (undated).  
  States the 3-2-1 rule on page 2: three copies of important files, on two media types, with one copy off-site. Source for 17.3.

- **Reutter, M.**  
  *Brave faces and tight lips as City Hall seeks to normalize a hacked government*, Baltimore Brew, May 15, 2019.  
  Baltimore employees had pens and paper but could not reach the data their work needed; the city stopped real property transactions. Source for the Interim Systems note in 17.4.

- **Bitdefender (HotForSecurity).**  
  *Google cuts Baltimore off Gmail as city officials struggle with RobbinHood ransomware aftermath*, May 27, 2019.  
  Citing The Baltimore Sun: Google's automated security disabled the Gmail accounts Baltimore created as temporary email, because many new accounts were created in one place. Source for 17.4.

- **Freed, B. (StateScoop).**  
  *Before cyberattack, Baltimore saved data only on local hard drives*, September 27, 2019.  
  The city audit found performance data lost because staff stored it on their own drives without backup; the CIO admitted BCIT had no disaster response plan for an attack of the May 7 scale; the 13-bitcoin (about $76,000) demand. Source for 17.2.

- **Associated Press (The Washington Times).**  
  *Audit finds Baltimore workers using outdated data storage*, September 28, 2019.  
  The city refused the ransom, and recovery cost at least $18 million. Source for 17.2.

- **Toner, E.**  
  *Planning to Failover*, GovLoop (undated).  
  A team with nightly offsite backups but no recovery environment faced a recovery of days; it moved to two active data centers and tested real-time failover on its most critical applications. Background for the failover testing paragraph in 17.5.

- **U.S. Department of Homeland Security, Office of Inspector General.**  
  *Management Alert: FEMA Did Not Safeguard Disaster Survivors' Sensitive Personally Identifiable Information (OIG-19-32)*, March 15, 2019.  
  FEMA sent a TSA contractor more than 20 unnecessary data fields per survivor for about 2.3 million survivors; the contractor kept 30 days of logs. Source for the data minimization and log retention steps in the Third-Party Compromise play.

- **Microsoft.**  
  *Overview of OneDrive in Microsoft 365* (Files Restore) and *Responding to ransomware attacks* (Microsoft Defender XDR playbook), Microsoft Learn.  
  Files Restore rolls a OneDrive back to any point in the past 30 days; Microsoft advises restoring only after the attacker is evicted. Source for the Files Restore step in the Ransomware play.

- **ASHRAE Technical Committee 9.9.**  
  *Thermal Guidelines for Data Processing Environments, 5th ed., reference card (2021).*  
  Recommended equipment inlet range of 18 to 27 °C (64.4 to 80.6 °F) for classes A1 to A4; allowable range for class A1 of 15 to 32 °C. Source for the cooling trigger in the Facility / Environmental play.

- **National Fire Protection Association.**  
  *NFPA 25, Standard for the Inspection, Testing, and Maintenance of Water-Based Fire Protection Systems, Chapter 15 (Impairments).*  
  Impairment procedures include notifying the fire department, the insurance carrier, and the alarm company while a system is out of service, and an approved fire watch. Summarized from J.F. Ahern Co., *Fire Protection System Impairments & Emergency Responses* (June 14, 2023). Source for the Facility / Environmental play.

- **Fire Systems, Inc.**  
  *How Does a Pre-Action Sprinkler System Work?* (January 18, 2025).  
  Pre-action pipes hold air until detection; a double-interlock system releases water only when a detector and a sprinkler head have both activated. Source for the pre-action recommendation in the Facility / Environmental play.

- **Swanson, M., Bowen, P., Phillips, A. W., Gallup, D., & Lynes, D.**  
  *Contingency Planning Guide for Federal Information Systems (NIST SP 800-34 Rev. 1), May 2010.*  
  Plan types, the three-step business impact analysis, MTD/RTO/RPO, alternate site types, the seven-step planning process, and the activation, recovery, and reconstitution phases.

- **Grance, T., Nolan, T., Burke, K., Dudley, R., White, G., & Good, T.**  
  *Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities (NIST SP 800-84), September 2006.*  
  Defines tabletop (discussion-based) and functional (simulated operational) exercises.

- **Microsoft.**  
  *Maximum tolerance for computer clock synchronization* (security policy setting), Microsoft Learn.  
  Kerberos accepts a timestamp only when client and domain controller clocks differ by less than this setting; the default is five minutes. Source for the time synchronization step in the 17.4 restore order.

- **Stipes, C.**  
  *New Report Details Impact of Winter Storm Uri on Texans*, University of Houston, March 29, 2021.  
  Hobby School of Public Affairs survey (YouGov, March 9 to 19, 2021, 1,500 respondents): 69% of Texans lost power, for an average of 42 hours, and 49% lost running water. Cited in 17.6.

- **NIST.**  
  *Computer Security Resource Center Glossary; NIST SP 800-72, Guidelines on PDA Forensics (2004); OSAC Lexicon.*  
  Sources for the forensically clean, inculpatory evidence, exculpatory evidence (ANSI/ASB Standard 154, 2024), steganography, anti-forensic, write-blocker, free space, wiping, bit stream imaging, and chain of custody entries in the Forensics Glossary.

- **NIST Computer Forensics Tool Testing (CFTT) Program.**  
  *Forensic File Carving Tool Specification, Draft Version 1.0, April 1, 2014.*  
  Definition of file carving used in the Forensics Glossary.

- **Conlan, K., Baggili, I., & Breitinger, F.**  
  *Anti-forensics: Furthering digital forensic science through a new extended, granular taxonomy.* DFRWS USA, 2016.  
  Defines anti-forensics and groups it into data hiding, artifact wiping, trail obfuscation, and attacks against forensic tools and processes.

- **U.S. Supreme Court.**  
  *Brady v. Maryland, 373 U.S. 83 (1963).*  
  Prosecution must disclose material exculpatory evidence. Cited in the Forensics Glossary.

- **U.S. Court of Appeals for the Sixth Circuit.**  
  *United States v. Warshak, 631 F.3d 266 (6th Cir. 2010).*  
  Warrant required to compel stored email content; SCA unconstitutional to the extent it allows less.

- **U.S. Courts, Federal Rules of Criminal Procedure.**  
  *Rule 41, Search and Seizure, subdivision (b)(6), effective December 1, 2016 (Cornell Legal Information Institute text).*  
  Remote access warrants for media whose location is concealed through technological means, or for protected computers damaged in five or more districts.

- **U.S. Courts of Appeals (Playpen NIT warrant).**  
  *United States v. Werdene, No. 16-3588 (3d Cir. Feb. 21, 2018); United States v. Eldred, No. 17-3367 (2d Cir. Aug. 9, 2019).*  
  The NIT warrant exceeded Rule 41(b) as it then read; the good-faith exception barred suppression. *Eldred* notes the nine circuits that ruled before it.

- **Cox, J. (Motherboard).**  
  *The FBI Hacked Over 8,000 Computers In 120 Countries Based on One Warrant, 2016.*  
  Reach of the Playpen NIT from evidentiary hearing testimony.

- **Associated Press; Sullum, J. (Reason); Thomson, I. (The Register).**  
  *Child Porn Case Dropped as US Refuses to Show Software Code (AP via KSL, March 8, 2017); Feds Drop Child Porn Charges, Saying the Source of Their Evidence Is Secret (Reason, March 7, 2017); FBI Let Alleged Pedo Walk Free Rather Than Explain How They Snared Him (The Register, January 6, 2017).*  
  *United States v. Michaud*: the defense request for the NIT code, the disclosure ruling, suppression, and the dismissal motion.

- **Deedman, R., and Propp, K. (Lawfare).**  
  *The U.K.-U.S. Data Access Agreement, June 20, 2025.*  
  The UK agreement was signed in 2019 and in force in 2022; the Australia agreement was signed in 2021 and in force in 2024; Canada and EU negotiations continue. Checked against the DOJ CLOUD Act Resources page, December 12, 2026.

- **Covington & Burling (Inside Privacy).**  
  *CLOUD Act Creates New Framework for Cross-Border Data Access, March 2018.*  
  The § 2703(h) comity motion and the preserved common-law comity challenge for countries without an agreement.

- **U.S. Supreme Court.**  
  *United States v. Microsoft Corp., 584 U.S. ___, 138 S. Ct. 1186 (April 17, 2018) (per curiam).*  
  The CLOUD Act made moot the dispute over a warrant for email stored in Dublin.

- **Compelled unlocking decisions.**  
  *State v. Andrews (N.J. 2020); State v. Valdez (Utah 2023); United States v. Payne, 99 F.4th 495 (9th Cir. 2024), cert. denied, No. 24-5871; United States v. Brown, 125 F.4th 1186 (D.C. Cir. 2025).*  
  Passcodes and biometric unlocking under the Fifth Amendment: the state split on passcodes and the circuit divide on biometrics.

- **U.S. House Judiciary Committee.**  
  *Testimony of Acting Assistant Attorney General Elana Tyrangiel on ECPA reform, March 19, 2013.*

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Best Practices for Personnel Presenting Digital Evidence in Legal Proceedings (23-Q-001), Version 1.1, February 2, 2024.*

- **U.S. Supreme Court.**  
  *Giglio v. United States, 405 U.S. 150 (1972).*  
  Impeachment material about prosecution witnesses must be disclosed.

- **U.S. Department of Justice, Attorney General's Cyber-Digital Task Force.**  
  *Cryptocurrency: An Enforcement Framework, October 2020.*

- **U.S. Department of Justice.**  
  *Blanche, T., Ending Regulation by Prosecution (Deputy Attorney General memorandum), April 7, 2025.*  
  Disbanded the National Cryptocurrency Enforcement Team and set current digital asset enforcement priorities.

- **U.S. Attorney's Office, Northern District of California.**  
  *Department of Justice Seizes $2.3 Million in Cryptocurrency Paid to the Ransomware Extortionists Darkside, June 2021.*

- **U.S. Department of Justice.**  
  *Bitfinex hack laundering arrests and seizure of approximately 94,000 bitcoin, February 8, 2022.*

- **Federal Bureau of Investigation, Internet Crime Complaint Center.**  
  *Internet Crime Report 2025, April 2026.*  
  Ransomware complaint and loss figures in Ransomware Investigations.

- **U.S. Department of Justice.**  
  *U.S. Department of Justice Disrupts Hive Ransomware Variant, January 26, 2023.*

- **UK National Crime Agency.**  
  *International investigation disrupts the world's most harmful cyber crime group (Operation Cronos), February 20, 2024.*

- **Scientific Working Group on Digital Evidence (SWGDE).**  
  *Best Practices for Mobile Device Evidence Collection, Preservation, Handling, and Acquisition (18-F-003), Version 2.0, August 21, 2025.*

- **Apple.**  
  *Apple Platform Security: Data Protection classes.*

- **Google, Android Open Source Project.**  
  *File-based encryption.*  
  Credential encrypted and device encrypted storage; file-based encryption required on devices launching with Android 10 or later.

- **Council of Europe.**  
  *Convention on Cybercrime (ETS No. 185), 2001, and Second Additional Protocol (CETS No. 224), 2022; treaty milestones page.*

- **U.S. Department of Justice.**  
  *CLOUD Act Resources; Criminal Resource Manual 276, Treaty Requests; United States Signs Protocol to Strengthen International Law Enforcement Cooperation to Combat Cybercrime, May 12, 2022.*

- **United Nations Office on Drugs and Crime.**  
  *United Nations Convention against Cybercrime, adopted December 24, 2024.*

## Breach Notification Law (Appendix F)

- **FIRST.**  
  *Traffic Light Protocol (TLP): FIRST Standards Definitions and Usage Guidance, Version 2.0*, August 2022, and the FIRST release of August 5, 2022 ("TLP:WHITE has become TLP:CLEAR").  
  The labels, definitions, and marking rules in Appendix F, and the STIX TLP 1.0 note in Appendix E.

- **State of Texas.**  
  *Texas Business & Commerce Code § 521.053, Notification Required Following Breach of Security of Computerized Data.*  
  Individual notice no later than 60 days after determining a breach occurred; Attorney General notice no later than 30 days after that determination when 250 or more Texas residents are affected.

- **State of California.**  
  *California Civil Code § 1798.82.*  
  Breach notification statute that prescribes the notice headings used in the Appendix F customer disclosure template.

- **U.S. Securities and Exchange Commission.**  
  *Cybersecurity Risk Management, Strategy, Governance, and Incident Disclosure (Final Rule), 2023; Form 8-K Item 1.05.*  
  Requires public companies to disclose a material cybersecurity incident within four business days of determining materiality.

- **U.S. Department of Health and Human Services.**  
  *HIPAA Breach Notification Rule, 45 CFR §§ 164.400–414.*  
  Individual notice within 60 days of discovery; HHS notice within 60 days for breaches affecting 500 or more people.

- **European Parliament and Council.**  
  *General Data Protection Regulation (EU) 2016/679, Article 33.*  
  Supervisory authority notice within 72 hours of becoming aware of a personal data breach, where feasible.

- **U.S. Congress.**  
  *Cyber Incident Reporting for Critical Infrastructure Act of 2022 (CIRCIA).*  
  Sets 72-hour incident and 24-hour ransom payment reporting to CISA for covered entities, effective when CISA's final rule takes effect.

## Assessment, Audit & Control Frameworks (Appendix I, Assessment & Audit)

- **NIST.**  
  *Guide for Conducting Risk Assessments (SP 800-30 Rev. 1)*, September 2012.  
  The four-step assessment process, the likelihood, impact, and risk scales (Tables G-5, H-3, I-2), and the risk table columns (Table I-5) behind the risk register on the Risk Assessment page.

- **Quinn, S., Ivy, N., Chua, J., Barrett, M., Feldman, L., Topper, D., Witte, G., and Gardner, R. (NIST).**  
  *Using Business Impact Analysis to Inform Risk Prioritization and Response (NIST IR 8286D-upd1)*, February 2025.  
  Leadership's risk appetite and tolerance are inputs to the BIA, and the BIA's output is the foundation for the enterprise risk management and cybersecurity risk management integration in the IR 8286 series. Source for 17.2 and the Risk Assessment page.

- **NIST.**  
  *Managing Information Security Risk: Organization, Mission, and Information System View (SP 800-39)*, March 2011.  
  The risk responses (accept, avoid, mitigate, share, transfer) on the Risk Assessment page.

- **NIST.**  
  *Protecting Controlled Unclassified Information in Nonfederal Systems and Organizations (SP 800-171 Rev. 3), 2024; Rev. 2 (2020) as enforced by DoD.*  
  Source for Appendix I.8.

- **U.S. Department of Defense.**  
  *Cybersecurity Maturity Model Certification, DFARS final rule, published September 10, 2025, effective November 10, 2025.*  
  Levels 1 through 3 and the four-phase implementation schedule in Appendix I.8.

- **NIST.**  
  *Developing Security, Privacy, and Cybersecurity Supply Chain Risk Management Plans for Systems (SP 800-18 Rev. 2), June 30, 2026.*  
  Supersedes SP 800-18 Rev. 1 (2006), withdrawn June 30, 2026.

- **General Services Administration, FedRAMP.**  
  *FedRAMP Consolidated Rules for 2026 (CR26): FedRAMP Certification; NTC-0004, Initial Outcome from RFC-0020 FedRAMP Authorization Designations (February 25, 2026); NTC-0007, Initial Outcome from RFC-0022 Leveraging External Frameworks (March 3, 2026); FedRAMP 20x Phase 2 Recap.*  
  Certification types, paths, and Classes A to D with their mapping to the former baselines, effective dates, and the 20x pilot phases in Appendix I.8.

- **Center for Internet Security (CIS).**  
  *CIS Critical Security Controls Version 8.1, June 2024.* <https://www.cisecurity.org/controls>  
  18 Controls and 153 Safeguards in three Implementation Groups; IG1 is 56 Safeguards. Mapped in Appendix I.1, with the Control 5 and 6 Safeguards from pp. 32 to 38 of the v8.1 guide.

- **National Institute of Standards and Technology (NIST).**  
  *SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations, Release 5.2.0, August 27, 2025; SP 800-53A Rev. 5, Assessing Security and Privacy Controls; SP 800-53B, Control Baselines.*  
  Twenty control families, the Low/Moderate/High/Privacy baselines, and the examine, interview, and test assessment methods with depth and coverage. Used in Appendix I.3 and the Audit Engagement Runbook.

- **National Institute of Standards and Technology (NIST).**  
  *SP 800-115, Technical Guide to Information Security Testing and Assessment, September 2008.*  
  Review, target identification and analysis, and target vulnerability validation techniques; source for the scan versus penetration test distinction.

- **National Institute of Standards and Technology (NIST).**  
  *SP 800-128, Guide for Security-Focused Configuration Management of Information Systems.*  
  Defines security-focused configuration management.

- **Cooke, I. (ISACA).**  
  *IS Audit Basics: Audit Programs. ISACA Journal, Vol. 4, July 1, 2017.* <https://www.isaca.org/resources/isaca-journal/issues/2017/volume-4/is-audit-basics-audit-programs>  
  Defines the audit program, gives the five steps for building one, and sets the order for choosing criteria (organization's standards first, then a disclosed external standard). Used in the Audit Engagement Runbook, Phase 1, and Audit Readiness.

- **ISACA.**  
  *COBIT 2019 Framework: Governance and Management Objectives.*  
  Forty objectives across the EDM, APO, BAI, DSS, and MEA domains. Summarized in Appendix I.5.

- **American Institute of Certified Public Accountants (AICPA).**  
  *SOC 1, SOC 2, and SOC 3 reporting; 2017 Trust Services Criteria (with revised points of focus, 2022).*  
  Report types, Type 1 and Type 2, and the five Trust Services Categories. Summarized in Appendix I.6.

- **Esser, M. R., Assistant Inspector General for Audits, U.S. Office of Personnel Management.**  
  *Statement before the House Committee on Oversight and Government Reform, June 16, 2015.*  
  OIG FISMA audit history: governance material weakness FY 2007 to FY 2013 (p. 2), 11 of 21 systems without valid authorization in FY 2014 (p. 3), no PIV authentication on 47 major applications (p. 5). Case study in the Audit Engagement Runbook.

- **The Institute of Internal Auditors (IIA).**  
  *Global Internal Audit Standards, released January 2024, effective January 9, 2025.*  
  Standard 14.3 (Evaluation of Findings) requires criteria, condition, cause, and effect for each finding; source for the finding format and auditor ethics in Assessment & Audit.

- **Johnson, R., Weiss, M., & Solomon, M. G.**  
  *Auditing IT Infrastructures for Compliance, 3rd ed. Jones & Bartlett Learning, 2024.*  
  The seven domains of a typical IT infrastructure used as the scoping model in Audits, Assessments & Tests.

- **Fielder, W.**  
  *Recovering from a Failed Security Audit: A Case Study. GIAC Security Essentials (GSEC) practical, c. 2003 (audit conducted spring 2001).* <https://www.giac.org/paper/gsec/2902/recovering-failed-security-audit-case-study/104890>  
  An outside audit's three findings at a post-secondary education agency, the larger set the internal team found by searching for the same causes, and the policy, patching, and training changes that followed. Source for the search-for-the-same-cause step in Audit Readiness.

- **W3C.**  
  *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, December 12, 2024. <https://www.w3.org/TR/WCAG22/>  
  Success Criterion 1.4.1, Use of Color: color is not the only visual means of conveying information. Source for the rating-in-words rule in Presenting to Non-Technical Audiences.

- **US Government Accountability Office and CIGIE.**  
  *Federal Information System Controls Audit Manual (FISCAM),* GAO-26-108633, June 29, 2026 (replaces GAO-24-107026, September 2024). US government work.  
  General control categories (security management, access controls, segregation of duties, configuration management, contingency planning) and business process controls; the framework is not intended to be used as criteria. Category names checked against the 2024 edition. Source for IT General Controls in the Audit Engagement Runbook.

- **Gelbstein, E. (ISACA).**  
  *IS Audit Basics: Risk-Based Audit Planning for Beginners,* ISACA Journal, 2017, vol. 2; and *IS Audit Basics: Auditing IS/IT Risk Management, Part 1,* ISACA Journal, 2016, vol. 2. Copyright ISACA; paraphrased.  
  The five planning steps, the audit universe areas, and the checks for auditing risk management. Source for the annual audit plan in the Audit Engagement Runbook.

- **US Securities and Exchange Commission.**  
  *Definition of the Term Significant Deficiency,* Release 33-8829, August 2007, with the material weakness definition in SEC rules and auditing standards.  
  The deficiency, significant deficiency, and material weakness definitions in Findings & Reporting.

- **CompTIA.**  
  *Security+ SY0-701 Exam Objectives,* version 5.0, objective 5.2.  
  The quantitative risk terms (SLE, ALE, ARO, exposure factor) used in Risk Assessment.

- **NIST.**  
  *SP 800-37 Rev. 2, Risk Management Framework for Information Systems and Organizations,* and *SP 1314, NIST RMF Small Enterprise Quick Start Guide* (July 2024).  
  The plan of action and milestones (POA&M) and the small-enterprise introduction cited in Risk Assessment.

- **NIST.**  
  *SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations* (2022), and SP 800-53 Rev. 5 controls SA-9 (external system services) and SR-8 (notification agreements).  
  The federal basis for 13.6.

## Operating System Hardening (Appendix P)

- **OpenBSD Project.**  
  *sshd_config(5)*, *ssh-keygen(1)* (section CERTIFICATES). OpenSSH manual pages.  
  `TrustedUserCAKeys`, `AuthorizedPrincipalsFile`, certificate principals, validity, the `source-address` and `force-command` critical options, and the `permit-pty` and forwarding extensions. Used in P.8.

- **Langasek, S. (vorlon).**  
  *SSHd now uses socket-based activation (Ubuntu 22.10 and later).* Ubuntu Discourse, August 24, 2022.  
  OpenSSH in Ubuntu uses systemd socket activation by default from `openssh-server` 1:9.0p1-1ubuntu1 (Ubuntu 22.10). Used in P.1.

- **Microsoft.**  
  *Advanced Audit Policy Configuration; Windows security baseline.* Microsoft Learn.  
  Audit Logon subcategory, its events (4624, 4625), and the Group Policy paths for audit and account policy settings in P.2.

- **Microsoft.**  
  *Policy CSP: DeviceLock.* Microsoft Learn.  
  "Minimum password length," "Relax minimum password length limits," and "Minimum password length audit": the 14-character legacy limit and how to raise it.

- **Microsoft.**  
  *Group Policy application rules for domain controllers; Configure fine grained password policies for Active Directory Domain Services; Group Policy processing.* Microsoft Learn.  
  Account Policies take effect for domain accounts only from a GPO linked to the domain; fine-grained password policies apply to global security groups and users; GPO processing order.

- **Center for Internet Security.**  
  *CIS Benchmarks.*  
  Consensus configuration baselines per operating system and version. The measurement standard P points to for anything beyond a handful of hosts.

- **Duebendorfer, T., & Frei, S.**  
  *Why Silent Updates Boost Security.* ETH Zurich, TIK Report 302, 2009.  
  21-day update uptake for Chrome (97%), Firefox (85%), Safari 3.1.1 (53%), and Opera (24%), and the restart that a silent update still needs. Used in P.5 Patching.

- **Microsoft.**  
  *Detect and remediate RC4 usage in Kerberos*; *Event 4768: A Kerberos authentication ticket (TGT) was requested*; *KB5073381: How to manage Kerberos KDC usage of RC4 for service account ticket issuance changes related to CVE-2026-20833* (January 13, 2026); *KB5014754: Certificate-based authentication changes on Windows domain controllers.*  
  Ticket encryption type `0x17`, Pre-Authentication Type 0, the April 14 and July 2026 RC4 enforcement phases and KDCSVC events 201 to 209, and the February 11 and September 9, 2025 strong certificate mapping dates. Used in P.3.

- **Schroeder, W., & Christensen, L.**  
  *Certified Pre-Owned: Abusing Active Directory Certificate Services.* SpecterOps, June 17, 2021.  
  The ESC1 to ESC8 misconfiguration classes and their preventive and detective guidance. Used in P.3.

- **Hildreth, J., and contributors.**  
  *Locksmith* (github.com/jakehildreth/Locksmith; PowerShell Gallery).  
  AD CS misconfiguration and CA auditing checks with fixes. Used in P.3.

- **Elastic.**  
  *Potential Shadow Credentials added to AD Object* (prebuilt detection rule documentation).  
  Event 5136 on `msDS-KeyCredentialLink`, the audit policy and audit rule it needs, and the Entra Connect and AD FS exceptions. Used in P.3.

- **Akamai Security Research (Y. Gordon).**  
  Blog posts on BadSuccessor (May 2025) and on Microsoft's patch for it (August 2025); Microsoft CVE-2025-53779.  
  dMSA migration abuse on Windows Server 2025 and the August 2025 fix. Used in P.3.

- **Proxmox Server Solutions.**  
  *Proxmox VE Administration Guide: User Management* (pve.proxmox.com), and the July 2025 pve-devel patch series adding the `VM.GuestAgent.*` privileges.  
  Separated and full-privilege API tokens, `Sys.Console`, and `VM.GuestAgent.Unrestricted`. Used in P.7.

- **CISA & FBI.**  
  *ESXiArgs Ransomware Virtual Machine Recovery Guidance*, joint Cybersecurity Advisory, February 8, 2023; VMware VMSA-2021-0002 (CVE-2021-21974).  
  The OpenSLP flaw on port 427 and the recovery script. Used in P.7.

- **Microsoft.**  
  *Active Directory Forest Recovery: Reset the krbtgt password*; *Active Directory accounts* (KRBTGT account maintenance); *Microsoft Defender for Identity: Account security posture assessments* (Change password for krbtgt account). Microsoft Learn, accessed December 2026.  
  Two resets more than the maximum ticket lifetime apart (10 hours by default), password history of 2, event ID 9 after the reset, and the 180-day assessment. Used in the P.3 domain controller baseline.

## EU Incident Reporting (Appendix R)

- **European Union.**  
  *Regulation (EU) 2024/2847 (Cyber Resilience Act)*, Official Journal, October 23, 2024.  
  Article 14 (24-hour early warning, 72-hour notification, final report 14 days after a fix for actively exploited vulnerabilities or one month after the notification for severe incidents; severe incident definition; informing users in 14(8)); Article 16 (ENISA Single Reporting Platform); Article 64(2) and (10) (fines up to €15 million or 2.5%; no fines on micro and small enterprises for a late early warning, or on open-source software stewards); Article 69(3) (Article 14 covers products placed on the market before December 11, 2027); Article 71(2) (Article 14 applies from September 11, 2026; the rest from December 11, 2027).

- **European Union.**  
  *Directive (EU) 2022/2555 (NIS2)*, Official Journal, December 27, 2022.  
  Article 2 (medium-sized enterprises and larger; DNS, TLD, and trust service providers at any size); Article 23(3) and (4) (significant incident; early warning 24 hours, notification 72 hours, final report one month); Article 26(1)(b) and (3) (digital infrastructure and service providers outside the EU name a representative); Article 34(4) and (5) (maximum fines of at least €10 million or 2% and €7 million or 1.4%); Article 41 (transposition by October 17, 2024).

- **European Union.**  
  *Regulation (EU) 2022/2554 (DORA)*, Article 19, with Commission Delegated Regulation (EU) 2025/301 (time limits) and (EU) 2024/1772 (classification criteria), as summarized by the Austrian Financial Market Authority, *DORA: ICT-related incidents*.  
  Initial notification within 4 hours of classification as major and no later than 24 hours from discovery; intermediate report 72 hours after the initial notification; final report no later than one month after the latest intermediate report; noon on the next working day for certain entities when a deadline falls on a weekend or holiday.

- **ENISA.**  
  *Single Reporting Platform (SRP)* pages and FAQ, and *The CRA Single Reporting Platform is launched* (news release).  
  The platform has operated since September 11, 2026, at portal.cra-srp.enisa.europa.eu, and sends each report to the CSIRT coordinator and ENISA.

- **ENISA.**  
  *Vulnerability Services* (EUVD and EU KEV Catalogue) and *Consult the European Vulnerability Database to enhance your digital security* (news release, 2025).  
  The EUVD is provided for by NIS2, includes CISA's KEV data, and has dashboards for critical, exploited, and EU-coordinated vulnerabilities; the EU KEV Catalogue lists vulnerabilities exploited in attacks on EU entities.

- **ManageEngine Insights.**  
  *The Netherlands gave 8,000 organizations five weeks to prepare for NIS2* (2026), citing the RegDossier transposition tracker.  
  22 of the 27 member states had a NIS2 law in force by July 18, 2026.

- **European Commission; Council of the EU.**  
  *Digital Omnibus* proposal, COM(2025) 837, November 19, 2025, and the Council negotiating mandate of October 21, 2026, as summarized by Usercentrics, *What to Know About the EU's Digital Omnibus Package*, and RegReportingDesk, *Digital Omnibus Incident Reporting: The Council Mandate* (both November 2026).  
  Proposed GDPR Article 33 change to 96 hours and a high-risk threshold; the Council replaced the single EU entry point with national entry points; the Parliament had not adopted a position.

## Real-World Incident Sources

After-action reports, advisories, court records, regulatory filings, and vendor post-mortems behind the Real-World Examples section of each play.

- **Congressional Research Service.**  
  *Department of Veterans Affairs: Information Security and Information Technology Management Reorganization*, RL33612, August 14, 2006. Read from a copy the author supplied.  
  The May 2006 VA laptop theft, the notification delay, and the VA's data-handling directives (Lost or Stolen Device play).

- **US Department of Health and Human Services, Office for Civil Rights.**  
  *Resolution Agreement and Corrective Action Plan*, BlueCross BlueShield of Tennessee, March 2012. Read from a copy the author supplied.  
  The theft of 57 hard drives, the alert left until Monday, the $1,500,000 payment, and the corrective action plan (Lost or Stolen Device play).

- **FBI, CISA, and partners (RCMP, ASD's ACSC, AFP, CCCS, NCSC-UK).**  
  Joint advisory AA23-320A, *Scattered Spider*, November 16, 2023, updated July 29, 2025; FBI, CISA, and HHS, joint advisory AA23-353A, *#StopRansomware: ALPHV Blackcat*, December 19, 2023, updated February 2024. Read from copies the author supplied.  
  Help desk impersonation, MFA transfer, and remote access tools (Social Engineering play); ALPHV affiliate methods and healthcare targeting (Ransomware play).

- **Anthropic.**  
  *Disrupting the first reported AI-orchestrated cyber espionage campaign*, November 13, 2025.  
  Claude Code misused by a group assessed as Chinese state-sponsored against about thirty targets. GenAI Tool Incident play.

- **Cloudflare.**  
  *Inside Mirai the Infamous IoT Botnet: A Retrospective Analysis*, December 14, 2017; *The mechanics of a sophisticated phishing scam and how we stopped it*, August 9, 2022; *HTTP/2 Rapid Reset: deconstructing the record-breaking attack*, October 10, 2023; *How Cloudflare mitigated yet another Okta compromise*, October 20, 2023; *Post Mortem on Cloudflare Control Plane and Analytics Outage*, November 4, 2023; *Exploitation of Log4j CVE-2021-44228 before public disclosure and evolution of evasion and exfiltration*, December 14, 2021; *Tracing Soon-to-Expire Federal .gov Certificates with CT Monitors*, January 23, 2019; *Addressing the unauthorized issuance of multiple TLS certificates for 1.1.1.1*, September 4, 2025.  
  Mirai and Dyn (IoT, DDoS), 0ktapus (Employee Phishing), Rapid Reset (DDoS), Okta HAR files (Session Token Theft), PDX-04 power failure (Facility), Log4Shell (Critical Vulnerability Prioritization), .gov expiries and Fina CA (CA Compromise or Certificate Expiry).

- **CircleCI.**  
  *CircleCI Jan 4, 2023 security incident report*, January 12, 2023.  
  Source Code Repository or CI/CD Pipeline Compromise and Session Token Theft plays.

- **Citizen Lab.**  
  *FORCEDENTRY: NSO Group iMessage Zero-Click Exploit Captured in the Wild*, Report No. 143, September 13, 2021.  
  Smartphone Malware play.

- **CISA.**  
  *ESXiArgs-Recover* (GitHub repository `cisagov/ESXiArgs-Recover`), 2023.  
  Backup or Hypervisor Compromise play.

- **Federal Bureau of Investigation, Internet Crime Complaint Center.**  
  *2025 IC3 Annual Report* (2026); Alert I-041224-PSA, *Smishing Scam Regarding Debt for Road Toll Services*, April 12, 2024; Alert I-052126-PSA, *Kali365 Phishing-as-a-Service Kit Hijacks Microsoft 365 Access Tokens*, May 21, 2026; Alert I-052726-PSA, *Threat Actors Spoofing FIFA Websites in Advance of the 2026 World Cup*, May 27, 2026.  
  BEC totals, the Oregon city recall, and the Financial Fraud Kill Chain (BEC play); Operation Chakra and cryptocurrency investment fraud (Scam play); Customer Phishing and Identity Provider Compromise plays.

- **Google Threat Intelligence Group / Mandiant (Google Cloud).**  
  *Global DNS Hijacking Campaign: DNS Record Manipulation at Scale*, January 9, 2019; *Unauthorized Access of FireEye Red Team Tools*, December 8, 2020; *3CX Software Supply Chain Compromise Initiated by a Prior Software Supply Chain Compromise*, April 20, 2023; *Zero-Day Vulnerability in MOVEit Transfer Exploited for Data Theft*, June 2, 2023; *Barracuda ESG Zero-Day Vulnerability (CVE-2023-2868) Exploited Globally*, June 15, 2023, and *Diving Deep into UNC4841 Operations Following Barracuda ESG Zero-Day Remediation*, August 29, 2023; *Cutting Edge, Part 3: Investigating Ivanti Connect Secure VPN Exploitation and Persistence Attempts*, February 27, 2024; *UNC5537 Targets Snowflake Customer Instances for Data Theft and Extortion*, June 10, 2024; *The Cost of a Call: From Voice Phishing to Data Extortion*, June 4, 2025; *Defending Against UNC3944: Cybercrime Hardening Guidance from the Frontlines*.  
  Domain or DNS Hijack, Red Team Detection, Malicious Software Update, Third-Party Compromise, Unix / Linux Intrusion, Critical Vulnerability Prioritization, Cloud Account or Storage Exposure, Blackmail / Extortion, and Social Engineering plays.

- **Mandiant.**  
  `red_team_tool_countermeasures` (GitHub repository, README and `CVEs_red_team_tools.md`).  
  Red Team Detection play.

- **Kaspersky (Securelist).**  
  *Operation Triangulation: iOS devices targeted with previously unknown malware*, June 1, 2023; *Operation Triangulation: The last (hardware) mystery*, December 27, 2023.  
  Smartphone Malware play.

- **Microsoft.**  
  *Analyzing Solorigate, the compromised DLL file that started a sophisticated cyberattack*, December 18, 2020; *HAFNIUM targeting Exchange Servers with 0-day exploits*, March 2, 2021; *Guidance for preventing, detecting, and hunting for exploitation of the Log4j 2 vulnerability*, December 11, 2021; *Destructive malware targeting Ukrainian organizations*, January 15, 2022; *Volt Typhoon targets US critical infrastructure with living-off-the-land techniques*, May 24, 2023; *Cadet Blizzard emerges as a novel and distinct Russian threat actor*, June 14, 2023; *Analysis of Storm-0558 techniques for unauthorized email access*, July 14, 2023; *Octo Tempest crosses boundaries to facilitate extortion, encryption, and destruction*, October 25, 2023; *Midnight Blizzard: Guidance for responders on nation-state attack*, January 25, 2024; *Chinese threat actor Storm-0940 uses credentials from password spray attacks from a covert network*, October 31, 2024; *Threat actors leverage tax season to deploy tax-themed phishing campaigns*, April 3, 2025; *Lumma Stealer: Breaking down the delivery techniques and capabilities of a prolific infostealer*, May 21, 2025; *Inside Tycoon2FA: How a leading AiTM phishing kit operated at scale*, March 4, 2026; Microsoft Security Insider, *AI Application Security Series 1: AI Tools*; Microsoft Security Response Center, *Microsoft mitigated exposure of internal information in a storage account due to overly-permissive SAS token*, September 18, 2023; Security Advisory 2607712, *Fraudulent Digital Certificates Could Allow Spoofing*, August 29, 2011.  
  Large-Scale Compromise, Malicious Software Update, Windows Intrusion, Critical Vulnerability Prioritization, Destructive Attack (Wiper), Website Defacement, Malicious Network Behavior, CA Compromise or Certificate Expiry, Social Engineering, Identity Provider Compromise, IoT or Embedded Device, Trademark Infringement, Windows Malware Detection, GenAI Tool Incident, and Information Leakage plays.

- **MITRE ATT&CK.**  
  Campaigns C0024 (SolarWinds Compromise), C0029 (Cutting Edge), C0045 (ShadowRay), C0046 (ArcaneDoor), C0051 (APT28 Nearest Neighbor Campaign), C0055 (Quad7 Activity), C0057 (3CX Supply Chain Attack), C0062; groups G1015 (Scattered Spider) and G1041 (Sea Turtle); software S0366 (WannaCry), S0368 (NotPetya), S0601 (Hildegard), S0689 (WhisperGate), S1186 (Line Dancer), S1188 (Line Runner). Enterprise v20.1.  
  Campaign and software summaries, and their cited reports, for the Real-World Examples.

- **Palo Alto Networks Unit 42.**  
  *SolarStorm Supply Chain Attack Timeline*, December 2020; *Hildegard: New TeamTNT Cryptojacking Malware Targeting Kubernetes*, February 3, 2021; *Brief on Russia/Ukraine Cyber Conflict: CVE-2021-32648, WhisperGate*, January 20, 2022; *Leaked Environment Variables Allow Large-Scale Extortion Operation in Cloud Environments*, August 15, 2024; *GitHub Actions Supply Chain Attack: A Targeted Attack on Coinbase Expanded to the Widespread tj-actions/changed-files Incident*, March 20, 2025, updated April 2, 2025.  
  Malicious Software Update, Resource Hijacking, Website Defacement, Cloud Account or Storage Exposure, and Source Code Repository or CI/CD Pipeline Compromise plays.

- **Okta.**  
  *Unauthorized Access to Okta's Support Case Management System: Root Cause and Remediation*, November 3, 2023; *Okta October 2023 Security Incident Investigation Closure*, February 8, 2024.  
  Session Token Theft play.

- **U.S. Department of Justice.**  
  *Department of Justice Seizes $2.3 Million in Cryptocurrency Paid to the Ransomware Extortionists Darkside*, June 7, 2021; *Ukrainian Arrested and Charged with Ransomware Attack on Kaseya*, November 8, 2021; US Attorney's Office, N.D. Cal., *Former Chief Security Officer For Uber Charged With Obstruction Of Justice*, August 20, 2020, and *Former Chief Security Officer Of Uber Convicted Of Federal Charges For Covering Up Data Breach Involving Millions Of Uber User Records*, October 5, 2022; *Chinese National Residing In California Arrested For Theft Of Artificial Intelligence-Related Trade Secrets From Google*, March 6, 2024; Indictment, *United States v. Andrienko et al.*, Crim. No. 20-316 (W.D. Pa., October 15, 2020).  
  Ransomware, Blackmail / Extortion, Insider Abuse, and Destructive Attack (Wiper) plays. Press release text was read through the Department of Justice's public API.

- **U.S. Securities and Exchange Commission (EDGAR filings).**  
  Microsoft Corp., Form 8-K, January 19, 2024, and Form 8-K/A, March 8, 2024; MGM Resorts International, Forms 8-K, September 13 and October 5, 2023; 23andMe Holding Co., Form 8-K/A, December 1, 2023, and Form 10-K for the fiscal year ended March 31, 2024; Ubiquiti Networks, Inc., Form 8-K, August 6, 2015.  
  Identity Provider Compromise, Social Engineering, Customer Account Takeover, and BEC plays.

- **UK National Audit Office.**  
  *Investigation: WannaCry cyber attack and the NHS*, October 2017.  
  Worm Infection play.

- **UK National Cyber Security Centre.**  
  *Alert: Apache Log4j vulnerabilities*, December 10, 2021.  
  Critical Vulnerability Prioritization play.

- **Volexity.**  
  *Dark Halo Leverages SolarWinds Compromise to Breach Organizations*, December 14, 2020; *Zero-Day Exploitation of Atlassian Confluence*, June 2, 2022; *Active Exploitation of Two Zero-Day Vulnerabilities in Ivanti Connect Secure VPN*, January 10, 2024; *The Nearest Neighbor Attack: How A Russian APT Weaponized Nearby Wi-Fi Networks for Covert Access*, November 22, 2024.  
  Large-Scale Compromise, Web Application Compromise, Edge Device or VPN Appliance Compromise, Critical Vulnerability Prioritization, and Rogue or Look-Alike Wireless Access Point plays.

- **CVE Program.**  
  CVE records cited in the Real-World Examples (`CVEProject/cvelistV5`), with KEV status from the CISA Known Exploited Vulnerabilities catalog, version 2026.12.11.  
  CVE descriptions and KEV dates in every Real-World Examples section.

## Notes on Use

- Government and standards-body sources are prioritized where possible for neutrality and longevity.

- Industry reports are included where they provide **empirical data** unavailable elsewhere.

- Academic sources support human factors, systems thinking, and governance considerations.

- Paywalled sources are noted and can be cited via summaries if access is restricted.

- Industry figures (breach costs, dwell times, attack rates) go stale each year. Before a release that touches them, check for new editions of the cited reports. The community list awesome-annual-security-reports (github.com/jacobdjwilson/awesome-annual-security-reports) collects annual vendor and agency reports by category and is a quick way to find a new edition.
