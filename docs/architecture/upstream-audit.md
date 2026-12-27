
# Upstream Rynas Source Audit

**Document Status:** Initial Audit  
**Audit Version:** 0.1  
**Audit Date:** 2026-12-27  
**Upstream Repository:** https://github.com/rylos/rynas

## 1. Purpose

This document records the technical audit of the upstream Rynas project.

The objective is to determine the feasibility of adapting the existing codebase to resource-constrained ARMv7 NAS hardware.

No source code modifications are authorized solely on the basis of this initial audit.

## 2. Reference Hardware

- Device: WD My Cloud Gen1
- CPU architecture: ARMv7
- ABI: armhf
- Operating system: Debian GNU/Linux 13
- Kernel: Linux 6.18.66
- Total OS-visible RAM: Approximately 227 MiB

## 3. Upstream Build Requirements

Based on the current upstream build documentation:

- Rust 1.93 or newer
- Rust Edition 2024
- wasm32-unknown-unknown target
- Trunk 0.22
- Cargo workspace build
- Debian 13 build environment

The documented build process includes:

- Building the WebAssembly interface.
- Building the native Rust workspace.
- Creating a Debian package.

These requirements must be independently verified against the upstream release workflow and exact source revision.

## 4. Upstream Architecture

The documented architecture includes:

### 4.1 Web Interface

- Leptos
- WebAssembly
- Client-side rendering
- Static asset delivery

### 4.2 Web Service

- HTTP API
- Authentication
- Session management
- Request validation
- Unprivileged execution

### 4.3 Privileged Daemon

- System management
- Authorized privileged operations
- Configuration application
- Task execution
- System integration

### 4.4 Internal Communication

- Unix Domain Sockets
- Restricted access
- Peer credential verification
- Validated request handling

### 4.5 Reverse Proxy

Caddy is included in the documented HTTPS access architecture.

Its necessity and resource cost must be evaluated for the ARMv7 profile.

## 5. Architecture Compatibility Assessment

| Component | ARMv7 Status | Required Action |
|---|---|---|
| Rust toolchain | Unknown | Verify toolchain support |
| Native backend | Unknown | Cross-build and runtime tests |
| WebAssembly UI | Unknown | Verify independent UI build |
| SQLite | Unknown | Verify ARMHF dependency |
| Authentication | Unknown | Audit native dependencies |
| Storage integration | Unknown | Verify system tool compatibility |
| Hardware integration | Unknown | Implement WD adapter |
| Caddy | Unknown | Measure and evaluate |
| Debian packaging | Unknown | Verify ARMHF package generation |

No component is considered ARMv7-compatible until successfully tested.

## 6. Initial Compatibility Risks

The following areas require investigation:

- Rust standard library support for ARMv7.
- Target CPU features and floating-point ABI.
- Native dependencies and system libraries.
- Build scripts and conditional compilation.
- SQLite and cryptographic dependencies.
- WebAssembly toolchain availability.
- Runtime memory consumption.
- Thread and worker configuration.
- Process count.
- External executable dependencies.
- Debian package architecture metadata.

## 7. Dependency Audit Method

Every relevant workspace crate must be evaluated using:

1. Cargo.toml inspection.
2. Cargo.lock inspection.
3. Direct dependency analysis.
4. Transitive dependency analysis.
5. Native library identification.
6. Build script inspection.
7. Target-specific compilation checks.
8. Runtime dependency inspection.
9. Memory and CPU measurements.

Workspace membership alone does not establish that a crate is required by the final application binaries.

## 8. Proposed Tiny Profile

The initial ARMv7 profile should prioritize:

- Authentication
- System information
- CPU and memory monitoring
- Storage inspection
- SMART monitoring
- RAID monitoring
- Network monitoring
- Service monitoring
- Basic user and share management

Optional capabilities must be evaluated individually.

No dependency should be removed until its impact on the final binaries and runtime behavior is understood.

## 9. Audit Results

### Confirmed from Upstream Documentation

- Rust-based implementation.
- Rust Edition 2024.
- Leptos and WebAssembly interface.
- Axum and Tokio backend.
- Unprivileged web service.
- Privileged system daemon.
- Unix Domain Socket communication.
- Debian packaging workflow.
- Modular hardware and plugin architecture.

### Not Yet Verified

- Successful ARMv7 compilation.
- Successful ARMHF Debian package generation.
- Complete runtime compatibility.
- Minimum runtime dependency set.
- Actual memory consumption on ARMv7.
- Compatibility with the WD My Cloud Gen1 hardware.
- Feasibility of the complete Tiny profile.

## 10. Required Next Actions

1. Record the exact upstream commit being audited.
2. Inspect the complete Cargo workspace.
3. Identify the application binary dependency graph.
4. Inspect build scripts and native dependencies.
5. Establish ARMv7 cross-compilation.
6. Build the unmodified upstream software.
7. Test runtime compatibility.
8. Measure resource consumption.
9. Identify the minimum viable feature set.
10. Document proposed modifications.

## 11. Audit Policy

Every compatibility claim must be supported by build output, runtime tests, or authoritative source documentation.

Assumptions must never be reported as verified results.

The original upstream implementation must remain identifiable.

All modifications must be traceable and reversible.

## 12. Current Conclusion

Rynas is a promising architectural foundation for Rynas Legacy.

However, ARMv7 support and operation within the WD My Cloud Gen1 memory constraints have not been established.

Further source inspection and hardware validation are mandatory before implementation decisions are finalized.

## 13. References

- https://github.com/rylos/rynas
- https://github.com/rylos/rynas/blob/main/docs/building.md
- https://github.com/rylos/rynas/blob/main/docs/phase0/01-architecture.md
- https://github.com/rylos/rynas/blob/main/docs/phase1/plan.md

---

**Status:** Initial Audit  
**ARMv7 Compatibility:** Not Verified  
**Runtime Compatibility:** Not Verified
