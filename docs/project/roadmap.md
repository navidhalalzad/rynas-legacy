
# Project Roadmap

## 1. Purpose

This document defines the development phases, milestones, dependencies, deliverables, and acceptance criteria for Rynas Legacy.

The roadmap establishes a controlled development process in which each phase must be completed and validated before the next dependent phase begins.

## 2. Current Evidence Snapshot (2026-12-30)
> **Execution-order note:** The ARMv7 cross-build, package assembly and initial management-panel deployment were completed as a controlled development validation on the already provisioned Debian 13 reference device. This milestone does not mark the Debian baseline, recovery rehearsal or optimization phases complete, does not waive their acceptance gates, and does not authorize destructive storage operations or a production release.


The ARMv7 work has advanced beyond initial feasibility assessment:

- Rynas 0.9.111 has been successfully built for ARMv7 hard-float.
- `rynasd` and `rynas-web` have been started on the WD My Cloud Gen1 reference NAS.
- An authenticated HTTPS login and dashboard load have been confirmed.
- Photos and Surveillance application builds have been reported successful; their runtime suitability on the 227 MiB reference system remains unverified.

These results are documented in [the ARMv7 validation report](../armv7/validation-report.md).

The project is **not release-ready**. Git synchronization, reproducible clean builds, background-worker verification, ARMHF package validation, feature-level tests, resource measurements, security review and stability testing remain open.

## 2. Development Strategy

Rynas Legacy will follow an ARMv7-first development strategy.

The WD My Cloud Gen1 is the initial reference platform.

Development will prioritize:

- Data preservation
- System recovery
- Debian optimization
- ARMv7 compatibility
- Resource efficiency
- Security
- Hardware validation
- Reproducible builds

ARMv5 support will be considered only after the ARMv7 implementation has reached a stable and validated state.

## 3. Development Phases

### Phase 0 - Project Foundation

Status: Complete for the initial ARMv7 foundation; documentation closeout and maintenance continue.

Objectives:

- Establish the public project repository.
- Define project vision and scope.
- Document development standards.
- Establish branch and commit conventions.
- Define testing and change control policies.
- Establish project status tracking.

Deliverables:

- Project vision
- Project scope
- Project roadmap
- Architecture documentation
- Development workflow documentation

Acceptance Criteria:

- Project documentation is available in the repository.
- Development conventions are documented.
- The ARMv7 reference target is clearly defined.
- All project documents are written in English.

### Phase 1 - Reference System Inventory

Status: Substantially Complete — inventory documented; minor clock/SMART/flash details remain

Objectives:

- Document the complete existing Debian installation.
- Identify hardware components.
- Record CPU and memory characteristics.
- Document bootloader and boot configuration.
- Identify all disk partitions.
- Record RAID and filesystem configurations.
- Document installed packages.
- Document enabled and running services.
- Record network configuration.
- Identify system dependencies.

Required Information:

- CPU architecture and processor details
- Total and available memory
- Kernel version and configuration
- Bootloader information
- Device tree information
- Disk and partition layout
- GPT metadata
- RAID configuration
- Filesystem configuration
- Installed package inventory
- Systemd services and timers
- Network interfaces and configuration
- SSH and recovery access

Deliverables:

- Hardware inventory report
- Debian baseline report
- Storage layout report
- Service inventory
- Package inventory
- Network configuration report

Acceptance Criteria:

- The existing system is fully inventoried.
- All storage devices and partitions are identified.
- Existing user data locations are documented.
- Recovery access is confirmed.
- No system configuration has been modified.

### Phase 2 - Full System Backup and Recovery Validation

Status: Backup integrity verified; independent copy and restore rehearsal pending

Priority: Critical

Objectives:

Create a complete offline backup of the reference NAS before any Debian optimization or application installation.

Backup Scope:

- Complete internal disk image
- All operating system partitions
- Boot and kernel partitions
- Swap partition metadata
- RAID metadata
- GPT primary and backup metadata
- User data partition
- Debian configuration
- Network configuration
- Boot configuration
- Relevant system configuration files

Additional Hardware Backup:

- SPI flash backup, if technically accessible and safely readable
- Bootloader environment backup, where applicable

Backup Requirements:

1. The source disk must not be modified during imaging.
2. Offline imaging must be used whenever practical.
3. The backup destination must be separate from the source disk.
4. SHA256 checksums must be generated.
5. A backup manifest must be maintained.
6. All backup files must be verified.
7. Recovery instructions must be documented.
8. At least one independent backup copy must be maintained.

Recovery Validation:

- Verify image readability.
- Verify image sizes and checksums.
- Verify partition table metadata.
- Inspect filesystem images where possible.
- Validate the recovery procedure using a separate test environment or replacement disk.
- Never perform destructive restore tests on the original user data disk.

Deliverables:

- Full disk image
- Configuration backup
- Backup manifest
- SHA256 checksum manifest
- Recovery procedure
- Backup verification report

Acceptance Criteria:

- All required partitions and user data are included.
- Backup integrity checks pass.
- Backup files are stored independently of the NAS.
- Recovery instructions are documented.
- A practical recovery validation has been completed.

Gate:

No Debian optimization, package removal, filesystem modification, or Rynas installation is permitted until this phase has been successfully completed and approved.

### Phase 3 - Debian Baseline and Resource Analysis

Status: In Progress — initial resource snapshot and NTP validation captured; repeatable CPU/I/O/service measurements remain.

Objectives:

Establish measurable performance characteristics of the original Debian installation.

Measurements:

- Idle RAM consumption
- Available RAM
- CPU utilization
- Process count
- Thread count
- Service count
- Startup time
- Disk utilization
- Disk I/O activity
- Swap utilization
- Root filesystem usage

Testing Conditions:

- NAS running without active file transfers
- Stable network conditions
- No background maintenance operation
- Consistent measurement tools and procedures

Deliverables:

- Baseline performance report
- Resource consumption report
- Service dependency analysis
- Optimization candidate list

Acceptance Criteria:

- Baseline measurements are recorded.
- Measurement procedures are reproducible.
- Potential optimization candidates are identified.
- Essential services and dependencies are documented.

### Phase 4 - Debian Minimalization and Optimization

Status: Pending

Objectives:

Reduce unnecessary resource consumption while preserving the reliability and functionality of the existing NAS.

Optimization Areas:

- Unnecessary services
- Unnecessary installed packages
- Background processes
- System logging configuration
- Memory consumption
- CPU utilization
- Startup overhead
- Persistent disk writes
- Network service overhead

Optimization Rules:

1. Only one logical change should be introduced at a time.
2. The system state must be recorded before each change.
3. Dependencies must be checked before removing packages or services.
4. Every change must have a documented rollback procedure.
5. SSH and recovery access must remain available.
6. Storage and user data must remain untouched.
7. Every optimization must be tested before acceptance.

Validation:

- System boots successfully.
- SSH access remains available.
- Network connectivity works.
- Storage mounts remain correct.
- RAID state remains healthy.
- Samba and required NAS services work.
- No unexpected errors appear in system logs.
- Memory and CPU measurements are recorded.
- Stability is verified after each significant change.

Deliverables:

- Optimized Debian configuration
- Removed package inventory
- Disabled service inventory
- Before-and-after benchmark reports
- Optimization change records
- Rollback instructions

Acceptance Criteria:

- Every accepted optimization has passed its relevant tests.
- No critical functionality has been lost.
- Resource improvements are measurable.
- System stability is maintained.

### Phase 5 - Upstream Rynas Source Audit

Status: Complete — upstream architecture and dependency audit documented; ARMv7 compatibility findings superseded by the successful build and deployment evidence.

Objectives:

Evaluate the upstream Rynas project before modifying its source code.

Audit Areas:

- Rust toolchain requirements
- Cargo workspace structure
- Crate dependencies
- Target architecture support
- ARMv7 compilation compatibility
- Runtime dependencies
- Memory consumption
- CPU utilization
- Process and thread model
- Privilege separation
- Authentication and security
- Web interface architecture
- Feature flags
- Build system
- License obligations

Deliverables:

- Upstream source audit
- Dependency compatibility matrix
- ARMv7 build feasibility report
- Resource optimization opportunities
- License compliance report
- Proposed Legacy architecture

Acceptance Criteria:

- All critical dependencies are identified.
- ARMv7 compatibility issues are documented.
- Required source modifications are identified.
- The proposed implementation strategy is documented.

### Phase 6 - Rynas ARMv7 Build and Integration

Status: Build, ARMHF package assembly and initial on-device deployment demonstrated; feature-level and release validation remain open.

Objectives:

Build and integrate Rynas for the reference WD My Cloud Gen1.

Tasks:

- Configure ARMv7 build targets.
- Configure cross-compilation.
- Resolve dependency incompatibilities.
- Produce ARMHF binaries.
- Validate runtime dependencies.
- Integrate systemd service management.
- Integrate the web interface.
- Validate authentication and privilege separation.

Deliverables:

- ARMv7 build configuration
- Reproducible build instructions
- ARMHF application binaries
- Installation procedure
- Initial integration test report

Acceptance Criteria:

- Build completes successfully.
- Application starts on the reference device.
- Required functionality is available.
- Runtime dependencies are satisfied.
- No unexpected system modifications occur.

### Phase 7 - Resource Optimization

Status: Pending

Objectives:

Optimize Rynas for memory-constrained ARMv7 hardware.

Optimization Areas:

- Heap allocation
- Memory fragmentation
- Unnecessary allocations
- Thread count
- Background workers
- API request overhead
- Background polling
- Logging overhead
- Static asset delivery
- Binary size
- Startup time

Testing:

- Idle memory usage
- Peak memory usage
- CPU utilization
- Concurrent request handling
- Long-running operation stability
- Memory growth over time

Deliverables:

- Optimization reports
- Before-and-after benchmarks
- Updated build configuration
- Regression test results

Acceptance Criteria:

- Resource improvements are measurable.
- Core functionality remains operational.
- No critical security regression occurs.
- Long-running tests pass.

### Phase 8 - NAS Feature Integration

Status: Pending

Objectives:

Implement and validate core NAS management functionality.

Feature Areas:

- Storage monitoring
- SMART monitoring
- RAID monitoring
- Filesystem information
- Samba management
- User and group management
- Network management
- Backup and restore
- System monitoring
- Hardware integration
- Web management interface

Development Policy:

Read-only features must be implemented and validated before enabling potentially destructive management operations.

Deliverables:

- Validated NAS management modules
- Hardware adapter implementation
- Feature test reports
- Security validation report

Acceptance Criteria:

- Required features work on the reference device.
- Privileged operations are properly restricted.
- Data safety requirements are satisfied.
- Feature-specific tests pass.

### Phase 9 - Stability, Recovery and Release

Status: Pending

Objectives:

Prepare the initial ARMv7 release for reliable operation.

Validation Areas:

- Boot reliability
- Service recovery
- Network recovery
- Storage integrity
- Backup and restore
- Authentication
- Security
- Long-running stability
- Resource consumption

Required Stability Test:

A minimum 72-hour continuous operation test.

Deliverables:

- Release candidate
- Installation guide
- Recovery guide
- Known issues list
- Hardware compatibility report
- Release notes

Acceptance Criteria:

- Required functional tests pass.
- Recovery procedures are documented and validated.
- The 72-hour stability test passes.
- No unresolved critical issue remains.

### Phase 10 - Future Hardware Enablement

Status: Future

Objectives:

Extend the platform to additional hardware architectures after ARMv7 stabilization.

Potential Targets:

- ARMv5
- ARM64
- Legacy x86
- Other Linux-compatible NAS devices

Each new hardware target must have its own:

- Hardware inventory
- Compatibility assessment
- Build configuration
- Hardware adapter
- Performance benchmarks
- Installation procedure
- Recovery procedure
- Validation report

ARMv5 support is not part of the initial ARMv7 release.

## 4. Milestone Dependencies

The following sequence defines the required development order:

1. Project Foundation
2. Reference System Inventory
3. Full System Backup and Recovery Validation
4. Debian Baseline and Resource Analysis
5. Debian Minimalization and Optimization
6. Upstream Rynas Source Audit
7. Rynas ARMv7 Build and Integration
8. Resource Optimization
9. NAS Feature Integration
10. Stability, Recovery and Release
11. Future Hardware Enablement

Phases may contain independent research activities, but no dependent phase may bypass its required acceptance gate.

## 5. Change Management

All project changes must follow a documented workflow:

1. Define the objective.
2. Record the current system state.
3. Identify risks and dependencies.
4. Implement one logical change.
5. Execute relevant tests.
6. Record observed results.
7. Document rollback instructions.
8. Commit validated changes.
9. Update project status.

Failed changes must be documented and must not be reported as completed optimizations.

## 6. Progress Tracking

The following information must be maintained throughout development:

- Current phase
- Current milestone
- Completed tasks
- Pending tasks
- Open issues
- Test results
- Accepted decisions
- Known risks
- Next planned action

The authoritative project status is maintained in:

`docs/project/status.md`

## 7. Current Project Status

Current Workstream: Documentation and Git closeout for the demonstrated Phase 6 ARMv7 build/package/deployment milestone. Phase 3 baseline measurements and Phase 2 recovery acceptance remain open; dependent production and destructive-operation gates are not waived.

Current Target: WD My Cloud Gen1

Target Architecture: ARMv7 / armhf

Operating System: Debian GNU/Linux 13 (trixie)

Development Language: Rust

Phase 1: inventory evidence is captured in [the reference system report](../phase1/reference-system-inventory-report.md); a read-only follow-up checklist is available at [reference-system evidence checklist](../phase1/reference-system-evidence-checklist.md). Minor clock, SMART and flash details remain open.

Phase 2: offline system/boot/configuration backup captured; 29/29 SHA256 checks and compressed archive integrity checks reported successful. Data partition 4 and Barebox/SPI flash are explicitly excluded; restore rehearsal and second independent copy remain pending. See [execution report](../backup/execution-report-2026-12.md) and [detailed backup report](../backup/reference-nas-backup-report.md).

Next Objective:

Complete repeatable CPU, process/thread, disk I/O, enabled-service and timer measurements. Record the results in docs/phase3/debian-baseline-2026-12-28.md. Keep Phase 4 blocked until Phase 2 recovery requirements are explicitly resolved.
