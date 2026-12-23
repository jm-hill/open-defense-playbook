# Mobile Device Acquisition

Modern phones are encrypted by default, and whether their data can be read depends on the state the phone is in when it is seized. This page explains that state and the acquisition options that follow from it. It draws on SWGDE 18-F-003 v2.0, *Best Practices for Mobile Device Evidence Collection, Preservation, Handling, and Acquisition* (August 21, 2025). NIST SP 800-101 Rev. 1 (2014) gives the older tool classification; its methods predate file-based encryption.

## Why the Phone's State Decides the Case

Both major platforms encrypt user data with keys that become available only after the user enters the passcode.

- **iOS.** Apple's Data Protection assigns each file a class. Most third-party app data defaults to *Protected Until First User Authentication*: its key stays in memory after the first unlock following a restart, even when the screen locks again. *Complete Protection* discards its key each time the device locks.
- **Android.** Every device launching with Android 10 or later must use file-based encryption. *Device encrypted* storage is available at boot, before unlock. *Credential encrypted* storage, the default for app data, is available only after the user unlocks the device.

That gives two states examiners care about:

- **After first unlock (AFU):** the phone has been unlocked at least once since it last restarted. Much of the data's keys are in memory, and extraction can reach far more data.
- **Before first unlock (BFU):** the phone has restarted and not been unlocked since. SWGDE notes a BFU extraction contains "a limited dataset" compared with other methods.

A restart moves a phone from AFU to BFU, and SWGDE warns that once a device has rebooted, "some data" may become unrecoverable. Some operating systems now restart on their own: iOS 18 reboots an iPhone that has not been unlocked for 72 hours, confirmed by researchers and forensic vendors. Time since seizure is therefore a factor in every phone case.

## Handling Rules (SWGDE 18-F-003)

- **Confirm legal authority first:** a warrant, court order, consent, or for organizations, an engagement letter or corporate policy ([M.2](../appendices/m-evidence-handling.md#m2-authority-before-collection)).
- **Leave a phone that is off, off.** Do not power on a damaged or submerged device.
- **Keep a phone that is on, on,** connected to steady external power, and avoid anything that triggers a restart.
- **Isolate it from networks.** Remote wipe is a real risk, and even momentary network exposure can destroy data. Airplane mode alone may not disable Bluetooth or Wi-Fi on current systems; confirm. Faraday shielding drains the battery and must be tested, and the power cable must not break the shield.
- **Do not guess passcodes casually.** Wrong attempts can erase the device or alert its owner. Record every attempt, and cover cameras and microphones first.
- **Check for management software** (MDM, parental controls) before changing anything.
- **Document** make, model, serial, IMEI or other identifiers, damage, power state, the time shown on the device, and every interaction. Photograph screen smudges before handling.

## Acquisition Options

SWGDE describes these, roughly from most to least data:

| Type | What it collects | Notes |
|---|---|---|
| Full file system | All available active files and folders | Preferred once the passcode is known, where a method exists for the model |
| File system (AFU) | Active files and some deleted remnants | First choice for an unlocked or AFU device with a supported method |
| Logical | Data the operating system returns on request | Used when full file system is not available |
| BFU | The limited data readable before unlock | Choosing it can reduce later options |
| Physical (bootloader, JTAG, chip-off) | Raw storage | SWGDE notes current methods cannot decrypt file-based-encrypted data; chip-off destroys the device |
| Manual | Screen-by-screen review | Last resort; record it on video |

Mobile storage changes constantly, so repeated extractions will not produce matching hashes; hash each extraction as acquired ([M.5](../appendices/m-evidence-handling.md#m5-hashing)). Corroborate findings with a second tool or manual review.

Much of a phone's data also lives in synced cloud accounts, which need their own legal process ([Legal Process](legal-process.md#cloud-data)).
