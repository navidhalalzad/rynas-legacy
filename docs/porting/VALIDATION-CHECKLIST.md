# ARMv7 Validation Checklist

Use this checklist for each significant ARMv7 portability change. Record the
date, commit SHA, host, target and actual command output in the project
work log or CI artifact. Do not convert an unexecuted check into a pass.

Status values:

- **PASS** — command completed successfully and evidence was saved.
- **FAIL** — command ran and exposed a failure.
- **BLOCKED** — could not run because a prerequisite was unavailable.
- **NOT RUN** — not attempted.

## A. Repository and patch integrity

- [ ] Confirm the current branch is `legacy/armv7-foundation`.
- [ ] Confirm the working tree is clean before starting a new task.
- [ ] Confirm the baseline tag still points to the baseline commit.
- [ ] Run `git diff --check`.
- [ ] Review all changes under `vendor/armv7-compat/`.
- [ ] Confirm Cargo resolves the intended patched crate versions.
- [ ] Confirm vendor license and notice files are present.
- [ ] Run the preparation script only from a clean or backed-up state.

Suggested commands:

```sh
git status --short
git branch --show-current
git show --no-patch --decorate armv7-foundation-0.1
git diff --check
cargo tree --target armv7-unknown-linux-gnueabihf -i socket2
cargo tree --target armv7-unknown-linux-gnueabihf -i nix
cargo tree --target armv7-unknown-linux-gnueabihf -i filetime
```

## B. Native-host regression checks

Run on the normal x86_64 development host:

- [ ] `cargo fmt --all -- --check`
- [ ] `cargo check` for the relevant workspace/packages.
- [ ] `cargo test` for affected crates.
- [ ] Build the relevant release binaries.
- [ ] Confirm Cargo.lock changes are expected and reviewed.

A successful ARM cross-build does not replace native regression testing.

## C. ARMv7 cross-build checks

On a cleanly provisioned cross-build host:

- [ ] Confirm target is installed:
  `rustup target list --installed`
- [ ] Confirm cross-linker and target sysroot are available.
- [ ] Record `rustc -Vv`, `cargo -V`, linker version and sysroot.
- [ ] Run `cargo check --target armv7-unknown-linux-gnueabihf -p rynasd`.
- [ ] Run `cargo build --release --target armv7-unknown-linux-gnueabihf -p rynasd`.
- [ ] Repeat for the other required workspace packages.
- [ ] Record any target-specific feature or cfg flags.
- [ ] Verify a clean checkout reproduces the build.

The baseline status report records a successful check and release build for
`rynasd`; rerun them after any change to confirm the result remains valid.

## D. Binary inspection

For each produced target binary:

- [x] Confirm ELF is 32-bit ARM.
- [x] Confirm EABI5 and hard-float ABI.
- [x] Confirm interpreter is appropriate for the target:
  `/lib/ld-linux-armhf.so.3`.
- [x] Inspect dynamic dependencies with target-aware `readelf` tools.
- [x] Confirm required GLIBC symbol versions exist on the target: maximum
  recorded requirement `GLIBC_2.39`; target provides glibc `2.41`.
- [x] Record binary size (42 MiB) and ELF Build ID; SHA256 still pending.

Useful commands:

```sh
file target/armv7-unknown-linux-gnueabihf/release/rynasd
readelf -h target/armv7-unknown-linux-gnueabihf/release/rynasd
readelf -l target/armv7-unknown-linux-gnueabihf/release/rynasd
readelf --version-info target/armv7-unknown-linux-gnueabihf/release/rynasd
sha256sum target/armv7-unknown-linux-gnueabihf/release/rynasd
```

Adjust the binary path to the actual Cargo target directory in use.

## E. Real-device checks (non-destructive first)

On the target ARMv7 device:

- [x] Record CPU architecture, kernel, userspace, libc and available RAM.
- [x] Verify dynamic loader and shared libraries; no missing libraries.
- [x] Run `rynasd --version`.
- [x] Run `rynasd --help`.
- [ ] Start the daemon in a controlled test environment.
- [ ] Verify logs, socket creation, permissions and clean shutdown.
- [ ] Verify systemd unit behavior only after manual execution is stable.
- [ ] Measure idle and peak memory and CPU.
- [ ] Exercise API health and authentication.
- [ ] Exercise file operations in a disposable test directory.
- [ ] Exercise storage discovery without modifying real disks.
- [ ] Test backup/restore only with disposable data and verified recovery.

Do not run destructive storage, RAID, partitioning, formatting or restore
operations against production disks as part of initial validation.

## F. Release readiness

Do not call the ARMv7 port release-ready until:

- [ ] A clean build is reproducible.
- [ ] Native-host regression tests pass.
- [ ] Target binary and ABI checks pass.
- [ ] Daemon startup, API and shutdown pass on target.
- [ ] Core file and storage workflows have been tested safely.
- [ ] Memory and performance are measured against device constraints.
- [ ] Known unsupported features are documented.
- [ ] Installation and rollback steps are documented.
- [ ] Artifacts and checksums are retained.

## Evidence record template

Copy this block for each validation run:

```text
Date/time:
Commit:
Branch:
Host:
Target device:
Rust version:
Cargo version:
Linker/sysroot:
Command:
Status: PASS | FAIL | BLOCKED | NOT RUN
Output/log location:
Notes:
```
