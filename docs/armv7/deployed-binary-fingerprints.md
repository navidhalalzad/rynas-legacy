# Deployed ARMv7 Binary Fingerprint Manifest

**Observation date:** 2026-12-30  
**Device:** WD My Cloud Gen1  
**Operating system:** Debian GNU/Linux 13 (trixie), armhf  
**Rynas release line:** 0.9.111  
**Observation method:** SHA-256 calculated from the live process executable through `/proc/<pid>/exe`.

## Running Processes

| Component | PID at observation | Executable path | SHA-256 |
|---|---:|---|---|
| `rynasd` | 280 | `/usr/libexec/rynas/rynasd` | `709c4217a4aab9194f650a465f20913a875b2b9ed17947b05768ab0e0f6e825f` |
| `rynas-web` | 370 | `/usr/libexec/rynas/rynas-web` | `dc896e02b889f94d687a4a0366cedcac10f624e890a24d01cb0f4e0cd1e3dce2` |

PIDs are transient process identifiers and are recorded only as observation context. They are not stable identifiers for a release.

## Runtime Command Lines

### rynasd

```text
/usr/libexec/rynas/rynasd --socket /run/rynas/rynasd.sock --state-dir /var/lib/rynas
```

### rynas-web

```text
/usr/libexec/rynas/rynas-web --listen auto --tls-listen [::]:8443 --ui-dir /usr/share/rynas/ui --rynasd-socket /run/rynas/rynasd.sock
```

## Debian Package Ownership

The NAS package database reports that both executable paths are owned by the same Debian package:

| Package | Version | Architecture |
|---|---|---|
| `rynas` | `0.9.111-1` | `armhf` |

This confirms that the running daemon and web executable are installed as part of the `rynas` ARMHF Debian package, rather than as untracked standalone files.

## ELF Metadata Status

The `readelf` utility was not installed on the NAS at the time of inspection. Therefore ELF class, machine, EABI and VFP calling-convention attributes have not yet been independently recorded from the installed executables. The Debian package architecture is `armhf`, but it is not a substitute for recording the ELF header and ARM attributes.

## What This Evidence Establishes

- Both processes were running on the NAS when inspected.
- The executable paths and process command lines were read from the live process table.
- SHA-256 fingerprints were calculated from the live executable objects exposed through `/proc/<pid>/exe`.
- The Rynas management web service was configured to listen with TLS on port 8443 and to communicate with `rynasd` through the Unix socket shown above.

The process inspection complements the maintainer's confirmation that the management panel was operational and that authentication and dashboard access had succeeded.

## Provenance Limitations

These fingerprints identify the exact executable bytes observed at runtime. They do **not**, by themselves, prove which source commit, build invocation, Rust toolchain, or package produced those bytes.

The ARMv7 compatibility source snapshot is recorded separately as commit `65af8ad2` on `legacy/armv7-foundation`. A cryptographic source-to-binary mapping still requires a trusted build manifest or archived build outputs whose hashes match the deployed fingerprints.

Do not claim that the two hashes are proven outputs of commit `65af8ad2` until that mapping has been verified. No rebuild is required merely to record these already-running binaries.

## Remaining Read-Only Metadata

The following metadata has not yet been captured:

- ELF class, machine, EABI and floating-point ABI attributes.
- Package ownership and installed package version, if these binaries are package-managed.
- Rust compiler version and exact build flags used for the deployed artifacts.
- Build-time source revision and build artifact hashes from the original build output.

These can be collected without stopping services, replacing binaries, or rebuilding Rynas.
