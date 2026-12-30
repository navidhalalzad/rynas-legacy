# Project Status

**Last updated:** 2026-12-30  
**Current development branch:** `legacy/armv7-foundation`  
**Source implementation commit:** `65af8ad28d1f90d032101de05b88c18dbabb7247` (pushed to `origin/legacy/armv7-foundation` on 2026-12-30). Documentation closeout has since been merged separately.

## Current Milestone

Rynas 0.9.111 has been successfully built for ARMv7 hard-float. The `rynasd` and `rynas-web` services have been started on the WD My Cloud Gen1 reference NAS, and an authenticated dashboard session over HTTPS port 8443 has been confirmed.

This establishes a working development milestone, not complete product or release readiness.

See [ARMv7 Build and On-Device Validation Report](../armv7/validation-report.md) for the evidence levels, compatibility work and outstanding tests.

## Workstream Status

| Workstream | Status | Evidence / next action |
|---|---|---|
| Project vision and scope | Defined | Review against the now-demonstrated ARMv7 milestone |
| Upstream source audit | Updated | ARMv7 build/deployment evidence recorded; dependency/profile matrix remains to be finalized |
| ARMv7 cross-build | Demonstrated | Reproduce from a clean Git commit |
| rynasd runtime | Demonstrated on reference NAS | Add service, API, restart and resource tests |
| rynas-web runtime | Demonstrated on reference NAS | Add API and page-level regression tests |
| Authentication and dashboard | Initial success | Expand test coverage |
| Photos and Surveillance builds | Reported successful | Runtime and memory suitability remain unverified |
| Background workers | Not fully validated | Rebuild from clean target and verify each binary |
| Debian packaging | Initial build and package inspection demonstrated | Reproduce from a clean source commit before release |
| Resource baseline | Incomplete | Capture process-level idle and peak measurements |
| Security and destructive-operation review | Incomplete | Keep write operations gated |
| Git synchronization | Compatibility patch set committed and pushed | Commit `65af8ad2`; confirm remaining local build artifacts and documentation changes separately |
| Documentation | ARMv7 deployment, sanitized inventory/backup evidence and repository audit merged | Continue with runtime, reproducibility and release validation |

## Reference Hardware and Backup Evidence

- Hardware inventory report: [reference system inventory](../phase1/reference-system-inventory-report.md).
- Read-only collection procedure: [reference-system evidence checklist](../phase1/reference-system-evidence-checklist.md).
- System-recovery backup: [execution report](../backup/execution-report-2026-12.md) and [detailed backup report](../backup/reference-nas-backup-report.md).
- The backup contained 29 files and 9 compressed archives (approximately 378 MiB); 29/29 SHA256 checks and compressed-archive integrity checks were reported successful.
- The backup intentionally excluded data partition 4 and did not include Barebox/SPI flash. It is not a full-disk or user-data backup.
- Independent restore/boot rehearsal and a second independent copy remain pending.

## Git Reconciliation

The ARMv7 compatibility patch set previously staged in the Linux development worktree has now been committed and pushed.

- Branch: `legacy/armv7-foundation`
- Commit: `65af8ad2`
- Message: `fix(armv7): vendor compatible dependencies and normalize time APIs`
- Remote: `origin/legacy/armv7-foundation`
- Push result: successful
- Post-push working tree: clean and synchronized with origin

The commit contains 37 files, including the root and Backup Worker Cargo manifests and lockfiles, Files Worker and Photos source adjustments, and vendored `quanta 0.12.6` and `socket2 0.5.10` compatibility sources.

The user confirmed that the full Rynas ARMv7 build had already succeeded, target binaries had been generated and installed on the WD My Cloud Gen1, and the management panel was running. The commit now preserves the corresponding staged source changes in Git. The exact deployed binary hashes and a machine-readable build manifest have not yet been recorded; do not claim artifact-level provenance until those are captured.

No clean/rebuild cycle is required merely to repeat the already successful ARMv7 build. Any future build should be tied to a specific source commit and performed only when needed for a new release or regression investigation.

## Completion Rule

A work item is complete only when:
1. Its source change is committed.
2. The relevant test or validation result is recorded.
3. Its documentation matches the committed implementation.
4. Any known limitation is stated explicitly.
5. The GitHub branch contains the exact validated revision.
