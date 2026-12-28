# Rynas ARMv7 Porting Status

## Target hardware

- Device: WD My Cloud Gen1
- Architecture: ARMv7l
- ABI: ARM EABI5 hard-float
- CPU: Dual-core ARMv7
- OS: Debian 13
- Kernel: 6.18.66
- GLIBC: 2.41
- OpenSSL: 3.5.10
- RAM: approximately 227 MiB

## Build environment

- Host: Debian 13 x86_64
- Target: armv7-unknown-linux-gnueabihf
- Branch: legacy/armv7-foundation

## Compatibility work

Vendored compatibility dependencies:

- socket2 0.6.5
- nix 0.31.3
- filetime 0.2.29

The patches address ARM32 time64 timeval type mismatches.

Project source compatibility changes:

- rynas-files/src/fsops.rs
- rynas-files/src/landlock.rs
- rynas-files/src/transfer.rs
- rynas-btrfs/src/restore.rs
- rynasd/src/restic_backup.rs

## Build configuration

The successful build used:

CARGO_BUILD_JOBS=4
CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_RUSTFLAGS='--cfg=libc_unstable_gnu_time_bits="64"'

Target directory:

target/abi64-central

Successful checks:

- cargo check --target armv7-unknown-linux-gnueabihf -p rynasd
- cargo build --release --target armv7-unknown-linux-gnueabihf -p rynasd

## Binary verification

- ELF: 32-bit ARM EABI5, hard-float
- Interpreter: /lib/ld-linux-armhf.so.3
- Required GLIBC versions: up to GLIBC_2.39
- Dynamic dependencies were resolved on WD My Cloud.
- rynasd --version succeeded.
- rynasd --help succeeded.

## Important limitation

This confirms cross-compilation, dynamic linking and basic
binary execution on the target device.

It does NOT yet confirm complete daemon operation,
systemd integration, memory behavior under load,
or all application features.

## Next steps

1. Make the compatibility preparation script portable and repeatable.
2. Verify x86_64 builds remain unaffected.
3. Verify ARMv7 release reproducibility.
4. Test daemon operation on WD My Cloud.
5. Test memory usage and service behavior.
6. Document installation and rollback procedures.
