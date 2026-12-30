# Reference NAS backup execution report

**Project:** Rynas Legacy  
**Phase:** 2 — System backup and recovery preparation  
**Reference device:** WD My Cloud Gen 1  
**Status:** Backup copy and integrity verification completed; independent restore test remains outstanding.

## Backup destination and source protection

- Backup destination: a separate private SMB share (server address and share name omitted from this public report).
- Mounted at a dedicated temporary mount point in the SystemRescue environment (local path omitted).
- Source disk in the offline imaging environment: `/dev/sdb`.
- Source write protection was verified with `blockdev --getro /dev/sdb` returning `1`.
- The source disk was imaged offline; the original disk was not used as the backup destination.

## Captured material

The final backup directory contained 29 files and occupied approximately 378 MiB (compressed files plus reports/manifests).

| Backup area | Captured content |
|---|---|
| Disk metadata | Disk size, GPT backup, GPT layout and GPT verification report |
| System partitions | Compressed images of sdb1, sdb2 and sdb3 |
| Boot area | First 15 MiB of disk and compressed images of sdb5, sdb6, sdb7 and sdb8 |
| Boot analysis | Extracted boot scripts for partitions 7 and 8, including cleaned shell-script copies |
| Debian configuration | Compressed configuration archive, package inventory, dpkg status, OS release, kernel modules and systemd unit inventory |
| Reports | Disk layout, RAID members and SMART report |
| Integrity | SHA256SUMS covering the backup files |

The system partition layout uses partitions 1 and 2 as RAID1 root members, partition 3 as swap, partition 4 as data, and partitions 5–8 for boot-related content.

## Explicit exclusions and limitations

- **Partition 4 (the data filesystem) was intentionally excluded** from this system backup.
- The Barebox bootloader resides in device flash and is not included in the disk image.
- This backup is therefore a system/boot/configuration recovery package, not a full clone of every byte of the original disk.
- A separate data backup is not represented by this package. The project owner reported that the NAS share/data area had been cleared for the new project setup; this is an operational statement, not proof that partition 4 was imaged.
- No destructive restore has been performed.

## Verification performed

- Every retained `.zst` file passed `zstd -t`.
- A final `SHA256SUMS` manifest was generated.
- `sha256sum -c 06-Verification/SHA256SUMS` reported **OK for every listed file**.
- Final directory size: approximately 378 MiB.
- Final file count: 29.
- Source device read-only state: confirmed (`1`).
- Backup destination was a separate network filesystem with free space available.

## Recovery guidance

1. Preserve the original disk and the verified backup unchanged.
2. Before any restore, identify the target disk by model, serial and exact capacity; never assume its Linux device name.
3. Recreate/verify the partition layout and RAID metadata deliberately. Do not blindly restore a full-disk GPT to a smaller replacement disk.
4. Restore the required system and boot partitions according to the recovery plan.
5. Barebox flash recovery is a separate procedure and must not be attempted without a verified flash-specific method and backup.
6. Assemble RAID and validate root filesystem and boot configuration before attempting normal boot.
7. Keep user-data recovery separate because partition 4 is excluded from this package.
8. Test restoration on a spare/replacement disk or isolated test environment, never by overwriting the original disk.

## Phase 2 checklist

- [x] Offline source imaging completed.
- [x] Source disk confirmed read-only during finalization.
- [x] GPT metadata and layout reports retained.
- [x] System and boot partition images retained.
- [x] Debian configuration/package inventory retained.
- [x] Compressed images passed zstd integrity tests.
- [x] SHA256 manifest generated and all entries verified.
- [x] Restore limitations and exclusions documented.
- [ ] Maintain a second independent copy of the backup.
- [ ] Perform a non-destructive restore rehearsal on a spare disk or test environment.
- [ ] Decide whether a separate image/backup of partition 4 is required before making any storage changes.

**Acceptance:** Integrity-verified backup package exists. Full Phase 2 acceptance remains conditional on independent-copy and restore-rehearsal decisions. The project may proceed only with non-destructive inspection and baseline work until the recovery rehearsal is complete.
