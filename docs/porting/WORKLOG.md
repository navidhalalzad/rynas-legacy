# ARMv7 Porting Work Log

This log records durable milestones for the ARMv7 workstream. Add a new
dated section for each meaningful implementation or validation milestone.
Keep raw command output in an attached CI artifact or a clearly named
evidence file when practical.

## 2026-12-28 — Foundation 0.1 published

### Source-control milestone

- Fork: `navidhalalzad/rynas-legacy`
- Upstream project: `rylos/rynas`
- Work branch: `legacy/armv7-foundation`
- Baseline tag: `armv7-foundation-0.1`
- Baseline commit:
  `9a5c77a343ff809361c0f5224951b18563f35ef9`
- Commit subject:
  `feat(portability): establish ARMv7 compatibility foundation`

The baseline branch and tag were successfully pushed to the personal fork
using SSH. The branch was configured to track
`origin/legacy/armv7-foundation`. No push to the upstream repository was
performed.

### Implementation recorded in the baseline

- Added Cargo path patches for vendored `socket2 0.6.5`, `nix 0.31.3`
  and `filetime 0.2.29`.
- Added `scripts/prepare-armv7-compat.py` to prepare those compatibility
  sources from the local Cargo registry with guarded replacements.
- Added ARMv7-related portability adjustments in:
  - `crates/rynas-btrfs/src/restore.rs`
  - `crates/rynas-files/src/fsops.rs`
  - `crates/rynas-files/src/landlock.rs`
  - `crates/rynas-files/src/transfer.rs`
  - `crates/rynasd/src/restic_backup.rs`
- Added the initial technical status report at
  [ARMV7-STATUS.md](ARMV7-STATUS.md).

### Validation evidence already recorded

The initial status report records:

- Cross-target `cargo check` for `rynasd` on
  `armv7-unknown-linux-gnueabihf`.
- Cross-target release build for `rynasd`.
- ARM ELF / EABI5 hard-float binary inspection.
- Dynamic dependency resolution on the WD My Cloud target.
- Successful `rynasd --version` and `rynasd --help` invocations.

These are the results recorded for the baseline environment. Re-run them
from a clean checkout before treating them as independently reproduced.

### Not yet established

The baseline does not claim complete product support. The following remain
open until evidence is captured:

- Reproducible clean build on a fresh host.
- Native x86_64 regression suite after the portability changes.
- Full daemon lifecycle and systemd integration on the device.
- API and authentication end-to-end checks on ARMv7.
- Safe file and storage workflow tests on disposable data.
- Memory, CPU and performance measurements under realistic load.
- Packaging, install, upgrade and rollback validation.
- Feature-by-feature support matrix for the target device.

### Documentation added after the baseline

The following documentation files are maintained on the same work branch:

- [Documentation index](README.md)
- [Foundation notes](FOUNDATION.md)
- [Validation checklist](VALIDATION-CHECKLIST.md)
- [Git workflow](GIT-WORKFLOW.md)

The documentation commits are intentionally later than the immutable
`armv7-foundation-0.1` tag. The tag continues to identify the original
source foundation without these follow-up documentation commits.

## Future entry template

```markdown
## YYYY-MM-DD — Short milestone title

### Change
- What changed and why.

### Environment
- Host:
- Target:
- Branch and commit:

### Validation
- Command:
- Status: PASS | FAIL | BLOCKED | NOT RUN
- Evidence:

### Known limitations
- Remaining gaps or risks.

### Next steps
- Concrete follow-up work.
```

## 2026-12-28 — Reproducible ARMv7 release build and device CLI smoke test

### Build host

- Host OS: Debian 13, x86_64.
- Rust: 1.101.0; Cargo: 1.101.0.
- Installed targets: `x86_64-unknown-linux-gnu`,
  `armv7-unknown-linux-gnueabihf`.
- Build host resources at validation time: 15 GiB RAM, 16 logical CPUs.
- Work branch: `legacy/armv7-foundation`.
- Documentation checkpoint before this run: `1b8fcb43`.

### Reproduction command

A separate target directory was used to avoid reusing the earlier
`target/abi64-central` artifacts:

```sh
CARGO_BUILD_JOBS=4 \
CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_RUSTFLAGS='--cfg=libc_unstable_gnu_time_bits="64"' \
CARGO_TARGET_DIR="$HOME/rynas-legacy/target/armv7-repro-20261228" \
cargo build --release \
  --target armv7-unknown-linux-gnueabihf \
  -p rynasd
```

- Result: PASS.
- Profile: release (optimized).
- Reported build time: 29m 08s.
- Output: `target/armv7-repro-20261228/armv7-unknown-linux-gnueabihf/release/rynasd`.
- Binary size: 42 MiB.
- Build ID: `f0692edd54322690148b9b5014a7a371c173a056`.

The independently selected target directory produced the same ELF Build ID
as the earlier successful ARMv7 release build. This is strong evidence of
identical output for these two runs, but it is not yet a clean-room build
from an empty Cargo registry/cache.

### ELF inspection

- Result: PASS.
- ELF class: ELF32, little-endian.
- Machine: ARM.
- ABI: EABI5, hard-float.
- Type: PIE executable (DYN).
- Interpreter: `/lib/ld-linux-armhf.so.3`.
- Required GLIBC symbol versions: up to `GLIBC_2.39` (recorded for the
  earlier binary with the identical ELF Build ID); target glibc is 2.41.
- Dynamic dependencies: `libpam.so.0`, `libssl.so.3`,
  `libcrypto.so.3`, `libzstd.so.1`, `libsqlite3.so.0`,
  `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`.

### WD My Cloud Gen1 target environment

Device information captured from the target:

- Kernel: `6.18.66`, architecture: `armv7l`.
- Debian userspace: Debian 13.
- glibc: `2.41-12+deb13u6`.
- OpenSSL: `3.5.10`.
- CPU: 2 ARMv7 cores.
- RAM: approximately 227 MiB.
- Swap: approximately 488 MiB.

The tested binary's dynamic dependencies resolved on the device; `ldd`
reported no missing libraries. The test copy at `/tmp/rynasd-test`
successfully returned `rynasd 0.9.111` for `--version` and printed
its CLI help for `--help`.

The current reproduction has the same ELF Build ID as that tested copy,
which links the successful CLI smoke test to the reproduced artifact.

### Scope and remaining work

This milestone proves a reproducible release build in a separate target
directory, correct ARMv7 hard-float ELF metadata, target library resolution,
and basic CLI startup on the real device. It does not prove full daemon
operation.

Still open:

- Capture SHA256 of the reproduced binary and retain it with release evidence.
- Full `--dry-system` daemon startup, socket lifecycle and clean shutdown.
- API/authentication and systemd integration.
- Idle/peak RSS, CPU, startup time and memory-pressure measurements.
- Safe file/storage workflow tests using disposable paths/data.
- Native x86_64 regression tests and formatting check.
- Clean-room build from a fresh checkout with documented dependency cache.
- Packaging, install, upgrade and rollback validation.

## 2026-12-29 — Apply ARMv7 compatibility patches to isolated worker workspaces

### Cause
- The main workspace excludes `crates/rynas-files-worker` and
  `crates/rynas-backup-worker`; each has its own Cargo workspace and lockfile.
- Therefore the root `[patch.crates-io]` entries for `nix`, `socket2`,
  and `filetime` do not apply when either worker is built with
  `--manifest-path`.

### Change
- Added path patches in both worker manifests pointing to the existing
  root `vendor/armv7-compat/{nix,socket2,filetime}` sources.
- Updated both worker lockfiles to record these crates as path dependencies.
- No changes were made to the root daemon build or to upstream.

### Commits
- Files worker manifest: `1bebfd1a54e4867e6e7a111e490b08263ab9b1cb`
- Files worker lockfile: `6aaea0d000e6159a7c87ab598f115be6a6198c61`
- Backup worker manifest: `36d68c7b329fd947a2d04c6cd5d57b272404d02d`
- Backup worker lockfile: `3e83ffd28ce17db1d447dd59412fa2389efa541b`

### Validation
- Remote file read-back: PASS.
- ARMv7 worker compilation: NOT RUN yet.
- `quanta` appears in the Backup worker dependency graph; no compiler error
  for it has been established from the diagnostic output alone. Do not patch
  it unless the actual compiler output demonstrates an incompatibility.
- Full Debian packaging and installation remain NOT RUN.
