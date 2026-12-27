
# Reference Hardware Profile

**Profile ID:** WD-MYCLOUD-GEN1
**Status:** Initial Hardware Inventory
**Target:** ARMv7 Tiny

## 1. Device Identification

- Device: WD My Cloud Gen1
- Generation: First Generation
- Manufacturer: Western Digital
- CPU Family: Mindspeed Comcerto 2000
- SoC: Freescale LS1024A
- CPU Architecture: ARMv7
- CPU Cores: 2
- CPU Frequency: Approximately 650 MHz
- Bootloader: Barebox

## 2. Memory

- Total OS-visible RAM: Approximately 227 MiB
- Available RAM: Variable
- Swap: Must be measured during each benchmark

Memory measurements must distinguish between RSS, PSS,
cache, buffers, and available memory.

## 3. Storage

- Reference Disk: WDC WD20EFRX
- Capacity: 2 TB
- Disk Family: WD Red
- Filesystem: ext4 where configured
- Partition Layout: To be documented
- RAID Configuration: To be verified

Storage operations must remain read-only during initial validation.

## 4. Software Environment

- Operating System: Debian GNU/Linux 13
- Architecture: armhf
- Kernel: Linux 6.18.66
- Reference Device Hostname: wdmycloud

The exact Debian package versions and kernel configuration
must be recorded for reproducible testing.

## 5. Hardware Integration Requirements

The initial hardware adapter should investigate:

- CPU information
- Memory information
- Disk identification
- SMART information
- Temperature sensors
- LED control
- Fan control, if supported
- Ethernet interfaces
- System boot information

Unsupported hardware functions must be reported as unavailable
rather than simulated.

## 6. Performance Test Conditions

All benchmarks must record:

- Hardware profile ID
- Debian version
- Kernel version
- Application version
- Active services
- Background processes
- Memory state
- CPU utilization
- Test duration

## 7. Compatibility Status

| Component | Status |
|---|---|
| ARMv7 identification | Confirmed |
| Debian 13 | Confirmed |
| armhf userspace | Confirmed |
| WD hardware adapter | Not implemented |
| Temperature integration | Not verified |
| LED integration | Not verified |
| Fan integration | Not verified |
| Rynas ARMv7 build | Not verified |

## 8. Safety Requirements

1. Preserve existing user data.
2. Maintain emergency SSH access.
3. Verify backups before system modifications.
4. Never perform automatic partition changes.
5. Keep hardware-specific code isolated.
6. Record all hardware-specific assumptions.

## 9. Future Hardware Profiles

Future profiles may include:

- ARMv5 NAS devices
- ARM64 NAS devices
- x86 NAS devices
- x86-64 NAS devices

Each profile requires independent validation.

---

**Profile Status:** Initial
**Hardware Validation:** In Progress
