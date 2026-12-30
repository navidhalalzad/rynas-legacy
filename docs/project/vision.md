
# Rynas Legacy

## Project Vision

Rynas Legacy is an ARM-first optimization and hardware enablement initiative based on the Rynas NAS management platform.

The project aims to extend modern NAS management capabilities to older and resource-constrained NAS devices that are no longer supported by their original manufacturers.

Rather than developing an entirely new NAS management platform, Rynas Legacy builds upon the existing Rynas architecture and progressively adapts it to older hardware.

## Primary Objective

The primary objective is to make Rynas practical and reliable on legacy ARM-based NAS hardware while preserving its modular architecture, security model, maintainability, and core functionality.

The first development target is the WD My Cloud Gen1 running Debian 13.

## Development Strategy

Development will follow an incremental, hardware-validated approach.

1. Establish a complete and documented baseline of the existing Debian installation.
2. Create and verify a complete offline backup before making system changes.
3. Audit the upstream Rynas source code and dependencies.
4. Establish ARMv7 compatibility.
5. Optimize system resource consumption.
6. Integrate hardware-specific functionality through dedicated adapters.
7. Validate NAS management features on the reference device.
8. Expand hardware compatibility after the ARMv7 implementation is stable.

## Initial Hardware Target

The first reference platform is:

- Device: WD My Cloud Gen1
- CPU architecture: ARMv7
- Operating system: Debian GNU/Linux 13
- Kernel: Linux 6.18.66
- Userspace ABI: armhf

Exact hardware specifications and test results are maintained in the hardware documentation.

## Future Hardware Targets

After successful ARMv7 validation, the project intends to investigate support for:

- ARMv5-based NAS devices
- ARM64-based NAS devices
- Legacy x86 NAS devices
- Other Linux-compatible embedded NAS platforms

These targets are future objectives and are not considered supported until successfully tested.

## Core Design Principles

### 1. Resource Efficiency

Minimize RAM, CPU, storage, and background I/O consumption.

### 2. Hardware Independence

Keep generic NAS management functionality separate from hardware-specific implementations.

### 3. Data Safety

Never perform destructive storage operations without explicit validation, confirmation, and a documented recovery strategy.

### 4. Security

Preserve secure authentication, privilege separation, and controlled system operations.

### 5. Modularity

Enable optional features so resource-constrained devices can run only the functionality they need.

### 6. Reproducibility

Every system modification must have documented steps, test results, and a rollback procedure.

### 7. Upstream Compatibility

Maintain a clear relationship with the upstream Rynas project and document all modifications.

## Project Scope

The planned functionality includes:

- Storage and RAID management
- SMART monitoring
- Filesystem management
- SMB and NFS administration
- User and permission management
- Network configuration
- Backup and recovery
- System monitoring
- Service management
- Hardware monitoring
- Firmware and system update management

Features will be introduced incrementally according to hardware capabilities.

## Development Language and Documentation

Rust is the primary application development language.

All source code, comments, commit messages, technical documentation, issues, and test reports must be written in English.

Project discussions and collaboration may use other languages.

## Validation Policy

No optimization is considered successful until its expected behavior has been verified through relevant tests.

Each change must include:

- A description of the change
- The reason for the change
- The test procedure
- The observed result
- Any known limitations
- A rollback procedure when applicable

## Project Status

As of 2026-12-30, the first ARMv7 implementation milestone has been demonstrated:

- Rynas 0.9.111 was cross-compiled for ARMv7 hard-float on the Debian 13 x86_64 build host.
- The core application and independent worker binaries were produced.
- The main, Photos and Surveillance ARMHF Debian packages were assembled and inspected.
- The packages were installed on the WD My Cloud Gen1 reference device.
- The `rynasd` and `rynas-web` processes are running from the installed package, and authenticated dashboard access over HTTPS port 8443 was confirmed.

This is a successful development build and initial deployment milestone. It is not a production release or proof that every feature, optional plugin, resource target or long-duration stability requirement has passed.

The current project work is documentation and Git closeout, followed by feature-level, resource, recovery and stability validation. The reference NAS has been used for controlled development validation; destructive storage operations and production-readiness claims remain gated by the documented backup, safety and test requirements.

The next hardware targets remain future work. ARMv5, ARM64 and legacy x86 are not considered supported by this ARMv7 result.
