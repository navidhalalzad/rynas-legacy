# WD My Cloud Gen1 — System Recovery Backup Record

**Record date:** 2026-12-28  
**Backup destination:** `//192.168.90.1/RynasBackup` (Windows SMB share mounted in SystemRescue at `/mnt/rynas-backup`)  
**Source disk:** WDC WD20EFRX, 2 TB (approximately 1.8 TiB)  
**Backup method:** SystemRescue; source disk `/dev/sdb` explicitly set block-device read-only  
**Purpose:** Preserve enough system, partition, kernel and boot material to reconstruct the Debian-based NAS foundation on a replacement disk. This is not a user-file backup.

## 1. Maintainer-confirmed device state

The maintainer confirms that the NAS has been intentionally cleared:

- Shared files and share contents have been deleted.
- No NAS users or passwords are configured.
- The NAS is considered empty; there is no user-data migration or recovery requirement for the current project stage.

This is a maintainer-provided operational statement, not an independently audited forensic wipe. The system-recovery backup remains important because it preserves the working Debian 13 / ARMv7 platform and the device-specific boot setup.

## 2. Captured material

The backup set contains 29 files and occupies approximately 378 MB at the time of finalization.

| Area | Captured material | Notes |
|---|---|---|
| Disk metadata | GPT binary backup, GPT layout, GPT verification output, disk byte size | Original disk geometry and identifiers |
| System RAID | Raw compressed images of partitions 1 and 2 | RAID1 metadata version 0.90; both members were on the same physical disk |
| Swap | Raw compressed image of partition 3 | Captured for completeness |
| Boot area | First 15 MiB of the disk | Compressed raw capture |
| Boot partitions | Raw compressed images of partitions 5, 6, 7 and 8 | Includes observed kernel image, installer RAMDisk and Barebox boot scripts |
| Debian environment | Debian system configuration archive, package status, package inventory, kernel module inventory, OS release and systemd/configuration inventories | Captured from the mounted Debian root filesystem |
| Reports | Disk layout, RAID member metadata and SMART report | Hardware and storage reference evidence |
| Extracted boot scripts | Original extracted script payloads and cleaned readable shell-script copies | For analysis/reference |

The data partition 4 was intentionally excluded. The maintainer confirms that the NAS is empty and no user-file recovery is needed. The backup should therefore be described as a **system-recovery/foundation backup**, not a full-disk image.

## 3. Integrity verification

At finalization:

- All 9 `.zst` archives passed `zstd -t`.
- All 29 files listed in `06-Verification/SHA256SUMS` passed `sha256sum -c`.
- The source disk reported read-only (`blockdev --getro /dev/sdb` returned `1`).
- The destination SMB share was mounted and had sufficient free space.
- The incomplete Partclone image attempt for partition 4 and its log were removed; no valid partition-4 image is included.

**Important:** Zstandard integrity and SHA256 checks prove that the stored files match their recorded checksums. They do not prove that the disk can be restored and booted. A restore drill to a separate replacement disk remains pending.

## 4. Important recovery limitations

1. **SPI/Barebox flash was not backed up.** The running Linux system exposed a 512 KiB MTD device (`mtd0`, `spi0.0`), but its contents and Barebox environment were not read or imaged. Do not write to MTD without a board-specific, reviewed recovery procedure.
2. **Partition 4 is absent.** This is intentional for the current empty-NAS project state; it is not recoverable from this package.
3. **This is not a whole-disk clone.** The GPT metadata and selected partitions are captured separately. Recreating a disk requires careful partition geometry and boot/RAID reconstruction.
4. **RAID1 is same-disk.** The original root array used partitions 1 and 2 from one physical HDD; this does not protect against physical disk failure.
5. **No restore test has been completed.** The backup is integrity-verified but not yet boot-verified on a replacement disk.
6. **Disk device names are session-dependent.** Never assume `/dev/sda` or `/dev/sdb` identifies the same disk in a later environment. Confirm model, serial, capacity and stable identifiers before any restore command.

## 5. Recovery objective

The intended recovery objective is to bring a replacement disk to a bootable Debian 13 ARMv7/armhf environment on the WD My Cloud Gen1 hardware, with the required platform kernel, drivers, storage/RAID root setup, network and management access.

The next safe milestone is a **restore design and dry-run plan**, followed by a controlled restore test using a separate replacement disk. The original source disk and the verified backup set must remain untouched.

## 6. Evidence still to attach

The backup share itself contains the authoritative files. For repository traceability, add or attach:

- The exact output of `find /mnt/rynas-backup -type f -printf '%P %s bytes\\n' | sort`.
- The exact `06-Verification/SHA256SUMS` manifest.
- The final `sha256sum -c` output and final `zstd -t` output.
- A copy of `README-RESTORE.txt`.

Do not commit the binary backup archives or sensitive SMART serial details to a public repository. Keep the actual backup on the protected SMB destination and store only appropriately redacted manifests/reports in Git.

## 7. Status

- Backup creation: **Completed**
- Compressed archive integrity: **Verified**
- SHA256 manifest: **Verified (29/29)**
- User-data backup: **Not applicable to the current intentionally empty NAS state; partition 4 excluded**
- SPI/Barebox flash backup: **Not done**
- Replacement-disk restore design: **Pending**
- Independent restore/boot test: **Pending**
