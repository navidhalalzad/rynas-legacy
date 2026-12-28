# ARMv7 Compatibility Foundation

## Purpose

The `legacy/armv7-foundation` branch isolates the first set of portability
changes needed to build Rynas for the ARMv7 hard-float Linux target. It is
maintained on the personal fork and is not merged into the upstream
developer's repository.

This work started because the original project did not include this ARMv7
compatibility foundation. The intent is to make the target build reproducible
and to keep architecture-specific work reviewable.

## Baseline identity

| Item | Value |
|---|---|
| Fork | `navidhalalzad/rynas-legacy` |
| Upstream | `rylos/rynas` |
| Working branch | `legacy/armv7-foundation` |
| Baseline tag | `armv7-foundation-0.1` |
| Baseline commit | `9a5c77a343ff809361c0f5224951b18563f35ef9` |
| Commit subject | `feat(portability): establish ARMv7 compatibility foundation` |
| Rust target | `armv7-unknown-linux-gnueabihf` |

## Changes included in the baseline

### 1. Dependency compatibility patches

The repository vendors the following dependency versions under
`vendor/armv7-compat/` and redirects Cargo through `[patch.crates-io]`:

- `socket2 0.6.5`
- `nix 0.31.3`
- `filetime 0.2.29`

The patch set adjusts Linux time-related type conversions where the ARM32
time64 ABI can expose type-width mismatches (notably timeval/time-related
fields). The exact modifications are in the vendored source and should be
reviewed as source patches, not treated as upstream releases.

The full upstream crate source and license files are retained in the vendor
directories. When updating a vendored crate:

1. Record its exact upstream version and source revision.
2. Re-run the preparation script against that exact version.
3. Review the resulting diff; never blindly overwrite local patches.
4. Preserve and verify the upstream license and notices.
5. Run both ARMv7 and native-host checks after changing the patch set.

### 2. Repeatable preparation script

`scripts/prepare-armv7-compat.py` copies the pinned dependency sources from
the local Cargo registry into `vendor/armv7-compat/`, applies guarded text
replacements, and adds the Cargo patch section.

The script intentionally checks expected source snippets and match counts.
If a dependency version changes or source layout differs, it should stop
rather than silently apply a partial patch.

The script assumes the repository is located at
`~/rynas-legacy` and that the required crate versions already exist in the
user's Cargo registry. Review these assumptions before using it on another
machine. Do not run it over local vendor modifications without first
committing or backing them up.

### 3. Project source compatibility adjustments

The baseline modifies these project files:

- `crates/rynas-btrfs/src/restore.rs`
- `crates/rynas-files/src/fsops.rs`
- `crates/rynas-files/src/landlock.rs`
- `crates/rynas-files/src/transfer.rs`
- `crates/rynasd/src/restic_backup.rs`

The changes make time-related structures and integer conversions explicit
where the ARMv7 target's C ABI types differ from assumptions that compile on
the development host. See the baseline commit diff for the authoritative
line-by-line record.

### 4. Build configuration recorded for the baseline

The recorded cross-build environment used:

```sh
CARGO_BUILD_JOBS=4
CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_RUSTFLAGS='--cfg=libc_unstable_gnu_time_bits="64"'
```

The status report records the target directory as
`target/abi64-central`. Build flags and target-directory choices must be
verified against the current build host before being reused.

## What this checkpoint means

The baseline is a source-control and compatibility milestone. It preserves
the dependency patches and source adaptations as a reviewable commit and tag.

The accompanying status report records successful cross-compilation and
basic binary checks for the captured environment. Those results are evidence
for that specific build, not a blanket guarantee for all ARMv7 devices or
all Rynas features.

In particular, a successful build does not by itself prove:

- that every daemon subsystem works on the target;
- that systemd services install and start correctly;
- that storage operations are safe on real disks;
- that all optional features and plugins are available;
- that memory and CPU use are acceptable under realistic load;
- that the complete web UI and application workflows work end to end.

## Next engineering priorities

1. Re-run the preparation script from a clean Cargo cache or document the
   required cache inputs precisely.
2. Verify that native x86_64 builds and tests remain unaffected.
3. Reproduce the ARMv7 build from a clean checkout.
4. Capture compiler version, target linker, sysroot, libc and kernel details.
5. Test daemon startup and shutdown on the real device.
6. Exercise read-only and non-destructive workflows before any disk-writing
   operation.
7. Measure resident memory, peak memory, CPU and startup time on target.
8. Add automated CI coverage where a suitable ARMv7 runner or cross-build
   environment is available.

## Change discipline

- Keep ARMv7-specific work on `legacy/armv7-foundation` or a clearly named
  child branch.
- Do not commit directly to `main` for this workstream.
- Do not push to `rylos/rynas`.
- Never force-push or move `armv7-foundation-0.1`.
- Before rebasing or merging upstream changes, compare them and resolve
  conflicts deliberately.
- Record every test as PASS, FAIL, BLOCKED or NOT RUN, with command, date,
  target and relevant output.
