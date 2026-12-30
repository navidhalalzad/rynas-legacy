# WD My Cloud Gen1 — System Recovery Backup Report

**Report date:** 2026-12-28  
**Backup purpose:** Debian operating-system and boot/recovery preservation  
**Reference platform:** WD My Cloud Gen1, ARMv7 / armhf  
**Source disk:** WDC WD20EFRX, 2 TB  
**Backup destination:** `a separate private SMB destination (details withheld)`  
**Status:** Checksums verified; restore validation pending

## 1. Scope clarification

This backup set was created to preserve the Debian installation and the material needed to investigate or recover the system boot path. It was **not** intended to be a complete backup of the NAS user data.

The NAS data partition `sda4` was deliberately excluded. This report must therefore not be described as a full-disk image, a complete NAS backup, or a user-data backup.

The source HDD was accessed read-only during the imaging operation. Device names shown by a rescue environment may differ from the names shown by the running NAS; identify the source by model, serial, capacity and partition layout before repeating any operation.

## 2. Backup result

| Measure | Recorded result |
|---|---:|
| Files in backup set | 29 |
| Compressed archives | 9 |
| Total reported size | Approximately 378 MB |
| SHA256 checks | 29 / 29 passed |
| Source access | Read-only |
| Destination | `a separate private SMB destination (details withheld)` |

The file-level manifest and SHA256 list are the authoritative record of exact names, sizes and digests. They should be kept beside this report in the backup directory and, where practical, copied into the project repository after review.

## 3. Recorded coverage

The following coverage was reported for this backup set:

- GPT partition-table metadata.
- RAID1 system partitions/members, including `sda1` and `sda2` as identified in the NAS inventory.
- Swap partition `sda3`.
- Boot/configuration-related partitions `sda5` through `sda8`.
- The first 15 MiB of the source disk.
- Debian system, configuration, installed-package, kernel and related inventory reports.

Exact archive-to-partition mapping must be taken from the backup manifest; this summary is not a substitute for that manifest.

## 4. Explicit exclusions and gaps

| Item | State | Consequence |
|---|---|---|
| User-data partition `sda4` | Intentionally excluded | No user-data recovery claim can be made from this backup set. Preserve the original partition. |
| Barebox/SPI flash contents | Not captured | Bootloader flash recovery is not yet independently backed up. |
| Bootloader environment | Not verified as backed up | Recovery may require additional inspection and a safe read procedure. |
| Full-disk image | Not present in the reported set | Do not claim sector-for-sector whole-disk recovery. |
| Restore to replacement disk/test VM | Not performed | Backup integrity is verified; recovery procedure is not yet proven. |
| Successful boot from restored media | Not tested | Boot recovery remains an open validation item. |

## 5. Integrity verification

The reported SHA256 verification result was **29 of 29 files passed**.

A future verification run should:

1. Read the exact checksum manifest from the backup destination.
2. Recalculate every digest without modifying the backup files.
3. Compare every result with the recorded digest.
4. Record the date, host, command, number of files checked and failures.
5. Keep the output log beside the manifest.

Do not mark restore validation complete solely because SHA256 verification passes. Checksums prove that the files match their recorded digests; they do not prove that the images are complete or bootable.

## 6. Recovery validation plan

The recovery validation must be non-destructive to the original user-data disk.

1. Confirm the backup destination is independently accessible.
2. Re-verify the SHA256 manifest.
3. Inspect GPT metadata and confirm partition boundaries against the inventory report.
4. Inspect the RAID metadata and filesystem images/archives using a separate recovery environment.
5. Determine whether the Barebox/SPI and boot environment can be safely read and backed up.
6. Prepare a replacement disk or isolated test environment with sufficient capacity.
7. Restore only to that test target after independently identifying it; never use the original source disk as a test target.
8. Attempt boot and record serial-console/network/SSH results.
9. Record every command, tool version, image mapping, error and result.

A test restore must not write to `sda4` on the original HDD. If a replacement disk or safe test environment is unavailable, the restore test remains pending.

## 7. User-data preservation

The user-data partition `sda4` is outside the scope of this system-recovery backup. Its preservation is a separate requirement.

Until a separate user-data protection plan is explicitly approved:

- Do not format, repartition, repair, resize or write to `sda4`.
- Do not use `fsck` in repair mode.
- Do not mount it read-write.
- Do not include it in a system restore operation.
- Record its filesystem, UUID, size and mount state using read-only inspection only.

## 8. Acceptance status

| Acceptance item | Status |
|---|---|
| Source disk identified | Reported as WDC WD20EFRX 2 TB; serial should be copied from the authoritative inventory |
| Read-only source access | Reported complete |
| Backup destination separate from source | Reported complete |
| GPT and required system/boot partitions captured | Reported complete; verify exact mapping from manifest |
| 29-file SHA256 verification | Verified: 29/29 passed |
| Debian/configuration/package/kernel reports | Reported included |
| User-data partition `sda4` preserved outside this backup | Explicitly excluded; preserve in place |
| Barebox/SPI backup | Pending |
| Bootloader environment backup | Pending |
| Independent restore test | Pending |
| Successful boot from restored target | Pending |

**Overall result:** System-recovery backup integrity is verified. Full recovery readiness is not yet verified.

## 9. Evidence to attach

The following evidence should be retained with this report:

- Original file listing with sizes.
- Exact archive names and archive contents listing.
- `SHA256-ALL.txt` (or the actual checksum manifest filename).
- SHA256 verification output showing all 29 checks passed.
- Source disk identification and partition inventory.
- Imaging command log and tool versions.
- Destination filesystem/share details and timestamp.

Do not fabricate missing serial numbers, file names, partition boundaries or command logs. If evidence is unavailable, mark it as not recorded and collect it during the next safe inspection.
