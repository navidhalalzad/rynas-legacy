# Project status

**Updated:** 2026-12-28  
**Branch:** legacy/armv7-foundation  
**Reference device:** WD My Cloud Gen1 — LS1024A, ARMv7/armhf, 256 MB RAM class  
**OS:** Debian 13.8, custom kernel 6.18.66-wdmycloud

## Current position

| Phase | Status | Evidence / remaining gate |
|---|---|---|
| 0 — Project foundation | Documentation established | Maintain architecture, scope and development decisions |
| 1 — Reference inventory | Substantially complete | Inventory documented; full SMART detail and Barebox flash details remain |
| 2 — Backup and recovery | Integrity verified; recovery rehearsal pending | Partition 4 and Barebox flash excluded; second copy and restore rehearsal pending |
| 3 — Debian baseline | In progress | Initial snapshot and NTP validation captured; repeatable CPU/I/O/service measurements remain |
| 4 — Debian optimization | Blocked | No package removal or service changes until baseline and recovery gate are accepted |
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
- Data partition is ext4 at /srv/data.
- SMART overall-health result passed; full SMART detail remains to be captured.
- SSH and Samba are active; no failed systemd units were reported.
- Clock synchronization was confirmed on 2026-12-28 after reconnecting the NAS to its normal network; Chrony reported Stratum 2 and Leap status Normal.

## Backup gate

The offline backup package was created on a separate SMB destination. Compressed images passed zstd -t; all entries in the final SHA256 manifest passed sha256sum -c. The source was confirmed read-only during finalization.

Important exclusions: data partition 4 was intentionally omitted; Barebox flash was not backed up. The owner reports that the NAS shares and user accounts were cleared for the new project setup; this does not change the fact that partition 4 is not present in the system backup. A verified backup package is not the same as a proven restore. Phase 2 remains conditional on a second independent copy and a safe restore rehearsal, plus an explicit decision on whether partition 4 needs a separate image.

## Immediate next work

1. Finish Phase 3 repeatable CPU, process/thread, disk I/O, enabled-service and timer measurements.
2. Finish the remaining Phase 1 full SMART and flash/bootloader inventory items.
3. Keep Phase 4 blocked until the recovery gate is explicitly resolved.
4. Then audit Cargo features and dependencies for the planned low-memory, above-512-MiB and above-1-GiB hardware classes before choosing an ARMHF build strategy.

## Safety constraints

- No partitioning, formatting, RAID changes, filesystem repair, bootloader/flash writes or package removal during baseline collection.
- Preserve the original disk and the verified backup.
- Every later optimization must be one change at a time, with before/after measurements and rollback instructions.
