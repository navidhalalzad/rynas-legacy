
# Backup and Recovery Plan

**Status:** In Progress — system-recovery backup checksums verified; independent restore validation pending
**Reference Platform:** WD My Cloud Gen1
**Operating System:** Debian 13
**Architecture:** ARMv7 / armhf

## 1. Purpose

This document defines the backup, verification, and recovery strategy for Rynas Legacy development.

A verified recovery path must exist before any system optimization, package removal, or application deployment.

## 2. Backup Scope

The project tracks two distinct protection scopes: (1) system/boot recovery material and (2) existing user data. A verified system backup does not imply user-data backup coverage. The reference HDD data partition `sda4` was intentionally excluded from the current system-recovery backup and must remain untouched. Any future user-data backup is a separate work item with its own source, destination, verification and restore test.


The backup process must cover the following areas.

### 2.1 Partition and Disk Metadata

- GPT primary partition table
- GPT backup partition table
- Partition UUIDs and PARTUUIDs
- Filesystem UUIDs
- Partition layout
- Disk identification information

### 2.2 Boot and Recovery

- Barebox-related partitions and configuration
- Boot configuration
- Kernel images
- Device Tree files
- Initramfs files, where applicable
- Boot environment information, where accessible

### 2.3 Operating System

- Root filesystem
- Installed package inventory
- Package versions
- APT configuration
- systemd units
- Network configuration
- SSH configuration
- User and group information
- Application configuration
- Relevant system logs

### 2.4 Storage Configuration

- mdadm configuration
- RAID metadata
- Filesystem information
- Mount configuration
- fstab
- Storage-related system configuration

### 2.5 User Data

Existing user data must be preserved.

System backups and user data backups must be documented separately.

Existing verified backups may be reused after their integrity and coverage have been confirmed.

## 3. Backup Destination

The backup destination must:

- Be physically separate from the NAS system disk.
- Have sufficient free capacity.
- Support reliable file storage.
- Preserve backup metadata.
- Be accessible during recovery.

The destination filesystem and available capacity must be recorded before backup execution.

## 4. Backup Strategy

The backup process must include:

1. Disk and partition inventory.
2. GPT metadata backup.
3. RAID metadata backup where applicable.
4. Boot and recovery partition backup.
5. Root filesystem backup.
6. System configuration backup.
7. Package inventory export.
8. User data backup or verification.
9. SHA256 checksum generation.
10. Backup integrity verification.

Block-level images must only be created after identifying the exact source device and partition boundaries.

## 5. Backup Verification

Every backup must include:

- Backup timestamp
- Source device identification
- Source partition identification
- Backup method
- File size
- SHA256 checksum
- Verification result

A backup is not considered verified merely because the copy operation completed successfully.

## 6. Recovery Requirements

Recovery documentation must describe:

- Required recovery environment
- Disk identification
- Partition restoration
- Bootloader recovery
- Filesystem restoration
- RAID assembly where applicable
- Configuration restoration
- Boot verification
- Network and SSH verification

Destructive restoration must require explicit confirmation.

## 7. Recovery Validation

The project must distinguish between:

- Backup integrity verification
- Individual file restoration testing
- Full system recovery testing

A full recovery test should be performed on a separate disk or suitable test environment whenever practical.

## 8. Safety Policy

1. Never overwrite the source disk during backup.
2. Never assume a disk device name without verification.
3. Never restore partition metadata without confirming the target disk.
4. Preserve existing user data.
5. Maintain independent recovery access.
6. Verify checksums before accepting a backup.
7. Do not begin system optimization without an approved backup.

## 9. Backup Acceptance Criteria

The backup phase is complete only when:

- All required system partitions are identified.
- Disk metadata has been saved.
- Required system files have been backed up.
- Backup checksums have been generated.
- Checksum verification has passed.
- User data coverage has been confirmed.
- Recovery instructions have been documented.
- Recovery feasibility has been evaluated.

## 10. Current Status

- Disk inventory: Initial inventory exists; consolidated evidence review remains in progress.
- Backup destination: Separate network destination reported as `//192.168.90.1/RynasBackup`.
- System backup: Completed; 29 files, including 9 compressed archives, approximately 378 MB reported.
- User data verification: Not included in this system backup; `sda4` intentionally excluded and must be preserved.
- Checksum verification: 29 of 29 SHA256 checks reported successful.
- Barebox/SPI and bootloader environment backup: Pending.
- Independent restore validation: Pending.
- Successful boot from a restored replacement/test target: Pending.

The detailed result and limitations are recorded in [`reference-nas-backup-report.md`](reference-nas-backup-report.md).

---

**Status:** In Progress
**Modification Authorization:** Not Granted
