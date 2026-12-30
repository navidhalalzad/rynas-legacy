
# Rynas Legacy - Architecture Overview

**Document Status:** Partially validated on ARMv7 reference hardware  
**Architecture Version:** 0.1  
**Reference Platform:** WD My Cloud Gen1  
**Initial Target:** ARMv7 / Debian armhf  
**Upstream Project:** https://github.com/rylos/rynas

## 1. Purpose

> **Implementation status (2026-12-30):** The Rynas 0.9.111 `rynasd` and `rynas-web` components have been built for ARMv7 hard-float and started on the WD My Cloud Gen1 reference NAS. An authenticated HTTPS dashboard session has been confirmed. This validates the initial process and web-access path only; the full feature set, optional applications, workers, resource envelope and release readiness remain under test. See [the ARMv7 validation report](../armv7/validation-report.md).


This document describes the proposed architecture of Rynas Legacy.

Rynas Legacy is an ARM-first optimization and hardware enablement initiative based on the upstream Rynas NAS management platform.

The initial objective is to adapt the existing platform to resource-constrained ARMv7 NAS hardware while preserving its security model, maintainability, and compatibility with standard Debian components.

This document defines the intended architecture. Implementation details must be validated against the actual upstream source code before modification.

## 2. Architectural Principles

### 2.1 Preserve Upstream Functionality

Reuse existing Rynas components wherever practical.

Avoid rewriting existing functionality without a demonstrated technical reason.

### 2.2 Resource Efficiency

Optimize runtime memory, CPU usage, process count, thread count, startup time, and storage writes.

Measure all optimizations under reproducible conditions.

### 2.3 Least Privilege

The web application must not run with unrestricted root privileges.

Privileged system operations must remain behind a restricted and authenticated interface.

### 2.4 Hardware Independence

Generic NAS management functionality must remain independent of vendor-specific hardware implementations.

### 2.5 Debian Compatibility

Use standard Debian services and tools whenever practical.

Rynas Legacy must not unnecessarily replace existing Linux infrastructure.

### 2.6 Data Safety

System changes must be validated, auditable, and recoverable.

Destructive storage operations must remain disabled until their safety requirements are implemented and tested.

### 2.7 Incremental Development

Changes must be introduced in small, testable steps.

Existing functionality must not be removed solely on the assumption that it consumes excessive resources.

## 3. Upstream Architecture

The upstream Rynas project currently uses a multi-component architecture.

The principal components include:

- `rynas-web`: Non-root web server and API.
- `rynasd`: Privileged system management daemon.
- `rynas-ui`: Leptos-based WebAssembly interface.
- `rynas-caddy`: Reverse proxy and web access component.
- Internal crates: Authentication, configuration, storage, networking, tasks, hardware, and other functionality.

The browser communicates with the web server through HTTP APIs.

The web server communicates with the privileged daemon through a Unix Domain Socket.

The privileged daemon performs authorized system operations.

## 4. Proposed Legacy Architecture

Rynas Legacy intends to preserve the upstream security boundaries while reducing unnecessary runtime overhead.

### 4.1 Logical Components

#### Web Interface

Responsibilities:

- System dashboard
- Storage dashboard
- Network dashboard
- User and share management
- Background task monitoring
- System notifications

The interface is delivered as static assets and should not require server-side rendering on the NAS.

#### Web Service

Responsibilities:

- HTTP API
- Authentication and sessions
- Request validation
- Access control
- API routing
- Static asset delivery
- Communication with the privileged daemon

The web service must run as an unprivileged system account.

#### Privileged Management Daemon

Responsibilities:

- Authorized system operations
- Storage inspection and management
- Network operations
- Service management
- Configuration application
- Background system tasks
- Hardware integration

The daemon is the controlled privileged execution boundary.

#### Hardware Adapter Layer

Responsibilities:

- Hardware identification
- Sensor discovery
- LED management where supported
- Fan management where supported
- Device-specific operations

Hardware-specific code must not leak into generic NAS management modules.

#### Debian Integration Layer

Responsibilities:

- systemd integration
- Standard Linux utilities
- Filesystem discovery
- RAID monitoring
- SMART monitoring
- Samba and NFS integration
- Network configuration inspection

## 5. Process and Security Model

The initial architecture should retain the upstream separation between the web service and privileged daemon.

Conceptual request flow:

Browser
  |
  | HTTP / HTTPS
  v
Web Service (Unprivileged)
  |
  | Restricted Unix Domain Socket
  v
Privileged Daemon
  |
  | Validated Operations
  v
Debian System

Security requirements:

1. The web service must not run as root.
2. The privileged daemon must validate every request.
3. Unix socket permissions must restrict access.
4. Peer credentials must be verified where supported.
5. Every privileged operation must have an explicit authorization rule.
6. User input must never be passed directly to a shell.
7. External commands must use validated arguments and execution timeouts.
8. Destructive operations must require explicit confirmation.
9. Security-sensitive actions must be logged.
10. Privilege separation must not be removed for performance reasons.

## 6. Modular Architecture

The project should use a modular Rust workspace.

Core functionality should remain separate from optional capabilities.

Proposed functional areas:

- API types
- Authentication
- Configuration
- Task management
- Storage
- Network
- Hardware
- System integration
- Web interface

The exact crate boundaries must follow the actual upstream workspace and dependency graph.

Existing upstream crates should be reused before introducing replacements.

## 7. Build Profiles

Rynas Legacy will investigate feature-based build profiles.

### 7.1 ARMv7 Tiny

Initial target:

- WD My Cloud Gen1
- ARMv7
- Debian armhf
- Approximately 227 MiB total OS-visible RAM

Priorities:

- Essential system management
- Read-only storage inspection
- SMART monitoring
- RAID monitoring
- Network monitoring
- Basic user and share management
- Minimal background activity
- Minimal optional dependencies

Excluded from the initial profile:

- AI workloads
- Photo processing
- Video transcoding
- Container orchestration
- Resource-intensive application services

### 7.2 ARM64 Standard

Future target:

- ARM64 Linux systems

Intended capabilities:

- Expanded NAS management
- Optional plugins
- Advanced monitoring
- Additional backup capabilities

### 7.3 x86 Advanced

Future target:

- x86-64 Linux systems

Intended capabilities:

- Full upstream feature set where compatible
- Optional applications
- Container management
- Advanced media and monitoring capabilities

These profiles are architectural targets and are not yet validated implementations.

## 8. Feature and Dependency Management

Optional functionality should be excluded from a build when it is not required.

Before removing or disabling a component, evaluate:

- Direct dependencies
- Transitive dependencies
- Build scripts
- Native libraries
- Runtime dependencies
- Security implications
- Shared API types
- Frontend dependencies

Feature flags must not create incompatible or insecure combinations.

The build must remain reproducible.

## 9. Hardware Abstraction

The generic management core must not depend on WD-specific implementation details.

Proposed separation:

Generic NAS Management
  |
  v
Hardware Provider Interface
  |
  +-- Generic Linux Provider
  |
  +-- WD My Cloud Gen1 Provider
  |
  +-- Future Vendor Providers

The first hardware implementation will target WD My Cloud Gen1.

Existing upstream hardware interfaces should be reused where appropriate.

New interfaces must be introduced only when the upstream abstractions cannot represent the required hardware functionality.

## 10. System of Truth

The Linux system remains the source of truth for actual system state.

Examples:

- Disk state: Kernel and standard storage utilities
- RAID state: mdadm and kernel interfaces
- SMART state: smartctl
- Mount state: Kernel mount information
- Network state: Linux network interfaces and routing
- Service state: systemd

Persistent application storage may maintain desired configuration, policies, revisions, and task history.

It must not become an independent or conflicting representation of actual hardware state.

## 11. Configuration and Change Management

System changes should follow a controlled lifecycle:

1. Receive a validated request.
2. Check permissions.
3. Inspect the current system state.
4. Stage the requested configuration.
5. Generate a reviewable change summary.
6. Validate dependencies and conflicts.
7. Require confirmation where appropriate.
8. Apply the configuration.
9. Verify the resulting system state.
10. Roll back when a supported operation fails.

Existing upstream configuration and rollback mechanisms should be preserved where practical.

## 12. Performance Engineering

Performance optimization must be evidence-based.

Measurements should include:

- Resident memory
- Proportional Set Size where available
- Heap usage where measurable
- CPU utilization
- Process count
- Thread count
- Startup time
- API response time
- Binary size
- Disk I/O
- Background wake-up frequency

All results must identify:

- Hardware
- Kernel version
- Debian version
- Application version
- Build profile
- Test conditions
- Measurement tools

No fixed memory target is considered achieved until measured on the reference hardware.

## 13. Database Strategy

The existing upstream configuration database must be evaluated before modification.

SQLite should remain until its actual runtime and storage costs have been measured and its responsibilities are fully understood.

Any alternative configuration backend must preserve:

- Atomic updates
- Configuration validation
- Revision history
- Recovery
- Rollback
- Concurrent access safety

## 14. Packaging and Deployment

The initial deployment target is Debian 13 on ARMv7.

The packaging process must:

- Produce reproducible ARMHF packages.
- Declare runtime dependencies accurately.
- Install systemd units safely.
- Preserve existing user data.
- Support clean removal.
- Avoid overwriting unrelated system configuration.
- Provide an upgrade and rollback strategy.

Cross-compilation and native compilation must both be evaluated.

## 15. Testing Strategy

Testing must occur at multiple levels:

### Build Tests

- Rust compilation
- ARMv7 target compatibility
- Dependency resolution
- Package generation

### Unit Tests

- API validation
- Configuration logic
- Hardware abstraction
- Storage safety checks

### Integration Tests

- Unix socket communication
- Authentication
- systemd integration
- Storage inspection
- Network inspection

### Hardware Tests

- WD My Cloud Gen1 boot
- Memory consumption
- CPU consumption
- Storage detection
- Network connectivity
- Service stability

### Recovery Tests

- Configuration recovery
- Application rollback
- System backup verification
- Full disk recovery procedure

## 16. Current Architecture Status

Status: Proposed

Validated target:

- WD My Cloud Gen1
- ARMv7
- Debian GNU/Linux 13

Not yet validated:

- ARMv7 Rynas build
- ARMv7 runtime compatibility
- Tiny profile memory consumption
- WD hardware adapter
- Optimized deployment package

No architectural proposal in this document should be considered implemented until supported by source changes and test evidence.

## 17. Next Engineering Actions

1. Complete the upstream source audit.
2. Map existing crates and their dependencies.
3. Identify the minimum ARMv7 build dependency set.
4. Establish a reproducible ARMv7 build environment.
5. Compile the unmodified upstream components where possible.
6. Measure baseline application resource consumption.
7. Introduce the first minimal build profile.
8. Validate the build on WD My Cloud Gen1.
9. Document all changes and test results.

## 18. References

- Upstream repository: https://github.com/rylos/rynas
- Upstream build documentation: https://github.com/rylos/rynas/blob/main/docs/building.md
- Upstream architecture: https://github.com/rylos/rynas/blob/main/docs/phase0/01-architecture.md
- Upstream development plan: https://github.com/rylos/rynas/blob/main/docs/phase1/plan.md

---

Document Status: Proposed

Last Reviewed: 2026-12-27
