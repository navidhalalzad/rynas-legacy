
# Project Scope

## 1. Purpose

This document defines the functional and technical scope of Rynas Legacy.

It establishes the boundaries of the initial ARMv7 implementation and identifies capabilities that will be considered for future hardware generations.

## 2. Initial Target Platform

The initial development and validation platform is:

- Device: WD My Cloud Gen1
- CPU architecture: ARMv7
- ABI: armhf
- Operating system: Debian GNU/Linux 13
- Kernel: Linux 6.18.66
- Total OS-visible RAM: Approximately 227 MiB
- Available RAM: Variable, depending on system workload

These values describe the current reference environment and must be revalidated before performance testing.


## 3. In-Scope Features

The following capabilities are included in the initial project scope.

The inclusion of a feature in this document does not mean
that the feature is already implemented.

Implementation status must be tracked separately
through project issues and test reports.


### 3.1 Core System Management

- System information
- CPU and memory monitoring
- Process monitoring
- Service management
- System logs
- Network status
- System health reporting

### 3.2 Storage Management

- Physical disk discovery
- SMART information and health monitoring
- Partition information
- Filesystem information
- Mount and unmount operations
- Linux software RAID monitoring
- Storage capacity monitoring

Destructive storage operations must remain disabled until their safety requirements are implemented and tested.

### 3.3 Network Management

- Network interface discovery
- IP configuration monitoring
- Gateway and DNS information
- Network connectivity checks
- Network configuration management

### 3.4 File Sharing

- Samba configuration and monitoring
- NFS support where compatible
- Share management
- User and group permissions

### 3.5 User Management

- Local user discovery
- User creation and modification
- Group management
- Access control
- Authentication and session management

### 3.6 Backup and Recovery

- Configuration backup
- Scheduled backup jobs
- Backup status monitoring
- Backup integrity verification
- Restore procedures

### 3.7 Hardware Integration

- Hardware identification
- Temperature monitoring where supported
- LED management where supported
- Fan control where supported
- Hardware-specific adapters

### 3.8 Web Management Interface

- Responsive web interface
- System dashboard
- Storage dashboard
- Network dashboard
- User and share management
- Background task monitoring
- Notification system

## 3.9 Operation Safety Classification

All management operations must be classified according to
their potential impact on the system and user data.

### Read-only Operations

Read-only operations retrieve information without modifying
system configuration or persistent data.

Examples include:

- Disk information and SMART monitoring
- RAID status monitoring
- Filesystem and mount information
- Network configuration inspection
- CPU and memory monitoring
- Service status inspection
- System log inspection

### Write Operations

Write operations modify system state, configuration,
services, storage, or user data.

Examples include:

- Creating or deleting users
- Modifying network configuration
- Changing Samba or NFS configuration
- Starting, stopping, or restarting services
- Mounting or unmounting filesystems
- Modifying RAID configuration
- Partitioning or formatting disks
- Modifying filesystem permissions

### Safety Requirements

1. Read-only functionality must be implemented and validated
   before enabling potentially destructive operations.
2. Write operations must use validated and restricted execution paths.
3. Privileged operations must require appropriate authorization.
4. Destructive operations must require explicit user confirmation.
5. Operations affecting storage must validate the target device.
6. Operations must provide clear success or failure results.
7. Critical configuration changes must support rollback
   whenever technically possible.

### Implementation Policy

The initial development phase should prioritize read-only
monitoring and inspection capabilities.

Write operations must be introduced incrementally
after their security, validation, and recovery requirements
have been implemented and tested.

## 4. Resource Optimization Scope

Resource optimization is a primary requirement.

The project will investigate and optimize:

- RAM consumption
- CPU usage
- Process count
- Thread count
- Startup time
- Binary size
- Disk I/O
- Background polling
- Persistent storage writes

All optimization results must be measured and documented.


## 4.1 Performance Baseline

All performance measurements must be compared against
a documented baseline.

Measurements must include:

- Idle memory consumption
- Peak memory consumption
- CPU utilization
- Process and thread counts
- Application startup time
- Binary size
- Disk I/O activity

Measurements must identify the hardware, software version,
test conditions, and measurement tools.

Performance improvements must be evaluated using
comparable test conditions.


## 5. Out-of-Scope Features for Initial ARMv7 Release

The following features are excluded from the initial reference implementation:

- Docker and container orchestration
- AI and machine learning workloads
- Photo processing and indexing
- Video transcoding
- Virtual machine hosting
- Heavy application catalogs
- Resource-intensive media services
- Advanced distributed storage systems

These exclusions may be reconsidered for more capable hardware profiles.

## 6. Hardware Compatibility Scope

### Initial Target

- ARMv7
- Linux armhf
- WD My Cloud Gen1

### Future Targets

- ARMv5
- ARM64
- x86
- x86-64

Future architectures will only be considered supported after successful compilation, installation, and hardware validation.

## 7. Data Safety Requirements

The following rules apply to every development phase:

1. A verified backup must exist before system modifications.
2. Existing user data must be preserved.
3. Storage operations must validate their targets.
4. Destructive operations must require explicit confirmation.
5. Every system modification must have a documented rollback procedure.
6. Recovery access must remain available.
7. No optimization may be accepted without successful testing.

## 8. Acceptance Criteria

The initial ARMv7 implementation will be considered successful when:

- Rynas builds successfully for the reference ARMv7 environment.
- All required runtime dependencies are available.
- The application starts reliably through systemd.
- The web interface is accessible over the local network.
- Authentication and privilege separation work correctly.
- Core NAS management features pass their tests.
- Memory and CPU consumption are measured.
- No existing user data is modified unexpectedly.
- Backup and recovery procedures are documented.
- The system passes a minimum 72-hour stability test.

Performance targets must be established using actual measurements rather than assumptions.

## 9. Change Control

Changes to this scope must be documented and reviewed.

New features must not be added to the initial release without evaluating their impact on:

- Memory consumption
- CPU usage
- Storage requirements
- Security
- Hardware compatibility
- Maintenance complexity

## 10. Current Status

Status: Active baseline — ARMv7 build, package assembly and initial on-device deployment demonstrated; feature, resource and stability acceptance remains in progress.

Target release: Initial ARMv7 Edition

Reference hardware: WD My Cloud Gen1

### 10.1 Verified Implementation Snapshot (2026-12-30)

- Rynas version: 0.9.111.
- Target ABI: ARMv7 hard-float (`armhf`).
- Installed core package: `rynas 0.9.111-1 armhf`.
- Core daemon and web service: running on the reference NAS.
- HTTPS management panel: authenticated dashboard access confirmed on port 8443.
- Photos and Surveillance: ARMHF package builds succeeded; runtime suitability on the approximately 227 MiB reference device is not established.

The build and deployment evidence is recorded in [the ARMv7 build and packaging report](../armv7/build-and-packaging.md) and [the on-device validation report](../armv7/validation-report.md).

### 10.2 Acceptance Status

The initial ARMv7 acceptance criteria are not all complete:

- Build and package generation: demonstrated.
- Installation and initial daemon/web startup: demonstrated.
- Authentication and dashboard access: demonstrated.
- Core NAS feature-by-feature validation: incomplete.
- Destructive storage operation safety: gated; not accepted by this milestone.
- Idle/peak resource measurements on the reference NAS: incomplete.
- Minimum 72-hour stability test: not yet recorded as passed.
- Recovery and rollback rehearsal: pending.

Compilation or package availability does not imply that optional modules are enabled or supported at runtime on the low-memory reference device.

The initial ARMv7 runtime profile continues to prioritize safe core management and read-only inspection. Optional or resource-intensive capabilities remain excluded from the accepted runtime profile until their resource, security and feature tests pass.
