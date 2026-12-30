# ARMv7 Compatibility Patch Inventory

**Target:** ARMv7 hard-float (armhf)  
**Rynas version:** 0.9.111  
**Reference branch:** `legacy/armv7-foundation`  
**Source snapshot:** `65af8ad2`

## Purpose

This document records the targeted compatibility overrides required by the tested ARMv7 build. These overrides are part of the maintained source tree and must not exist only in a local Cargo registry cache or an undocumented build-server modification.

## Vendored Dependencies

| Crate | Version | Repository path | Reason |
|---|---:|---|---|
| `socket2` | 0.6.5 | `vendor/armv7-compat/socket2` | Shared local override for the newer dependency line |
| `socket2` | 0.5.10 | `vendor/armv7-compat/socket2-0.5.10` | Preserve compatibility for consumers requiring the 0.5 API line |
| `quanta` | 0.12.6 | `vendor/armv7-compat/quanta-0.12.6` | Local compatibility source used by the Backup Worker |

The root workspace patches crates.io to the local sources. The Backup Worker has its own manifest and lockfile and therefore explicitly references the vendored `quanta` source. Keep root and worker manifests/lockfiles consistent with their independent Cargo workspace boundaries.

## Source-Level Compatibility Adjustments

### Files Worker

The Files Worker initializes `libc::timespec` values through `Default::default()` and assigns `tv_sec` and `tv_nsec` fields explicitly in the affected `utimensat` call paths.

Affected source:
- `crates/rynas-files-worker/src/jobs/remote_jobs.rs`
- `crates/rynas-files-worker/src/jobs/worker.rs`

### Photos

The Photos thumbnail code explicitly converts the `libc::syscall(SYS_gettid)` return value into the expected integer type.

Affected source:
- `crates/rynas-photos/src/thumb.rs`

## Git Record

The compatibility set was committed and pushed:

- Commit: `65af8ad2`
- Message: `fix(armv7): vendor compatible dependencies and normalize time APIs`
- Files changed: 37
- Insertions: 11,006
- Deletions: 8

## Maintenance Rules

1. Do not edit vendored source without recording the upstream crate version and the reason for the local patch.
2. Keep the original upstream license and copyright notices.
3. Prefer a small, isolated compatibility patch over broad source changes.
4. Keep Cargo lockfiles committed for each independent workspace.
5. Do not replace one dependency version globally if the workspace requires multiple semver lines.
6. When updating a vendored crate, record the upstream release, local patch delta and regression evidence.
7. Do not remove a compatibility override solely because a newer compiler happens to build on x86_64; validate the ARMv7 target first.
8. Treat successful compilation, on-device startup and feature-level runtime tests as separate evidence levels.

## Validation Status

The user confirmed that the full Rynas ARMv7 build succeeded, target binaries were generated and installed on the WD My Cloud Gen1, and the management panel was running before this compatibility set was committed. The source set is now preserved in Git.

The exact binary hashes, build toolchain manifest and binary-to-commit provenance are still to be recorded. This document does not claim that every optional feature or worker has passed independent runtime testing.
