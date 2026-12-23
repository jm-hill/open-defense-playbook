#Requires -Version 7.0
<#
.SYNOPSIS
    Read-only configuration-baseline audit for a Windows 10 or 11 host, in a workgroup or a domain.

.DESCRIPTION
    SCOPE: read-only, local host, infrastructure you own. Every value is read with a
    non-destructive cmdlet, CIM query, registry read, or report command
    (Get-NetFirewallProfile, Get-SmbServerConfiguration, Get-MpComputerStatus,
    Get-LocalGroupMember, auditpol /get, NetUserModalsGet). Nothing is changed.

    It compares the live settings to baseline.json and reports OK / DRIFT / MISSING /
    WARN / SKIP: the Windows equivalent of checking a machine against a policy
    baseline when there is no Active Directory to push Group Policy from. On a domain
    member it reads the same local settings and adds a WARN row: domain Group Policy
    can set or revert them, so compare with gpresult /h before changing one. The checks
    follow Appendix P (P.2 password, lockout, audit policy, banner, and firewall;
    P.3 logon events; P.6 local administrators and disk encryption).

    Requires PowerShell 7 on Windows 10 or 11. Every module it uses (NetSecurity,
    SmbShare, Defender, Microsoft.PowerShell.LocalAccounts) runs natively in
    PowerShell 7 on Windows 10 1809 and later. Messages from auditpol are parsed
    in English; on another display language those rows report SKIP.

.PARAMETER Baseline
    Path to the baseline JSON. Defaults to baseline.json beside this script.

.PARAMETER Json
    Emit the results as JSON instead of a table.

.PARAMETER Strict
    Exit 1 if any DRIFT or MISSING is found.

.EXAMPLE
    .\Get-HostAudit.ps1
    .\Get-HostAudit.ps1 -Json
    .\Get-HostAudit.ps1 -Baseline baseline.prod.json -Strict

.NOTES
    Run in an elevated PowerShell 7 session. Without elevation, the audit policy,
    BitLocker, Security log, and some Defender checks report WARN.
#>
[CmdletBinding()]
param(
    [string]$Baseline = (Join-Path $PSScriptRoot 'baseline.json'),
    [switch]$Json,
    [switch]$Strict
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not $IsWindows) {
    # Not Write-Error: with ErrorActionPreference 'Stop' it ends the script before 'exit 2' runs.
    [Console]::Error.WriteLine('Get-HostAudit.ps1 audits a Windows host. Use tools/audit/baseline.py on Linux.')
    exit 2
}
if (-not (Test-Path -LiteralPath $Baseline)) {
    [Console]::Error.WriteLine("$Baseline not found. Copy baseline.example.json to baseline.json and edit it.")
    exit 2
}
$base = Get-Content -LiteralPath $Baseline -Raw | ConvertFrom-Json

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
$results = [System.Collections.Generic.List[object]]::new()

# ------------------------------------------------------------------ helpers

function Add-Result([string]$Status, [string]$Check, [string]$Detail) {
    $results.Add([pscustomobject]@{ Status = $Status; Check = $Check; Detail = $Detail })
}

# Return a property of a JSON section, or $null when the baseline leaves it out.
function Get-Setting($Section, [string]$Name) {
    if ($null -eq $Section) { return $null }
    $p = $Section.PSObject.Properties[$Name]
    if ($p) { return $p.Value }
    return $null
}

function Get-Section([string]$Name) { Get-Setting $base $Name }

function Get-RegValue([string]$Path, [string]$Name) {
    try { return (Get-ItemProperty -LiteralPath $Path -Name $Name -ErrorAction Stop).$Name } catch { return $null }
}

# OK when the live value equals the wanted value (or any value in a wanted array).
function Test-Setting([string]$Check, $Want, $Have) {
    if ($null -eq $Want) { return }
    if ($null -eq $Have) { Add-Result 'MISSING' $Check 'not set / not found'; return }
    $allowed = @($Want | ForEach-Object { [string]$_ })
    if ($allowed -contains [string]$Have) { Add-Result 'OK' $Check ([string]$Have) }
    else { Add-Result 'DRIFT' $Check ("got '{0}', want {1}" -f $Have, ($allowed -join ' or ')) }
}

function Test-AtLeast([string]$Check, $Min, $Have, [string]$Unit = '') {
    if ($null -eq $Min) { return }
    if ($null -eq $Have) { Add-Result 'MISSING' $Check 'not set / not found'; return }
    $status = if ([double]$Have -ge [double]$Min) { 'OK' } else { 'DRIFT' }
    Add-Result $status $Check "$Have$Unit (want >= $Min$Unit)"
}

function Test-AtMost([string]$Check, $Max, $Have, [string]$Unit = '') {
    if ($null -eq $Max) { return }
    if ($null -eq $Have) { Add-Result 'MISSING' $Check 'not set / not found'; return }
    $status = if ([double]$Have -le [double]$Max) { 'OK' } else { 'DRIFT' }
    Add-Result $status $Check "$Have$Unit (want <= $Max$Unit)"
}

# True when an error means the session lacks rights. Some cmdlets (Get-WinEvent on the
# Security log, for one) wrap the access error in another type, so check the whole chain.
function Test-AccessDenied($ErrorRecord) {
    $e = $ErrorRecord.Exception
    while ($e) {
        if ($e -is [System.UnauthorizedAccessException] -or $e -is [Microsoft.Management.Infrastructure.CimException] -or
            $e.HResult -eq -2147024891) { return $true }   # 0x80070005 E_ACCESSDENIED
        $e = $e.InnerException
    }
    return [string]$ErrorRecord.Exception.Message -match 'unauthorized operation|elevated user rights|access is denied'
}

# Run one section. A missing cmdlet or class becomes SKIP; access denied without elevation becomes WARN.
function Invoke-Section([string]$Name, [scriptblock]$Body) {
    if ($null -eq (Get-Section $Name)) { return }
    try { & $Body (Get-Section $Name) }
    catch [System.Management.Automation.CommandNotFoundException] {
        Add-Result 'SKIP' $Name "cmdlet not available: $($_.Exception.CommandName)"
    }
    catch {
        if (-not $isAdmin -and (Test-AccessDenied $_)) { Add-Result 'WARN' $Name ($_.Exception.Message.Trim() + ' (run elevated)') }
        else { Add-Result 'SKIP' $Name $_.Exception.Message.Trim() }
    }
}

function Get-OptionalFeatureState([string]$Name) {
    $f = Get-CimInstance -ClassName Win32_OptionalFeature -Filter "Name='$Name'"
    if ($null -eq $f) { return 'Absent' }
    switch ([int]$f.InstallState) { 1 { 'Enabled' } 2 { 'Disabled' } default { 'Absent' } }
}

# ------------------------------------------------------------------ netapi32 (local reads, no WMI)

# One type for every netapi32 call. A new type name for each new set of members: Add-Type cannot
# change a type that an earlier run already loaded into this PowerShell session.
function Initialize-NetApi {
    if ('HostAudit.Netapi32' -as [type]) { return }
    Add-Type -Namespace HostAudit -Name Netapi32 -MemberDefinition @'
[DllImport("netapi32.dll", CharSet = CharSet.Unicode)]
public static extern int NetUserModalsGet(string server, int level, out IntPtr buffer);
[DllImport("netapi32.dll", CharSet = CharSet.Unicode)]
public static extern int NetGetJoinInformation(string server, out IntPtr nameBuffer, out int joinStatus);
[DllImport("netapi32.dll")]
public static extern int NetApiBufferFree(IntPtr buffer);
'@
}

# True on a domain member, false on a workgroup host, $null if Windows does not say.
# NetGetJoinInformation needs no WMI and no special group membership; status 3 is NetSetupDomainName.
# (A primary DNS suffix is no test: workgroup hosts can have one, for example in a workgroup cluster.)
function Get-DomainJoined {
    try {
        Initialize-NetApi
        $name = [IntPtr]::Zero
        $status = 0
        # [NullString]::Value passes a real NULL (the local computer); $null would arrive as an empty string.
        $rc = [HostAudit.Netapi32]::NetGetJoinInformation([NullString]::Value, [ref]$name, [ref]$status)
        if ($name -ne [IntPtr]::Zero) { [void][HostAudit.Netapi32]::NetApiBufferFree($name) }
        if ($rc -ne 0) { return $null }
        return $status -eq 3
    } catch { return $null }
}

# ------------------------------------------------------------------ host facts

$cv = 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
$build = [int](Get-RegValue $cv 'CurrentBuildNumber')
# Windows refuses WMI (CIM) queries in some sessions without administrator rights, for example a
# standard user over SSH. The host facts then come from the registry, so the report still runs.
$os = try { Get-CimInstance -ClassName Win32_OperatingSystem } catch { $null }
$cs = try { Get-CimInstance -ClassName Win32_ComputerSystem } catch { $null }
$wmiRefused = ($null -eq $os) -or ($null -eq $cs)
# Without WMI, build the name the way Caption shows it. The registry ProductName still says
# "Windows 10" on Windows 11, so use the build number and EditionID instead.
$editions = @{ Core = 'Home'; CoreSingleLanguage = 'Home Single Language'; Professional = 'Pro'
    ProfessionalEducation = 'Pro Education'; ProfessionalWorkstation = 'Pro for Workstations'
    Enterprise = 'Enterprise'; EnterpriseS = 'Enterprise LTSC'; Education = 'Education' }
$edition = [string](Get-RegValue $cv 'EditionID')
$osName = if ($os) { $os.Caption } else {
    'Microsoft Windows {0} {1}' -f $(if ($build -ge 22000) { 11 } else { 10 }), $(if ($editions[$edition]) { $editions[$edition] } else { $edition })
}
$domainJoined = if ($cs) { [bool]$cs.PartOfDomain } else { Get-DomainJoined }
$facts = [ordered]@{
    os          = $osName
    version     = Get-RegValue $cv 'DisplayVersion'
    build       = '{0}.{1}' -f $build, (Get-RegValue $cv 'UBR')
    powershell  = $PSVersionTable.PSVersion.ToString()
    elevated    = $isAdmin
    domainJoined = $domainJoined
    collectedAt = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
}
if ($domainJoined) {
    Add-Result 'WARN' 'domain' 'domain member: Group Policy can set or revert the local values below; compare with gpresult /h before changing one'
}
if ($wmiRefused) {
    Add-Result 'WARN' 'wmi' 'this session cannot query WMI: host facts come from the registry, and the checks that need WMI report WARN or SKIP'
}
if (-not $isAdmin) {
    Add-Result 'WARN' 'privileges' 'not elevated: audit policy, BitLocker, Security log, and some Defender checks will be incomplete'
}

# ------------------------------------------------------------------ OS version

Invoke-Section 'os' {
    param($s)
    # Windows 11 24H2 is build 26100 and 25H2 is 26200; Windows 10 22H2 is 19045.
    Test-AtLeast 'os.MinimumBuild' (Get-Setting $s 'MinimumBuild') $build
}

# ------------------------------------------------------------------ firewall (P.2)

Invoke-Section 'firewall' {
    param($s)
    $profiles = Get-NetFirewallProfile -PolicyStore ActiveStore
    foreach ($name in 'Domain', 'Private', 'Public') {
        $p = $profiles | Where-Object Name -EQ $name
        if ($null -eq $p) { continue }
        Test-Setting "firewall.${name}Enabled" (Get-Setting $s "${name}Enabled") ([string]$p.Enabled -eq 'True')
        if (Get-Setting $s 'DefaultInboundBlock') {
            # NotConfigured falls back to the Windows default, which is Block.
            $blocks = [string]$p.DefaultInboundAction -in 'Block', 'NotConfigured'
            Test-Setting "firewall.${name}DefaultInboundBlock" $true $blocks
        }
    }
}

# ------------------------------------------------------------------ SMB

Invoke-Section 'smb' {
    param($s)
    $server = Get-SmbServerConfiguration
    $client = Get-SmbClientConfiguration
    Test-Setting 'smb.EnableSMB1Protocol' (Get-Setting $s 'EnableSMB1Protocol') $server.EnableSMB1Protocol
    Test-Setting 'smb.RequireSecuritySignature' (Get-Setting $s 'RequireSecuritySignature') $server.RequireSecuritySignature
    Test-Setting 'smb.ClientRequireSecuritySignature' (Get-Setting $s 'ClientRequireSecuritySignature') $client.RequireSecuritySignature
    $guest = $client.PSObject.Properties['EnableInsecureGuestLogons']
    if ($null -ne (Get-Setting $s 'ClientInsecureGuestLogons')) {
        if ($guest) { Test-Setting 'smb.ClientInsecureGuestLogons' (Get-Setting $s 'ClientInsecureGuestLogons') $guest.Value }
        else { Add-Result 'SKIP' 'smb.ClientInsecureGuestLogons' 'property not reported by this build' }
    }
    if ($null -ne (Get-Setting $s 'SMB1FeatureRemoved')) {
        $state = Get-OptionalFeatureState 'SMB1Protocol'
        Test-Setting 'smb.SMB1FeatureRemoved' (Get-Setting $s 'SMB1FeatureRemoved') ($state -ne 'Enabled')
    }
}

# ------------------------------------------------------------------ name resolution

Invoke-Section 'nameResolution' {
    param($s)
    if ($null -ne (Get-Setting $s 'LLMNR_Disabled')) {
        # LLMNR is on unless the policy value is 0.
        $v = Get-RegValue 'HKLM:\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient' 'EnableMulticast'
        Test-Setting 'nameResolution.LLMNR_Disabled' (Get-Setting $s 'LLMNR_Disabled') ($v -eq 0)
    }
    if ($null -ne (Get-Setting $s 'NetBIOS_Disabled')) {
        # TcpipNetbiosOptions 2 = disabled; 0 (DHCP default) and 1 leave NetBIOS on.
        $adapters = @(Get-CimInstance -ClassName Win32_NetworkAdapterConfiguration -Filter 'IPEnabled=True')
        $on = @($adapters | Where-Object { $_.TcpipNetbiosOptions -ne 2 } | ForEach-Object Description)
        $ok = ($adapters.Count -gt 0) -and ($on.Count -eq 0)
        $status = if ($ok -eq [bool](Get-Setting $s 'NetBIOS_Disabled')) { 'OK' } else { 'DRIFT' }
        Add-Result $status 'nameResolution.NetBIOS_Disabled' $(if ($on.Count) { "on for: $($on -join ', ')" } else { "off on $($adapters.Count) adapter(s)" })
    }
}

# ------------------------------------------------------------------ RDP

Invoke-Section 'rdp' {
    param($s)
    $ts = 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server'
    Test-Setting 'rdp.Enabled' (Get-Setting $s 'Enabled') ((Get-RegValue $ts 'fDenyTSConnections') -eq 0)
    Test-Setting 'rdp.NLA_Required' (Get-Setting $s 'NLA_Required') ((Get-RegValue "$ts\WinStations\RDP-Tcp" 'UserAuthentication') -eq 1)
}

# ------------------------------------------------------------------ password and lockout policy (P.2)

# NetUserModalsGet with no server name returns the local SAM policy as numbers, in any
# display language, on a workgroup host and a domain member alike. (The WinNT ADSI
# provider binds to a Computer object on a domain member, which has no policy properties.)
function Get-LocalAccountPolicy {
    Initialize-NetApi
    $read = {
        param([int]$Level, [int]$Count)
        $buf = [IntPtr]::Zero
        # [NullString]::Value passes a real NULL (the local computer); $null would arrive as an empty string.
        $rc = [HostAudit.Netapi32]::NetUserModalsGet([NullString]::Value, $Level, [ref]$buf)
        if ($rc -ne 0) { throw "NetUserModalsGet level $Level returned error $rc" }
        try { 0..($Count - 1) | ForEach-Object { [int64][Runtime.InteropServices.Marshal]::ReadInt32($buf, $_ * 4) -band 0xFFFFFFFFL } }
        finally { [void][HostAudit.Netapi32]::NetApiBufferFree($buf) }
    }
    $u0 = & $read 0 5   # USER_MODALS_INFO_0: min length, max age, min age, force logoff, history length
    $u3 = & $read 3 3   # USER_MODALS_INFO_3: lockout duration (s), observation window (s), threshold
    @{ MinLength = $u0[0]; History = $u0[4]; DurationSeconds = $u3[0]; Threshold = $u3[2] }
}

Invoke-Section 'passwordPolicy' {
    param($s)
    $pol = Get-LocalAccountPolicy
    Test-AtLeast 'passwordPolicy.MinimumPasswordLength' (Get-Setting $s 'MinimumPasswordLengthAtLeast') $pol.MinLength
    Test-AtLeast 'passwordPolicy.PasswordHistory' (Get-Setting $s 'PasswordHistoryAtLeast') $pol.History
    if ($null -ne (Get-Setting $s 'LockoutThresholdAtMost')) {
        if ($pol.Threshold -eq 0) { Add-Result 'DRIFT' 'passwordPolicy.LockoutThreshold' 'Never (want a threshold)' }
        else { Test-AtMost 'passwordPolicy.LockoutThreshold' (Get-Setting $s 'LockoutThresholdAtMost') $pol.Threshold }
    }
    $minDur = Get-Setting $s 'LockoutDurationMinutesAtLeast'
    if ($null -ne $minDur) {
        # 0xFFFFFFFF (TIMEQ_FOREVER): locked until an administrator unlocks the account.
        if ($pol.DurationSeconds -eq 0xFFFFFFFFL) { Add-Result 'OK' 'passwordPolicy.LockoutDuration' 'until an administrator unlocks' }
        else { Test-AtLeast 'passwordPolicy.LockoutDuration' $minDur ([math]::Round($pol.DurationSeconds / 60)) ' min' }
    }
}

# ------------------------------------------------------------------ audit policy (P.2, P.3)

# Subcategory GUIDs from Microsoft's "Auditing Constants" (Ntsecapi.h); GUIDs do not change with the display language.
$auditGuids = @{
    'Logon'                     = '{0CCE9215-69AE-11D9-BED3-505054503030}'
    'Logoff'                    = '{0CCE9216-69AE-11D9-BED3-505054503030}'
    'Account Lockout'           = '{0CCE9217-69AE-11D9-BED3-505054503030}'
    'Special Logon'             = '{0CCE921B-69AE-11D9-BED3-505054503030}'
    'Other Logon/Logoff Events' = '{0CCE921C-69AE-11D9-BED3-505054503030}'
    'Process Creation'          = '{0CCE922B-69AE-11D9-BED3-505054503030}'
    'Audit Policy Change'       = '{0CCE922F-69AE-11D9-BED3-505054503030}'
    'User Account Management'   = '{0CCE9235-69AE-11D9-BED3-505054503030}'
    'Security Group Management' = '{0CCE9237-69AE-11D9-BED3-505054503030}'
    'Credential Validation'     = '{0CCE923F-69AE-11D9-BED3-505054503030}'
}

Invoke-Section 'auditPolicy' {
    param($s)
    $force = Get-Setting $s 'ForceSubcategoryOverride'
    if ($null -ne $force) {
        $v = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' 'SCENoApplyLegacyAuditPolicy'
        Test-Setting 'auditPolicy.ForceSubcategoryOverride' $force ($v -eq 1)
    }
    $subs = Get-Setting $s 'Subcategories'
    if ($null -eq $subs) { return }
    if (-not $isAdmin) { Add-Result 'WARN' 'auditPolicy.Subcategories' 'auditpol needs an elevated session'; return }
    foreach ($p in $subs.PSObject.Properties) {
        $guid = $auditGuids[$p.Name]
        if (-not $guid) { Add-Result 'WARN' "auditPolicy.$($p.Name)" 'unknown subcategory name'; continue }
        $csv = & auditpol.exe /get "/subcategory:$guid" /r 2>$null
        $row = $csv | Where-Object { $_ -match ',' } | ConvertFrom-Csv | Select-Object -First 1
        $have = if ($row) { [string]$row.'Inclusion Setting' } else { $null }
        if ($have -and $have -notin 'Success and Failure', 'Success', 'Failure', 'No Auditing') {
            Add-Result 'SKIP' "auditPolicy.$($p.Name)" "'$have' is not English auditpol output"
            continue
        }
        # Success and Failure satisfies a baseline that asks for only one of them.
        $want = [string]$p.Value
        $ok = $have -eq $want -or ($have -eq 'Success and Failure' -and $want -in 'Success', 'Failure')
        Add-Result $(if ($ok) { 'OK' } else { 'DRIFT' }) "auditPolicy.$($p.Name)" $(if ($ok) { $have } else { "got '$have', want '$want'" })
    }
}

# ------------------------------------------------------------------ logon banner (P.2)

Invoke-Section 'logonBanner' {
    param($s)
    if (Get-Setting $s 'Required') {
        $sys = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System'
        $caption = [string](Get-RegValue $sys 'LegalNoticeCaption')
        $text = [string](Get-RegValue $sys 'LegalNoticeText')
        $ok = $caption.Trim() -and $text.Trim()
        Add-Result $(if ($ok) { 'OK' } else { 'DRIFT' }) 'logonBanner.Required' $(if ($ok) { "title '$caption'" } else { 'title or text is empty' })
    }
}

# ------------------------------------------------------------------ local accounts (P.3, P.6)

Invoke-Section 'accounts' {
    param($s)
    $users = Get-LocalUser
    $guest = $users | Where-Object { $_.SID.Value -like 'S-1-5-*-501' }
    $admin = $users | Where-Object { $_.SID.Value -like 'S-1-5-*-500' }
    if ($guest) { Test-Setting 'accounts.GuestDisabled' (Get-Setting $s 'GuestDisabled') (-not $guest.Enabled) }
    if ($admin) { Test-Setting 'accounts.BuiltinAdministratorDisabled' (Get-Setting $s 'BuiltinAdministratorDisabled') (-not $admin.Enabled) }
    $allowed = Get-Setting $s 'AdministratorsAllowed'
    if ($null -ne $allowed) {
        # By SID, so the check works whatever the group is called in this display language.
        $members = @(Get-LocalGroupMember -SID 'S-1-5-32-544' | ForEach-Object Name)
        $extra = @($members | Where-Object { $_ -notin $allowed -and ($_ -split '\\')[-1] -notin $allowed })
        $status = if ($extra.Count) { 'DRIFT' } else { 'OK' }
        Add-Result $status 'accounts.AdministratorsAllowed' ("{0}{1}" -f ($members -join ', '), $(if ($extra.Count) { " (unexpected: $($extra -join ', '))" } else { '' }))
    }
}

# ------------------------------------------------------------------ UAC

Invoke-Section 'uac' {
    param($s)
    $sys = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System'
    Test-Setting 'uac.Enabled' (Get-Setting $s 'Enabled') ((Get-RegValue $sys 'EnableLUA') -eq 1)
    Test-Setting 'uac.PromptOnSecureDesktop' (Get-Setting $s 'PromptOnSecureDesktop') ((Get-RegValue $sys 'PromptOnSecureDesktop') -ne 0)
    Test-Setting 'uac.ConsentPromptBehaviorAdmin' (Get-Setting $s 'ConsentPromptBehaviorAdmin') (Get-RegValue $sys 'ConsentPromptBehaviorAdmin')
}

# ------------------------------------------------------------------ credential protection

Invoke-Section 'credentialProtection' {
    param($s)
    if ($null -ne (Get-Setting $s 'LsaProtection')) {
        # WinInit event 12 records that LSASS started as a protected process at this boot. It also
        # covers the default-on case on Windows 11 22H2 and later, where RunAsPPL may be unset.
        # Without WMI there is no boot time: the uptime counter gives the same moment.
        $boot = if ($os) { $os.LastBootUpTime } else { (Get-Date).AddMilliseconds(-[Environment]::TickCount64) }
        $evt = Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Microsoft-Windows-Wininit'; Id = 12; StartTime = $boot } -MaxEvents 1 -ErrorAction SilentlyContinue
        $ppl = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' 'RunAsPPL'
        $on = [bool]$evt -or $ppl -in 1, 2
        $src = if ($evt) { 'WinInit event 12 this boot' } elseif ($ppl -in 1, 2) { "RunAsPPL=$ppl (takes effect after reboot)" } else { 'no event 12 this boot, RunAsPPL unset' }
        $status = if ($on -eq [bool](Get-Setting $s 'LsaProtection')) { 'OK' } else { 'DRIFT' }
        Add-Result $status 'credentialProtection.LsaProtection' $src
    }
    if ($null -ne (Get-Setting $s 'CredentialGuard')) {
        $dg = Get-CimInstance -Namespace 'root\Microsoft\Windows\DeviceGuard' -ClassName Win32_DeviceGuard
        $running = @($dg.SecurityServicesRunning) -contains 1
        Test-Setting 'credentialProtection.CredentialGuard' (Get-Setting $s 'CredentialGuard') $running
    }
    if ($null -ne (Get-Setting $s 'WDigestDisabled')) {
        # UseLogonCredential=1 makes WDigest keep cleartext passwords in LSASS memory.
        $v = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest' 'UseLogonCredential'
        Test-Setting 'credentialProtection.WDigestDisabled' (Get-Setting $s 'WDigestDisabled') ($v -ne 1)
    }
}

# ------------------------------------------------------------------ Secure Boot and BitLocker (P.6)

Invoke-Section 'secureBoot' {
    param($s)
    $v = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\SecureBoot\State' 'UEFISecureBootEnabled'
    Test-Setting 'secureBoot.Enabled' (Get-Setting $s 'Enabled') ($v -eq 1)
}

Invoke-Section 'bitlocker' {
    param($s)
    if ($null -ne (Get-Setting $s 'OSVolumeProtected')) {
        $vol = Get-CimInstance -Namespace 'root\CIMV2\Security\MicrosoftVolumeEncryption' -ClassName Win32_EncryptableVolume -Filter "DriveLetter='$env:SystemDrive'"
        if ($null -eq $vol) { Add-Result 'SKIP' 'bitlocker.OSVolumeProtected' 'BitLocker not available on this edition'; return }
        # ProtectionStatus 1 = on; 0 = off or suspended.
        Test-Setting 'bitlocker.OSVolumeProtected' (Get-Setting $s 'OSVolumeProtected') ([int]$vol.ProtectionStatus -eq 1)
    }
}

# ------------------------------------------------------------------ Defender

Invoke-Section 'defender' {
    param($s)
    $mp = Get-MpComputerStatus
    foreach ($name in 'AMServiceEnabled', 'AntivirusEnabled', 'RealTimeProtectionEnabled', 'BehaviorMonitorEnabled', 'IsTamperProtected') {
        $want = Get-Setting $s $name
        if ($null -ne $want) { Test-Setting "defender.$name" $want (Get-Setting $mp $name) }
    }
    # Normal = Defender is the active antivirus; Passive Mode means another product is.
    Test-Setting 'defender.AMRunningMode' (Get-Setting $s 'AMRunningMode') (Get-Setting $mp 'AMRunningMode')
    Test-AtMost 'defender.SignatureAge' (Get-Setting $s 'SignatureAgeAtMostDays') (Get-Setting $mp 'AntivirusSignatureAge') ' days'
    $needPrefs = @('PUAProtection', 'NetworkProtection', 'AsrRulesBlock') | Where-Object { $null -ne (Get-Setting $s $_) }
    if ($needPrefs) {
        $pref = Get-MpPreference
        # 1 = block for both settings; 2 = audit only.
        Test-Setting 'defender.PUAProtection' (Get-Setting $s 'PUAProtection') ([int](Get-Setting $pref 'PUAProtection') -eq 1)
        Test-Setting 'defender.NetworkProtection' (Get-Setting $s 'NetworkProtection') ([int](Get-Setting $pref 'EnableNetworkProtection') -eq 1)
        $rules = Get-Setting $s 'AsrRulesBlock'
        if ($null -ne $rules) {
            $ids = @(Get-Setting $pref 'AttackSurfaceReductionRules_Ids')
            $acts = @(Get-Setting $pref 'AttackSurfaceReductionRules_Actions')
            foreach ($id in $rules) {
                $act = $null
                for ($i = 0; $i -lt $ids.Count -and $i -lt $acts.Count; $i++) {
                    if ([string]$ids[$i] -eq [string]$id) { $act = [int]$acts[$i] }
                }
                $label = switch ($act) { 1 { 'Block' } 2 { 'Audit' } 6 { 'Warn' } 0 { 'Off' } $null { 'not configured' } default { "$act" } }
                Add-Result $(if ($act -eq 1) { 'OK' } else { 'DRIFT' }) "defender.AsrRule.$id" "$label (want Block)"
            }
        }
    }
}

# ------------------------------------------------------------------ PowerShell

Invoke-Section 'powershell' {
    param($s)
    if ($null -ne (Get-Setting $s 'ScriptBlockLogging')) {
        $winps = Get-RegValue 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' 'EnableScriptBlockLogging'
        $core = 'HKLM:\SOFTWARE\Policies\Microsoft\PowerShellCore\ScriptBlockLogging'
        $pwsh = if ((Get-RegValue $core 'UseWindowsPowerShellPolicySetting') -eq 1) { $winps } else { Get-RegValue $core 'EnableScriptBlockLogging' }
        Test-Setting 'powershell.ScriptBlockLogging.WindowsPowerShell' (Get-Setting $s 'ScriptBlockLogging') ($winps -eq 1)
        Test-Setting 'powershell.ScriptBlockLogging.PowerShell7' (Get-Setting $s 'ScriptBlockLogging') ($pwsh -eq 1)
    }
    if ($null -ne (Get-Setting $s 'PowerShellV2Removed')) {
        # Windows 11 24H2 (from August 2025) and 25H2 no longer include it; on Windows 10 it is a feature to disable.
        $state = Get-OptionalFeatureState 'MicrosoftWindowsPowerShellV2Root'
        Add-Result $(if (($state -ne 'Enabled') -eq [bool](Get-Setting $s 'PowerShellV2Removed')) { 'OK' } else { 'DRIFT' }) 'powershell.PowerShellV2Removed' $state
    }
}

# ------------------------------------------------------------------ event log

Invoke-Section 'eventLog' {
    param($s)
    $min = Get-Setting $s 'SecurityMaxSizeMBAtLeast'
    if ($null -ne $min) {
        $log = Get-WinEvent -ListLog Security
        Test-AtLeast 'eventLog.SecurityMaxSize' $min ([math]::Round($log.MaximumSizeInBytes / 1MB)) ' MB'
    }
}

# ------------------------------------------------------------------ updates

Invoke-Section 'updates' {
    param($s)
    $maxDays = Get-Setting $s 'MaxDaysSinceLastInstall'
    if ($null -ne $maxDays) {
        $last = (New-Object -ComObject Microsoft.Update.AutoUpdate).Results.LastInstallationSuccessDate
        if ($last -is [datetime] -and $last.Year -gt 2000) {
            $days = [int]((Get-Date).ToUniversalTime() - $last).TotalDays
            Test-AtMost 'updates.DaysSinceLastInstall' $maxDays $days ' days'
        } else { Add-Result 'MISSING' 'updates.DaysSinceLastInstall' 'no successful installation recorded' }
    }
    if ($null -ne (Get-Setting $s 'RebootPending')) {
        $keys = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired',
                'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
        $pending = [bool]($keys | Where-Object { Test-Path -LiteralPath $_ })
        Test-Setting 'updates.RebootPending' (Get-Setting $s 'RebootPending') $pending
    }
}

# ------------------------------------------------------------------ AutoRun

Invoke-Section 'autorun' {
    param($s)
    if ($null -ne (Get-Setting $s 'DisabledAllDrives')) {
        $v = Get-RegValue 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer' 'NoDriveTypeAutoRun'
        Test-Setting 'autorun.DisabledAllDrives' (Get-Setting $s 'DisabledAllDrives') ($v -eq 255)
    }
}

# ------------------------------------------------------------------ services

Invoke-Section 'services' {
    param($s)
    foreach ($name in @(Get-Setting $s 'running')) {
        if (-not $name) { continue }
        $svc = Get-Service -Name $name -ErrorAction SilentlyContinue
        if ($null -eq $svc) { Add-Result 'MISSING' "service.${name}.Status" 'not installed' }
        else { Add-Result $(if ($svc.Status -eq 'Running') { 'OK' } else { 'DRIFT' }) "service.${name}.Status" "$($svc.Status) (want Running)" }
    }
    foreach ($name in @(Get-Setting $s 'stopped')) {
        if (-not $name) { continue }
        $svc = Get-Service -Name $name -ErrorAction SilentlyContinue
        if ($null -eq $svc) { Add-Result 'OK' "service.${name}.Status" 'not installed' }
        else { Add-Result $(if ($svc.Status -eq 'Stopped') { 'OK' } else { 'DRIFT' }) "service.${name}.Status" "$($svc.Status) (want Stopped)" }
    }
    foreach ($name in @(Get-Setting $s 'disabled')) {
        if (-not $name) { continue }
        $svc = Get-Service -Name $name -ErrorAction SilentlyContinue
        if ($null -eq $svc) { Add-Result 'OK' "service.${name}.StartType" 'not installed' }
        else { Add-Result $(if ([string]$svc.StartType -eq 'Disabled') { 'OK' } else { 'DRIFT' }) "service.${name}.StartType" "$($svc.StartType) (want Disabled)" }
    }
}

# ------------------------------------------------------------------ report

$known = 'os', 'firewall', 'smb', 'nameResolution', 'rdp', 'passwordPolicy', 'auditPolicy', 'logonBanner', 'accounts',
    'uac', 'credentialProtection', 'secureBoot', 'bitlocker', 'defender', 'powershell', 'eventLog', 'updates', 'autorun', 'services'
foreach ($p in $base.PSObject.Properties) {
    if ($p.Name -notin $known -and $p.Name -notlike '_*') { Add-Result 'WARN' $p.Name 'unknown baseline section, not checked' }
}

$drift = @($results | Where-Object { $_.Status -in 'DRIFT', 'MISSING' }).Count
if ($Json) {
    [ordered]@{ host = $facts; rows = $results; drift = $drift } | ConvertTo-Json -Depth 4
} else {
    "{0} {1} (build {2}), PowerShell {3}, collected {4}" -f $facts.os, $facts.version, $facts.build, $facts.powershell, $facts.collectedAt
    $results | Format-Table -AutoSize -Wrap | Out-String -Width 200
    "$drift drift/missing item(s) of $($results.Count) checked"
}
if ($Strict -and $drift -gt 0) { exit 1 }
exit 0
