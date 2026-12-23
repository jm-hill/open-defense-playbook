# Appendix P: Operating System Hardening Reference

Where the settings live and which command confirms them, for Windows (Group Policy and Active Directory) and Linux. [7.2 Hardening and Patching](../defense/07-network-and-system-protection.md#hardening-and-patching) states the principle. This appendix is the lookup table for doing it by hand on a small number of hosts. For more than a few hosts, script the baseline ([12.1](../defense/12-automation-and-soar.md#121-baseline-configuration-automation)) and measure against the CIS Benchmark for the operating system.

## P.1 Change Method

Hardening changes lock people out when they are wrong. Use the same four steps for every change in this appendix.

1. Take a restore point, snapshot, or backup of the host, and confirm the backup job finished.
2. Apply the change to a test host or a test organizational unit (OU) first. A virtual lab copy of the production layout is enough ([15.2](../program/15-specialized-environments.md#152-lab-homelab-security)).
3. Run a positive test and a negative test. For a password policy, set one compliant password and try one that breaks the rule. Keep the error message as evidence.
4. Record the change in an account or configuration change record ([6.3](../foundations/06-human-factors-and-governance.md#account-change-record)).

A virtual test environment has limits. It does not reproduce hardware-specific drivers, real traffic volume, or every licensed product, so a change that passes in the lab still gets a staged rollout.

**Remote changes to the network, the firewall, or SSH.** An incorrect value can disconnect the session that you use to repair it. Use an automatic rollback:

1.  Make a copy of each file that you change.

2.  Start a timer that puts back the copies: `systemd-run --on-active=4min --unit=rollback /bin/sh -c '<restore commands>'`.

3.  Apply the change.

4.  Open a new SSH session from a different terminal.

5.  If the new session operates, stop the timer from the new session: `systemctl stop rollback.timer`.

    A session that was open before the change can continue to operate after a change that blocks all new sessions.

6.  If the new session does not operate, wait for the timer. Then examine the change again.

**Applying an sshd change on a socket-activated host.** On some hosts systemd holds port 22 in `ssh.socket` and starts `ssh.service` with the open port (the default on Ubuntu since 22.10, and present on some Debian 13 hosts). On such a host, `systemctl reload ssh` makes sshd start itself again, and the new process cannot open the port: the log shows `fatal: Cannot bind any address` and the service stops. The next connection starts it again, so the fault is short and easy to miss. It was seen with OpenSSH 10.0 on Debian 13. Before you apply an sshd change, run `sshd -t`, then `systemctl is-active ssh.socket`. If the socket is active, use `systemctl restart ssh.service`: the socket keeps port 22 open and the open sessions continue. Otherwise use `systemctl reload ssh`.

**Changes to the boot path.** Before you disable the boot files on a disk, put bootable rescue media into the host. If the host cannot start from the disk, the rescue media lets you repair the disk. Without it, the repair of a host with no local console can be necessary from a second computer with special tools.

## P.2 Windows: Group Policy Locations

Paths are for a domain Group Policy Object (GPO) opened in the Group Policy Management Editor. On a standalone host, `gpedit.msc` shows the same tree without the `Policies` node, and `secpol.msc` opens the Security Settings branch directly.

| Goal | Path under Computer Configuration > Policies > Windows Settings > Security Settings | Setting |
|---|---|---|
| Password length | Account Policies > Password Policy | Minimum password length. Values above 14 require "Relax minimum password length limits" to be enabled first. Use "Minimum password length audit" to find applications that break before raising the limit. |
| Password reuse | Account Policies > Password Policy | Enforce password history |
| Lockout | Account Policies > Account Lockout Policy | Account lockout threshold, duration, and reset counter |
| Logon auditing | Advanced Audit Policy Configuration > Audit Policies > Logon/Logoff | Audit Logon: Success and Failure. Produces events 4624 (success) and 4625 (failure). |
| Subcategory precedence | Local Policies > Security Options | "Audit: Force audit policy subcategory settings to override audit policy category settings": Enabled. Without it, the nine legacy categories can overwrite the subcategories. |
| Logon banner | Local Policies > Security Options | "Interactive logon: Message title for users attempting to log on" and "Message text for users attempting to log on" |
| Host firewall | Windows Defender Firewall with Advanced Security | Firewall state On for the Domain, Private, and Public profiles; inbound connections Block (default); outbound Allow (default) |

Set values to match the [Password Management Policy](../program/13-policies-and-organizational-integration.md#134-password-management-policy): length over composition, and no scheduled expiration. Leave "Password must meet complexity requirements" and "Maximum password age" out of step with that policy only where a regulator or contract requires them, and record the exception.

Three rules decide whether a setting takes effect:

- **Account Policies apply to domain accounts only from a GPO linked to the domain.** Edit the Default Domain Policy for password, lockout, and Kerberos settings. The same settings in a GPO linked to an OU change only the local accounts on the computers in that OU.
- **Different password rules for different people need a fine-grained password policy.** Create it in the Active Directory Administrative Center under System > Password Settings Container and apply it to a global security group, for example a stricter policy for administrator accounts.
- **GPOs apply in the order local, site, domain, OU.** The GPO closest to the computer or user wins unless a higher link is enforced.
- **A domain member takes the Account Policies for its local accounts from the domain too.** The Default Domain Policy applies to every computer in the domain, so its password and lockout values replace the values that `secpol.msc` set on the member before the join. To give the local accounts on some computers other values, link a GPO with those settings to their OU. Run `net accounts` on the member to read the values in effect.

User-interface restrictions for kiosks and shared workstations are under User Configuration > Policies > Administrative Templates:

| Restriction | Path | Setting |
|---|---|---|
| Block Control Panel | Control Panel | Prohibit access to Control Panel and PC settings |
| Hide selected Control Panel items | Control Panel | Hide specified Control Panel items |
| Block Task Manager | System > Ctrl+Alt+Del Options | Remove Task Manager |

These reduce what a walk-up user can change. They are not a security boundary against someone with administrator rights.

Apply and verify:

```
gpupdate /force
gpresult /r
auditpol /get /category:"Logon/Logoff"
```

`gpresult /r` lists the GPOs that applied to the computer and the user. If the GPO is missing from the list, check the link, the OU the object sits in, and security filtering before changing the setting again.

## P.3 Windows: Accounts, OUs, and Logon Events

Group users and computers into OUs by role or function, and link each GPO to the OU it governs. One GPO per purpose (workstation baseline, kiosk restrictions, server audit policy) keeps `gpresult` output readable and makes a bad change easy to unlink.

| Task | Tool |
|---|---|
| Domain users, groups, and OUs | Active Directory Users and Computers (`dsa.msc`) or Active Directory Administrative Center |
| Local users and groups | `lusrmgr.msc` |
| Force a password change at next logon | The account's properties in either tool. Use it after any administrator-set password. |
| Create one domain account from the command line | `net user <name> * /add /domain` (the `*` prompts for the password so it stays out of command history) |
| Folder permissions | The folder's Security tab. Grant to groups, not to named users, so a role change is a group change. |

Logon and account events worth an alert on a site with no SIEM:

| Event ID | Meaning | Why it matters |
|---|---|---|
| 4625 | An account failed to log on | A burst against one account is guessing. A spread across many accounts is password spraying. |
| 4740 | A user account was locked out | Confirms the lockout threshold fired |
| 4720 | A user account was created | Unexpected accounts are a persistence method |
| 4728, 4732 | A member was added to a security-enabled global group (4728) or local group (4732) | Catches additions to Domain Admins and local Administrators |
| 1102 | The audit log was cleared | Attackers clear logs to remove evidence |

Event 4624 (successful logon) is the record to search during an investigation ([Windows Intrusion](../incident-response/playbooks/endpoint-host/windows-intrusion.md)). It fires too often to alert on by itself.

**Is an account still in use?** Do not decide from the logon date attributes alone. `lastLogon` is kept on each domain controller and not replicated, so read it on every DC. `lastLogonTimestamp` replicates, but a DC updates it only when the stored value is older than the update interval (`ms-DS-Logon-Time-Sync-Interval`, 14 days by default), so it can be two weeks old. In one domain, LDAP binds by applications left `lastLogon` empty on both DCs for an account that bound every few minutes. Count event 4624 for the account on every DC for at least 7 days. An application's LDAP bind appears with logon type 3, authentication package `MICROSOFT_AUTHENTICATION_PACKAGE_V1_0`, logon process `Advapi`, and the application's address in `IpAddress`. This needs Audit Logon (success) on the DCs. Disable an account only when no DC recorded a logon in that period, and keep it disabled for one cycle of the slowest job before you delete it.

To act on an event without a SIEM, create a Task Scheduler task with the trigger "On an event": Log `Security`, Source `Microsoft-Windows-Security-Auditing`, and the event ID. Have the task write to a separate log or send a message. This is a stopgap. Forwarding the Security log to a collector ([Section 8](../defense/08-monitoring-detection-and-logging.md)) keeps the record when the host itself is compromised.

Windows Defender Firewall is stateful. A reply to a connection the host started is allowed without an inbound rule, so an inbound rule is needed only for traffic that other hosts start.

### Domain controller baseline

Settings to apply to every DC in a small domain. The policy settings go in the Default Domain Controllers Policy, or a GPO linked to the Domain Controllers OU.

| Setting | Where | Why |
|---|---|---|
| Print Spooler stopped and disabled | Services on each DC | The spooler lets any domain user make the DC authenticate to a host the user names (the "printer bug"), which feeds NTLM relay. It also carried PrintNightmare (CVE-2021-34527) |
| `ms-DS-MachineAccountQuota` = 0 | Attribute on the domain object | By default any user can join 10 computers. An attacker-made computer account is the starting point for resource-based constrained delegation abuse |
| Domain controller: LDAP server signing requirements = Require signing | Security Options | Unsigned LDAP binds can be relayed |
| Domain controller: LDAP server channel binding token requirements = When supported (Always once every client supports it) | Security Options | Ties an LDAPS bind to its TLS channel, so a relayed bind fails |
| Network security: LAN Manager authentication level = Send NTLMv2 response only. Refuse LM & NTLM | Security Options | Removes LM and NTLMv1, whose responses crack quickly |
| Network security: Do not store LAN Manager hash value on next password change = Enabled | Security Options | No LM hash in the directory to steal |
| Admin accounts in Protected Users, with "Account is sensitive and cannot be delegated" | Account properties and group membership | Members cannot use NTLM, DES, or RC4, cannot be delegated, leave no cached credentials, and get a 4-hour Kerberos TGT |
| Advanced audit policy, with "Audit: Force audit policy subcategory settings to override audit policy category settings" enabled | GPO on the Domain Controllers OU | `auditpol` settings made on one DC stay on that DC and disappear on a rebuild. `auditpol /backup /file:<path>` writes the `audit.csv` format that a GPO stores |
| Windows LAPS policy | GPO on the workstation and server OUs | Each computer gets its own rotated local Administrator password, stored in AD |
| `krbtgt` password changed twice, more than 10 hours apart, on a schedule and after a suspected domain compromise | Active Directory Users and Computers (Reset Password on `krbtgt`), as a Domain Admin | The domain controllers sign every Kerberos ticket with keys from this password. A stolen `krbtgt` hash makes forged tickets (golden tickets) that stay valid until the password changes. The account keeps its two newest passwords, so one change leaves the old key valid. Wait longer than the maximum ticket lifetime (10 hours by default) between the two changes, then look for event ID 9 from Kerberos-Key-Distribution-Center in the System log. Microsoft Defender for Identity reports a `krbtgt` password older than 180 days |

No password policy changes the `krbtgt` password: it changes only when an administrator resets it. With no scheduled password expiration ([13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy)), service account passwords also change only when an administrator changes them. Record the date of the last change of each one (`pwdLastSet`, shown by `Get-ADUser <name> -Properties PasswordLastSet`) in the renewal tracker. Then a missed `krbtgt` change, and a service account that kept its password after someone with access left, show up in the tracker.

A Protected Users account joining a workgroup computer to the domain must sign in as `user@domain`. As `DOMAIN\user` the computer falls back to NTLM, and the DC answers "Account restrictions are preventing this user from signing in."

### Directory attack paths to audit

These attacks need no malware. Each one reads or writes a directory attribute, or asks a domain controller or a certification authority for something it will grant. Audit for the condition that allows each attack, and alert when it is used. Run the checks from an administrative workstation with the ActiveDirectory PowerShell module.

| Attack | Condition that allows it | Check | Alert on |
|---|---|---|---|
| Kerberoasting | A user account with a service principal name (SPN) and a password that a person chose. Any domain user can request a service ticket for it and guess the password offline. RC4 tickets are the fastest to crack | `Get-ADUser -Filter 'ServicePrincipalName -like "*"' -Properties ServicePrincipalName,PasswordLastSet` | Event 4769 with Ticket Encryption Type `0x17` (RC4), and one account that requests tickets for many services in a short time |
| AS-REP roasting | An account with "Do not require Kerberos preauthentication" set. Anyone can request a reply encrypted with its password and guess the password offline | `Get-ADUser -Filter 'DoesNotRequirePreAuth -eq $true'` | Event 4768 with Pre-Authentication Type `0` |
| Certificate template abuse (ESC1) | An AD CS template that allows client authentication, lets the requester write the subject name (`CT_FLAG_ENROLLEE_SUPPLIES_SUBJECT`), needs no manager approval or authorized signature, and lets Domain Users or Authenticated Users enroll. Any user can get a certificate that signs in as a Domain Admin | Locksmith (`Invoke-Locksmith -Mode 1`, free, PowerShell Gallery) lists vulnerable template and CA conditions (ESC1 and later) and CA auditing gaps, with a fix for each | Event 4887 (certificate issued) from a template that allows a requester-supplied subject. CA auditing is off by default: `certutil -getreg CA\AuditFilter` returns 127 when every category is on |
| Shadow credentials | Write access to an account's `msDS-KeyCredentialLink` attribute. The attacker adds a key of their own and signs in as that account with a certificate | Review who can write to user and computer objects | Event 5136 that changes `msDS-KeyCredentialLink`, from any account other than the Entra Connect or AD FS service accounts. Needs "Audit Directory Service Changes" and an audit rule on the attribute |
| Reading managed passwords | Membership in a gMSA's `PrincipalsAllowedToRetrieveManagedPassword`, or read rights on Windows LAPS password attributes. Either one reads the password from the directory | `Get-ADServiceAccount -Filter * -Properties PrincipalsAllowedToRetrieveManagedPassword`, and `Find-LapsADExtendedRights -Identity "<OU>"` for each OU with LAPS | Changes to those groups and rights (event 5136) |
| Object owner left from a build or a delegation | An account that owns a directory object. The owner of an object can always change its permissions (implicit `READ_CONTROL` and `WRITE_DAC`), so it can give itself any right on the object later, also after it leaves every admin group. In one domain, an account in Administrators but not in Domain Admins owned each OU, group, and user that it created | `Get-ADObject -Filter * -Properties nTSecurityDescriptor -ResultSetSize $null \| Where-Object { $_.nTSecurityDescriptor.Owner -notmatch 'Domain Admins\|Enterprise Admins\|Administrators\|SYSTEM' } \| Select-Object DistinguishedName, @{n='Owner';e={$_.nTSecurityDescriptor.Owner}}` | Event 5136 that changes `nTSecurityDescriptor` on groups that grant access, from an account that is not a Tier 0 administrator |
| dMSA migration abuse (BadSuccessor) | A domain with a Windows Server 2025 domain controller, and a user who can create or change a delegated Managed Service Account in any OU | Install the August 2025 or later updates on every Server 2025 DC (CVE-2025-53779). List who can create objects in each OU | New dMSA objects and changes to their migration attributes (event 5136) |

Fixes:

- **Service accounts.** Move each service to a group Managed Service Account, whose password the domain generates and rotates. Where a service must keep a user account, give it a long random password and set `msDS-SupportedEncryptionTypes` to AES only (`0x18`). Since the April 14, 2026 updates, domain controllers assume AES only for accounts with no explicit setting, and the July 2026 updates removed the rollback (Microsoft KB5073381, CVE-2026-20833). KDCSVC events 201 to 209 in the System log on each DC name the accounts that still need RC4.
- **Preauthentication.** Clear "Do not require Kerberos preauthentication" on every account. Record the reason for any account that keeps it.
- **Certificate templates.** Remove the requester-supplied subject from templates that allow client authentication, or require manager approval on them. Give Enroll only to the groups that need the template. Turn on CA auditing before anything else, so the other changes are logged. Domain controllers have enforced strong certificate mapping since the February 11, 2025 updates, and the September 9, 2025 updates removed the compatibility-mode setting (Microsoft KB5014754), so an unpatched DC is itself a finding.
- **Object owners.** Before an account leaves an admin group, make Domain Admins the owner of each object that the account owns (`Get-Acl "AD:\<DN>"`, `SetOwner`, `Set-Acl`), then run the check again. Then scan for explicit permission entries that name the account. To remove the implicit owner rights on an object without a change of owner, add an entry for `OWNER RIGHTS` (S-1-3-4): Windows then ignores the implicit `READ_CONTROL` and `WRITE_DAC` of the owner.
- **Write and read rights.** Only Tier 0 administrators and the provisioning accounts that need it should write to user and computer objects or read managed passwords. Re-run the checks above after each delegation change.

If the domain has no AD CS, the certificate row does not apply. If it has no Windows Server 2025 DC, the dMSA row does not apply.

### LDAP clients of the domain

Applications that read users and groups from AD connect to the DCs with LDAP. The DC settings above do not make these connections safe by themselves.

- With "Require signing", a DC refuses a simple bind on port 389 without TLS (result 8, `strongerAuthRequired`). But the client sends the password in clear text before the DC refuses the bind. Thus a client that uses port 389 discloses its password, although the DC refuses the bind.
- For LDAPS on port 636, a certificate on each DC is necessary. Without a certificate, the DC accepts connections on 636, but the TLS handshake is unsatisfactory.
- The DC certificate must have the Server Authentication EKU, and the DC name in the SAN. If the clients use the domain name (for example `ad.example.com`), put that name in the SAN too.
- The DC selects a new certificate in LocalMachine\My without a restart. The rootDSE operation `renewServerCertificate` makes the DC load it immediately, but only a Domain Admin can use it.
- Trust the issuing CA in LocalMachine\Root on the DCs only. Do not add a private CA without name constraints to NTAuth. In NTAuth, that CA can issue logon certificates for each account in the domain.
- Give each application its own bind account in Domain Users only. Each bind account can read most of the directory, which is the data that attack-path tools collect. Thus keep the number of LDAP clients small.
- An internet-facing login portal that uses AD lets outside users try AD passwords. The portal must ban an attacker before the AD lockout threshold. If the portal searches the full domain, an attacker can also lock out admin accounts. Limit the user search to the OU of the usual user accounts.

**Make sure that a DC refuses a simple bind without TLS.** A test with an incorrect password gives an incorrect result. The DC examines the password first and gives result 49 (`invalidCredentials`), not result 8.

1.  Make a temporary user with a random password.

2.  Make a simple bind on port 389 without TLS with that user.

    The result must be 8 (`strongerAuthRequired`).

3.  Make a simple bind on port 636 with the same user.

    The result must be 0.

4.  Delete the temporary user.

### Connecting an appliance to the domain

An appliance or an application can use domain accounts in three ways. Each way gives the appliance a different level of trust in the domain.

| Method | The appliance holds | An attacker who controls the appliance gets | Network path |
|---|---|---|---|
| Single sign-on through an identity provider (OIDC or SAML) | A client secret for the identity provider | Logins to that application only | To the identity provider only |
| LDAP bind with a read-only account | The password of the bind account | Read access to most of the directory | LDAPS (636) to each DC |
| Domain join | A computer account and its Kerberos keys | A domain identity that can read the directory and get Kerberos tickets | Kerberos, LDAP, DNS, and SMB to the DCs |

- Use the method with the least trust that does the necessary work. Single sign-on also gives the application the second factor of the identity provider. An LDAP bind checks a password only.
- Only some functions need a domain join: file share permissions with domain users and groups, and Kerberos single sign-on from domain computers.
- A domain join on a storage appliance changes its file sharing service and the mapping of user IDs. A failed join, or a clock difference of more than 5 minutes for Kerberos, can stop access to the files. A failed LDAP bind stops directory logins only.
- A domain join needs an account that can make computer accounts. Do not type a Domain Admin password into an appliance, because an appliance is not a tier 0 system. Give a separate join account the right to make computer objects in one OU only.
- Some vendors keep directory logins to the administrator interface for a paid edition. For example, TrueNAS 25.10 Community Edition accepts an LDAP configuration, but it refuses web interface and API logins of directory users without an Enterprise license. A configuration screen that does not show a necessary field is often the first sign.
- Keep a local administrator account on each appliance. If the identity provider or the DCs stop, that account is the only way in.

**Select how to connect an appliance to the domain.**

1.  Record each function of the appliance that must use domain accounts.

2.  Find the edition, the version, and the license of the appliance.

3.  Make sure that the vendor documentation shows each function for that edition and license.

    If a configuration screen does not show a field for a function, the edition possibly does not have that function.

4.  If the appliance accepts OIDC or SAML for administrator logins, connect it to the identity provider.

5.  If not, connect it with LDAPS and a bind account that is a member of Domain Users only.

6.  Use a domain join only for file share permissions with domain groups or Kerberos single sign-on.

7.  For a domain join, use an account that can make computer objects in one OU only.

8.  Before the change, record each setting that you change and the steps that remove it.

9.  After the change, log in with a domain account and with the local administrator account.

10. If a necessary function does not operate, remove all the changes and the bind password that the appliance keeps.

### OpenSSH key logins on Windows

Windows OpenSSH reads a user's authorized keys from one of two files, and group membership selects the file. For a member of the Administrators group, `sshd` reads `%ProgramData%\ssh\administrators_authorized_keys`, one shared file for every administrator. For any other user, it reads `.ssh\authorized_keys` in the user's home folder. The default `sshd_config` makes the switch with a `Match Group administrators` block (Microsoft, OpenSSH Server configuration for Windows Server and Windows).

On a domain controller, the Administrators group is a domain group, so a change to it reaches every domain controller through replication. If an automation account logs in to the domain controllers with an SSH key, removing it from Administrators moves its key file on every controller at the same time. When the key is only in the shared file, the account loses SSH on each controller, and it has no rights left to repair the key file. In one case, key login still worked on one controller after the change and failed on the other.

**Removing an account from Administrators when it logs in with an SSH key:**

1.  On each host, find the home folder that the host uses for the account.

    `Get-CimInstance Win32_UserProfile` lists each profile with its `SID` and `LocalPath`. Do not assume `C:\Users\<name>`: the folder name can differ from the account name.

2.  On each host, copy the account's key line into `.ssh\authorized_keys` in that folder.

    Keep the options of the key line, for example the `from=` source restriction.

3.  Remove inheritance from the file, and give access only to SYSTEM, Administrators, and the account.

    `sshd` refuses a key file that other accounts can change.

4.  Make sure that no `AllowGroups` line in `sshd_config` lists only administrator groups.

5.  Keep a second way to each host as an administrator, for example the console or a different administrator key.

6.  Remove the account from the Administrators group.

7.  Open a new SSH session to each host with the account's key.

8.  On each host, try one administrator action and make sure that the host refuses it.

9.  If a host refuses the key, use the second way in and correct the key file on that host.

### Files for a task that runs as SYSTEM

A scheduled task or service that runs as SYSTEM is only as safe as the files it runs. An account that can change the program, the script, or a file that the script reads can run its own code as SYSTEM. Check the access list of each file, because a folder with a strict access list does not protect a file that keeps its own entries.

On one NTFS volume, a moved file keeps its own access list entries and its owner (Microsoft, KB 310316). Current Windows versions also apply the entries that the new folder passes down, but the old entries stay (Microsoft, KB 320246). A copied file is a new file: it gets only the entries of the destination folder, and the account that copies it becomes the owner (for a member of Administrators, by default the Administrators group). An owner can always read and change the access list of the file, with no entry that gives it that right. So an account that staged files in its own profile and then moved them can still give itself write access after it leaves the Administrators group. To remove the implicit rights of an owner without a change of owner, see `OWNER RIGHTS` under [Directory attack paths to audit](#directory-attack-paths-to-audit).

In one domain, an install script moved a certificate client, its script, and an API token from the automation account's profile into a folder that only SYSTEM and Administrators could open. Each moved file kept a Full Control entry for the automation account, and the account stayed the owner of three of them. After the account left the Administrators group, it could still read the token and replace the script that ran daily as SYSTEM on both domain controllers.

**Putting files in place for a task that runs as SYSTEM:**

1.  Create the destination folder, and give access only to SYSTEM and Administrators.

    `icacls <folder> /inheritance:r /grant:r "NT AUTHORITY\SYSTEM:(OI)(CI)F" "BUILTIN\Administrators:(OI)(CI)F"`

2.  Copy each file into the folder. Do not move the files.

3.  Reset the access lists of the files to the inherited entries.

    `icacls "<folder>\*" /reset /T /C`

4.  In an elevated prompt, make the Administrators group the owner of the folder and of each file.

    `takeown /F <folder> /R /A /D Y`. The `/A` option gives the files to the group. If `icacls /setowner` reports "Access is denied", use `takeown`: it uses the take ownership privilege and ignores the access list.

5.  Delete the staging folder and each copy of a secret in it.

6.  Record the SHA-256 hash of each program and script that the task runs.

7.  Log in as the account that staged the files.

8.  Try to read each file, read its access list, and open each file for write.

    All three must fail. `Test-Path` is not a test of access: it reads only the file attributes, which the bypass traverse checking right allows.

9.  If a non-administrator had write access at any time, compare the hashes from step 6 again.

To audit the tasks that already exist, list the tasks that run as SYSTEM (`Get-ScheduledTask | Where-Object { $_.Principal.UserId -match 'SYSTEM' }`). For each task, run `icacls` on the program, on each script or file in its arguments, and on each parent folder. An entry that gives Write, Modify, or Full Control to an account that is not an administrator, or an owner that is not SYSTEM or Administrators, is a path to SYSTEM. Attackers look for these entries for privilege escalation. Do the same check for services (`sc qc <service>` shows the program path).

## P.4 Linux: Permissions

Each permission digit is the sum of read (4), write (2), and execute (1), in the order owner, group, other.

| Mode | Owner | Group | Other | Typical use |
|---|---|---|---|---|
| 600 | rw- | --- | --- | Private keys, credential files |
| 640 | rw- | r-- | --- | Configuration files a service group reads |
| 644 | rw- | r-- | r-- | World-readable files |
| 750 | rwx | r-x | --- | Scripts and directories for one group |
| 755 | rwx | r-x | r-x | Public directories and programs |

A fourth leading digit sets the special bits:

| Bit | Value | Effect | Example |
|---|---|---|---|
| SUID | 4 | A program runs with its owner's privileges | `chmod 4755 file` |
| SGID | 2 | A program runs with its group's privileges; on a directory, new files inherit the directory's group | `chmod 2770 dir` |
| Sticky | 1 | In a shared directory, only a file's owner (or root) can delete or rename it | `chmod 1777 dir` |

The sticky bit is least privilege for a shared directory: every user can create files, and no user can remove another user's. It protects availability as well as integrity.

Review commands:

```bash
ls -l <path>                                         # show mode, owner, group
find / -xdev -type f -perm -4000 2>/dev/null         # every SUID program
find / -xdev -type d -perm -0002 ! -perm -1000 2>/dev/null   # world-writable directories with no sticky bit
```

Keep a list of the SUID programs a clean install ships with. A SUID file that is not on the list is a finding ([Unix / Linux Intrusion](../incident-response/playbooks/endpoint-host/unix-linux-intrusion.md)).

**Sudo rules and SUID programs that give a shell.** Many ordinary programs can start a shell or write any file: text editors, pagers such as `less`, `find`, `tar`, `python`, and `systemctl` among them. A sudo rule that lets a user run one of them as root gives that user a root shell, even when the rule looks narrow. GTFOBins (gtfobins.org) lists these programs and marks which abuses work through sudo and which through a SUID bit. List the rules with `sudo -l -U <user>` for each user, or read `/etc/sudoers` and `/etc/sudoers.d/`. Look up each program the rules name. Replace a rule for a program GTFOBins lists with a wrapper script that does only the one task, owned by root and not writable by the user.

**File modes on an NFS share.** A mode such as 700 or 600 on an NFS share stops root on a client only when the server maps that client's root user to an unprivileged user (root squashing). The Linux NFS server does this by default (`root_squash`). The export option `no_root_squash`, or a storage appliance setting that maps root to root (TrueNAS calls it Maproot User), turns it off. Container hosts often need that setting for their data folders. Then root on each client reads every file on the share whatever its mode, and so does each container that runs as root on a client and mounts the share, such as a backup tool or a metrics agent. A mode of 700 then stops only the accounts that are not root.

- Read the export options on the server: `exportfs -v` on Linux, or the export's mapping settings on an appliance.
- On a client, as root, read one byte of a file that has mode 600 and belongs to a different user: `sudo head -c 1 <file> > /dev/null`. If the command succeeds, root on this client is not squashed.
- Keep secrets that the root users of the clients must not read off such a share, or encrypt them ([17.8](../program/17-business-continuity-and-disaster-recovery.md#178-backups-that-hold-credentials)).

**Removing world write access from shared data folders.** On a share that several containers use, a folder with mode 777 often hides the fact that the app does not run as the folder's owner. Remove the write bit for others only after you know which user each container that mounts the folder runs as. Take that user from the running processes. A service name, a compose file, or a `PUID` value in another stack is not proof: two instances of one image can run as different users. On a Docker host, `docker ps --filter name=<text>` matches every container whose name contains the text, so a filter for one service can select a second service with a longer name. Select a Swarm task by its full name prefix with the dots (`<stack>_<service>.1.`) or by the label `com.docker.swarm.service.name`. In one case, a name filter selected a second instance of the same application. Its user ID went onto the first instance's folders, and the first instance could no longer write to them.

1.  List each container that mounts the folder or a folder above it: `docker inspect -f '{{range .Mounts}}{{.Source}} {{end}}' <container>` on every node.

2.  For each of those containers, read the user and group IDs of its processes.

    `docker top <container> -eo uid,gid,comm`, and the `Groups:` line in `/proc/<host pid>/status` for supplementary groups.

3.  Change the owner or group of the folder only to an ID that step 2 showed.

4.  Remove the write bit for others: `chmod o-w <folder>`.

5.  Test a write inside each container as its own user: `docker exec -u <uid> <container> touch <folder>/.test`.

6.  Record the old and new owner and mode of each folder, so that one command can restore them.

**NFS clients after a restart of the server.** With a hard mount, a process waits for the server instead of getting an error. That wait does not end by itself on every client. After an NFS server restarts, each NFSv4 client must reclaim its open files and locks, and a client whose reclaim stops keeps every process that touches the mount waiting, also after the server answers again. The kernel can log that the server is "OK" while the client's state manager thread (named after the server address, for example `10.0.0.5-manager`) stays in uninterruptible sleep. Container health checks that only test the process report the containers as running, and a check that starts a command inside the container fails with an error from the container runtime. In one case, one client stayed stuck after a NAS restart, and only a restart of that client cleared it.

After each restart of an NFS server, check every client:

1.  On each client, count the processes in uninterruptible sleep: `ps -eo stat,wchan:30,comm | awk '$1 ~ /^D/'`.

    A process that waits on NFS shows `rpc_wait_bit_killable` or a similar `rpc` or `nfs` entry in the `wchan` column.

2.  On each client, read each NFS mount with a time limit: `timeout 10 ls <mount point>`.

3.  Read the kernel log for the server's messages: `dmesg -T | grep -i nfs`.

4.  If a client has stuck processes 10 minutes after the server answers, move its workloads to other clients.

    In a cluster, drain the node, so that the scheduler starts its services on other nodes.

5.  Restart the client.

    The shutdown can wait several minutes for the stuck mount. Keep an out-of-band power control ready in case it does not finish.

6.  Do steps 1 and 2 again on the restarted client before it gets workloads again.

**The Docker socket.** Whoever can write to `/var/run/docker.sock` can start a privileged container that mounts `/`, which is root on the host. On a clean install the socket is `root:docker` with mode 660, so membership in the `docker` group is root without a password and without a `sudo` log entry. Give the group to as few accounts as possible, and let automation use `sudo docker` so each call is logged.

```bash
stat -c '%U:%G %a' /var/run/docker.sock      # expected: root:docker 660
getent group docker                           # every member is root on this host
```

A socket owned by any other account gives that account root, and it takes access away from the `docker` group. Two causes are common:

- A container that mounts the socket and changes its owner at startup. An image that starts as root and runs `chown <app user> /var/run/docker.sock` gives the socket to the host account with the same UID. Run such images as a non-root user, with the host's `docker` group ID as the container's group (`user: "<uid>:<docker gid>"`). The `docker` group ID can differ between hosts.
- An attacker who plants access. A `chown` of the socket to an ordinary account survives until the next reboot and looks like a permissions fault, not a backdoor.

A `:ro` flag on the socket bind mount (`/var/run/docker.sock:/var/run/docker.sock:ro`) does not limit the API. It only stops the container from replacing the socket file: a container with a read-only mount can still create, start, and delete containers. To give a container read-only access, put a socket proxy between it and the socket that allows only the `GET` endpoints the container needs.

Set a socket proxy up one consumer at a time, and watch both the consumer's log and the proxy for `403` answers:

- Give each consumer its own proxy on a private internal network. A shared proxy has the union of every consumer's permissions, and container inspect, which most consumers need, shows each container's environment variables.
- Expect API sections that the consumer's documentation does not name. A log shipper that lists containers also needed the networks section to label them, and a separate switch for container logs. An intrusion-detection engine that reads one Swarm service's logs also listed containers at start, and it exited when the proxy refused.
- Read what each switch allows. In the `linuxserver/socket-proxy` image, the switch that allows restarts also allows stop and kill, and start is a separate switch.
- The container API is per node. A consumer that acts on containers needs the proxy on its own node, not a shared proxy behind a virtual IP.
- A consumer that connects only at startup can start before its proxy answers and then never retry. Check its log after every joint deploy.

## P.5 Linux: Accounts, Quotas, Firewall, and Logs

**Accounts.** Give each administrator a named account in the `sudo` or `wheel` group. Do not share the root password.

```bash
sudo useradd -m -s /bin/bash <name>     # create with a home directory
sudo passwd <name>                      # set the password interactively
sudo usermod -aG <group> <name>         # add to a group; -a keeps existing groups
sudo passwd -l <name>                   # lock an account without deleting it
sudo chage -l <name>                    # show password aging for an account
```

**MFA on a web console that logs in through PAM.** Hypervisors and appliances with a "Linux PAM" login realm (Proxmox VE, for example) accept the password of every local Linux account that has one. A second factor on root covers root only: another account with a password and an admin role in the console still logs in with the password alone. API tokens skip the second factor by design. Check all three after you turn MFA on:

| Check | Proxmox VE example | Finding when |
|---|---|---|
| Console users and their second factors | `pvesh get /access/users`, `pvesh get /access/tfa` | An enabled user with a console role has no second-factor entry |
| Local accounts with a password | `passwd -S <user>` (`P` = password set) | A non-root account with a password can log in to the console through the PAM realm |
| What each API token can do | `pvesh get /access/users/<user>/token`, `pvesh get /access/acl` | A token without privilege separation (`privsep 0`) holds every right of its user |

To close the gaps, give every console user a second factor or limit the PAM realm to named users, and give each token privilege separation plus the smallest role it needs (a read-only dashboard needs an auditor role). Proxmox asks PAM for the service `proxmox-ve-auth` and falls back to `/etc/pam.d/other` when that file is missing. A `/etc/pam.d/proxmox-ve-auth` that starts with `auth required pam_listfile.so item=user sense=allow file=<allow list> onerr=fail`, followed by the same includes as `other`, limits console logins to the users in the list and leaves SSH and `sudo` unchanged. Test a refused login and a good root login before you close the session that made the change.

**Secrets typed at the shell.** Bash rewrites a command line before it runs it, and three of those rewrites change a secret without an error you would notice:

| What you type | What bash does | Result |
|---|---|---|
| `echo "pa$Xy9"` | Replaces `$Xy9` with the value of a variable named `Xy9`, which is empty | The file gets `pa`; the login fails |
| `echo "pa!q9"` | Starts history expansion at `!` in an interactive shell | `event not found`; with `\!` the backslash stays in the value |
| A line that ends in `\` | Joins the next line to the same command | Three commands become one `echo`, and the file holds all of them as text |

Single quotes stop all three, but the value still goes into the shell history and onto the screen. Read the secret instead, so bash never parses it:

```bash
 read -rsp 'Password: ' P; echo; (umask 077; printf '%s\n' "$P" > <file>); unset P
wc -c < <file>                          # check the length without showing the value
```

The leading space keeps the first line out of the history when `HISTCONTROL` contains `ignorespace` or `ignoreboth` (the Debian and Ubuntu default in `~/.bashrc`). `umask 077` creates the file readable by its owner only, so it is never readable by others, even for a moment. Bash writes the history file when the shell exits: if a secret was typed in a running shell, run `history -c` in that shell before closing it.

Check a secret file by testing it, not by printing it. Compare its length with the expected one, or test it against the service or against a stored hash. `cat` puts the value on the screen, in the terminal scrollback, and in any session recording or AI assistant transcript. Treat a value that appeared there as exposed, and replace it.

The same history is evidence. `~/.bash_history` often holds an intruder's commands, so careful intruders start commands with a space, `unset HISTFILE`, set `HISTSIZE=0`, or link the history file to `/dev/null`. An account that logs in but has an empty or missing history file, or a history file linked to `/dev/null`, is a finding. auditd still records each external program that runs, but shell builtins such as `echo`, `read`, and `printf` leave no EXECVE record, so a secret written with them is not in the audit log ([H.6](h-generative-ai-in-cybersecurity.md#h6-governance-and-policy-considerations) covers secrets in program arguments).

**Filesystem quotas.** A quota stops one user or one runaway process from filling a filesystem and taking the service down. Mount the filesystem with the `usrquota` option, then:

```bash
sudo quotacheck -cum /home                                  # build the user quota file
sudo quotaon /home
sudo setquota -u <name> <soft> <hard> 0 0 /home             # block limits in 1 KB units; 0 0 leaves inode limits off
sudo repquota -a                                            # report usage against limits
```

Alert on the soft limit. A user who reaches the hard limit cannot write, so the soft limit is the warning that leaves time to act. The same idea applies to mailbox size limits on a mail server.

**Host firewall.** Enable the firewall as a service so it starts at boot. A firewall that an administrator starts by hand leaves the host open from boot until someone remembers.

```bash
# Ubuntu and Debian
sudo ufw default deny incoming
sudo ufw allow 22/tcp          # allow SSH before enabling, or the session drops
sudo ufw enable
sudo ufw status verbose

# RHEL, Rocky, AlmaLinux, Fedora
sudo systemctl enable --now firewalld
sudo firewall-cmd --list-all
```

**Listening services.** Every listening port is attack surface. List them, and disable what the host's role does not need. Include the hypervisors: a service left from a test runs there with the privileges of the host.

```bash
sudo ss -tulpn                              # listening TCP and UDP sockets with the owning process
sudo systemctl disable --now <service>
```

**Web tools that run commands.** Some dashboards and administration tools let their administrators enter shell commands. An example is a wake-on-LAN panel with custom wake and shutdown commands. A stolen login for such a tool runs commands on its host. If the host does not need these commands, stop the service from starting other programs:

```ini
[Service]
NoExecPaths=/
ExecPaths=/usr/local/bin/<tool>
NoNewPrivileges=true
ProtectSystem=strict
ReadWritePaths=/var/lib/<tool>
```

Test the setting. Enter a command in the tool that makes a file, and start it from the tool. The tool must show an error such as `fork/exec /bin/sh: permission denied`, and the file must not exist.

**Vendor board images and remaining agents.** Images from the vendors of single-board computers can include services for development. One example is the Android Debug Bridge daemon (`adbd`). On some images it listens on TCP 5555 on all addresses, operates as root, and accepts clients with no authentication. A client then gets a root shell. Agents can also stay on a host after the removal of their server (monitoring agents, SNMP agents, and NFS servers). Some of them answer queries with no authentication.

1.  Show the listening ports with `sudo ss -tulpn`.

2.  For each port that is not necessary for the role of the host, find the service that owns the port.

3.  If TCP 5555 is open, enter `adb connect <address>:5555`, then `adb devices`.

    The state `device` shows that the daemon accepts clients with no authentication. The state `unauthorized` shows that a key is necessary.

4.  Disable each service that is not necessary: `sudo systemctl disable --now <service>`.

5.  Remove each agent if its server is no longer available.

6.  If a service gave root access with no authentication, examine the host for signs of use.

    Look for unknown SSH keys, new accounts, cron jobs, and unknown processes. Flow logs of the gateway do not show traffic inside one network. Some gateways keep only one day of flows.

**Container overlay ports.** Docker Swarm sends overlay network traffic between nodes as VXLAN on UDP 4789. VXLAN has no authentication: a host that can send UDP to that port and knows or guesses a network's VXLAN ID can put frames onto an unencrypted overlay network. The `--data-path-addr` option of `docker swarm init` and `join` selects the address that a node sends overlay traffic from and advertises to the others. It does not limit where the node listens: the kernel VXLAN socket binds to all addresses (moby issues 47389 and 47667), so a node with interfaces in several networks answers VXLAN in each of them. `ss` shows the socket as `0.0.0.0:4789`, with no owning process, because the kernel owns it.

```bash
sudo ss -ulnp | grep 4789                    # 0.0.0.0:4789 = answers on every address
sudo nft list ruleset | grep 4789            # no rule = any network can send to it
```

Limit the port with a host firewall rule that accepts UDP 4789 only from and to the overlay subnet and drops it everywhere else. Load the rule before Docker starts, in a table of its own, so a Docker restart cannot remove it and the rule never flushes Docker's own rules. Encrypted overlay networks (`--opt encrypted`) protect the content of the traffic, but they do not close the port.

**Patching.**

```bash
sudo apt update && sudo apt upgrade        # Debian family; unattended-upgrades automates security updates
sudo dnf upgrade                           # RHEL family; dnf-automatic automates it
```

Turn on automatic security updates. A 2009 ETH Zurich report by Duebendorfer and Frei, *Why Silent Updates Boost Security*, counted which browser versions reached Google's web servers. Twenty-one days after a release, 97% of Chrome users ran the new version, against 85% for Firefox, 53% for Safari 3.1.1, and 24% for Opera. Chrome was the only one of the four that installed updates without asking the user. Chrome still did not reach 100%, because an installed update takes effect only after a restart. A Linux host is the same: a kernel or library update is installed but not running until the host or the service restarts. On the Debian family, the file `/var/run/reboot-required` exists when an installed update needs a reboot, and `/var/run/reboot-required.pkgs` names the packages.

Make sure that automatic updates operate. The usual settings can look correct while a vendor file disables all of the schedule. On one ARM board image, `/etc/apt/apt.conf.d/02-orangepi-periodic` set `APT::Periodic::Enable "0"`. The same file gave only the release and vendor sources, not the security source. About 190 security updates were not installed.

```bash
apt-config dump | grep -E '^APT::Periodic|Origins-Pattern'   # the effective settings, after all files
sudo unattended-upgrade --dry-run -d | grep 'Allowed origins'  # the sources it will really use
ls -l /var/lib/apt/periodic/                                   # the stamps change after each real run
apt list --upgradable 2>/dev/null | grep -c security           # updates that are still waiting
```

Put a local file that sorts after the vendor files (for example `52unattended-upgrades-local`). In it, set `APT::Periodic::Enable "1"`. apt adds the list entries from all files together. Thus, put the line `#clear Unattended-Upgrade::Origins-Pattern` (with its last semicolon) before the sources that you want.

Appliances installed from a vendor image can keep a repository that needs a paid subscription. The Proxmox VE and Proxmox Backup Server installers turn on the vendor's enterprise repository. Without a subscription, that repository answers the daily package list update with 401, and the task ends with a warning only. The appliance then gets no vendor updates, and the warning is the only sign. After each install, turn off the subscription repository and turn on the vendor's free repository, or add the subscription. Then install the waiting updates, and make sure that automatic security updates operate on the appliance too.

```bash
grep -rl enterprise.proxmox.com /etc/apt/sources.list.d/   # a subscription repository is configured
sudo apt update 2>&1 | grep -E '401|not signed'             # the repository refuses the host
```

**Logs.**

| Record | Debian and Ubuntu | RHEL family |
|---|---|---|
| Authentication and sudo | `/var/log/auth.log` | `/var/log/secure` |
| Failed logins | `sudo lastb` | `sudo lastb` |
| One service's journal | `journalctl -u <service>` | `journalctl -u <service>` |

Log hosts by fully qualified domain name. Short hostnames repeat across sites and make a multi-host timeline ambiguous. Forward logs off the host as they are written: an attacker with root can edit or delete local logs, and a copy that already left the host is the one a responder can trust.

**Locked audit rules.** auditd records what the host does. An attacker with root can delete its rules with `auditctl -D` and work unrecorded. Put `-e 2` as the last line of the last file in `/etc/audit/rules.d/`. The kernel then refuses every rule change until the next reboot, so changing the rules needs a reboot, which is itself visible.

```bash
sudo augenrules --load                  # load the rules from /etc/audit/rules.d/
sudo auditctl -s | grep enabled         # "enabled 2" = locked, "enabled 1" = on but changeable
journalctl -b -u audit-rules -o cat | grep '^enabled'   # what the rules loader reported at this boot
```

Confirm the lock after every reboot, and know where the proof is. On Debian 13 with auditd 4.0, a separate `audit-rules` service loads the rules before auditd starts. The record of the lock (a `CONFIG_CHANGE` line with `audit_enabled=2`) then appears neither in `/var/log/audit/audit.log` nor in the kernel log. The kernel log shows only `audit_enabled=0` from early boot, before any rules loaded. A check that searches `audit.log` for the lock reports it missing on a host where it is on. Use `auditctl -s`, or the `enabled 2` line that the rules loader writes to the journal.

The same gap works for an attacker. With root, an attacker can remove the `-e 2` line and reboot: the rules then load unlocked, and `audit.log` holds no record that marks the missing lock. Watch `/etc/audit/` with an audit rule so the edit is recorded before the reboot, ship that record off the host, alert on every reboot, and alert when a boot does not report `enabled 2`.

## P.6 Reading a Host Against This Appendix

Weaknesses that show up repeatedly in small-environment reviews, and the section that fixes each:

| Finding | Fix |
|---|---|
| Users are local administrators on their own workstations | Remove from the local Administrators group; alert on event 4732 (P.3) |
| Domain Admins is in the local Administrators group of every workstation (a domain join adds it) | Do not use Domain Admins accounts to manage workstations. Give that work to a separate group, and deny Domain Admins logon on workstations with the user rights "Deny log on locally" and "Deny log on through Remote Desktop Services" in a GPO on the workstation OU. A local-administrator allow-list for a domain member must name Domain Admins, or every check reports it as unexpected |
| A service still uses its vendor default account | Disable or rename it and issue named accounts ([13.4](../program/13-policies-and-organizational-integration.md#134-password-management-policy)) |
| Switches or servers are managed over Telnet or FTP | Replace with SSH and SFTP ([4.2](../foundations/04-cryptography-and-data-protection.md#retired-protocols)) |
| Laptop drives are unencrypted | BitLocker or LUKS full-disk encryption ([4.1](../foundations/04-cryptography-and-data-protection.md#41-data-states)) |
| Workstations, printers, and copiers are not patched on a schedule | P.5 patching; put devices that cannot be patched on their own VLAN ([7.1](../defense/07-network-and-system-protection.md#segmentation-and-vlans)) |
| No size limit on mailboxes or home directories | Quotas (P.5) |

## P.7 Hypervisor Hosts

Control of a hypervisor's management interface is control of every guest on it. The management plane can open any guest's console, run commands inside guests, copy any virtual disk, and make or restore backups, so an attacker there needs no guest exploit. Treat each hypervisor and its management interface as Tier 0, the same as a domain controller.

**Proxmox VE.** The web interface and REST API run on TCP 8006 (`pveproxy`).

- Allow port 8006 and SSH only from the management network or the administrators' VPN.
- Know which privileges equal root. `Sys.Console` opens a root shell on the node. `VM.GuestAgent.Unrestricted` (Proxmox VE 9) sends any QEMU guest agent command, including `guest-exec`, which runs a program inside the guest. `VM.Console` opens the guest's console. The right to make or restore backups, or to read the backup storage, is the right to read every disk in those backups. Give these privileges only to the people who administer the cluster.
- Make API tokens with separated privileges. Such a token gets only the permissions in its own access control list, limited further by its user's permissions. A token with full privileges has all of its user's rights. The token secret is shown once, at creation. List tokens with `pveum user token list <user>` after each change, and delete tokens that no script uses.
- Turn on two-factor authentication for every user who can sign in to the web interface, local and directory users alike. TOTP on `root@pam` does not protect other accounts that hold an administrator role.
- Protect backup storage as carefully as the hypervisor. A vzdump archive or a Proxmox Backup Server snapshot is a complete copy of the guest. The backup of a domain controller holds the directory database with every password hash. Export backup storage only to the hosts that write to it, and use client-side encryption where Proxmox Backup Server is in use.
- Turn off cloud-init in a guest after its first boot when nothing needs it again. cloud-init compares the instance ID that the cloud-init drive gives with the ID it stored. When they differ, it runs its once-per-instance modules again: on Debian and Ubuntu cloud images it deletes and makes the SSH host keys again (`ssh_deletekeys`, default true), writes the default user's sudo rule (`NOPASSWD:ALL` in the Debian image), sets the password, and writes `authorized_keys` from the VM settings. Any later hardening of those items is lost without a message. In one case, a guest restart after a hypervisor upgrade did this to an internet-facing server. To turn it off, create the file `/etc/cloud/cloud-init.disabled` in the guest. The settings that cloud-init already wrote stay. To check a guest, compare the times of `/etc/ssh/ssh_host_*`, `/etc/sudoers.d/90-cloud-init-users`, and `~/.ssh/authorized_keys` with the guest's boot times.
- `pveproxy` records API requests in `/var/log/pveproxy/access.log`, and each node keeps a task log of guest operations. Forward both to the log server.

**VMware ESXi.** In February 2023 the ESXiArgs ransomware campaign encrypted thousands of internet-reachable ESXi hosts through CVE-2021-21974, a flaw in the OpenSLP service on port 427 that VMware had patched in February 2021. CISA and the FBI published recovery guidance and a recovery script.

- Keep the ESXi and vCenter management interfaces off the internet and off user networks.
- Turn off the SLP service where nothing uses it, and keep SSH and the ESXi Shell off except during maintenance.
- Install ESXi patches on the same schedule as other internet-facing systems ([7.2 Hardening and Patching](../defense/07-network-and-system-protection.md#hardening-and-patching), P.5).

The [Backup or Hypervisor Compromise](../incident-response/playbooks/ransomware-extortion/backup-hypervisor-compromise.md) play covers the response when an attacker reaches a hypervisor or its backups.

## P.8 SSH User Certificates

An SSH certificate is a user's public key signed by a certificate authority (CA), with a list of principals (names the certificate may log in as), a validity period, critical options, and extensions. A host trusts the CA key (`TrustedUserCAKeys`), and a principals file names which principals may log in as each account (`AuthorizedPrincipalsFile /etc/ssh/principals/%u`). Certificates fix two weaknesses of static keys in `authorized_keys`. A static key works until someone removes it from every host. Certificates expire on their own, so a stolen one is useful for minutes. And access ends at one place, the signer, without a change on each host. The signer becomes the high-value target, so protect it like a CA ([4.4](../foundations/04-cryptography-and-data-protection.md#44-public-key-infrastructure-pki)) and back it up encrypted ([17.8](../program/17-business-continuity-and-disaster-recovery.md#178-backups-that-hold-credentials)). The validity period is only as good as the clock of the host that checks it: protect time synchronization too ([K.14](k-network-defense-reference.md#k14-time-synchronization)).

**Controls for an automation account.**

- One principal per certificate, one principal per host group. A certificate for one group then does not open another group's hosts.
- A principals file only for the account that uses certificates. Give root and personal accounts no principals file, so certificates cannot log in as them.
- The `source-address` critical option set to the automation host's address. A copied certificate then fails from any other address.
- Only the extensions the account needs. `permit-pty` gives a shell; leave out agent forwarding, port forwarding, and X11.
- A validity of one hour or less, renewed by a scheduled job that sends an alert when renewal fails. While the old static key stays in place, a failed renewal is silent: logins fall back to the key.
- A machine login to the signer bound to the automation host's address, with a policy that can only sign.
- Keep the static key during a transition period. Remove it only when the host logs show certificate logins and nothing else.

**Two signer settings that look safe and are not.** Both were found by tests on OpenBao 2.7.3, whose SSH secrets engine comes from HashiCorp Vault. Test the version you run.

- A role whose list of allowed principals names several groups signs one certificate for all of them when a request asks for several. A request for `pi,proxmox` received one certificate valid on both groups. Make one role for each principal.
- An empty list of allowed critical options allows every critical option. A request that asked for `source-address 0.0.0.0/0` got a certificate valid from any address, and the role's default address was gone. Set the list to a name that no request uses. The signer then refuses every requested critical option and applies the role's default. In the same version, an empty list of allowed extensions refused every requested extension.

**Testing a signing role before hosts trust the CA.**

1.  Log in to the signer with the machine login of the automation host, not with an administrator token.

2.  Send a signing request that has only the public key.

3.  Read the certificate with `ssh-keygen -L -f <certificate>`.

4.  Make sure that the certificate has one principal, the source address, the correct extensions, and the correct validity period.

5.  Send signing requests for `root`, for the name of the login account, and for a principal of a different group.

6.  Send one signing request with two principals.

7.  Send signing requests for a different source address, a `force-command` option, port forwarding, and a longer validity period.

8.  Make sure that the signer refuses each signing request in steps 5 to 7.

    A signed certificate is permitted if it does not show the value from the request. Read each signed certificate with `ssh-keygen -L`.

9.  Try to write a policy with the machine login.

10. Make sure that the signer refuses the policy.

11. Install the CA key on one host that has a second access path, for example a console.

12. Log in to that host with the certificate.

13. Make sure that the host log shows `ED25519-CERT` and the CA fingerprint.

    A satisfactory login is not proof. When the host refuses the certificate, `ssh` tries the plain key next.

14. Log in to that host with a certificate of a different group.

15. Make sure that the host refuses the certificate.

    The log shows `Certificate does not contain an authorized principal`.

16. Do the same tests on the other hosts, one group at a time.

17. Remove the static key only after the host logs show certificate logins and nothing else.
