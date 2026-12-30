# ARMv7 Build and On-Device Validation Report

**Report date:** 2026-12-30  
**Project:** Rynas Legacy  
**Rynas upstream version:** 0.9.111  
**Reference device:** WD My Cloud Gen1  
**Target:** ARMv7, ARM hard-float (armhf), Debian GNU/Linux 13 (trixie)  
**Reference kernel:** Linux 6.18.66  
**Memory:** approximately 227 MiB OS-visible RAM

## 1. Executive Summary

Rynas 0.9.111 has been successfully cross-built for the ARMv7 hard-float target. The `rynasd` and `rynas-web` application components were built, and the Photos and Surveillance application components were also reported as successfully built.

The web management panel was subsequently deployed to the WD My Cloud Gen1 reference NAS. The `rynasd` and `rynas-web` services were started on the NAS, and an authenticated login and dashboard load were confirmed over HTTPS on port 8443.

This is a meaningful milestone: ARMv7 support is no longer only a feasibility hypothesis. It is an experimentally demonstrated build and on-device startup result for the tested components.

It does **not** establish complete product readiness, full feature compatibility, long-duration stability, production security, or acceptable resource usage under peak load. Those require separate, reproducible tests.

## 1.1 Engineering Contribution and Attribution

**ARMv7 compatibility engineering and reference-device deployment: Navid Halalzad.**

The ARMv7 enablement work recorded in this report was carried out by **Navid Halalzad** on top of the existing Rynas codebase. The contribution includes the ARMv7 hard-float compatibility investigation, targeted dependency and application-source adaptations, the successful cross-build of Rynas 0.9.111, ARMHF package assembly and inspection, and deployment of the core management stack to the WD My Cloud Gen1 reference device. The device subsequently ran `rynasd` and `rynas-web`, and an authenticated HTTPS dashboard session was confirmed.

The committed compatibility work includes the vendored `quanta 0.12.6` and `socket2 0.5.10` sources, Cargo manifest and lockfile updates, Files Worker `timespec` initialization adjustments, and the Photos `SYS_gettid` return conversion. The source change set is recorded in commit [`65af8ad2`](https://github.com/navidhalalzad/rynas-legacy/commit/65af8ad28d1f90d032101de05b88c18dbabb7247) on `legacy/armv7-foundation`.

This attribution recognizes the engineering and validation work performed for this ARMv7 target. It does **not** claim that Navid Halalzad created the original Rynas project, owns its pre-existing source code, or authored upstream features. The original Rynas project and its upstream maintainers retain their respective authorship and rights; this repository documents a downstream compatibility and hardware-enablement effort. No claim of being the first person worldwide to run Rynas on ARMv7 is made by this report.

## 2. Reference Platform

| Property | Recorded value |
|---|---|
| Device | WD My Cloud Gen1 (2013, single-bay) |
| SoC family | Mindspeed Comcerto 2000 / Freescale LS1024A |
| CPU | Dual-core ARM Cortex-A9 |
| CPU architecture | ARMv7 |
| ABI | armhf (hard-float) |
| Operating system | Debian GNU/Linux 13 (trixie) |
| Kernel | Linux 6.18.66 |
| OS-visible memory | Approximately 227 MiB |
| Build target | ARMv7 hard-float |

The memory value is the total OS-visible RAM, not a promise that the complete product has sufficient free memory for every optional module or workload.

## 3. Build Evidence

The ARMv7 work used Rynas version 0.9.111 and the ARM hard-float target.

Reported successful application builds:

- `rynasd`
- `rynas-web`
- `rynas-photos`
- `rynas-surveillance`

Four dependency-tree reports were captured for the main backend and web components:

- `armv7-rynasd-normal.txt`
- `armv7-rynasd-features.txt`
- `armv7-rynas-web-normal.txt`
- `armv7-rynas-web-features.txt`

These files describe dependency resolution and enabled feature graphs. They are supporting build-analysis artifacts; they are not substitutes for compiler logs, binary inspection, runtime tests, or hardware test reports. Preserve the original reports unchanged and publish sanitized copies only if they contain no local usernames, private paths, or other identifying details.

## 4. Compatibility Work Recorded

The ARMv7 port required targeted compatibility work in the dependency graph and application code. The work recorded during the 0.9.111 effort includes:

- Compatibility handling for `socket2` versions 0.5.10 and 0.6.5.
- A vendored compatibility copy of `quanta` 0.12.6.
- ARM/Linux compatibility adjustments involving `libc::timespec`.
- An explicit `libc::syscall(SYS_gettid)` conversion in the Photos-related code path.

These are compatibility patches, not evidence that every dependency or feature in the upstream workspace is supported on ARMv7. Each patch must remain traceable, documented, and covered by the narrowest practical regression test.

## 5. On-Device Deployment Evidence

The following on-device milestone was reported on 2026-12-29:

- The Rynas web management stack was deployed on the WD My Cloud Gen1.
- `rynasd` started on the NAS.
- `rynas-web` started on the NAS.
- HTTPS access to the management interface on port 8443 succeeded.
- Authentication succeeded.
- The dashboard loaded successfully.

The public report intentionally omits the private IP address, account details, credentials, certificates, and other local network identifiers.

This evidence demonstrates service startup and an initial authenticated dashboard session. It does not yet prove every dashboard page, API endpoint, background worker, storage action, or optional application works correctly on the target device.

## 6. Build, Startup, and Feature Support Are Separate Claims

Use the following evidence levels consistently:

| Level | Meaning | Current result |
|---|---|---|
| Dependency resolution | Cargo resolves the target dependency graph | Captured for rynasd and rynas-web |
| Cross-compilation | Target binaries compile successfully | Reported successful for rynasd, rynas-web, Photos and Surveillance |
| Deployment | Artifacts are transferred and installed on the NAS | Completed for the web management stack |
| Process startup | Required services start on the target | rynasd and rynas-web started |
| Authentication and UI | A user can log in and load the dashboard | Confirmed |
| Feature validation | Individual product features behave correctly | Incomplete |
| Stability and resource validation | Memory, CPU, restart, load and endurance behavior are measured | Incomplete |
| Release readiness | Reproducible clean build, security review, regression suite and recovery validation pass | Not established |

Do not promote a claim to a higher evidence level without the corresponding test artifact.

## 7. Source Snapshot and Git Record

The ARMv7 compatibility source changes have been committed and pushed to the development branch:

- Branch: `legacy/armv7-foundation`
- Commit: `65af8ad2`
- Commit message: `fix(armv7): vendor compatible dependencies and normalize time APIs`
- Remote synchronization: successful; the Linux worktree was clean after push.

This commit contains the vendored `quanta 0.12.6` and `socket2 0.5.10` compatibility sources, Cargo manifest and lockfile updates, Files Worker `timespec` initialization changes, and the Photos `SYS_gettid` return conversion. The user confirms that the full ARMv7 build and NAS deployment had already succeeded with this source work staged in the development worktree. Live executable fingerprints have now been captured from the running NAS processes. See [Deployed ARMv7 Binary Fingerprint Manifest](deployed-binary-fingerprints.md). The fingerprints identify the running executable bytes, but a source-commit-to-binary mapping is still unverified.

## 8. Known Work Remaining

### 8.1 Source and Git integrity

- Complete ELF/ABI and package-owner inspection for the already-running binaries.
- Keep future source changes and generated artifacts clearly separated in Git.
- Preserve the exact Cargo manifests, lockfile, vendored sources and compatibility patches used for the successful build.
- Complete binary-to-source provenance when original build outputs or a trusted build manifest are available.
- Record the build commit SHA and artifact hashes.
- Remove accidental local paths and private identifiers from public reports.

### 8.2 Reproducible builds

- Preserve the original successful build logs and environment metadata where available. A clean rebuild is a future reproducibility task for a release or regression investigation, not a prerequisite to re-prove the already successful deployment.
- Record the Rust toolchain, target triple, linker, sysroot, native libraries and build flags.
- Capture complete compiler output and exit codes.
- Verify that the expected target binaries are ARM EABI5 / ARM hard-float and do not depend on unavailable host libraries.
- Map the recorded live executable fingerprints to original build artifacts or a trusted build manifest when that evidence is available.

### 8.3 Runtime validation

- Record service unit files, users, permissions, environment and startup ordering.
- Verify API health and representative authenticated API requests.
- Exercise the dashboard pages that are in the initial ARMv7 scope.
- Test restart, reboot, failure recovery and log behavior.
- Validate storage inspection and other read-only operations before enabling write operations.
- Test optional Photos and Surveillance components separately; successful compilation does not establish that they should be enabled on a 227 MiB system.

### 8.4 Resource and stability validation

- Capture idle and peak memory for each process.
- Record CPU use, thread count, process count and startup time.
- Observe OOM events, swap activity and journal errors.
- Run a controlled endurance test and record the duration and workload.
- Compare results with the documented reference baseline.

## 9. Safety Boundaries

Until the corresponding tests are complete:

- Treat the current ARMv7 deployment as a development validation system, not a production release.
- Keep destructive storage operations disabled.
- Do not run stress tests during recovery or disk-repair operations.
- Do not publish private NAS addresses, credentials, host keys, disk serials or backup paths.
- Keep independent backups before any operation that changes boot, storage, filesystem or network configuration.

## 10. Current Conclusion

Rynas 0.9.111 has passed an important ARMv7 milestone: successful builds of the recorded application components and successful on-device startup of the daemon and web service, followed by an authenticated dashboard session.

The next objective is not to claim broad ARMv7 support prematurely. It is to make the successful result reproducible from Git, publish complete English documentation, and close the remaining runtime, security, resource and stability validation work.

**Status:** ARMv7 build demonstrated; web management stack demonstrated on the reference NAS; full feature and release validation pending.
