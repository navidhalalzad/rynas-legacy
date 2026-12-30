# Reference NAS inventory

**Project:** Rynas Legacy  
**Phase:** 1 — Reference system inventory  
**Reference device:** Western Digital My Cloud Gen 1 (single-bay, 2013)  
**Inventory source:** `rynas-phase1-inventory.txt`, captured from the running NAS  
**Status:** Baseline captured; full SMART detail and flash inventory remain.

## Hardware and operating system

| Item | Observed value |
|---|---|
| Device-tree model | Western Digital My Cloud (Gen 1) |
| SoC | Freescale LS1024A |
| CPU | 2 × ARMv7 Cortex-A9, revision 1 |
| Architecture | armv7l / Debian armhf |
| Memory visible to Linux | 227 MiB (256 MB physical class) |
| OS | Debian GNU/Linux 13.8 (trixie) |
| Kernel | 6.18.66-wdmycloud |
| Network interface | eth0, driver fsl-ls1024a-pfe |
| Management address | Private IPv4 address (redacted) |
| Default gateway | Private IPv4 address (redacted) |

## Storage layout

Internal disk: **WDC WD20EFRX-68EUZN0**, approximately 2 TB. The device serial number is intentionally omitted from this public inventory.

| Partition | Approx. size | Current role |
|---|---:|---|
| sda1 | 1.9 GiB | RAID1 root member |
| sda2 | 1.9 GiB | RAID1 root member |
| sda3 | 489 MiB | Swap |
| sda4 | 1.8 TiB | ext4 data, mounted at /srv/data |
| sda5 | 95 MiB | Boot-related partition; raw image retained |
| sda6 | 96 MiB | Boot-related partition; raw image retained |
| sda7 | 1 MiB | Boot script/config partition |
| sda8 | 2 MiB | Boot script/config partition |

Root filesystem: /dev/md0, ext4, md RAID1 metadata version 0.90. Both members were active and synchronized at capture time (`[UU]`, clean, zero failed devices). Data filesystem: ext4 on /dev/sda4.

The device uses Barebox as its bootloader. Barebox itself resides in device flash; it is not included in the disk-partition backup. Boot scripts extracted from partitions 7 and 8 were inspected and retained in the backup.

## Runtime baseline

- SMART overall health returned **PASSED**.
- Running services included chrony, cron, mdmonitor, smartmontools, Samba, SSH and wsdd2.
- No failed systemd units were reported.
- Active timers included md maintenance, tmpfiles cleanup, package database backup, e2scrub and fstrim.
- Filesystems mounted at capture: root on /dev/md0 and /srv/data on /dev/sda4.
- The system was reachable over SSH and Samba.

## Known inventory gaps

- `fdisk` was not installed, so the inventory command could not produce its partition-table report. The GPT and partition layout were separately captured in the offline backup.
- The supplied report contains only the SMART overall-health result, not the complete SMART attribute/error log.
- Clock synchronization was confirmed on 2026-12-28 after reconnecting to the normal network. Chrony selected hodor.bsdbg.net, reported Stratum 2 and Leap status Normal; system time was 2026-12-28T06:11:07+00:00. timedatectl could not connect to the system scope bus; Chrony was used to verify synchronization.
- The inventory records current state, not a complete historical list of every installed package/configuration change.

## Phase 1 checklist

- [x] Identify reference device and SoC.
- [x] Record CPU architecture and memory.
- [x] Record Debian and kernel versions.
- [x] Record disk identity, partitions, RAID and filesystems.
- [x] Record network configuration.
- [x] Record running services, timers and failed units.
- [x] Confirm SMART overall health.
- [x] Confirm SSH management access.
- [ ] Attach/verify the full bootloader and flash inventory (Barebox flash remains outside disk image).
- [ ] Capture full SMART report and attribute/error log.
- [x] Confirm system clock synchronization over the normal network.
- [ ] Reconcile the GPT layout report with this inventory.

**Assessment:** The reference system is sufficiently characterized to proceed with read-only baseline analysis. Do not remove packages, alter partitions, change RAID, or modify boot flash based solely on this inventory.
