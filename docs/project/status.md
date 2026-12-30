# Project Status

**Last updated:** 2026-12-30  
**Current development branch:** `legacy/armv7-foundation`  
**Current recorded branch commit:** `a2cf67f4b183af3bc6a851955d79e628e8102224`

## Current Milestone

Rynas 0.9.111 has been successfully built for ARMv7 hard-float. The `rynasd` and `rynas-web` services have been started on the WD My Cloud Gen1 reference NAS, and an authenticated dashboard session over HTTPS port 8443 has been confirmed.

This establishes a working development milestone, not complete product or release readiness.

See [ARMv7 Build and On-Device Validation Report](../armv7/validation-report.md) for the evidence levels, compatibility work and outstanding tests.

## Workstream Status

| Workstream | Status | Evidence / next action |
|---|---|---|
| Project vision and scope | Defined | Review against the now-demonstrated ARMv7 milestone |
| Upstream source audit | Needs update | Replace feasibility-only conclusion with measured build/deployment evidence |
| ARMv7 cross-build | Demonstrated | Reproduce from a clean Git commit |
| rynasd runtime | Demonstrated on reference NAS | Add service, API, restart and resource tests |
| rynas-web runtime | Demonstrated on reference NAS | Add API and page-level regression tests |
| Authentication and dashboard | Initial success | Expand test coverage |
| Photos and Surveillance builds | Reported successful | Runtime and memory suitability remain unverified |
| Background workers | Not fully validated | Rebuild from clean target and verify each binary |
| Debian packaging | Pending verification | Produce and inspect a reproducible ARMHF package |
| Resource baseline | Incomplete | Capture process-level idle and peak measurements |
| Security and destructive-operation review | Incomplete | Keep write operations gated |
| Git synchronization | Incomplete | Commit and push all validated local changes |
| Documentation | In progress | Reconcile all project and architecture documents |

## Git Reconciliation

The latest recorded GitHub commit on the ARMv7 branch is `a2cf67f4b183af3bc6a851955d79e628e8102224`. Earlier development notes identify local changes in Cargo manifests, `Cargo.lock`, worker code, Photos code and vendored compatibility sources, including `quanta` 0.12.6 and `socket2` 0.5.10.

These local changes must be inspected in the actual development worktree before they are committed. This status file does not claim that they are already present in GitHub.

## Completion Rule

A work item is complete only when:
1. Its source change is committed.
2. The relevant test or validation result is recorded.
3. Its documentation matches the committed implementation.
4. Any known limitation is stated explicitly.
5. The GitHub branch contains the exact validated revision.
