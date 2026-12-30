# ARMv7 Build and Debian Packaging Record

**Recorded:** 2026-12-30  
**Rynas version:** 0.9.111  
**Reference device:** WD My Cloud Gen1  
**Build host:** Debian 13 x86_64 (`rynas-build`)  
**Target:** `armv7-unknown-linux-gnueabihf`  
**Debian package architecture:** `armhf`

## 1. Purpose and Scope

This document records the successful ARMv7 cross-compilation, WebAssembly UI builds, Debian package assembly and deployment evidence for the Rynas 0.9.111 development port.

The process had two distinct stages:

1. Compile the Rust application and worker binaries for ARMv7 hard-float on the x86_64 build host.
2. Assemble Debian ARMHF packages from those already-built binaries and the previously generated UI assets.

The ARMHF packaging mode is deliberately a **prebuilt-artifact packaging path**. It does not compile Rust binaries. Do not confuse a successful `packaging/build-deb.sh --armhf` run with a Rust cross-compilation run.

The commands below are a historical build record and a reference for a future controlled rebuild. They are not instructions to repeat the completed build now.

## 2. Build Host and Cross Toolchain

| Component | Recorded value |
|---|---|
| Host OS | Debian GNU/Linux 13 (trixie) |
| Host architecture | x86_64 |
| Hostname | `rynas-build` |
| Rust compiler | `rustc 1.101.0` |
| Cargo | Rust toolchain 1.101.0 |
| LLVM bundled with Rust | 23.1.8 |
| Cross compiler | `arm-linux-gnueabihf-gcc` |
| Cross GCC package version | Debian 14.2.0-19 |
| ARMHF cross libc development sysroot | `libc6-dev-armhf-cross 2.41-11cross1` |
| Rust target | `armv7-unknown-linux-gnueabihf` |
| Build parallelism | `CARGO_BUILD_JOBS=4` |
| Main ARM target directory | `target/armv7-repro-20261228` |

The target is ARMv7 Linux with the GNU EABI hard-float ABI. It is not AArch64 and must not be described as ARM64.

The workspace declares edition 2024 and `rust-version = "1.90"`. The successful build host used Rust 1.101.0, which is newer than that declared minimum.

## 3. ARMv7 Rust Build

### 3.1 Target and compatibility configuration

The successful build used:

```sh
export CARGO_BUILD_JOBS=4
export CARGO_TARGET_DIR="$HOME/rynas-legacy/target/armv7-repro-20261228"
export CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_RUSTFLAGS='--cfg=libc_unstable_gnu_time_bits="64"'
```

The target-specific cfg enabled the GNU time64 compatibility path required by the ARM32 glibc environment. The compatibility source overrides are maintained in the repository under `vendor/armv7-compat/`; they must not be stored only in Cargo's local registry cache.

### 3.2 Main workspace packages

The initial daemon cross-build was completed successfully with the following command and environment:

```sh
CARGO_BUILD_JOBS=4 \
CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_RUSTFLAGS='--cfg=libc_unstable_gnu_time_bits="64"' \
CARGO_TARGET_DIR="$HOME/rynas-legacy/target/armv7-repro-20261228" \
cargo build --release \
  --target armv7-unknown-linux-gnueabihf \
  -p rynasd
```

The recorded completion time for this daemon build was 29 minutes and 8 seconds.

The later successful main-workspace build covered the application packages:

```sh
cargo build --release --locked \
  --target armv7-unknown-linux-gnueabihf \
  -p rynasd \
  -p rynas-web \
  -p rynas-photos \
  -p rynas-surveillance
```

The successful artifact inventory recorded the following release binaries:

| Binary | Size (bytes) |
|---|---:|
| `rynasd` | 44,639,392 |
| `rynas-web` | 5,644,352 |
| `rynasctl` | 3,214,820 |
| `rynas-btrbk-filter` | 789,860 |
| `rynas-rsync-helper` | 396,440 |
| `rynas-files-worker` | 7,023,984 |
| `rynas-backup-worker` | 15,209,272 |
| `rynas-photosd` | 18,437,224 |
| `rynas-surveillanced` | 7,612,404 |

The recorded binary inspection identified the outputs as ELF32 ARM EABI5 hard-float executables using the ARMHF dynamic loader `/lib/ld-linux-armhf.so.3`. These are build-artifact observations; the NAS-side package metadata independently confirms the installed package architecture as `armhf`.

The main ARMv7 target output directory was:

```text
target/armv7-repro-20261228/armv7-unknown-linux-gnueabihf/release/
```

### 3.3 Independent worker workspaces

The Files and Backup workers have independent Cargo manifests and lockfiles. They must be built using their own manifest paths and `--locked`:

```sh
cargo build --release --locked \
  --target armv7-unknown-linux-gnueabihf \
  --manifest-path crates/rynas-files-worker/Cargo.toml

cargo build --release --locked \
  --target armv7-unknown-linux-gnueabihf \
  --manifest-path crates/rynas-backup-worker/Cargo.toml
```

Both used the same `CARGO_TARGET_DIR` shown above. The worker outputs were placed in the target triple's `release/` directory.

Do not run `cargo clean -p` as a substitute for handling these independent workspaces: their separate manifests and lockfiles are intentional.

## 4. WebAssembly UI Builds

The main UI was built from `crates/rynas-ui` using Trunk 0.22.0, the `wasm32-unknown-unknown` target and Binaryen `wasm-opt` version 131:

```sh
cd crates/rynas-ui

TRUNK_TOOLS_WASM_OPT=version_131 \
CARGO_BUILD_JOBS=4 \
CARGO_TARGET_DIR="$HOME/rynas-legacy/target/wasm-ui" \
trunk build --release
```

The recorded main UI output was approximately 16 MB in `dist/`, with the WebAssembly module approximately 11 MB.

The Photos and Surveillance UI bundles were also reported as successfully built. Their package staging paths are:

- `crates/rynas-photos-ui/dist`
- `crates/rynas-surveillance-ui/dist`

Each plugin UI provides an `entry.txt` file identifying its hashed entry module. The package script expects these prebuilt UI directories to exist when it is run without `--build-ui`.

Exact historical Trunk and wasm-opt invocations for the two plugin UI builds were not preserved in the available command transcript. Do not invent their tool versions or claim a separately recorded build command beyond the successful build result.

## 5. ARMHF Debian Package Assembly

### 5.1 Packaging mode

The repository's `packaging/build-deb.sh --armhf` mode consumes the already-built ARMHF binaries from:

```text
target/armv7-repro-20261228/armv7-unknown-linux-gnueabihf/release/
```

The script's default ARMHF target directory is `target/armv7-repro-20261228`. It can be overridden with `RYNAS_ARMHF_TARGET_DIR`.

The ARMHF mode:

- Does not invoke `cargo build` for the Rust binaries.
- Requires the prebuilt release directory, `readelf`, `dpkg-architecture` and the ARMHF Debian multiarch metadata/libraries used by `dpkg-shlibdeps`.
- Checks the expected executable set for ARM ELF and hard-float ABI.
- Uses `cargo deb --no-build --no-strip` to assemble packages.
- Extracts each package and compares packaged executable bytes with the prebuilt ARMHF artifacts.
- Verifies the package architecture is `armhf`.
- Produces the core Rynas package and separate Photos and Surveillance plugin packages.

The recorded packaging mode was equivalent to:

```sh
RYNAS_ARMHF_TARGET_DIR="$HOME/rynas-legacy/target/armv7-repro-20261228" \
  packaging/build-deb.sh --armhf
```

The script's ARMHF output directory is `target/debian-armhf/`.

### 5.2 Package outputs

The following three packages were successfully produced and inspected:

| Package | Size (bytes) | Debian architecture |
|---|---:|---|
| `rynas_0.9.111-1_armhf.deb` | 35,986,276 | armhf |
| `rynas-photos_0.9.111-1_armhf.deb` | 12,248,960 | armhf |
| `rynas-surveillance_0.9.111-1_armhf.deb` | 5,560,072 | armhf |

Package metadata and contents were inspected with `dpkg-deb -f` and `dpkg-deb -c`. The packaging validation also compared the executable files extracted from each package against the corresponding ARMHF build artifacts byte-for-byte.

### 5.3 Package SHA-256

| Package | SHA-256 |
|---|---|
| `rynas_0.9.111-1_armhf.deb` | `010b2906595f860ddda81ee946a0667cce2f3378cf6ead62f0e01839c3bf9bce` |
| `rynas-photos_0.9.111-1_armhf.deb` | `4c3ad562f554a355d85ecf64bf51a1e93ad43e58274dce46fbaf107fa8cedf31` |
| `rynas-surveillance_0.9.111-1_armhf.deb` | `2b2519fa921ab4372d183bccd13c0ad5e1821927756b675a0a4e6a3896a3fc2f` |

These hashes identify the package files recorded during the 2026-12-29 packaging session. They are distinct from the hashes of the live executables captured on the NAS on 2026-12-30.

## 6. Deployment Evidence on WD My Cloud Gen1

The packages were transferred to the WD My Cloud Gen1 and installed. The NAS package database later confirmed:

```text
rynas 0.9.111-1 armhf
```

Both live executable paths were reported as owned by this package:

- `/usr/libexec/rynas/rynasd`
- `/usr/libexec/rynas/rynas-web`

The daemon and web service were running, and the maintainer confirmed successful authentication and dashboard access over HTTPS port 8443.

The exact package installation command was not preserved in the available transcript and is intentionally not reconstructed here.

## 7. Live Binary Fingerprints

See [Deployed ARMv7 Binary Fingerprints](deployed-binary-fingerprints.md) for the exact hashes of the running `rynasd` and `rynas-web` executables and their runtime command lines.

The package hashes, live executable hashes and source commit are separate pieces of evidence. A cryptographically verified mapping from the deployed binaries to a particular source commit has not yet been established.

## 8. Source Snapshot

The compatibility source set was committed and pushed to:

- Branch: `legacy/armv7-foundation`
- Commit: `65af8ad2`
- Message: `fix(armv7): vendor compatible dependencies and normalize time APIs`

This commit contains the vendored `quanta 0.12.6` and `socket2 0.5.10` sources, manifest and lockfile updates, Files Worker time initialization changes and Photos syscall return conversion.

The deployed package and executable fingerprints were recorded separately. Do not claim that their source provenance is proven by the commit identifier alone.

## 9. Outstanding Evidence and Follow-up

The following are documentation/provenance or additional validation tasks, not reasons to repeat the already successful build:

- Preserve the original full build logs and exact final command transcript, if available.
- Record the full compiler/linker configuration and sysroot metadata from the successful session.
- Record exact Trunk/wasm-opt versions for the Photos and Surveillance UI builds if their logs are available.
- Preserve the package build log and the package-to-source artifact manifest.
- Capture ELF headers and ARM attributes from the installed NAS binaries when a suitable inspection tool is available.
- Record service restart/reboot, representative feature, resource and stability tests separately.

Do not rebuild or reinstall the current NAS deployment solely to fill documentation gaps. Any future rebuild must be tied to a new explicit validation or release objective.
