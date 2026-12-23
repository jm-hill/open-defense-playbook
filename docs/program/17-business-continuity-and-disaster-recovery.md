# 17. Business Continuity & Disaster Recovery

Incident response stops an attacker. Business continuity keeps the work going while systems are down. Disaster recovery brings the systems back, somewhere else if it has to. This section defines the three plans, the business impact analysis that sets their targets, how to test them, and how staff reach the site when an area-wide disaster closes the roads. It follows NIST SP 800-34 Rev. 1, *Contingency Planning Guide for Federal Information Systems* (2010), with exercise types from NIST SP 800-84.

## 17.1 Which Plan Does What

| | Incident Response Plan (IRP) | Business Continuity Plan (BCP) | Disaster Recovery Plan (DRP) |
|---|---|---|---|
| **Question it answers** | How do we detect, contain, and remove a security incident? | How does the organization keep doing its essential work during a disruption? | How do we restore IT systems, at an alternate site if needed, after a major disruption? |
| **Focus** | The threat | Business processes | Information systems and facilities |
| **Owner** | IR lead ([13.3](13-policies-and-organizational-integration.md#133-incident-response-policy)) | Business leadership; each process owner for their process | IT operations |
| **Trigger** | A suspected or confirmed security incident | Any disruption to an essential process: cyber attack, outage, weather, loss of staff | Loss of a system or site for longer than its recovery time objective allows |
| **CIA emphasis** | Confidentiality and integrity, by stopping the attacker; availability, by containing damage | Availability of the process, often through manual workarounds | Availability of systems, and integrity of the data restored to them |
| **In this playbook** | [Sections 9](../incident-response/09-incident-response-framework.md) and [10](../incident-response/10-incident-response-playbooks.md) | 17.2 and 17.4 | 17.3 and 17.4 |

A 911 center shows the difference. When the computer-aided dispatch system fails, call-takers switch to paper cards and radio logs and keep dispatching. That is continuity: the process survives without the system. When the center itself has to be evacuated and calls roll to a backup answering point, that is disaster recovery: the operation moves to an alternate site. If the CAD failure was ransomware, the incident response plan runs alongside both.

SP 800-34 lists other plans that sit next to these three:

- **Information System Contingency Plan (ISCP):** recovery of a single system, at its current location or an alternate one. The DRP coordinates many ISCPs.
- **Continuity of Operations (COOP) Plan:** restores mission-essential functions at an alternate site. Required by federal directive for government agencies.
- **Crisis Communications Plan:** internal and external communication during a disruption. The [Appendix F](../appendices/f-communications-templates.md) templates are this playbook's version.
- **Occupant Emergency Plan (OEP):** protects people and property at a facility during a physical threat. Life safety comes before every other plan.

**Handoff from incident response.** The six-phase lifecycle's Recovery phase restores systems that the incident damaged. When the primary site or platform cannot be trusted or used (ransomware that reached the hypervisors, a building fire), the IR lead hands recovery to the DRP. The incident response plan keeps running for evidence and eradication. Restoring infected systems at the alternate site moves the incident there, so every restore follows the IOC check in the [Large-Scale Compromise](../incident-response/playbooks/network/large-scale-compromise.md) play.

## 17.2 Business Impact Analysis

The business impact analysis (BIA) sets the recovery targets that every continuity and recovery decision depends on. SP 800-34 runs it in three steps:

1. **Determine business processes and recovery criticality.** List each process the system supports, what an outage does to it, and how long it can be down.
2. **Identify resource requirements.** Facilities, people, equipment, software, data, and vital records each process needs.
3. **Identify recovery priorities.** Order the system resources so the most critical come back first.

Three numbers come out of step 1:

| Metric | Definition (SP 800-34) | What it decides |
|---|---|---|
| **Maximum Tolerable Downtime (MTD)** | The total time the system owner will accept a process being down, including all impact considerations | The outer limit for everything else |
| **Recovery Time Objective (RTO)** | The longest a system resource can stay unavailable before it causes an unacceptable impact on other resources, processes, and the MTD | Which recovery site and strategy can meet it (17.3). The RTO must be shorter than the MTD, because the process also needs time to resume after the system returns |
| **Recovery Point Objective (RPO)** | The point in time before an outage to which data can be recovered | How often backups or replication run. An RPO of four hours means a backup at least every four hours. SP 800-34 notes RPO is not part of the MTD |

Example: if billing can tolerate 24 hours down (MTD) and staff need four hours to reconcile once the system returns, the billing system's RTO is at most 20 hours. If the business can re-enter at most one hour of transactions by hand, the RPO is one hour, and nightly backups do not meet it.

The MTD is a risk decision. SP 800-34 defines it as the downtime the system owner is willing to accept, so record each MTD in the [risk register](../assessment-audit/risk-assessment.md#risk-register) as an Accept entry, with the owner's name and a review date. When a system cannot meet its RTO and the MTD cannot move, SP 800-34 calls for a plan of action and milestones; record that in the register too. NIST IR 8286D adds the other direction: leadership's risk appetite and tolerance are inputs to the BIA, and the BIA's impact values feed the enterprise risk register.

A process left out of the BIA still has an MTD: the length of whatever outage happens, accepted by no one. In Baltimore's 2019 ransomware attack, staff in the city's IT department had kept performance data only on their own hard drives, the ransomware destroyed it, and the department had no disaster response plan for an attack of that scale. The city refused a ransom of about $76,000, and recovery cost at least $18 million.

Restore order in the [Large-Scale Compromise](../incident-response/playbooks/network/large-scale-compromise.md) play ("identity first") comes from step 3. Identity services, DNS, and logging come before the applications that depend on them.

[15.2](15-specialized-environments.md#152-lab-homelab-security) shows how to scale a BIA down to a lab.

## 17.3 Recovery Site Types

SP 800-34 defines five alternate site types. Cost rises as recovery time falls.

| Site | What is there before the disaster | Time to operate | Cost |
|---|---|---|---|
| **Cold** | Space and infrastructure: power, telecommunications, environmental controls. Little or no equipment | Slowest: equipment must be delivered and installed | Lowest |
| **Warm** | Partly equipped: some or all hardware, software, and telecommunications | Shorter: only the missing equipment and data must be added | Moderate |
| **Hot** | Fully configured for the system, with hardware, infrastructure, and support staff | Shortest of the equipped sites | High |
| **Mobile** | A transportable shell with telecommunications and system equipment, delivered on demand | SP 800-34 notes delivery often within 24 hours, plus setup | Varies by contract |
| **Mirrored** | A fully redundant site with real-time replication, identical to the primary | Near-continuous availability | Highest |

Match the site to the RTO. A system with a four-hour RTO cannot recover at a cold site. Paying for a hot site for a system with a one-week RTO wastes money.

Replication copies every change to the recovery site, and ransomware encryption is a change. A warm, hot, or mirrored site that only holds the current replica holds encrypted files after a ransomware attack. Keep point-in-time copies at the recovery site (storage snapshots or a replication journal) and keep them long enough to reach a time before the earliest attacker activity. Before failover, confirm which point in time is clean.

Backups are not a recovery site, but they decide the RPO at any site. The plays treat backups as a target: attackers delete or encrypt them before the ransomware runs ([Ransomware](../incident-response/playbooks/ransomware-extortion/ransomware.md), [Worm Infection](../incident-response/playbooks/network/worm-infection.md)). Keep at least one copy offline or immutable, on credentials the production directory does not control ([Section 11](../defense/11-kill-chain-control-mapping.md), Actions on Objectives). The #StopRansomware Guide reports that ransomware actors collect credentials from the target environment and use them to try to access backup solutions, so the backup administrator account must not be a domain administrator account or share its password. Send an alert when someone deletes a backup job, changes its retention, or deletes stored backups. The NIST National Cybersecurity Center of Excellence states the baseline as the 3-2-1 rule: three copies of important data (the original and two backups), on two different media types, with one copy off-site.

A retention exception is recorded in one store. A flag that keeps one backup out of the retention job (a legal hold, "protected", "keep forever") stays in the store where it was set, and a job that copies backups to a second store does not always copy the flag. The second store then deletes its copy on the normal schedule. Set the flag in each store, and run each store's retention job in its simulation mode to see what it would delete. A restore test has the same limit: it proves only the copy that it read. Test a restore from the off-site copy too, and confirm that the data came from the remote store and not from a local cache.

Backup jobs are production load. A job that reads guests from storage that production VMs share can starve those VMs, so cap its bandwidth and give database hosts their own slot. An endpoint that writes its backups to a file share can delete or encrypt them. Keep scheduled snapshots on the storage side, which the endpoint's account cannot manage. Backups of hosts that hold credentials for the environment (domain controllers, automation hosts, password managers, certificate authorities) need encryption to an offline key as well ([17.8](#178-backups-that-hold-credentials)).

Network device configurations belong in the backup scope. Capture router, firewall, and switch configurations after every change, to versioned storage, with an encrypted copy kept outside the server room. The router is the path to every other backup and to the recovery site, so its configuration has to be restorable without the router. Keep a spare router of the same model where the RTO allows no shipping delay: a same-model unit accepts the saved configuration as written, while a different model means rebuilding each rule by hand.

The recovery site is only reachable if the building still has a way out. When the internet handoff, the phone system, and the network core sit in the server room, one leak or power fault there takes out the servers, the phones, and the connection staff need to reach the recovery site. Put the internet handoff and the phone system somewhere else where the building allows it, or use a hosted phone service and a cellular backup circuit. The [Facility / Environmental](../incident-response/playbooks/physical-environmental/facility-environmental.md) play covers the first response to that room.

## 17.4 Planning Process and Plan Phases

SP 800-34's seven-step contingency planning process:

1. Write the contingency planning policy statement.
2. Conduct the BIA (17.2).
3. Identify preventive controls that reduce disruption (redundant power, replicated storage, backups).
4. Create recovery strategies that meet the RTO and RPO (17.3).
5. Write the contingency plan.
6. Test the plan, train the people in it, and exercise it (17.5).
7. Maintain the plan: review it on a schedule and after every change to the system it covers.

Each plan then runs in three phases:

| Phase | What happens | Lifecycle equivalent |
|---|---|---|
| **Activation and notification** | Assess the outage, decide to activate the plan, and notify the recovery team | Identification and the escalation in the [Quick Reference Matrix](../incident-response/10-incident-response-playbooks.md#108-incident-response-quick-reference-matrix) |
| **Recovery** | Restore operations at the alternate site or with contingency capabilities, in priority order | Recovery |
| **Reconstitution** | Test and validate the restored system, return to normal operations, and prepare for the next outage | End of Recovery, then Lessons Learned |

Reconstitution is where restored systems are checked before users return. A system that comes back fast but holds the attacker's persistence has not been recovered.

### Interim Systems

Recovery can run on temporary systems while the primary ones are rebuilt. Baltimore's response to the May 2019 RobbinHood ransomware attack shows two ways they fail:

- **Paper needs data.** Baltimore Brew reported on May 15, 2019, that city employees had pens and paper but could not reach the data their work needed, so the city stopped all real property transactions and could not record water bills or pay vendors. A paper workaround needs an offline copy of the records it depends on (a recent export of customer, account, or property data; for a finance office, the vendor list, open invoices, and the payroll register) printed or stored outside the affected systems.
- **Interim accounts need to exist before the incident.** City staff moved to Gmail as temporary email, and Google's automated security disabled the accounts because many new ones were created in one place at once (reported by The Baltimore Sun, as cited by Bitdefender on May 27, 2019). Set up the interim communication accounts in advance and test them during an exercise.

### Default Restore Order

Use this order when the BIA gives no other priority. Each step depends on the ones before it.

1. Get life-safety clearance before staff enter a damaged facility.
2. Restore the core network, internet access, and the out-of-band management path.
3. Restore identity, DNS, DHCP, and time synchronization.
4. Restore logging and monitoring before users return.
5. Restore the backup system at the recovery site.
6. Restore applications in BIA priority order.
7. Compare each restored system with its RPO. Record the data lost.
8. Do the IOC check on each system if an attack caused the outage.
9. Start backups for each restored system.
10. Restore the remaining systems. Then return users.

![Default restore order as a dependency chain: life-safety clearance; the core network, internet access, and out-of-band management path; identity, DNS, DHCP, and time synchronization; then logging and monitoring and the backup system at the recovery site, side by side; then applications in BIA priority order; then, for each restored system, the RPO comparison, the IOC check if an attack caused the outage, and the start of its backups; and last the remaining systems, before users return.](../assets/images/restore-order.png)

Time synchronization is in step 3 because Kerberos rejects authentication when clocks differ by more than the allowed skew, five minutes by default in Active Directory. [K.14](../appendices/k-network-defense-reference.md#k14-time-synchronization) describes an internal time tier and its controls. The organization is at a minimally running state after step 6 for the first BIA tier: users can sign in, reach the most critical application, and do the essential process.

## 17.5 Testing, Training, and Exercises

NIST SP 800-84 defines two exercise types:

- **Tabletop exercise:** a discussion-based session in which people talk through their roles and decisions for a scenario, led by a facilitator. It deploys no equipment. The 13.3 policy requires at least one per year.
- **Functional exercise:** people carry out their roles in a simulated operational environment. It ranges from one part of a plan to every part of it.

A backup that has never been restored is untested. The minimum functional exercise is a restore: pick one service, restore it from backup to an isolated host, and time it against its RTO. Record the result in the [Section 14](14-metrics-governance-continuous-improvement.md) metrics.

**A restore test for a database dump.** Restore the dump into a new database container with no network, so that nothing can connect to the restored data and the restored data cannot connect out:

1.  Start a database container of the same major version with `--network none` and a new volume.

2.  Copy the dump into the container.

3.  Restore the dump.

4.  Count the tables of each database in the restored copy.

5.  Compare each count with the same database on the live server.

    For a database that changes slowly, also compare the row counts of its main tables.

6.  Read each restore error.

    Errors for an extension that the test image does not have are expected. Record which tables they affect. Any other error is a finding.

7.  Delete the container and its volume.

    The restored copy holds the same data as the live server. Delete it so that it does not become a second, unwatched copy.

Failover gets the same treatment. Run one timed failover test a year for each system with a recovery site, and measure it against the RTO. A failover can break for reasons unrelated to the servers: DNS records that still point at the primary site, replication that is hours behind, or service accounts at the secondary site with expired passwords. A failover that has never run is as untested as a backup that has never been restored.

## 17.6 Staff Access During Area-Wide Disasters

Most continuity plans assume staff can get to the building. An area-wide disaster can break that assumption for days while every system stays up. A University of Houston Hobby School survey found that during Winter Storm Uri in February 2021, 69% of Texans lost power at some point, for an average of 42 hours, and 49% lost running water. An organization whose building kept power through a storm like that still needed its on-site staff to travel to work.

For each essential process in the BIA, the BCP records the people side of step 2 (resource requirements):

| Item | What the plan states |
|---|---|
| **Minimum staffing** | The fewest people per shift who can run the process at a reduced level |
| **Remote work** | Which roles can work from home, and the equipment and access they need there before the event |
| **Transport** | How on-site staff reach the building when roads close: agency or four-wheel-drive vehicles, or rides arranged in advance with law enforcement or public works |
| **On-site lodging** | Cots, bedding, food, water, and hygiene supplies for a stated number of staff and days |
| **Holdover rules** | Who stays past shift end, and the maximum consecutive hours before mandatory rest |
| **Contact roster** | Personal phone numbers for every essential role, kept outside corporate systems |
| **Trigger** | The forecast or warning that activates these measures, set so staff move before the roads close |

The [Occupant Emergency Plan](#171-which-plan-does-what) covers people already in the building. This table covers the people who need to get there.

## 17.7 Planned Migration of a Stateful Service

A planned move of a database or a different stateful service to new hardware is a small recovery event with a known start time. All data must go to the target server, and all clients must move. The copy on the source server must not start again by accident. A practice run with the production data gives the duration and the problems before the cutover.

**Before the cutover:**

1.  Do a full practice run of the dump, the transfer, and the restore on the target server.

    The practice run gives the duration of the outage. It also shows the errors before the cutover.

2.  Record the clients of the service from its active connections (for PostgreSQL, `pg_stat_activity`).

    A review of the deployment files does not find all clients. Some clients keep the server address in a file outside the repository.

3.  Record the services that are stopped at this time, and their replica counts.

4.  Find the clients that are necessary for the deployment tools, for example a Git server that the deployment tool reads.

    If the Git server is a client of the database, you cannot deploy the other clients until the Git server operates again.

5.  Prepare the configuration changes for all clients on a branch. Do not deploy them.

6.  Before the Git server stops, get a copy of each deployment file that is necessary during the cutover.

**Cutover:**

7.  Stop all clients.

8.  Make sure that the source server shows no client connections.

9.  Dump the data and the accounts, and restore them on the target server.

10. Compare the source server and the target server with the checklist that follows this procedure.

11. Set a new password for the administrator account on the target server.

12. Change the configuration of each client to the target server.

13. Start the Git server and the other clients that are necessary for the deployment tools.

14. Start the other clients with the scale command (`docker service scale`), not with a full stack deployment.

    A full stack deployment sets each service to the replica count in the stack file. Thus services that you stopped for a different reason start again.

15. Make sure that each client connects with its own account and with TLS.

16. Stop the service on the source server, and disable it.

    A disabled service does not start again when the source server restarts. A copy that operates on the source server can get writes from a client that you did not move.

17. Keep the source server unchanged until the rollback period is complete.

18. After the rollback period, delete the dump files.

    A dump has all the data and the password hashes of all accounts.

**Comparison checklist:**

| Item | Pass condition |
|---|---|
| Restore output | No errors |
| Database owners and settings | The same on the two servers |
| Extension versions | The same |
| Index count and invalid indexes | The same count, no invalid index |
| Row counts of the largest tables in each database | The same |
| Replication to the standby | No lag after the restore |
| WAL archive or backup | No failures after the restore |

The practice run is a good estimate of the data part of the cutover. In one migration of 21 databases, the dump and restore took about 75 seconds in the practice run and in the cutover. The full outage was about 10 minutes. Most of that time went to stopping, starting, and checking the clients.

## 17.8 Backups That Hold Credentials

A backup of a host holds every secret on that host. Some hosts hold the secrets of the whole environment: a domain controller (the directory database with every password hash), an automation or jump host (API tokens, SSH keys, service passwords), a password manager server, and a certificate authority (its private key). Anyone who reads one of their backups gets those secrets offline, with no login, no alert, and unlimited time to crack hashes.

Access limits on the backup share control one path to the files. Each of these other paths reads the archives without the share's permission check:

- The storage administrators, and every API key or account with admin rights on the storage system.
- Storage snapshots. A snapshot keeps a deleted archive until the snapshot expires, and a scheduled snapshot can catch a plaintext file that a script deletes minutes later.
- Replication and off-site copies of the dataset, which often have their own, weaker access rules.
- NFS with `AUTH_SYS`. The server trusts the client's IP address, so a host that takes the permitted address can mount the export. Without root squashing, root on each permitted client, and each root container there that mounts the share, reads every file whatever its mode ([P.4](../appendices/p-operating-system-hardening.md#p4-linux-permissions)).
- Disks that leave the building for repair, return, or disposal.
- Old archives. A backup keeps every secret that was valid on its date, and an archive can outlive the access rules around it.

Encrypt the archives of these hosts before the data reaches shared storage. Use an asymmetric key: the backup system gets only the public key, and the private key stays offline (a password manager entry or paper in a safe), not on the backup system, the protected host, or the storage. A symmetric key file on the hypervisor gives root on the hypervisor every old backup. Proxmox client-side encryption to a Proxmox Backup Server, for example, keeps its key file on each hypervisor. With an asymmetric key, an attacker who takes over the backup system later reads only the backups it makes after the takeover. Store two copies of the private key in separate places: a lost private key makes every encrypted archive useless.

An attacker who controls the backup system can also attack the encryption step. A changed public key encrypts new backups for the attacker, and a broken encryption step can leave plaintext on disk. Record the key fingerprint in the runbook, compare the installed key with it during configuration reviews, and make the backup job fail when encryption fails.

**Setting up encrypted backups for a host that holds credentials:**

1.  Make a key pair (a public key and a private key) on a host that is not the backup system or the source host.

    Make it in memory (for example a temporary keyring under `/dev/shm`) so that no copy stays on a disk.

2.  Put the private key in the password manager.

3.  Write the key fingerprint in the runbook.

4.  Install only the public key on the backup system.

5.  Set the backup job to write the archive to the local disk of the backup system.

    A plaintext archive on the shared storage can stay in a storage snapshot after the job deletes it.

6.  Add a step that encrypts the archive with the public key and writes the result to the shared storage.

7.  Write a checksum of the plaintext archive to a file adjacent to the encrypted file.

    The checksum lets a later test confirm a decrypted archive without a restore.

8.  If the encryption step has an error, set the backup job to stop with an error status.

    The plaintext archive then stays on the local disk only, and the backup monitor shows the error.

9.  Delete the local plaintext archive after the encrypted file and its checksum are complete.

10. Set the backup monitor to count the encrypted files.

    Backup tools often list only their own archive format, and then show the host as not backed up.

11. Do the backup job one time.

12. Decrypt the copy on the shared storage on a different host.

13. Compare the checksum of the decrypted data with the recorded checksum.

14. Delete the previous plaintext archives of the source host from the shared storage.

15. Write the expiry date of the storage snapshots that hold the previous archives in the runbook.

    Until that date, the previous archives stay readable through the snapshots. Also delete any replica or off-site copy.

16. Remove the private key from the host where you made the key pair.

17. Do a full restore from an encrypted archive at each restore test ([17.5](#175-testing-training-and-exercises)).

## 17.9 Who Can Delete Each Backup Copy

A backup copy survives an attack only while no credential that the attacker can reach is able to delete it. A design usually names the key that the backup job uses. Other credentials often reach the same copy: a key kept for storage or bucket settings, the storage system's administrator API key, the hypervisor's root account, and the cloud console login. One of them on the wrong host cancels the design.

Object storage often separates "hide" from "delete". A key without delete rights can only hide a file: the old version stays, and a lifecycle rule sets how long it stays. A key with delete rights removes each version, and a key that can change the lifecycle rule can shorten the recovery window to nothing. Check both rights on every key that reaches the bucket.

One small environment's off-site copy shows the gap. The backup server's own key could only hide files, and the bucket kept hidden versions for 30 days. A second key, with rights to delete versions and to change the 30-day rule, was stored on the automation host for bucket settings. A compromise of the automation host, which could already delete the local and NAS copies, could also have removed the off-site copy.

**Mapping who can delete each copy:**

1.  List each backup copy and the system that stores it.

2.  For each copy, list each credential that can delete it or shorten its retention.

    Include storage administrator keys, hypervisor root accounts, cloud console logins, and keys kept only for settings.

3.  For each credential, write down each host and vault that stores it.

4.  For each host, list the copies that the credentials on that host can delete.

5.  Make sure that at least one copy stays out of reach of each single host.

6.  Move each delete-capable key that no job uses daily into the password manager.

    Write in the runbook how to get the key for a settings change, and remove the copy from the host.

7.  Read the rights of each remaining key from the provider's API or console.

    Do not use the design document as the source: it can be out of date.

8.  Do this check again after each new backup target, new key, or new administrator host.
