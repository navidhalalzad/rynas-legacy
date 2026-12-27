
# Storage Compatibility Assessment

**Status:** Preliminary Assessment
**Target:** WD My Cloud Gen1
**Architecture:** ARMv7 / armhf

## 1. Purpose

This document evaluates the compatibility of upstream Rynas storage functionality with the existing storage layout of the WD My Cloud Gen1.

The initial objective is safe inspection and monitoring without modifying existing user data.

## 2. Reference Storage Environment

The reference NAS uses an existing Debian installation with:

- Linux software RAID where configured
- ext4 filesystems
- Existing GPT partition layout
- Existing user data
- Existing system and boot partitions

The exact partition and RAID layout must be documented in the hardware inventory.

## 3. Initial Storage Requirements

The initial WD profile must support:

- Physical disk discovery
- SMART monitoring
- Partition inspection
- RAID status monitoring
- ext4 filesystem inspection
- Mount monitoring
- Capacity monitoring
- Storage health reporting

## 4. Compatibility Matrix

| Capability | WD Requirement | Initial Policy |
|---|---|---|
| Disk discovery | Required | KEEP |
| SMART | Required | KEEP |
| GPT inspection | Required | KEEP |
| mdadm monitoring | Required | KEEP |
| ext4 inspection | Required | KEEP |
| Mount monitoring | Required | KEEP |
| Btrfs management | Not initially required | OPTIONAL |
| LUKS management | Not yet established | INVESTIGATE |
| Volume creation | Not required initially | DISABLE |
| Partition formatting | Not required initially | DISABLE |
| RAID creation | Not required initially | DISABLE |
| Filesystem conversion | Not required | DISABLE |

## 5. Data Safety Policy

The initial storage integration must operate in read-only inspection mode.

The application must not:

- Format existing partitions.
- Recreate existing RAID arrays.
- Modify partition tables.
- Convert existing filesystems.
- Automatically mount unknown filesystems read-write.
- Modify existing user data.

Any future write operation requires a separate design, authorization policy, recovery procedure, and hardware validation.

## 6. Upstream Integration Strategy

Existing upstream storage components should be reused where compatible.

WD-specific behavior should be implemented through a dedicated hardware or storage integration layer.

The project must avoid replacing the existing Debian storage stack unnecessarily.

## 7. Required Validation

Before enabling storage management operations:

- Identify all physical disks.
- Record all partition UUIDs.
- Record RAID metadata.
- Verify filesystem types.
- Verify existing mount points.
- Validate read-only inspection.
- Confirm that inspection does not modify storage state.

## 8. Current Status

Read-only storage compatibility: Pending validation

Write operations: Disabled

WD storage adapter: Proposed

Full storage compatibility: Not verified
