# Rynas ARMv7 Porting Status

**Last updated:** 2026-12-30  
**Rynas version:** 0.9.111  
**Status:** Successful full ARMv7 application build, Debian package assembly and initial on-device deployment demonstrated.

## Reference Platform

- Device: WD My Cloud Gen1
- CPU architecture: ARMv7 (32-bit ARM)
- ABI: ARM EABI5 hard-float (`armhf`)
- CPU: Dual-core ARM Cortex-A9
- Operating system: Debian GNU/Linux 13 (trixie)
- Kernel: Linux 6.18.66
- GLIBC: 2.41
- OpenSSL: 3.5.10
- OS-visible RAM: approximately 227 MiB

## Build Host

- Hostname: `rynas-build`
- OS: Debian GNU/Linux 13 (trixie), x86_64
- Rust: `rustc 1.101.0`
- LLVM bundled with Rust: 23.1.8
- Cross compiler: `arm-linux-gnueabihf-gcc`, Debian 14.2.0-19
- ARMHF cross libc development sysroot: `libc6-dev-armhf-cross 2.41-11cross1`
- Rust target: `armv7-unknown-linux-gnueabihf`
- Build parallelism: 4 jobs
- Main target directory: `target/armv7-repro-20261228`

## Completed Milestones

- Cross-compiled the main Rynas workspace for ARMv7 hard-float.
- Built the separate Files Worker and Backup Worker workspaces for the same target.
- Built the main WebAssembly UI and reported successful Photos and Surveillance UI builds.
- Produced the Rynas core, Photos and Surveillance ARMHF Debian packages.
- Inspected package metadata and contents and verified packaged executables byte-for-byte against the corresponding ARMHF build artifacts.
- Transferred and installed the packages on WD My Cloud Gen1.
- Confirmed `rynasd` and `rynas-web` running from package-owned executable paths.
- Confirmed authenticated dashboard access over HTTPS port 8443.

## Source and Compatibility Snapshot

The ARMv7 compatibility patch set is committed and pushed:

- Branch: `legacy/armv7-foundation`
- Commit: `65af8ad2`
- Message: `fix(armv7): vendor compatible dependencies and normalize time APIs`

The commit includes the vendored `quanta 0.12.6` and `socket2 0.5.10` sources, Cargo manifest/lockfile updates, Files Worker `timespec` changes and Photos syscall return conversion. Other ARMv7 compatibility sources already present in the branch include the local `nix` and `filetime` patches.

## Detailed Records

- [ARMv7 build and Debian packaging record](../armv7/build-and-packaging.md)
- [ARMv7 build and on-device validation report](../armv7/validation-report.md)
- [Deployed binary fingerprints and package ownership](../armv7/deployed-binary-fingerprints.md)
- [ARMv7 compatibility patch inventory](../architecture/armv7-compatibility-patches.md)

## Remaining Work

The successful build and initial deployment are established milestones. The remaining work is not to repeat them, but to complete the engineering record and broaden validation:

1. Preserve exact original build logs and any missing toolchain/sysroot details.
2. Complete source-to-binary provenance for the package and live executable hashes.
3. Record ELF header and ARM ABI attributes from the installed binaries.
4. Validate representative application features and optional plugin runtime behavior on the reference device.
5. Measure idle and peak memory, CPU, startup time and long-duration stability.
6. Record service restart and controlled reboot behavior.
7. Keep production/release readiness separate from the successful development deployment.

Do not describe the ARMv7 work as merely a feasibility experiment. The application build, package assembly and initial on-device management-panel deployment have been demonstrated. Do not describe the full product as production-ready until the remaining validation gates are complete.
