# Appendix J: Application Security Reference

Lookup material for reviewing web applications and reading scanner output. Examples come from OpenVAS scans of a deliberately vulnerable Ubuntu server and from a design review of a PostgreSQL and Tomcat transaction system.

## J.1 OWASP Top 10 (2021)

Use as a design-review checklist and as shared vocabulary for scan findings. The right column is the question to ask first.

| **ID** | **Category**                               | **First question**                                                                                       |
|--------|--------------------------------------------|----------------------------------------------------------------------------------------------------------|
| A01    | Broken Access Control                      | Can a user reach a record or function that belongs to someone else? Is the check enforced on the server? |
| A02    | Cryptographic Failures                     | Does any sensitive data move or rest unencrypted?                                                        |
| A03    | Injection                                  | Does user input ever reach a query or command as code? (Cross-site scripting sits here in 2021.)         |
| A04    | Insecure Design                            | Was the design threat modeled before code was written?                                                   |
| A05    | Security Misconfiguration                  | Are default settings, sample files, and debug features still on?                                         |
| A06    | Vulnerable and Outdated Components         | Is every library and service on a supported version?                                                     |
| A07    | Identification and Authentication Failures | Does the system accept default, weak, or reused credentials?                                             |
| A08    | Software and Data Integrity Failures       | Is code and data verified before it is used?                                                             |
| A09    | Security Logging and Monitoring Failures   | Would an attack here produce an alert that someone reads?                                                |
| A10    | Server-Side Request Forgery                | Can the server be told to fetch a URL the attacker chooses?                                              |

## J.2 OWASP Top 10 Proactive Controls (2024)

The Proactive Controls are the developer-side fixes. The pairing with a Top 10 risk is a closest match by topic, not an official OWASP table.

| **ID** | **Control**                               | **Closest Top 10 risk**    |
|--------|-------------------------------------------|----------------------------|
| C1     | Implement Access Control                  | A01                        |
| C2     | Use Cryptography to Protect Data          | A02                        |
| C3     | Validate all Input & Handle Exceptions    | A03                        |
| C4     | Address Security from the Start           | A04                        |
| C5     | Secure By Default Configurations          | A05                        |
| C6     | Keep your Components Secure               | A06                        |
| C7     | Secure Digital Identities                 | A07                        |
| C8     | Leverage Browser Security Features        | A03 (cross-site scripting) |
| C9     | Implement Security Logging and Monitoring | A09                        |
| C10    | Stop Server Side Request Forgery          | A10                        |

## J.3 Common Vulnerabilities and Exposures (CVE) and CVSS

A CVE is a unique ID for one publicly disclosed vulnerability in a specific product, written CVE-year-number. Look up the details in the National Vulnerability Database (nvd.nist.gov) or at cve.org.

CVSS rates severity from 0.0 to 10.0. Scanners such as OpenVAS print the score next to each finding.

| **CVSS v3.x score** | **Severity** |
|---------------------|--------------|
| 0.1 to 3.9          | Low          |
| 4.0 to 6.9          | Medium       |
| 7.0 to 8.9          | High         |
| 9.0 to 10.0         | Critical     |

Example from scans of a deliberately vulnerable Ubuntu server:

- The UnrealIRCd backdoor finding listed CVE-2010-2075.

- The vsftpd 2.3.4 backdoor finding scored CVSS 7.5, and the report listed no CVE ID for it.

- The PostgreSQL weak password finding scored CVSS 9.0.

Playbook use: when a finding has no CVE, search NVD by product and version and work from the scanner's CVSS score until a match turns up. Combine the score with exploit availability and asset criticality, as in section 10.7. [J.13](#j13-cve-and-kev-data) covers CVE record states, CVSS v4.0, EPSS, the KEV catalog fields, and advisories with no CVE.

## J.4 Common Weakness Enumeration (CWE)

CWE is the MITRE-maintained community list of weakness types. A CVE names one flaw in one product. A CWE names the kind of mistake behind it. The CWE Top 25 appears in the References.

| **Weakness**                                   | **CWE**  | **CWE name**                                                                         |
|------------------------------------------------|----------|--------------------------------------------------------------------------------------|
| SQL injection                                  | CWE-89   | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') |
| Cross-site scripting                           | CWE-79   | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') |
| HTTP page and transactions in clear text       | CWE-319  | Cleartext Transmission of Sensitive Information                                      |
| Application account with administrative access | CWE-269  | Improper Privilege Management                                                        |
| PostgreSQL postgres/postgres login             | CWE-1392 | Use of Default Credentials                                                           |

Playbook use: cite the CVE for the product flaw and the CWE for the fix pattern.

## J.5 Worked Mapping: PostgreSQL and Tomcat Transaction System

| **Design finding**                                    | **OWASP** | **Control** | **Design principle** | **CWE** | **Fix**                                                                                |
|-------------------------------------------------------|-----------|-------------|----------------------|---------|----------------------------------------------------------------------------------------|
| Transaction server has administrative database access | A01       | C1          | Least privilege      | CWE-269 | Dedicated non-superuser role with SELECT, INSERT, and UPDATE on the needed tables only |
| Clear text HTTP, unencrypted transactions             | A02       | C2          | Defense in depth     | CWE-319 | HTTPS and HSTS on Tomcat, TLS from Tomcat to PostgreSQL                                |

## J.6 Cookie Security Checklist

- Store a random session ID in the cookie and keep user data on the server.

- Set Secure so the cookie travels only over HTTPS, and HttpOnly so JavaScript cannot read it (RFC 6265).

- Set SameSite to limit cross-site sending, which blunts cross-site request forgery.

- Keep session lifetimes short and invalidate the session on the server at logout.

- Theft of the session cookie is the remaining weak spot. Device Bound Session Credentials, shipped in Chrome 146 for Windows, tie a session to a private key held in the TPM and issue short-lived cookies.

- Limit what a token can do when a service hands one to another party. A session cookie is a bearer token: whoever holds it can use it ([Session Token Theft](../incident-response/playbooks/identity-access/session-token-theft.md)). Macaroons, described by Birgisson and five co-authors at NDSS 2014, add conditions called caveats inside the token, such as an expiry time, a source address, or a permitted operation, and the service checks every caveat on each request. The caveats are chained with HMACs, so a holder can add a caveat to narrow the token before passing it on and cannot remove one.

## J.7 Remediation Notes

- vsftpd 2.3.4 backdoor (CVSS 7.5): the FTP listener on port 21 belonged to xinetd. Running `/etc/init.d/xinetd stop` closed it. Verify with `ss -tlnp | grep -E ':21|:6200'`, which should return nothing. The lasting fix is a clean vsftpd package with a verified signature.

- PostgreSQL default password (CVSS 9.0): change the postgres password with `ALTER USER`, then confirm that a login with the old password fails. Then restrict port 5432 at the firewall to the application servers that need it.

- Shell gotcha: in a double-quoted command, `$` starts a variable and `!` can trigger history expansion. A password with those characters can change silently. Use single quotes or leave them out.

- Real incidents behind these findings: in July 2011 the official vsftpd 2.3.4 download was replaced with a backdoored copy, and in December 2020 the PGMiner botnet guessed PostgreSQL passwords and ran commands through `COPY FROM PROGRAM`.

- Applications that log in as the database superuser (CWE-250, Execution with Unnecessary Privileges). Many self-hosted applications ask for a PostgreSQL host, user, and password, and the easy answer is `postgres`. Then one compromised application owns every database on the server: a superuser can read and change all of them, and `COPY ... TO PROGRAM` or `COPY ... FROM PROGRAM` runs operating-system commands as the database service account.
    - Find it: `SELECT usename, datname, client_addr, application_name, count(*) FROM pg_stat_activity WHERE client_addr IS NOT NULL GROUP BY 1,2,3,4;` lists who logs in from where. Any row with a superuser name and a network address is a finding. Also read `pg_hba_file_rules` for lines that let the superuser log in over the network, and note any with the `password` method, which sends the password in clear text.
    - Fix, one application at a time: create a login role for the application with no superuser, create-database, or create-role rights. Make it the owner of the application's databases with `ALTER DATABASE ... OWNER TO`, then change the owner of each table, view, and sequence in the database. Sequences that belong to a table column follow their table, and PostgreSQL refuses a direct owner change on them. Run `REVOKE CONNECT, TEMPORARY ON DATABASE ... FROM PUBLIC`. Add a `pg_hba.conf` line for that role and those databases from the application hosts only, with `scram-sha-256`.
    - Changing table owners takes an exclusive lock. Set `lock_timeout` for the session so a busy application makes the change fail, instead of queuing the application's own queries behind it.
    - Switch the application's settings to the new role and restart it. Confirm in `pg_stat_activity` that it logs in with the new role, and in the application's log that it started without database errors.
    - When no application uses the superuser over the network, change its password and remove its network lines from `pg_hba.conf`. Administration then goes through local peer authentication on the server. Old copies of the superuser password stay in application config files and in their backups, so the password change is what closes them.
    - The backup job does not need the superuser either. In PostgreSQL 14 and later, make the backup role a member of `pg_read_all_data`, which reads every table, view, and sequence. Membership does not give CONNECT: grant CONNECT on each database to the role, and put that grant on the checklist for each new database. A database where CONNECT was revoked from `PUBLIC` refuses the role without it. Membership also does not bypass row-level security, and `pg_dump` stops with an error on a table with row-level security unless the role has `BYPASSRLS`. `pg_dumpall` reads role passwords from `pg_authid`, which only a superuser can read, so run it with `--no-role-passwords` and keep the role passwords in the password manager. Test with a dump that logs in as the backup role itself, then restore the dump ([17.5](../program/17-business-continuity-and-disaster-recovery.md#175-testing-training-and-exercises)).
    - Counters to look for after a suspected compromise: a superuser can make another superuser role, run commands through `COPY ... PROGRAM`, and change server settings such as `archive_command`, which the server then runs as a shell command. Check `pg_roles` for unexpected roles with `rolsuper`, and `pg_settings` for changed `archive_command` and `shared_preload_libraries` values. With `log_statement = none`, the default, none of these statements reach the log.

## J.8 Secure Development Lifecycle

NIST's Secure Software Development Framework (SSDF), SP 800-218 v1.1 (February 2022), groups secure development practices into four areas. A v1.2 draft (December 2025) adds continuous process improvement (PO.6) and reliable update delivery (PW.10).

| Group | Goal |
|---|---|
| Prepare the Organization (PO) | People, processes, and technology are ready to develop securely |
| Protect the Software (PS) | All components are protected from tampering and unauthorized access |
| Produce Well-Secured Software (PW) | Releases ship with minimal vulnerabilities |
| Respond to Vulnerabilities (RV) | Vulnerabilities in released software are found and fixed |

### Questions for the Planning Phase

A security analyst brought in at the start of a project should ask:

- What data will the application handle, and which laws apply to it ([Appendix O.5](o-privacy-law-reference.md#o5-which-laws-does-this-incident-touch))?
- Where are the trust boundaries? Run STRIDE on the data flow diagram ([Section 5](../foundations/05-threat-modeling-frameworks.md)).
- How do users authenticate, and how is authorization checked on every request? Broken Access Control is first in the OWASP Top 10 (J.1).
- What gets logged, and does any log line contain secrets or personal data?
- Which third-party components does it depend on, and who watches them for vulnerabilities?

### Continuous Security After Release

A clean scan describes the day it ran. Security continues after release:

1. Keep an inventory of every library, framework, base image, and server component (an SBOM), so a new CVE can be checked against it in minutes.
2. Scan dependencies in the build pipeline and the running environment on a schedule (J.3).
3. Patch to the severity deadlines in [Section 14](../program/14-metrics-governance-continuous-improvement.md).
4. Alert on application signals: repeated authentication failures, unusual query patterns, and unexpected outbound connections.
5. Retest after every significant change. A new feature can reopen an old finding.
6. Give every open finding an owner, and track how long findings stay open.

### Secrets in a Git Repository

A `.gitignore` line tells Git which new files to ignore. It has no effect on a file that is in the repository at this time. Thus a `.env` file that you commit before you add its `.gitignore` line stays in the repository, and each subsequent commit records its changes. A file that you remove also stays in all earlier commits. Each clone, fork, mirror, and backup of the repository keeps a copy of that history.

To find the files in the repository that a `.gitignore` line agrees with, and the commits that contain one of them:

```bash
git ls-files -ci --exclude-standard     # files in the repository that a .gitignore line agrees with
git log --oneline --all -- .env         # the commits that contain the file
```

To repair a repository that contains a secret:

1. Replace each secret at the service that issued it (the bot service, the API, the database). Do this step first, because only this step makes the secret in the history unusable.
2. Remove the file from the repository with `git rm --cached .env`, and commit the change. The file stays on the disk.
3. Move the values to the deployment platform: environment variables in the orchestrator, or a secret manager.
4. Optional: remove the file from the history with `git filter-repo --invert-paths --path .env`, then do `git push --force`. This step does not remove the copies in clones, forks, caches, and backups. Do it only after step 1.
5. Add a secret scanner, for example `gitleaks`, to a pre-commit hook or to the build pipeline. The scanner stops the next commit of a secret.

**Investigation and its counters.** The Git history is a source of evidence. An attacker with read access to a repository searches all of the history, not only the current files. The attacker uses `git log -p --all -S <string>` or a scanner, for example `trufflehog`. An investigator uses the same commands to find the secrets in the history and the dates of their commits.

A history rewrite does not always remove the data. Git keeps objects without a reference until `git gc` removes them, and `git reflog` and `git fsck --lost-found` show them. A Git hosting service can also keep commits that forks refer to. Thus a new secret is the only reliable repair. A repository that was private at the time of the leak does not make the secret in the history safe.

### Dependency Confusion

A build that installs internal packages by name can install a public package with the same name. The package manager looks in more than one registry and picks a version by its own rules: pip with `--extra-index-url`, for example, searches the private index and PyPI and installs the highest version it finds. An attacker who learns an internal package name publishes a package with that name and a higher version number to the public registry. The next build installs it, and install-time scripts (npm `preinstall` and `postinstall`, Python build hooks) run on the build host and on developer laptops. In February 2021 a researcher used this method to run code inside more than 35 organizations through npm, PyPI, and RubyGems.

Attackers find internal package names in places that the organization publishes without thinking of them as sensitive:

- JavaScript bundles and source maps that the public web site serves, which name the scoped packages they were built from.
- `package.json`, `requirements.txt`, and lock files in public repositories, forks, and gists.
- Stack traces and error pages that print module paths.

Controls, in order of effect:

- Use one package source. Point the package manager at a private registry that proxies the public registry, and give internal names priority there. For pip, use `--index-url` with that registry, never `--extra-index-url`: pip's own documentation calls the second form unsafe for private packages.
- Put internal npm packages under a scope that the organization owns on the public registry (`@example-co/...`), so no one else can publish under it.
- Pin exact versions with hashes in lock files (npm `package-lock.json` integrity values, pip `--require-hashes`), so a new public version with the same name fails the hash check.
- Do not serve source maps from production web sites.
- Watch the public registries for new packages with internal names.

**Investigation.** If a build installed a public package with an internal name, treat the build host and every machine that ran the install as compromised, because the install scripts ran with that user's rights. Check the package manager logs and the lock file history for the registry each package came from, and the date the public package first appeared.

### Build Integrity

Source review checks the code a person reads. The build tools turn that code into the binary that ships, and a compromised build tool can add code that no review of the source will find.

Ken Thompson described the method in his 1984 Turing Award lecture, *Reflections on Trusting Trust*. He changed the C compiler so that it miscompiled the UNIX `login` command to accept a known password, and so that it put both changes back each time it compiled a clean copy of its own source. After one build from the changed source, the compiler's source showed nothing. His conclusion: "No amount of source-level verification or scrutiny will protect you from using untrusted code."

SolarWinds Orion is the same attack on a build server. CrowdStrike's January 2021 analysis of the SUNSPOT implant describes a program on the build server that watched for `MsBuild.exe` building Orion, swapped one source file for a version carrying the SUNBURST backdoor during the build, and put the original file back afterward. The source repository stayed clean, and SolarWinds signed the backdoored builds and shipped them through its normal update channel.

Controls:

- Build releases on a dedicated build host or runner that does nothing else, from a pinned toolchain image, and keep the build logs.
- Make builds reproducible: two separate builds of the same commit produce byte-identical output. A release whose hash differs from an independent rebuild shows that a toolchain, an input, or the build host changed.
- For high-value releases, rebuild on a second builder that a different person maintains, compare the hashes, and publish only on a match. David A. Wheeler's diverse double-compiling applies the same comparison to the compiler itself, as a direct test for Thompson's attack.
- Sign artifacts on the build host and record which commit and toolchain produced each one. Verify the signature before deployment.
- Keep code from outside contributors away from pipeline secrets. On GitHub, a `pull_request` workflow started from a fork gets no secrets and a read-only token. A `pull_request_target` workflow runs with the base repository's secrets and write token, and GitHub's documentation warns against using it to build or run code from the pull request. Never check out and build the pull request's code in a `pull_request_target` workflow, and give each workflow only the token permissions it needs.
- Treat a self-hosted runner as a host that runs other people's code. By default a runner keeps its files between jobs, so code from one job can leave a program for the next job, and secrets from earlier jobs stay in its work folder. GitHub recommends self-hosted runners only for private repositories, and ephemeral runners, which take one job and then are removed. Register runners with `--ephemeral` (GitHub's `config.sh` and Gitea's `act_runner register` both support it) and build each one from a clean image. Put runners on a network segment that cannot reach the management network. Keep runner registration tokens in the secrets vault: anyone with one can attach their own machine and receive jobs with their secrets.
- Put each runner on a host where its jobs can reach only what the jobs need. A runner that gives its jobs the container daemon (to build images) gives every job root on that host. On a cluster manager node, root reaches the whole cluster: its secrets, its configurations, and every service. Run such runners on a worker node or a separate VM. Keep runners for repositories with different owners on different hosts, and give a runner that does not build images no container daemon at all. On GitHub, the Actions setting "Approval for running fork pull request workflows from contributors" holds workflows from public forks until a maintainer approves them. The default holds only first-time contributors, and one merged change ends the hold for that user. With a self-hosted runner, select "Require approval for all external contributors". Workflows that `pull_request_target` starts always run, whatever the setting.

**Investigation.** If a released binary does something its source does not explain, compare it with a clean rebuild of the same commit before you suspect the source. A difference points at the build host or the toolchain. The [Malicious Software Update](../incident-response/playbooks/mobile-insider-third-party/malicious-software-update.md) play covers the response when you installed the build, and the [Source Code Repository or CI/CD Pipeline Compromise](../incident-response/playbooks/mobile-insider-third-party/source-code-pipeline-compromise.md) play covers it when you made the build.

## J.9 Reading a Vulnerability Scan Report

This section uses Greenbone's OpenVAS reports as the example. Nessus, Qualys, and other scanners report the same three things under different names: how bad a finding is (severity), how sure the scanner is (detection confidence), and what kind of fix exists (solution type). Read all three before ranking anything.

### Severity Classes

OpenVAS scores each result on CVSS from 0.0 to 10.0 and puts it in a class. The class names depend on the version:

| Version | Classes |
|---|---|
| Current Greenbone releases (GOS 25.0) | Critical 9.0 to 10.0, High 7.0 to 8.9, Medium 4.0 to 6.9, Low 0.1 to 3.9, Log 0.0. Always computed from CVSS v3.0/v3.1 (the J.3 bands) |
| Older releases (GOS 21.04 and earlier, and many lab images) | High, Medium, Low, and Log, as sub-ranges set by the NVD scheme. No separate Critical class, so a 9.8 prints as High. Log results are informational |

Use the class names the report actually prints. A finding a current release calls Critical shows up as High in an older one.

### Quality of Detection (QoD)

QoD is the scanner's confidence that a result is real, from 0% to 100%. It comes from how the check detected the issue. When more than one method applies, the lowest QoD is used.

| QoD | Detection method |
|---|---|
| 100% | exploit |
| 99% | remote_vul |
| 98% | remote_app |
| 97% | package, registry (authenticated checks of installed packages or the Windows registry) |
| 95% | remote_active |
| 80% | remote_banner, executable_version |
| 75% | no QoD information |
| 70% | remote_analysis |
| 50% | remote_probe |
| 30% | remote_banner_unreliable, executable_version_unreliable, package_unreliable |
| 1% | general_note |

By default, reports show only results with QoD of 70% or higher. Lowering the filter shows more results and more false positives. The person who lowers it is responsible for checking them.

**Confirm before ranking.** A High finding at 80% QoD from a banner on a Linux distribution package is often a false positive, because distributions backport fixes without changing the upstream version number. Check the installed package version and the distribution's security advisory for that CVE. If the host is patched, mark the result with an override (Greenbone's rule for changing a result's severity, including to False Positive), and record why.

### Solution Types

Each result carries one solution type from the vulnerability test that found it. The type tells you what remediation looks like before you open the details.

| Solution type | Greenbone definition | Typical remediation path |
|---|---|---|
| Vendor fix | The original vendor issued an official fix; unless noted, it fully resolves the vulnerability | Scheduled patching or upgrade |
| Workaround | A configuration or deployment change that avoids exposure; the first line of defense before a fix exists | Configuration change, then patch when a fix ships |
| Mitigation | A configuration or deployment change that reduces the risk without resolving the vulnerability | Configuration or policy change; document the residual risk |
| None available | No fix exists now | Compensating control or isolation; watch for a fix |
| Will not fix | No fix exists and none ever will, often for unmaintained or deprecated products | Plan to retire or replace the component |

Greenbone's cloud service prints different labels for these in its report views. Check the result details for the underlying type.

Grouping results by solution type sorts the work by who does it and how fast it can happen. Patches follow the change process, configuration changes follow policy, and findings with no fix need a management decision.

### Exports

| Export | Contents | Audience |
|---|---|---|
| Executive report | Scan summary and hosts sorted by severity | Management briefing; [Findings & Reporting](../assessment-audit/findings-and-reporting.md#executive-summary-template) |
| Technical report | Summary, host details, and full detail for each result | Remediation teams, audit evidence |
| XML | Machine-readable results | Import into a ticketing system or another tool |

Turn on the anonymized option before sharing an export outside the team. It removes IP addresses.

### Triage Order

1. Filter to QoD 70% or higher.
2. Confirm every High or Critical result below 95% QoD against the host before ranking it.
3. Mark confirmed false positives with an override, with the reason.
4. Group results from the same test that share one value, such as a password or a certificate.
5. Find the single setting behind each group, and rank the group as one finding.
6. Group the remaining results by solution type.
7. Rank within each group with the priority table in the [Critical Vulnerability Prioritization play](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md#prioritization).
8. Find the single patch or upgrade that closes the most results. Schedule it first.
9. Export the technical report as evidence, and keep it for the next scan's comparison.

Steps 4 and 5 keep one misconfiguration from filling the report. A default-credentials test reports each username that worked as a separate result. In one scan of a single Windows server, 27 High SMB results each paired a different username with the password guest, and several of the usernames were obvious wordlist guesses. That pattern points to one setting, an enabled Guest account accepting unknown usernames, so it is one finding: disable the Guest account, block anonymous access to IPC$, and rescan. Count findings by cause when you report totals to management, and keep the result count for the evidence file.

## J.10 MFA Implementation Checklist

Use this list when you build or review an application that does its own second-factor check. Disclosed bug-bounty reports show MFA bypassed through the implementation, with the factor itself intact: the tester skips the MFA page, guesses the code without a limit, or uses a recovery path that has no MFA. The numbered requirements come from NIST SP 800-63B-4 (July 2025). Policy for which factors are allowed is in [13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy).

**Session state**

- Keep the MFA state on the server. After the password step, the session can reach the MFA page and nothing else. Check the full authentication level on every protected request.
- Decide the result on the server. A response field such as `"mfa": "success"` that the browser sends back must not change the outcome.
- Check and consume a code in one atomic operation. Two parallel requests with the same code must not both succeed.

**Codes**

- Accept each code only once while it is valid (SP 800-63B-4 Sec. 3.1.3 and 3.1.4).
- Make a code sent to a phone or app valid for no more than 10 minutes, with at least six digits from an approved random generator (Sec. 3.1.3).
- Disable the authenticator after no more than 100 consecutive failed attempts on the account, and slow attempts down well before that (Sec. 3.2.2).
- Do not reset the failure count when a new code is sent (Sec. 3.1.3). Otherwise each "resend code" gives the attacker a new set of guesses.
- Limit the number of push notifications sent since the last successful sign-in (Sec. 3.1.3). A user who gets many prompts may approve one to make them stop.
- Show a number on the sign-in page that the user must type into the app to approve a push. An attacker who triggers the prompt cannot see that number on the user's screen.

**Recovery and backup**

- Accept each recovery code only once, and store recovery codes hashed, like passwords (Sec. 3.1.2).
- Do not let a password reset sign the user in. Send the user to the normal sign-in, MFA included.
- Ask for an existing factor before adding, removing, or changing a factor, the email address, or the phone number. An attacker who has only the password will try to enroll a factor of their own.

**Remembered devices**

- Bind a "remember this device" token to the device and give it a fixed lifetime.
- Cancel all remembered devices when the password or a factor changes.
- Ask for the second factor again for security changes, even on a remembered device.

**Logging**

- Log each failed code, each factor enrollment or removal, each recovery code use, and each remembered-device creation, with the account, source address, and time. Alert on enrollments from a new device or location.

## J.11 Web Vulnerability Classes Outside the OWASP Top 10 Names

The OWASP Top 10 (J.1) groups vulnerabilities into broad categories. Bug-bounty reports and penetration test findings often name narrower classes that sit inside those categories or between two components. A first-time reader who sees one of these names in a report can find the control and the log signal here.

| Class | What goes wrong | Control | Detection signal |
|---|---|---|---|
| HTTP request smuggling | The front end (proxy, CDN, load balancer) and the back end disagree on where one request ends, for example because a request carries both `Content-Length` and `Transfer-Encoding`. The attacker's hidden second request is added to the start of the next user's request. | Reject requests with ambiguous framing at the front end. RFC 9112 Sec. 6.3 says a request with both headers "ought to be handled as an error". Use HTTP/2 from end to end where the components support it. | Back-end errors for malformed requests, back-end log entries with no matching front-end entry, users who get another user's response. |
| Web cache poisoning | The cache stores a response that the server built from an input outside the cache key, such as an `X-Forwarded-Host` header, and serves it to every user. | Put every input that changes the response into the cache key, or remove those headers at the edge. Do not cache responses that copy request headers into the page. | Cached pages that contain a foreign host name or script, and bursts of unusual request headers. |
| Web cache deception | The cache stores a private page because its URL looks like a static file (`/account/profile.css`). | Cache only by explicit path and content type. Send `Cache-Control: no-store` or `private` on authenticated responses. | Cache hits on authenticated paths with static-file suffixes. |
| Host header attacks | The application builds absolute URLs, such as password reset links, from the `Host` header. A reset request with a changed `Host` header sends the user a link to the attacker's domain, which captures the reset token (password reset poisoning). | Build absolute URLs from a configured host name. Reject unknown `Host` values at the proxy. | Reset requests with a `Host` value that is not one of your domains, and reset tokens used from a new address. |
| CORS misconfiguration | The server copies any request `Origin` into `Access-Control-Allow-Origin` and also sends `Access-Control-Allow-Credentials: true`. Any web site can then read the user's authenticated responses. | Allow an exact list of origins. Never copy the request origin, and never allow the `null` origin with credentials. | Responses whose `Access-Control-Allow-Origin` is an origin you do not own. |
| Open redirect in OAuth | The authorization server matches registered redirect URIs loosely (prefix or wildcard), or an allowed domain has an open redirect. The authorization code or token goes to the attacker. | Exact string matching of redirect URIs (RFC 9700 Sec. 2.1, a MUST). Use PKCE. Remove open redirects from domains in the allow list. | Authorization requests whose redirect URI differs from the registered one, and codes redeemed by an unfamiliar client. |
| JWT validation flaws | The verifier trusts the token's own `alg` header: it accepts `none`, or verifies an `HS256` token with the RSA public key as the HMAC secret (RFC 8725 Sec. 2.1). Or it uses the token's `kid`, `jku`, or `x5u` values to find or download the key. | Set the allowed algorithms in the verifier, never from the token (RFC 8725 Sec. 3.1). Use a fixed key per issuer. Check `iss`, `aud`, and `exp`. Never fetch keys from a URL in the token. | Tokens with an `alg` value that your issuer never uses, and `kid` or `jku` values that point outside your key store. |
| SAML signature wrapping and comment injection | The service provider checks the signature on one element but reads the identity from another (signature wrapping, published 2012). Or the XML parser reads only part of a `NameID` that contains an XML comment, so an account that the attacker registered under a longer look-alike address signs in as the shorter address it contains (six libraries, disclosed by Duo in February 2018). | Keep the SAML library patched. Validate the XML against local, trusted schemas, and select security elements with absolute XPath (OWASP SAML Security Cheat Sheet). | Responses with more than one `Assertion` element, `NameID` values that contain comments, and administrator sign-ins through SAML from unfamiliar sessions. |

## J.12 Memory-Corruption Vulnerabilities

C and C++ programs manage memory by hand. A mistake lets input read or write memory that the program never meant to expose. Szekeres, Payer, Wei, and Song (*SoK: Eternal War in Memory*, IEEE Symposium on Security and Privacy 2013) model every such exploit as starting the same way. A pointer goes out of bounds (a buffer overflow or an indexing error) or keeps pointing at memory that was already freed (use-after-free). The program then reads or writes through that pointer. From there the attacker changes data, changes a code pointer to take control of the program, or reads memory to leak secrets such as addresses and keys.

Scan reports name these bugs by CWE (J.4):

| CWE | Name | What happens |
|---|---|---|
| CWE-787 | Out-of-bounds Write | Data is written past the end (or before the start) of a buffer |
| CWE-125 | Out-of-bounds Read | Data is read past the buffer, which can leak memory contents |
| CWE-416 | Use After Free | Memory is used after the program returned it, so it may now hold attacker-chosen data |

The common defenses each stop one step on the exploit path. The paper shows how attackers get past each one:

| Defense | What it stops | How exploits get past it |
|---|---|---|
| Stack cookies (canaries) | An overflow that runs across the stack to overwrite the saved return address | A direct write to one chosen address, for example through an indexing error, skips the cookie. Attacks on function pointers and object tables never touch it |
| Data Execution Prevention (non-executable memory) | Running code that the attacker placed in data memory | Reusing code already in the program: return-to-libc, and return-oriented programming (ROP), which chains short existing instruction sequences |
| Address Space Layout Randomization (ASLR) | Knowing where code and data are in memory | An information leak, often a second memory bug, reveals the addresses. Browsers and document readers run attacker scripts that find them at run time |

The paper lists browser exploits of its time that defeated DEP and ASLR together. It also found that protections costing more than about 10% in performance did not reach wide use in production, which is why stricter checks stayed out of shipped software.

What this means in practice:

- Rate a memory-corruption CVE in a C or C++ component as possible code execution even when DEP and ASLR are on. The mitigations raise the cost of an exploit; they do not remove the bug.
- Patch components that parse untrusted input first: browsers, document and image readers, VPN and remote-access services, and network-facing daemons.
- For new code, the NSA and CISA joint guide *Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development* (June 2025) recommends memory-safe languages, which check bounds and manage memory in the language itself. The guide states that adoption does not require rewriting existing code, and it covers how to make C and C++ safer where a change of language is not practical.

## J.13 CVE and KEV Data

J.3 gives the short version: a CVE ID names one vulnerability, and CVSS rates it. This section covers where the data in a vulnerability record comes from, which parts to trust for which decision, and how to read the CISA Known Exploited Vulnerabilities (KEV) catalog. The [Critical Vulnerability Prioritization](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md) play uses these inputs.

### The CVE Record

**Who assigns CVE IDs.** A CVE Numbering Authority (CNA) is an organization authorized to assign CVE IDs and publish CVE records within a set scope, usually its own products. Most large vendors, many open-source projects, and some national CERTs are CNAs; the CVE Program's partner list held 576 organizations with the CNA role in December 2026. A CNA of Last Resort assigns IDs for vulnerabilities that no other CNA's scope covers. If a vendor is not a CNA, a researcher asks the CNA of Last Resort for an ID.

**Record states.** Every CVE ID is in one of three states:

| State | Meaning | What to do |
|---|---|---|
| Reserved | A CNA has set the ID aside, but has not published details | Expect an advisory soon. A Reserved ID in a vendor bulletin with no public record is normal |
| Published | The CNA has filled in the record and published it | Read it |
| Rejected | The ID should no longer be used. The record stays on the CVE List with the reason | Remove it from tracking. Look in the record for the ID that replaced it, if any |

A record can also carry a tag. `disputed` means someone, often the vendor, disputes that the issue is a vulnerability or disputes the record's content. Treat a disputed CVE on an internet-facing system as real until your own test or the vendor's fix shows otherwise. `unsupported-when-assigned` means the product was already out of support when the ID was assigned, so no fix is coming. `exclusively-hosted-service` means the flaw was in a cloud service that the provider fixed, and customers have nothing to install.

**Containers.** A CVE record uses the CVE Record Format, version 5 (JSON). It holds one CNA container, written by the CNA, and zero or more ADP containers. An Authorized Data Publisher (ADP) adds information to records published by CNAs, such as scores, references, and weakness types, without changing the CNA's data. CISA is the program's ADP. Its enrichment, called Vulnrichment and public since 2024, adds three SSVC decision points to records: Exploitation, Automatable, and Technical Impact. Some higher-risk records also get a CVSS score or a CWE ID from CISA, and records for KEV entries get a KEV block. CISA stopped adding CPE product strings on December 10, 2024.

**Where to read a record.** cve.org shows the record, and the `CVEProject/cvelistV5` repository on GitHub holds every record as a JSON file, which scripts can read. The National Vulnerability Database (NVD) is a separate NIST service that adds its own analysis (CVSS, CWE, CPE) to CVE records. A record can be published before NVD adds its analysis, so a missing NVD score does not mean that no score exists: check the CNA container and the CISA ADP container first.

### Product Matching (CPE)

A Common Platform Enumeration (CPE) name identifies a product and version in a standard form, so that a scanner can match a CVE to the software it found. The CPE 2.3 formatted string has eleven parts after the prefix:

```text
cpe:2.3:part:vendor:product:version:update:edition:language:sw_edition:target_sw:target_hw:other
cpe:2.3:a:microsoft:internet_explorer:8.0.6001:beta:*:*:*:*:*:*
```

`part` is `a` for an application, `o` for an operating system, and `h` for hardware. A `*` means any value.

Version matching causes most scanner errors in both directions:

- **False positives from backports.** Linux distributions often fix a flaw in their own package without changing the upstream version number. A scanner that reads only the upstream version reports the CVE on a fixed host. Check the distribution's security tracker for the package version that contains the fix.
- **False negatives from naming.** A product that the scanner names differently from the CPE, a component bundled inside another product, or a version string the scanner cannot read produces no match. A vendor advisory that lists your exact product and version overrides a clean scan.

### CVSS v4.0

FIRST published CVSS v4.0 on November 1, 2023. Newer CVE records carry v4.0 scores, often next to a v3.1 score; compare scores of the same version only.

- v4.0 has four metric groups: Base, Threat, Environmental, and Supplemental. Supplemental metrics add information and do not change the score.
- The name of a score says which groups it used: **CVSS-B** (Base only), **CVSS-BT** (Base and Threat), **CVSS-BE** (Base and Environmental), and **CVSS-BTE** (all three). Public sources such as NVD normally give CVSS-B only.
- The severity bands are the same as in v3.x (J.3): Low 0.1 to 3.9, Medium 4.0 to 6.9, High 7.0 to 8.9, Critical 9.0 to 10.0.
- FIRST's own FAQ says that CVSS-B base scores are not risk and should not be used alone for patch prioritization. Use them with KEV status, EPSS, and exposure, as 10.7 does.

### EPSS

The Exploit Prediction Scoring System (EPSS), also from FIRST, estimates the probability that a published CVE will be exploited in the wild in the next 30 days. FIRST publishes a score from 0 to 1 and a percentile for every CVE every day. The percentile ranks a CVE against all other scored CVEs: a percentile of 0.95 means the CVE scores higher than about 95 percent of scored CVEs.

- The model changes over time. EPSS v4 started on March 17, 2025, and EPSS v5 started on June 15, 2026. A score from before a model change is not comparable with one after it, so record the model version in the ticket.
- The FIRST API (`api.first.org`) is for looking up a few CVEs at a time. For a whole inventory, download the daily CSV file listed on FIRST's EPSS data page.
- EPSS predicts exploitation activity in general. It does not know whether your system is exposed. A low EPSS score on a KEV entry does not lower its priority.

### The KEV Catalog

CISA's KEV catalog lists vulnerabilities with evidence of exploitation in the wild. Under BOD 22-01 (November 3, 2021), CISA added an entry only when three conditions held: the vulnerability has a CVE ID, there is reliable evidence of active exploitation, and there is a clear remediation action, such as a vendor update. KEV is therefore a list of flaws that are exploited and fixable. A flaw with no fix yet is not on it, even if it is exploited.

The catalog is published as JSON and CSV in the `cisagov/kev-data` GitHub repository and on cisa.gov. Each entry has these fields:

| Field | What it holds | Use |
|---|---|---|
| `cveID` | The CVE ID | Join key with scanners, the CVE record, and EPSS |
| `vendorProject`, `product` | Vendor and product names, in CISA's spelling | Match against the asset inventory. Spellings differ from CPE and from your inventory, so match by hand for important assets |
| `vulnerabilityName`, `shortDescription` | A short name and summary | Ticket text |
| `dateAdded` | The date CISA added the entry | Start of your SLA clock (10.7 Emergency: 7 days) |
| `dueDate` | The date federal agencies must remediate by | A deadline for agencies bound by the directive. For everyone else, a signal of how urgent CISA thinks the flaw is |
| `requiredAction` | What CISA requires: apply the update, apply mitigations, or stop using the product | The minimum action |
| `knownRansomwareCampaignUse` | `Known` or `Unknown` | 10.7 raises the priority one level for `Known` |
| `forensicTriage` | `Yes` or `No`: whether forensic triage is required for the entry | A `Yes` means that patching alone is not enough. Check exposed hosts for compromise, as 10.7 Containment step 3 does |
| `notes` | Advisory links and references | Vendor advisory and indicators for the hunt |
| `cwes` | Weakness types (CWE IDs) | Root cause grouping in Lessons Learned |

The catalog's top level also has `catalogVersion`, `dateReleased`, and `count`. Catalog version 2026.12.11 had 1,826 entries, 364 of them marked `Known` for ransomware use and 136 marked `Yes` for forensic triage.

**The directive behind the due dates changed in 2026.** Under BOD 22-01, the default deadline was two weeks for CVE IDs assigned in 2021 or later and six months for older ones. Since June 11, 2026, new KEV entries cite BOD 26-04, "Prioritizing Security Updates Based on Risk", and CISA's separate forensic triage requirements. Of the 209 entries that cite BOD 26-04 in catalog version 2026.12.11, 164 have a due date 3 days after `dateAdded` and 45 have 14 days. The `cisagov/kev-data` README now names BOD 26-04 as the catalog's authority.

> **Note:** This summary was not checked against the full BOD 26-04 text. Read the directive and its implementation guidance on cisa.gov for its scope, deadlines, criteria for adding to KEV, and forensic triage requirements before you rely on the details here.

**Pulling the catalog into a script.** This reads the JSON feed and prints the entries added in the last 7 days for vendors in a list. It needs only the Python standard library.

```python
import datetime, json, urllib.request

URL = ("https://raw.githubusercontent.com/cisagov/kev-data/main/"
       "known_exploited_vulnerabilities.json")
VENDORS = {"ivanti", "fortinet", "proxmox", "microsoft"}  # from your inventory

with urllib.request.urlopen(URL, timeout=60) as resp:
    kev = json.load(resp)

since = datetime.date.today() - datetime.timedelta(days=7)
for v in kev["vulnerabilities"]:
    added = datetime.date.fromisoformat(v["dateAdded"])
    if added >= since and v["vendorProject"].lower() in VENDORS:
        print(v["cveID"], v["vendorProject"], v["product"], "due", v["dueDate"],
              "ransomware:", v["knownRansomwareCampaignUse"],
              "triage:", v.get("forensicTriage", "n/a"))
```

ENISA publishes a European list of exploited vulnerabilities, the EU KEV Catalogue, in the European Vulnerability Database ([R.4](r-eu-incident-reporting.md#r4-eu-vulnerability-and-incident-sources)). 10.7 treats an entry on either list as active exploitation.

### Vulnerabilities With No CVE

Many open-source vulnerabilities are first published as advisories with no CVE ID, or get a CVE ID days later.

- **GitHub Advisory Database.** IDs have the form `GHSA-xxxx-xxxx-xxxx`. An advisory is marked as reviewed when GitHub's security curators have checked it; treat one without that mark as a lead to confirm. Dependabot and `npm audit` use this database. The advisories are stored in the OSV format.
- **OSV (Open Source Vulnerabilities).** A format that maps a vulnerability to exact package versions or commit hashes in a named ecosystem, such as npm, PyPI, Maven, Go, crates.io, NuGet, RubyGems, Debian, Ubuntu, Alpine, or GitHub Actions. osv.dev collects advisories from many sources in this format, and the `osv-scanner` tool checks lock files against it.

For dependencies, an OSV match on an exact package version is more precise than a CPE match, because it uses the package manager's own names and version ranges.

### Supported Release Branches

A patch release fixes only the branch that it belongs to. When a project ends security support for a branch, new fixes go only to the supported branches, and the newest patch release of the old branch stays vulnerable. A check that asks "do we run the newest patch of our branch?" then passes on software that gets no fixes.

- Read the vendor's support table for each component. Traefik's release page, for example, gives two end dates for each minor version: one for bug fixes and one for security fixes.
- Expect advisories to name the old branches as affected and to give no fix for them. Traefik advisory GHSA-rf44-j88r-hh8c (August 2026) lists every v1, v2, and v3 release before the fix as affected, and says that the unmaintained lines among them get no patch of their own.
- Record the end date of security support for each component in the asset inventory. Plan the move to a supported branch before that date.
- Read the migration notes for each version between the old branch and the new branch. A move between minor versions can change defaults and remove options.
- Treat a component on a branch past its end date as a finding, also when no CVE is open against the version that you run.

### Reading One Vulnerability

When an advisory, a scanner finding, or a KEV entry names a CVE:

1. Read the CVE record on cve.org, including the CNA container and the CISA ADP container.
2. Check the state and tags: Reserved, Rejected, `disputed`, or `unsupported-when-assigned`.
3. Look up the CVE in the KEV catalog and the EU KEV Catalogue. Record `dateAdded`, `dueDate`, `knownRansomwareCampaignUse`, and `forensicTriage`.
4. Look up the EPSS score and percentile, with the model version.
5. Compare the affected versions in the vendor advisory with the versions you run.
    For Linux packages, use the distribution's security tracker, not the upstream version.
6. Record the CVSS score with its version and name (for example CVSS-B 4.0 or CVSS 3.1 base).
7. Take these inputs to the [10.7 Identification](../incident-response/playbooks/vulnerability-management/critical-vulnerability-prioritization-cti-driven.md#identification) steps.

## J.14 Connecting an Application to Single Sign-On

With single sign-on (SSO), the identity provider proves who the user is. The application still decides whether to create an account for that user and which role the account gets. Many applications create the account at the first login (just-in-time provisioning). Each of the four assumptions below can be wrong, and the documentation often does not say so.

| Assumption | What can occur | Where to put the control |
|---|---|---|
| "Registration is off, so no new accounts appear." | The registration setting can apply to the local sign-up form or to some login providers only. | In the identity provider: permit only named users or one group for this client, and deny all others by default. |
| "The first account becomes the administrator." | The rule can apply to local sign-up only. The first SSO user then gets the normal role, and the administrator position stays open for the first local sign-up. | Map a group from the identity provider to the administrator role, and turn local sign-up off before the application is reachable. |
| "The application gets the user's groups." | Some identity providers send groups only from the userinfo endpoint, or only when the client requests a `groups` scope. | Set the scope, and tell the application where to read the groups. |
| "SSO replaces the local login." | The local login form or its API can stay active beside SSO, without the identity provider's MFA. | Turn the local login off, or keep one local emergency account with a long random password. |

LibreChat v0.8.9 shows the first two. Its setting `ALLOW_SOCIAL_REGISTRATION=false` stops new accounts from the social login providers, but the OpenID Connect login code does not read the setting and creates the account. Its first-user administrator rule covers email sign-up and LDAP. An OpenID Connect user starts with the normal role.

Do this procedure with a test copy of the application, or before the application is reachable for other users:

1.  In the identity provider, permit only the necessary users or group for this client.

2.  Set the default policy of the client to deny.

3.  In the application, turn off local sign-up.

4.  Map one identity provider group to the administrator role.

5.  Log in as the planned administrator, and look at the role in the application.

6.  Log in with a test account that is not in the permitted group.

    The identity provider must refuse the login. Make sure that the application has no new account for this user.

7.  Add the test account to the permitted group, and log in again.

    Make sure that it gets the normal role and has no administrator functions.

8.  Try the local login form and the local sign-up address.

    Send the request directly to the API also. A form that is not visible can have an API that still answers.

9.  Remove the test account from the group and from the application.

    An account in the application can stay after the user leaves the identity provider. Add the application to the offboarding list.

When the documentation is not clear, search the source code of the installed version for the name of the setting. The result shows which login methods read it. The test in steps 6 to 8 is the proof.

## J.15 Identity Headers From a Reverse Proxy

With forward authentication, the reverse proxy asks an authentication service about each request. After a login, the proxy sends the user to the application in request headers, for example `Remote-User` and `Remote-Groups`. The application trusts these headers and does no login of its own. The proxy replaces any copy of the header that the client sent. Two gaps let a client's own value through.

**Header names that alias each other.** HTTP permits `_`, `.`, and other punctuation in header names. The Go HTTP library, and so Traefik, treats `Remote-User`, `Remote_User`, and `Remote.User` as three different headers, and the forward authentication middleware replaces only the dash form. Backends that make variable names from header names (CGI, WSGI, PHP, and others) change each punctuation character to an underscore, so all three become the same `HTTP_REMOTE_USER` variable. Traefik advisory GHSA-rf44-j88r-hh8c (August 2026) describes a PHP backend that read a client's `X.Authenticated.User` value in place of the identity from forward authentication. An earlier fix had stopped only the underscore form.

**Paths around the proxy.** A client that reaches the application's own port sends any header it wants.

Controls:

- In Traefik 3.7.12 and later, set `aliasHeadersStrategy: delete` or `reject` on every entry point, or once with `global.aliasHeadersStrategy`. The default is `keep`, and Traefik logs a warning at startup for each entry point without a value. Both values also remove headers that an application uses on purpose with such a name (for example `X_Request_Id`). Search the application configuration for header names with punctuation before you set the option.
- In other proxies, find the setting that drops or rejects header names with characters other than letters, digits, and dashes. A default nginx configuration drops names with underscores.
- Let the application accept identity headers only from the proxy's address, and keep the application's port off every other network.

Test from a client outside the proxy's trusted networks:

1.  Without a login, send a request with the header `Remote-User: test-admin`.

    The proxy must send the login page. A page for `test-admin` shows that the proxy does not check this route.

2.  Log in as a test user with no administrator role.

3.  Send a request with the session cookie and the header `Remote.User: test-admin`.

4.  Do step 3 again with `Remote_User` and with `Remote~User`.

    The application must show the test user each time.

5.  Send a request to the application's own port from a different network.

    The connection must fail.

6.  Record each request and response as the evidence of the test.
