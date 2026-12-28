# Rynas Legacy — Current Project Status

**Status date:** 2026-12-28  
**Status owner:** Project maintainer  
**Repository:** `navidhalalzad/rynas-legacy`  
**Working baseline:** `legacy/armv7-foundation`  
**Reference device:** WD My Cloud Gen1 (`model=sq`)  
**Current documentation branch:** `docs/armv7-status-and-recovery-2026-12-28`

## 1. Executive status

Rynas Legacy is adapting the upstream Rynas NAS management system for older, resource-constrained NAS hardware. The first target is the WD My Cloud Gen1, using ARMv7/armhf and Debian 13. ARMv5 is a later target and is not part of the current validation gate.

The uploaded inventory capture reports Debian GNU/Linux 13.8, kernel 6.18.66, ARMv7/armhf, two CPU cores and active core NAS services. Its device-reported collection timestamp is 2026-04-14, which conflicts with December 2026 kernel build and timer metadata; confirm the capture's chronology and current live state before relying on time-sensitive conclusions.

The project has completed substantial foundation and preparation work. The next controlled work is to finish the reference-system inventory, formalize the verified system-recovery backup, and continue the upstream source/dependency audit before attempting an ARMv7 build.

## 2. Reference hardware and operating environment

| Item | Recorded value | Evidence status |
|---|---|---|
| Device | WD My Cloud Gen1, single-bay (2013) | Confirmed |
| Board / SoC family | Mindspeed Comcerto 2000 / Freescale LS1024A | Confirmed |
| CPU | 2 × ARM Cortex-A9, approximately 650 MHz | Confirmed |
| Architecture / ABI | ARMv7 / armhf | Confirmed |
| RAM visible to Linux | Approximately 227 MiB | Confirmed from prior inventory |
| Bootloader | Barebox | Confirmed |
| OS | Debian GNU/Linux 13.8 | Last reported booted state |
| Kernel | Linux 6.18.66 | Recorded reference environment |
| Internal HDD | WDC WD20EFRX, 2 TB | Confirmed |
| Data partition | `sda4` on the NAS | Preserve; not included in system-recovery backup |

Device node names such as `/dev/sda` and `/dev/sdb` are session-dependent. Always identify disks by model, serial, size, partition layout and stable identifiers before any operation.

## 3. Phase and workstream status

| Workstream | Status | Notes |
|---|---|---|
| Phase 0 — Project foundation | Complete | Vision, scope, roadmap, architecture and decision records exist. |
| Phase 1 — Reference-system inventory | In progress — substantial evidence captured | Uploaded outputs now document CPU/OS, memory, packages, services, network, one physical disk, GPT partitions, md0 and mount state. Clock inconsistency, confirmation of intended automatic data-volume mount policy, SPI/Barebox, device tree and other evidence gaps remain. |
| Phase 2 — System backup and recovery | System backup verified; restore validation pending | 29 files, 9 compressed archives, approximately 378 MB; 29/29 SHA256 checks passed. Maintainer confirms the NAS has been intentionally cleared: shared files removed and no NAS users/passwords remain. Partition 4 was intentionally excluded; no user-file recovery is currently required. |
| Phase 3 — Debian baseline measurements | Pending | Collect reproducible idle and workload measurements on the reference NAS. |
| Phase 4 — Debian minimalization | Not authorized | Do not remove packages, disable services or optimize until the recovery gate is explicitly approved. |
| Phase 5 — Upstream source audit | In progress | Initial architectural audit exists; exact upstream revision, workspace dependency graph and build/runtime evidence remain to be recorded. |
| Phase 6 — ARMv7 build and integration | Not started | No ARMv7 compatibility claim until an actual build and runtime test pass. |
| Phase 7 — Resource optimization | Not started | Depends on baseline measurements and validated build. |
| Phase 8 — NAS feature integration | Not started | Hardware adapter and feature profile follow compatibility results. |
| Phase 9 — Stability, recovery and release | Not started | Includes recovery drills and sustained stability testing. |
| Phase 10 — Future hardware enablement | Future | ARMv5/other platforms only after ARMv7 is stable. |

## 4. Verified system-recovery backup

The most recent backup operation preserved operating-system and boot/recovery material for Debian/boot recovery, not user files. The maintainer confirms the NAS has been intentionally cleared: shared files and their contents were deleted, and no NAS users or passwords are configured. The device is considered empty for current project purposes; user-data recovery is not a project requirement.

- Destination: `//192.168.90.1/RynasBackup`
- Source disk family: WDC WD20EFRX, 2 TB
- Source was accessed read-only for imaging.
- 29 files were produced, including 9 compressed archives.
- Total reported backup size: approximately 378 MB.
- SHA256 verification: 29 of 29 files passed.
- Recorded coverage: GPT metadata, RAID1 system members/partitions, swap, boot-related partitions `sda5`–`sda8`, the first 15 MiB of the disk, and Debian/package/configuration/kernel reports.
- Excluded intentionally: user-data partition `sda4`.
- Not captured: Barebox/SPI flash contents and a verified bootloader environment backup.
- Not yet performed: restore test to a separate disk/environment or destructive recovery drill.

The detailed backup record is `docs/recovery/wdmycloud-gen1-system-backup.md`. The exact archive/file list and checksum manifest remain on the protected SMB backup destination and should be attached in redacted form to the repository. Do not infer restore capability from checksums alone.

## 5. Non-negotiable safety constraints

1. Preserve the existing user data on `sda4`; do not format, repartition, repair, resize, mount read-write or overwrite it as part of this project.
2. Do not assume Linux device names are stable between boots or recovery environments.
3. Do not perform destructive writes to the original HDD during backup validation.
4. Keep a separate verified system-recovery backup and keep user-data protection status distinct.
5. Do not remove packages, disable services, alter boot partitions, change RAID metadata or deploy Rynas until the applicable recovery gate is approved.
6. Maintain emergency access (SSH and a documented recovery path) before changing network or boot configuration.
7. Mark every result as **planned**, **observed**, **verified**, or **not tested**. Never promote an assumption to a verified result.
8. Keep upstream Rynas identifiable; make compatibility changes traceable and reversible.

## 6. Latest inventory findings (2026-12-28)

- CPU/OS: LS1024A, ARMv7 Cortex-A9-class CPU, 2 cores, armhf, Debian 13.8, kernel 6.18.66.
- Memory: 227 MiB RAM; approximately 489 MiB swap; 8 KiB swap used in the snapshot.
- Storage: one WDC WD20EFRX 2 TB physical disk was detected.
- Root: ext4 on `/dev/md0`, RAID1 assembled from `sda1` and `sda2` on the same physical disk; kernel warns that disk-failure protection is compromised.
- User data: `/dev/sda4` mounted at `/srv/data` as ext4 `rw,noatime` in the supplied capture. The supplied fstab uses `defaults,noatime`, so automatic read-write mounting at boot is expected; maintainer recalls this may have been intentional when reinstalling the disk. Confirm policy and backup coverage; this is not evidence of a manual remount.
- Flash: `/proc/mtd` exposes one 512 KiB `spi0.0` MTD device; contents and Barebox environment have not been backed up or validated.
- Network: `eth0` reports `192.168.50.20/24`, gateway/DNS `192.168.50.1`; SSH and SMB listeners are active.
- Time: device date output reports April 14, 2026 while kernel build and timer metadata include December 2026; investigate before trusting log chronology.

Detailed evidence and limitations: `docs/phase1/reference-system-inventory-report.md`.

## 7. Immediate work queue

### P0 — Documentation and evidence

- [x] Record the current project status and phase position.
- [x] Separate system-recovery backup from user-data backup in the documentation.
- [x] Document backup method, scope, exclusions, integrity checks and restore limitations in `docs/recovery/wdmycloud-gen1-system-backup.md`.
- [ ] Attach the exact 29-file manifest and SHA256 manifest (redacted; no serials or sensitive details) to the repository.
- [x] Record source disk model, serial, WWN, GPT GUID, partition UUIDs and stable identifiers from uploaded inventory evidence.
- [ ] Link the existing Debian, package, kernel, network, service and storage reports from the reference inventory.
- [x] Record Barebox/SPI backup feasibility as an explicit open item; `mtd0` is 512 KiB and remains un-read.

### P1 — Reference NAS validation

- [ ] Confirm the NAS still boots Debian 13.8.
- [x] Capture `uname -a`, `cat /etc/os-release`, `dpkg --print-architecture`, memory and CPU reports in the supplied evidence.
- [ ] Confirm capture chronology and collect a fresh current-state snapshot.
- [x] Capture disk, partition, UUID, RAID and mount evidence.
- [ ] Confirm that automatic read-write mounting of `/dev/sda4` at `/srv/data` via the existing fstab `defaults,noatime` entry is intentional.
- [x] Capture installed package inventory and enabled/running systemd units.
- [x] Capture interface addresses, routes, DNS and SSH/SMB listeners.
- [x] Record maintainer confirmation that shared files were deleted and no NAS users/passwords remain; user-data recovery is not currently required.
- [ ] Confirm backup manifest and restore procedure against a separate replacement disk.

### P2 — Upstream audit and build feasibility

- [ ] Pin the exact upstream Rynas commit/tag being audited.
- [ ] Inspect workspace members, application binaries and their actual dependency graph.
- [ ] Identify native libraries, build scripts, target-specific code and external executable requirements.
- [ ] Verify Rust toolchain availability for ARMv7/armhf and the required CPU features/ABI.
- [ ] Establish a reproducible cross-build environment on a separate build host.
- [ ] Build unmodified upstream first; retain logs and artifacts.
- [ ] Only after a successful build, test runtime dependencies and memory/CPU consumption on the NAS.

## 8. Gates and next milestone

**Current milestone:** Complete backup evidence traceability and design a safe restore test on a separate replacement disk; close remaining Phase 1 evidence gaps; then complete the first reproducible upstream build-feasibility assessment.

**Phase 4 gate:** Not approved. No Debian minimalization or optimization is authorized by this status document.

**Phase 6 gate:** Do not start adaptation patches until the exact upstream revision and unmodified build result are recorded. An ARMv7 build failure must be captured with logs and classified before changing source code.

**Next review:** After attaching the redacted backup manifest/checksum evidence, drafting the replacement-disk restore plan, confirming the device clock and intended `/srv/data` automatic mount policy, and collecting remaining boot/device-tree evidence.
