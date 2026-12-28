# Project status

**Updated:** 2026-12-28  
**Branch:** `legacy/armv7-foundation`  
**Reference device:** WD My Cloud Gen1 — LS1024A, ARMv7/armhf, 256 MB RAM class  
**OS:** Debian 13.8, custom kernel 6.18.66-wdmycloud

## Current position

| Phase | Status | Evidence / remaining gate |
|---|---|---|
| 0 — Project foundation | Existing project documentation | Continue maintaining decisions and architecture docs |
| 1 — Reference inventory | Substantially complete | [Inventory](../phase1/reference-system-inventory.md); confirm clock, full SMART and flash details |
| 2 — Backup and recovery | Backup verified; recovery rehearsal pending | [Execution report](../backup/execution-report-2026-12.md); partition 4 and Barebox flash excluded |
| 3 — Debian baseline | Not started | Next active phase; read-only measurements only |
| 4 — Debian optimization | Blocked | Do not remove packages/services before baseline and recovery gate |
| 5 — Upstream source audit | Pending | Review workspace, Cargo features and ARMHF dependency tiers |
| 6 — ARMv7 build/integration | Pending | Depends on source audit and build strategy |
| 7 — Resource optimization | Pending | Depends on working ARMv7 build |
| 8 — NAS feature integration | Pending | Read-only capabilities before write operations |
| 9 — Stability/release | Pending | Includes recovery and 72-hour stability test |
| 10 — Other hardware | Future | After ARMv7 stabilization |

## Confirmed reference platform

- WD My Cloud Gen1, Freescale LS1024A, dual Cortex-A9 ARMv7.
- Debian GNU/Linux 13.8 (trixie), armhf, kernel 6.18.66-wdmycloud.
- 227 MiB memory visible to Linux.
- 2 TB WDC WD20EFRX-68EUZN0; root RAID1 is clean with both members active.
- Data partition is ext4 at `/srv/data`.
- SMART overall-health result passed.
- SSH and Samba are active; no failed systemd units were reported.

## Backup gate

The offline backup package was created on a separate SMB destination. Compressed images passed `zstd -t`; all entries in the final SHA256 manifest passed `sha256sum -c`. The source was confirmed read-only during finalization.

Important exclusions: data partition 4 was intentionally omitted; Barebox flash was not backed up. A verified backup package is not the same as a proven restore. Do not treat Phase 2 as fully accepted until a second copy and a safe restore rehearsal are addressed.

## Immediate next work — Phase 3

1. Capture idle CPU, memory, process/thread counts, uptime and disk I/O without changing system state.
2. Record enabled services and package-to-service dependencies.
3. Identify the three planned dependency profiles from Cargo.toml: low-memory NAS, systems above 512 MB, and advanced systems above 1 GB. Validate exact thresholds and crate feature sets against the current source.
4. Produce a baseline report and optimization candidates; do not uninstall or disable anything yet.

## Safety constraints

- No partitioning, formatting, RAID changes, filesystem repair, bootloader/flash writes or package removal during baseline collection.
- Preserve the original disk and the verified backup.
- Every later optimization must be one change at a time, with before/after measurements and rollback instructions.
