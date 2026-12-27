
# Dependency and Component Audit Matrix

**Status:** Preliminary Inventory
**Target:** ARMv7 / armhf
**Upstream Version:** 0.9.111

## 1. Purpose

This document tracks workspace components, their intended roles,
ARMv7 compatibility, and their inclusion in the ARMv7 Tiny profile.

Workspace membership does not prove that a component is required
by the final application binaries.

## 2. Core Components

| Component | Initial Policy | ARMv7 Status |
|---|---|---|
| rynas-api-types | KEEP | Not Audited |
| rynas-auth | KEEP | Not Audited |
| rynas-web | KEEP | Not Audited |
| rynasd | KEEP | Not Audited |
| rynas-config | KEEP | Not Audited |
| rynas-tasks | KEEP | Not Audited |
| rynas-services | KEEP | Not Audited |
| rynas-net | KEEP | Not Audited |
| rynas-ui | KEEP | Not Audited |
| rynas-hw | KEEP | Not Audited |
| rynas-storage | KEEP | Not Audited |

## 3. Optional Components

| Component | Initial Policy | ARMv7 Status |
|---|---|---|
| rynas-btrfs | OPTIONAL | Not Audited |
| rynas-notify | OPTIONAL | Not Audited |
| rynas-scheduler | OPTIONAL | Not Audited |
| rynas-schedule | OPTIONAL | Not Audited |
| rynas-power | OPTIONAL | Not Audited |
| rynas-nut | OPTIONAL | Not Audited |
| rynas-dns | OPTIONAL | Not Audited |
| rynas-tailscale | OPTIONAL | Not Audited |
| rynas-dedup | OPTIONAL | Not Audited |
| rynas-apps | OPTIONAL | Not Audited |
| rynas-module | INVESTIGATE | Not Audited |
| rynas-http | INVESTIGATE | Not Audited |
| rynas-updates | INVESTIGATE | Not Audited |
| rynas-tls | KEEP | Not Audited |
| rynas-files | INVESTIGATE | Not Audited |
| rynas-zip | INVESTIGATE | Not Audited |
| rynas-removable | OPTIONAL | Not Audited |
| rynas-hw-synology | DISABLE for WD profile | Not Audited |
| rynas-hw-qnap | DISABLE for WD profile | Not Audited |

## 4. Heavy or Hardware-Specific Features

| Component | Initial Policy | ARMv7 Status |
|---|---|---|
| rynas-docker | DISABLE for Tiny | Not Audited |
| rynas-photos | DISABLE for Tiny | Not Audited |
| rynas-photos-ui | DISABLE for Tiny | Not Audited |
| rynas-surveillance | DISABLE for Tiny | Not Audited |
| rynas-surveillance-ui | DISABLE for Tiny | Not Audited |
| rynas-mp4 | DISABLE for Tiny | Not Audited |
| rynas-backup | INVESTIGATE | Not Audited |

## 5. Excluded Workspace Members

These crates are excluded from the root workspace and require
independent inspection.

- rynas-files-worker
- rynas-backup-worker
- rynas-agent

Their exclusion does not mean they are unused or unnecessary.

## 6. Shared Dependency Risk Register

| Dependency | Investigation |
|---|---|
| ring | Native ARMv7 compilation and runtime |
| blake3 | ARMv7 implementation and CPU features |
| zstd | Native build and system library |
| rusqlite | SQLite system library integration |
| tract-onnx | Optional feature and build footprint |
| fast_image_resize | SIMD compatibility |
| jpeg-encoder | SIMD compatibility |
| image | Codec selection and dependency footprint |
| zbus | D-Bus runtime requirements |
| pam-client | PAM integration |
| tokio | Runtime and worker configuration |

## 7. Required Audit Evidence

Every component must be evaluated using:

- Exact upstream commit
- Cargo manifest
- Cargo.lock
- Reverse dependency graph
- Enabled Cargo features
- Build scripts
- Native dependencies
- Target compilation results
- Runtime test results
- Memory and CPU measurements

## 8. Decision Rules

KEEP:
Required for the initial product.

OPTIONAL:
Useful but not required for the minimum installation.

DISABLE:
Excluded from the initial Tiny build profile.

REPLACE:
Replacement required after a documented compatibility assessment.

INVESTIGATE:
Insufficient evidence for a final decision.

No component may be removed from upstream solely because
it appears unnecessary from its name or workspace membership.

## 9. Current Status

Workspace inventory: Preliminary
Binary dependency graph: Not Audited
ARMv7 compilation: Not Verified
Runtime memory: Not Measured
Tiny profile: Proposed
