# Phase 1 — WD My Cloud Gen1 Reference-System Evidence Checklist

**Status:** In progress  
**Target:** WD My Cloud Gen1 / ARMv7 / Debian 13  
**Collection mode:** Read-only inspection only  
**Purpose:** Close the evidence gaps before Debian optimization or Rynas installation.

## 1. Safety boundary

This checklist is for observation only. Do not run filesystem repair, RAID assembly with write intent, package installation/removal, service changes, firmware changes, partition edits, or write tests while collecting this inventory.

Do not run commands that mount the user-data filesystem read-write. Do not run `fsck` in repair mode. Do not infer the source disk from `/dev/sda` alone.

Before collecting storage details, record the output of the disk identity commands and compare model, serial, capacity and partition layout with the existing backup manifest.

## 2. Collection metadata

Record:

- Date/time and timezone.
- Hostname and NAS model.
- SSH session identity (do not include passwords, tokens or private keys).
- Whether the NAS is idle or serving file transfers.
- Whether any RAID resync, scrub, SMART test or filesystem check is active.
- Exact command used and exit status for each report.

## 3. Operating system and CPU

Run:

```sh
date --iso-8601=seconds
hostnamectl 2>&1 || hostname
cat /etc/os-release
uname -a
dpkg --print-architecture
getconf LONG_BIT
lscpu 2>&1
cat /proc/cpuinfo
```

Record Debian release, kernel, architecture, CPU model/features, core count and clock information. Redact network identifiers if publishing logs publicly.

## 4. Memory and runtime baseline snapshot

```sh
free -h
cat /proc/meminfo
cat /proc/swaps
uptime
vmstat 1 5
ps -eo pid,ppid,user,stat,%cpu,%mem,rss,comm --sort=-%mem | head -40
ps -eLf | wc -l
systemctl list-units --type=service --state=running --no-pager
systemctl list-unit-files --type=service --state=enabled --no-pager
systemctl list-timers --all --no-pager
```

This is a point-in-time snapshot, not yet the formal Phase 3 idle benchmark. Record workload conditions and repeat measurements under a defined idle window later.

## 5. Disk, partition, RAID and filesystem inventory

First identify all disks:

```sh
lsblk -e 7 -o NAME,PATH,MODEL,SERIAL,SIZE,TYPE,ROTA,TRAN,FSTYPE,FSVER,LABEL,UUID,PARTUUID,MOUNTPOINTS
blkid
cat /proc/partitions
cat /proc/mdstat
mdadm --detail --scan 2>&1
findmnt -rn -o SOURCE,TARGET,FSTYPE,OPTIONS
cat /etc/fstab
```

For each physical disk, capture stable identity and partition table read-only:

```sh
for d in /dev/sd?; do
  [ -b "$d" ] || continue
  echo "===== $d ====="
  udevadm info --query=property --name="$d" 2>&1
  fdisk -l "$d" 2>&1
done
```

Do not copy raw disk contents or run a repair command as part of this inventory. If a command is unavailable, record that fact; do not install it during this phase.

### Storage safety checks

- Confirm the user-data partition by UUID/PARTUUID, not only its current device name.
- Record whether it is mounted and the exact mount options.
- Record md arrays and member state without assembling or modifying them.
- Record filesystem type and UUID.
- Compare partition boundaries and metadata against the backup manifest.
- Do not change mount flags during this collection.

## 6. Boot chain and device tree

```sh
cat /proc/cmdline
cat /proc/mtd 2>&1
ls -l /boot 2>&1
find /boot -maxdepth 3 -type f -printf '%p %s bytes\n' 2>&1
find /lib/firmware -maxdepth 2 -type f 2>/dev/null | head -200
find /proc/device-tree -maxdepth 2 -type f 2>/dev/null | head -200
dmesg --level=err,warn 2>&1 | tail -200
```

Barebox is the recorded bootloader. These commands only inventory Linux-visible boot information; they do not prove that SPI flash or the Barebox environment has been backed up. Do not write to MTD devices.

## 7. Packages and APT configuration

```sh
dpkg-query -W -f='${binary:Package}\t${Version}\t${Architecture}\n' | sort
apt-cache policy
find /etc/apt -maxdepth 3 -type f -print
```

Before sharing, inspect APT source files for embedded credentials or private repository tokens and redact them. Keep the unredacted copy in a secure local backup, not in a public commit.

## 8. Network and remote recovery access

```sh
ip -details -brief address
ip route show table all
ip -6 route show table all
ip rule show
cat /etc/resolv.conf
systemctl status ssh.service ssh.socket --no-pager 2>&1
ss -lntup
```

Do not publish public IPs, VPN endpoint addresses, MAC addresses, internal hostnames or SSH fingerprints unless explicitly needed. Never include private keys, passwords or tokens.

## 9. Logs and failed units

```sh
systemctl --failed --no-pager
journalctl -p warning..alert -b --no-pager -n 300
dmesg --level=err,warn
```

Capture the time window and note any expected warnings. Do not clear journals or reset failed units.

## 10. Output packaging

Save each report as a separate text file with timestamped names. Preserve raw command output; do not manually edit the only copy. Create a SHA256 manifest for the collected reports and store it with the evidence package.

Suggested report names:

- `os-cpu.txt`
- `memory-processes.txt`
- `storage-raid-filesystems.txt`
- `boot-device-tree.txt`
- `packages-apt.txt`
- `network-ssh.txt`
- `services-timers.txt`
- `warnings-journal.txt`
- `collection-metadata.txt`

## 11. Acceptance criteria

Phase 1 inventory can be closed only when:

- [ ] Hardware, CPU, memory, OS, kernel and ABI are recorded.
- [ ] All disks and partitions have stable identifiers recorded.
- [ ] RAID arrays, members and filesystem/mount states are documented.
- [ ] The user-data partition is explicitly identified and protected.
- [ ] Boot chain, Barebox-visible information and device tree evidence are recorded.
- [ ] Installed package versions and APT sources are inventoried.
- [ ] Enabled/running services, failed units and timers are recorded.
- [ ] Network configuration and SSH/recovery access are documented.
- [ ] Raw evidence files are preserved and checksummed.
- [ ] No configuration was modified during collection.

**Important:** Completing this checklist closes the inventory evidence task only. It does not authorize Debian optimization, package removal, filesystem modification, Rynas installation or bootloader changes.
