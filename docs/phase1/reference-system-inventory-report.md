# WD My Cloud Gen1 — Reference System Inventory Report

**Evidence received:** 2026-12-28 (uploaded command-output files)  
**Device hostname:** `wdmycloud`  
**Collection date reported by device:** `2026-04-14T11:02:43+00:00`  
**Collection method:** Read-only inventory commands supplied by the maintainer  
**Status:** Partial inventory evidence captured; review and follow-up required

> This report records the uploaded command output. It does not imply that the commands were re-run during documentation. Values are observations from that capture and may have changed since then.

## 1. Executive summary

The reference WD My Cloud Gen1 is running Debian GNU/Linux 13.8 (trixie), kernel 6.18.66, ARMv7/armhf. The CPU identifies as ARMv7 part `0xc09` (Cortex-A9 class) on Freescale LS1024A, with two online cores. Linux reports 227 MiB of RAM and approximately 489 MiB of swap.

The storage report shows one physical 2 TB WDC WD20EFRX disk. The root filesystem is an ext4 filesystem on `/dev/md0`, assembled as RAID1 from `/dev/sda1` and `/dev/sda2`. Both members are partitions on the same physical disk. The kernel explicitly warns that this arrangement does not provide true single-disk failure protection.

The user-data partition `/dev/sda4` (UUID `a65188c9-572e-433e-b5c0-7e66c5cdd59c`) is mounted at `/srv/data` as ext4 **read-write** in this capture. The supplied `/etc/fstab` contains `/dev/sda4 /srv/data auto defaults,noatime 0 2`; `defaults` includes read-write mounting. Therefore the observed `rw` state is consistent with automatic mounting during boot and does not prove that the maintainer manually remounted it. The maintainer recalls that this may have been the intended setup when the disk was reinstalled. Confirm the current intent/state before future storage operations; no change was made.

## 2. Hardware and OS

| Field | Observed value |
|---|---|
| Hostname | `wdmycloud` |
| Hardware | Freescale LS1024A |
| CPU | ARMv7 Processor rev 1, part `0xc09` (Cortex-A9 class) |
| CPU cores | 2 online |
| CPU features | `half thumb fastmult vfp edsp thumbee neon vfpv3 tls vfpd32` |
| Architecture | `armv7l` |
| Debian architecture | `armhf` |
| Word size | 32-bit |
| OS | Debian GNU/Linux 13.8 (trixie) |
| Kernel | `6.18.66 #5 SMP Tue Dec 22 04:28:25 UTC 2026` |
| Boot command line | root `/dev/md0`, ext4, `model=sq`, serial console |
| Bootloader | Barebox (known platform context; not independently queried in these outputs) |

`hostnamectl` could not connect to the system scope bus. The fallback hostname and `/etc/os-release` output were available.

## 3. Memory and point-in-time load

| Metric | Observed |
|---|---:|
| RAM total | 232,844 kB (about 227 MiB) |
| RAM free | 10,320 kB |
| RAM available | 180,072 kB |
| Swap total | 500,732 kB (about 489 MiB) |
| Swap used | 8 kB |
| CMA total / free | 65,536 kB / 208 kB |
| Load average | 0.00 / 0.00 / 0.00 |
| Threads | 96 |
| Sampled CPU idle | 100% in the five short vmstat samples |

This is a low-load snapshot only. It is not a controlled benchmark and must not be used as the final Phase 3 baseline. The process list shows Samba as the largest resident process in this capture, at approximately 19 MiB RSS; this is a single process snapshot.

## 4. Physical disk and partition layout

One physical SATA disk was reported:

- Model: `WDC WD20EFRX-68EUZN0`
- Serial: `WD-WCC4MEENNHEJ`
- WWN: `0x50014ee20ac9f72a`
- Capacity: approximately 2 TB decimal / 1.8 TiB
- Rotation: 5400 RPM
- Partition table: GPT
- GPT disk GUID: `b0b3bd8a-01ea-431d-b44e-0221dfb91270`

| Partition | Approx. size | Observed role | UUID / PARTUUID |
|---|---:|---|---|
| `sda1` | 1.9 GiB | md RAID member | PARTUUID `ac00bc4b-a739-4902-a462-18fde36a372f` |
| `sda2` | 1.9 GiB | md RAID member | PARTUUID `24c6e359-d33e-4ba4-8733-141744660a24` |
| `sda3` | 489 MiB | swap | UUID `90956816-75ac-43df-bad8-388eec6978fb` |
| `sda4` | about 1.8 TiB | ext4 user data at `/srv/data` | UUID `a65188c9-572e-433e-b5c0-7e66c5cdd59c`; PARTUUID `13caab8b-39de-4502-9464-2a3df1cfa869` |
| `sda5` | 95 MiB | purpose not established by this capture | PARTUUID `373d1e1b-2189-4a67-bd3d-a8e1b43d4da9` |
| `sda6` | 96 MiB | purpose not established by this capture | PARTUUID `0dc29b58-9233-4dd3-9de7-69217675de4b` |
| `sda7` | 1 MiB | purpose not established by this capture | PARTUUID `b251726d-ea8b-4c87-bcd0-e3aa3af4a977` |
| `sda8` | 2 MiB | purpose not established by this capture | PARTUUID `c790e772-efbd-4069-8bc4-fcbb5cf2e6cc` |

The `fdisk` command was not installed, so its output is unavailable. The partition information above comes from `lsblk`, `blkid`, `/proc/partitions` and udev properties. Do not install tools just to fill this gap until a package-change gate is approved.

## 5. RAID and filesystem state

Observed md status:

```text
md0 : active raid1 sda2[1] sda1[0]
      1999808 blocks [2/2] [UU]
```

- `/dev/md0` is mounted as root `/`, ext4, read-write.
- RAID metadata version: 0.90.
- md UUID: `8ec1f232:27ee9366:997ceb89:519129b4`.
- Both RAID members are partitions on the same physical disk (`/dev/sda`).
- The kernel warning states: `sda1 appears to be on the same physical disk as sda2` and warns that true single-disk failure protection may be compromised.

**Interpretation:** `[2/2] [UU]` means both configured members are present; it does not mean there are two independent physical disks. This layout does not provide protection against failure of the single physical HDD.

The `/dev/sda4` ext4 filesystem is mounted at `/srv/data` with options `rw,noatime`, consistent with the supplied `/etc/fstab` entry using `defaults,noatime`. This is an observed boot configuration/state, not evidence of a manual remount. Do not perform writes, repair, remounting or other storage changes as part of this documentation task.

## 6. Boot and flash observations

- Kernel command line identifies `root=/dev/md0`, `rootfstype=ext4`, `model=sq`, and serial console `ttyS0,115200n8`.
- `/proc/mtd` reports one MTD device: `mtd0`, size 512 KiB, erase size 4 KiB, name `spi0.0`.
- `/boot` was empty in the supplied listing.
- `fdisk` was unavailable.
- The supplied commands did not read or back up SPI contents or Barebox environment.

The MTD listing proves that Linux exposes a 512 KiB SPI MTD device; it does not establish which Barebox components or environment sectors it contains. No read or write operation against MTD is authorized by this report.

## 7. Services and packages

At collection time:

- 16 systemd services were reported running.
- 12 service unit files were enabled.
- No failed systemd units were reported.
- 7 timers were listed.
- Key running services included SSH, Samba, WSD discovery, mdmonitor, smartmontools, chrony, cron, journald and udev.
- Installed package inventory was emitted by `dpkg-query`; the capture shows a relatively small Debian 13 armhf system including systemd, mdadm, Samba, OpenSSH, smartmontools, rsync, nftables, Python 3.13 and core utilities.
- `apt-cache policy` showed installed-package state, and `/etc/apt/sources.list` plus apt configuration file paths were listed. The contents of repository source files were not included in the supplied output.

Do not infer that a package is safe to remove from this list. Package dependencies, boot requirements and NAS feature requirements must be audited first.

## 8. Network and remote access

| Item | Observed value |
|---|---|
| Interface | `eth0` |
| IPv4 | `192.168.50.20/24` |
| Default gateway | `192.168.50.1` |
| DNS resolver | `192.168.50.1` |
| SSH | Active, enabled, TCP 22 |
| Samba | TCP 445 |
| WSD / LLMNR discovery | UDP/TCP 3702 and 5355 |

SSH was listening on all IPv4 and IPv6 addresses. Samba was listening on TCP 445. Treat this as internal infrastructure information; redact IPs and identifiers before publishing outside the private project.

## 9. Warnings and anomalies requiring investigation

### 9.1 System clock inconsistency — high priority

The collection command reported `2026-04-14T11:02:43+00:00`, while the kernel build string contains a December 2026 build date and systemd logs report timer timestamps in December 2026 as being in the future relative to the device clock. The supplied logs also contain April 13, 2026 boot timestamps.

This indicates inconsistent time information across the device, kernel build metadata and persistent timer state. Do not assume the NAS wall clock is correct. Investigate NTP/RTC/timezone and the origin of future timer timestamps before relying on log chronology, backup timestamps, certificate validity or scheduled maintenance. No clock changes were made.

### 9.2 Same-disk RAID1 — critical architecture limitation

The root RAID1 consists of `sda1` and `sda2`, both on the same HDD. The kernel explicitly warns about this. The NAS has only one detected physical SATA disk in this capture. A second independent physical disk is not shown.

### 9.3 User data mounted read-write — configuration to confirm

The data filesystem `/dev/sda4` is mounted `rw` at `/srv/data`, and `/etc/fstab` specifies `defaults,noatime` for this mount. The maintainer recalls that this may have been intentionally set when the disk was reinstalled, so automatic read-write mounting at boot is the likely explanation. This is not, by itself, evidence of an accidental manual change. Confirm that read-write operation is intended and that a separate verified user-data backup exists before future storage work. No mount change was made.

### 9.4 Other warnings

- systemd reports a corrupted or uncleanly shut down persistent journal and says it renamed/replaced the journal file.
- systemd-tmpfiles reports unsafe ownership/path transitions involving `/etc` and directories such as `/etc/ssh`.
- udev reports a `dummy0` to `eth0` rename conflict.
- Kernel logs contain platform regulator/PHY warnings and a USB3 `dr_mode` mismatch.
- `fdisk` is unavailable.
- `hostnamectl` cannot connect to the system scope bus.
- `systemctl --failed` reports no failed units.

These messages need classification; none alone is a reason to make a change without further evidence.

## 10. Phase 1 completion matrix

| Inventory item | Status |
|---|---|
| OS, kernel, architecture and CPU | Observed |
| RAM and swap | Observed |
| Process and thread snapshot | Observed |
| Physical disk model, serial and WWN | Observed |
| Partition sizes, UUIDs and PARTUUIDs | Observed |
| RAID status and membership | Observed; same-disk risk identified |
| Filesystem and mount state | Observed; `/srv/data` read-write is consistent with fstab defaults; intent recalled, confirmation pending |
| Running/enabled services and timers | Observed |
| Installed package list | Observed |
| Network and SSH listeners | Observed |
| Boot command line and MTD inventory | Partial |
| Barebox/SPI contents and environment backup | Not tested |
| Device tree inventory | Not included in supplied output |
| APT source contents | Not included |
| Full storage partition table via fdisk | Not available; command absent |
| Fresh evidence after this capture | Pending |
| User-data backup and restore validation | Pending / separate workstream |

## 11. Safe next steps

1. Preserve the uploaded raw output files and record their hashes in the evidence package.
2. Confirm whether the supplied capture represents the currently running NAS state; in particular, confirm the date/time and whether automatic read-write mounting of `/srv/data` is intended.
3. Review the existing system-backup manifest against the disk model, serial, GPT GUID, partition UUIDs and partition map recorded here.
4. Confirm the user-data protection strategy separately. Do not rely on the system backup report as coverage for `sda4`.
5. Investigate the clock discrepancy using read-only inspection first.
6. Determine the meaning of `mtd0` and the safe Barebox/SPI backup method through board-specific documentation before any MTD operation.
7. Complete the missing device-tree, APT source and partition-table evidence where safely possible.

**No optimization, package removal, filesystem repair, RAID change, remount, SPI access or Rynas installation is authorized by this inventory report.**
