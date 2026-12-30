# GitHub Repository Audit and Consolidation Plan

**Audit date:** 2026-12-30  
**Scope:** Three repositories that make up the current WD My Cloud Gen1 / Rynas workstream  
**Coverage note:** This is a focused project-portfolio audit of the three repositories listed below. It is not a claim that every repository in the connected GitHub account has been inventoried.

## Executive Summary

The three repositories have distinct responsibilities and should remain separate:

1. `wdmycloud-gen1-debian13-hardware-validation` — independent real-hardware evidence, test procedures and recovery observations.
2. `wdmycloud-gen1-debian` — device-specific Debian firmware, kernel, installer, root filesystem and recovery implementation.
3. `rynas-legacy` — the NAS management product, shared Rust codebase, ARM compatibility work, packaging and application-level validation.

No repository deletion or archival is recommended. These repositories are complementary, not redundant. A future unified product repository may be created after the existing documentation and validation gates are closed, but it should not absorb or erase the history of the firmware and hardware-evidence repositories.

## 1. Repository Inventory

| Repository | Role | Current disposition |
|---|---|---|
| `wdmycloud-gen1-debian13-hardware-validation` | Independent evidence and hardware procedures | Retain as a standalone, versioned evidence repository. Rynas panel validation is now documented and merged. |
| `wdmycloud-gen1-debian` | WD My Cloud Gen1 platform firmware | Retain as the device-specific firmware project. The shared-default credential remediation and core documentation have been merged. |
| `rynas-legacy` | NAS management product and compatibility work | Retain as the primary product repository. Continue ARMv7 work on `legacy/armv7-foundation`; keep `main` separate until a deliberate upstream/product integration decision is made. |

## 2. Current GitHub Closeout Status

### Hardware Validation

- Rynas panel deployment report merged in PR #1.
- Main branch includes the Rynas 0.9.111 ARMv7 package ownership and live executable fingerprints.
- The report correctly distinguishes initial dashboard success from full feature, worker, resource and stability validation.
- Remaining hardware work includes restore/boot verification, SPI/Barebox backup assessment, sustained workload testing, peripheral tests and network reliability follow-up.

Repository: https://github.com/navidhalalzad/wdmycloud-gen1-debian13-hardware-validation

### Debian Firmware

- Security PR #1 was merged. The shared `mycloud` root and Samba password defaults were removed.
- The build now requires unique `ROOTPW` and `SMBPW` values and passes them only to the rootfs build container.
- A non-destructive credential-input regression test was added. It covers missing credentials, newline/carriage-return rejection and environment forwarding. It passed in an isolated test copy.
- Documentation PR #3 was merged. The README and project status now accurately describe the one-shot installer having been exercised on one device, the first-boot SSH defect and its manual repair, and the remaining fresh-image validation.
- Earlier documentation PR #2 was closed as superseded by PR #3.

Repository: https://github.com/navidhalalzad/wdmycloud-gen1-debian

**Still required before a firmware release:**
- Clean rootfs/full release build using disposable unique credentials.
- Inspect the generated image to confirm credential state and absence of shared defaults.
- Fresh-target first boot, root password change and Samba credential rotation.
- Fresh-image SSH host-key generation and reboot regression test.
- Full release checks, checksums and a release manifest.

The upstream SSH correction remains under review at https://github.com/frebergguru/wdmycloud-gen1-debian/pull/2. The live-device manual repair is evidence of recovery, not proof that a freshly rebuilt image passes the first-boot sequence.

### Rynas Legacy

- ARMv7 source compatibility changes were committed and pushed on `legacy/armv7-foundation` at source commit `65af8ad28d1f90d032101de05b88c18dbabb7247`.
- Rynas documentation PR #4 was merged into `legacy/armv7-foundation` as documentation closeout commit `85750aeb8a3190b8f572d1c9d1ec45262b36efd7`.
- Sanitized platform and backup evidence PR #5 was merged as commit `c44d9d719e81b0a37d8d44f18f75a97c4c58101c`.
- The merged documentation records the successful Rynas 0.9.111 ARMv7 hard-float build, ARMHF package assembly and initial on-device deployment.
- The deployed `rynasd` and `rynas-web` processes, package ownership and live executable fingerprints are recorded. The hashes identify the live bytes but do not by themselves prove full source-commit-to-binary provenance.
- PR #7 is the current repository-audit update; its merge remains pending.
- Older Rynas PR #1 was closed as superseded. It contains outdated status plus private hardware/network identifiers in its historical branch commits; it must not be merged. Its useful evidence was reintroduced in sanitized form through merged PR #5.
- Older Rynas PR #2 was closed as superseded by the current audit. Its earlier draft was based on an outdated commit.

Repository: https://github.com/navidhalalzad/rynas-legacy

**Still required before an ARMv7 release:**
- Complete and review PR #5 and this repository-audit update.
- Reconcile remaining source/build artifacts from the Linux build host and record the exact clean source revision for future builds.
- Validate background workers and representative feature flows on the reference NAS.
- Measure idle/peak RAM, CPU, startup time and long-duration stability.
- Complete security review of privileged and destructive operations.
- Complete a source-to-binary provenance manifest for any release candidate.

The successful ARMv7 build and initial dashboard deployment must not be repeated merely to recreate evidence already captured. New builds should be tied to a specific source commit and run only for reproducibility, regression or release validation.

## 3. Repository Boundaries

Keep the three repositories separate:

- **Hardware validation:** factual test evidence, reproducible procedures, sanitized logs, and device-specific validation results.
- **Debian firmware:** Barebox/boot integration, kernel, device tree, installer, recovery, base Debian and hardware-specific services.
- **Rynas Legacy:** shared NAS product code, hardware abstraction, compatibility profiles, feature selection, UI, application packaging and product documentation.

Rynas Legacy should consume validated platform facts and documented firmware interfaces. It should not copy the full firmware build tree into the product repository. Device-specific code should remain behind hardware adapters and reproducible platform definitions.

## 4. Hardware and Memory Profile Direction

The agreed product direction is one shared Rust codebase with build/package/runtime profiles rather than separate product forks:

- **Low-memory / Legacy:** includes the 128 MiB class; the WD My Cloud Gen1 ARMv7 device is the first validation target. Heavy features must be optional or excluded based on measured dependency and runtime costs.
- **Standard:** broader services where measured resource budgets permit.
- **Advanced:** full feature set where hardware, kernel and native dependencies support it.

Exact RAM boundaries and feature membership are not yet final. The profile matrix must be derived from per-binary dependency trees, Cargo features, native dependencies and measured runtime memory—not from workspace membership alone. See `docs/architecture/hardware-memory-profiles.md` and the dependency matrix.

ARMv5 remains a later target after ARMv7 is validated. It is not established by the current ARMv7 result.

## 5. Backup and Data-Safety Position

The existing backup is a system/boot recovery set, not a full-disk or user-data backup:

- 29 files were reported, including 9 compressed archives.
- Approximately 378 MiB was reported.
- 29/29 SHA256 checks and compressed-archive integrity checks were reported successful.
- The source disk was reported block-device read-only during imaging.
- Data partition 4 was intentionally excluded.
- Barebox/SPI flash and its environment were not captured.
- Independent restore/boot rehearsal and a second independent copy remain pending.

Do not describe the backup as a complete NAS backup. Do not overwrite or repair the original data partition as part of documentation closeout. Keep the original raw manifests and backup archives outside the public Git repository.

## 6. Consolidation Plan

The maintainer's selected order is:

1. Finish documentation and Git reconciliation in all three existing repositories.
2. Close or supersede stale pull requests and preserve the useful, sanitized evidence.
3. Complete the minimum safety, reproducibility and runtime validation gates.
4. Only then create a new, separate repository for the unified product direction.

The future repository should define the cross-hardware product architecture and compatibility contract. It should link to the existing firmware and hardware-validation repositories rather than importing their full histories or duplicating their source trees.

No new repository has been created as part of this audit.

## 7. Remaining Work Before Portfolio Closeout

### Priority 0 — Public documentation hygiene
- Complete review of the sanitized Rynas backup and inventory evidence in PR #5.
- Do not merge the stale Rynas PR #1; it is superseded.
- Keep internal IP addresses, disk serials, WWNs, filesystem UUIDs, MAC addresses, credentials and private backup paths out of public docs.
- Preserve original raw evidence and manifests in private storage.

### Priority 1 — Firmware release safety
- Run a clean firmware build with disposable unique credentials.
- Inspect generated rootfs and test credentials on a separate target.
- Validate fresh-image SSH host-key ordering and reboot persistence.
- Keep Linux 7.4 explicitly marked as untested on physical hardware.

### Priority 2 — Rynas ARMv7 validation
- Verify worker runtime behavior and selected core NAS workflows.
- Record process-level idle and peak memory/CPU measurements.
- Perform a controlled stability test.
- Complete source-to-binary provenance for release artifacts.
- Keep destructive storage actions gated until recovery and authorization requirements are met.

### Priority 3 — New product repository
- Create only after documentation PRs are merged and the minimum validation gate is accepted.
- Establish a compatibility matrix for ARMv7, ARMv5, ARM64 and legacy x86 without claiming untested targets.
- Define shared-core and hardware-adapter boundaries.
- Preserve attribution, upstream licenses and source history.
- Use English-only documentation, source comments, commit messages and PR descriptions.

## 8. Commit Message Conventions

- `fix(ssh): generate host keys before validating sshd`
- `fix(security): require unique firmware build credentials`
- `docs(armv7): record successful ARMv7 deployment`
- `docs(platform): add sanitized hardware and backup evidence`
- `build(armhf): improve reproducible cross-build checks`
- `test(armv7): validate worker runtime behavior`

## Final Recommendation

Keep all three repositories. Do not delete or archive any of them. The firmware and hardware-validation repositories are valuable platform/evidence assets; Rynas Legacy remains the product repository. Complete PR #5 and this audit update, then use the remaining validation gates to decide when the separate unified product repository is ready to begin.
