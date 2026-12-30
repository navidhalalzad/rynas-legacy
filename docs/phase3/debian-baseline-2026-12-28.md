# Debian 13 baseline report — WD My Cloud Gen1

**Project:** Rynas Legacy  
**Phase:** 3 — Debian baseline and resource analysis  
**Reference device:** WD My Cloud Gen1, LS1024A, ARMv7 / armhf  
**Capture date:** 2026-12-28  
**Status:** Initial baseline captured; complete idle benchmark and I/O sampling remain pending.

## 1. Test conditions

The NAS was connected to its normal network before time validation. The default gateway became reachable and Chrony synchronized successfully. No package removal, service disablement, storage modification, RAID operation, or Rynas installation was performed during this baseline work.

## 2. Platform

| Item | Observed value |
|---|---|
| OS | Debian GNU/Linux 13.8 (trixie) |
| Kernel | 6.18.66-wdmycloud |
| Architecture | armv7l / armhf |
| SoC | Freescale LS1024A |
| CPU | 2 × ARM Cortex-A9 |
| Linux-visible RAM | 227 MiB |
| Root | ext4 on /dev/md0, RAID1 |
| Data mount | ext4 /dev/sda4 at /srv/data |
| Network | eth0, private IPv4 address (redacted) |
| Gateway | Private IPv4 address (redacted) |

## 3. Resource snapshot

The following values were captured from the running system during the initial idle-state inspection. They are a snapshot, not yet a repeatable benchmark series.

| Metric | Observed value |
|---|---:|
| Processes | 99 |
| Load average | 0.00 / 0.01 / 0.00 |
| RAM total | 227 MiB |
| RAM used | 51 MiB |
| RAM free | 13 MiB |
| Buffers/cache | 179 MiB |
| RAM available | 176 MiB |
| Swap total | 488 MiB |
| Swap used | 0 MiB at capture |
| Root filesystem | 395 MiB used of 1.9 GiB |
| Failed systemd units | 0 reported |
| Running services | 16 |

Linux memory accounting must use MemAvailable, not the small MemFree value alone. Cached memory is reclaimable and should not be treated as permanently consumed.

## 4. Running service inventory

The following services were reported active:

- chrony
- cron
- mdmonitor
- smartmontools
- smbd
- ssh
- systemd-journald
- systemd-udevd
- wsdd2
- getty instances and serial-getty

Samba and SSH are required reference-platform functions and must not be disabled as generic optimization candidates. SMART and mdadm monitoring are also retained as storage safety functions. Any service optimization requires dependency analysis and a rollback plan.

## 5. Clock and network validation

Initial direct-PC connection had no reachable gateway, so Chrony had no usable time sources. After connecting the NAS to its normal network:

- The configured default gateway responded to ping with 0% packet loss.
- Chrony selected hodor.bsdbg.net as its current source.
- Chrony reported Stratum 2 and Leap status: Normal.
- Four NTP sources were visible.
- System time reported: 2026-12-28T06:11:07+00:00.

Time synchronization is therefore confirmed at the end of this check. timedatectl could not connect to the system scope bus in this environment; Chrony tracking and source status were used as the synchronization evidence.

## 6. Storage and safety state

- Root RAID1 /dev/md0 was observed active and clean with both members present.
- /dev/sda4 is mounted at /srv/data.
- No storage write or repair operation was performed during baseline collection.
- The separate offline system/boot backup is integrity-verified; see the backup execution report.

## 7. Remaining measurements

The following are still required before Phase 3 can be accepted:

- [ ] Repeat CPU utilization sampling over a defined idle interval.
- [ ] Capture process and thread counts with reproducible commands.
- [ ] Capture disk I/O counters and activity over an interval.
- [ ] Record enabled services and timers, not only running services.
- [ ] Record boot duration if reliable boot-time data is available.
- [ ] Repeat memory and swap measurements after the system has settled.
- [ ] Map critical services to package dependencies before proposing changes.

## 8. Phase 3 safety rules

- Do not remove packages or disable services during baseline collection.
- Do not change RAID, partitions, filesystems, mounts, or boot flash.
- Preserve SSH access and the existing NAS file-sharing functions.
- Treat optimization candidates as hypotheses until measured.
- Make one change at a time only after the recovery gate is explicitly accepted.

**Assessment:** Initial baseline evidence is captured and the clock is synchronized. Phase 3 remains in progress; Phase 4 optimization remains blocked.
