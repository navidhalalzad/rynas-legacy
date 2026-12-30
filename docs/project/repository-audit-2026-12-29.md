# GitHub Repository Audit and Consolidation Plan

**Audit date:** 2026-12-29  
**Account:** navidhalalzad  
**Scope:** Repositories visible to the connected GitHub account at the time of review

## Executive Summary

Three repositories are currently visible to the connected account. They serve different purposes and should remain separate:

1. `wdmycloud-gen1-debian13-hardware-validation` — independent real-hardware validation evidence and recovery tooling.
2. `wdmycloud-gen1-debian` — the WD My Cloud Gen1 Debian firmware, kernel, installer, root filesystem and recovery implementation.
3. `rynas-legacy` — the long-term NAS management product and compatibility work.

No repository deletion or archival is recommended by this audit. The repositories are complementary, not redundant.

## Repository Inventory

| Repository | Current state | Recommendation |
|---|---|---|
| `wdmycloud-gen1-debian13-hardware-validation` | Public, `main`, release `v1.0.0`, no open pull requests, no open issues | Keep as a completed, versioned validation report. Preserve its outstanding hardware checklist as explicit follow-up work; do not describe every hardware experiment as complete. |
| `wdmycloud-gen1-debian` | Public fork, `main` plus `fix/ssh-first-boot-hostkeys` | Keep as the device-specific firmware project. Preserve upstream history and attribution. |
| `rynas-legacy` | Public; `main`, `legacy/armv7-foundation`, and a documentation branch; one open Draft PR | Keep as the primary product repository. Keep `main` stable and continue ARMv7 work on the dedicated feature branch. |

## Repository 1: Hardware Validation

The repository has a published `v1.0.0` release and a single `main` branch. Its documentation records successful installation, normal boot, network recovery, SSH repair and a range of hardware observations.

The release is complete as an independently published validation report. The checklist correctly retains additional work that has not been independently demonstrated, including restore/boot verification, SPI backup, sustained workload testing and further peripheral tests.

**Disposition:** Retain as a standalone evidence repository. Do not merge its complete contents into the product repository. Link to it from Rynas Legacy and the firmware repository where relevant.

## Repository 2: Debian Gen1 Firmware

The repository contains the device-specific build pipeline: kernel and patch series, boot scripts, installer, initramfs, Debian root filesystem, Samba configuration, recovery tools and release checks.

The branch `fix/ssh-first-boot-hostkeys` contains one focused change to SSH startup ordering. Upstream PR #2 is open and has no recorded review yet:

- https://github.com/frebergguru/wdmycloud-gen1-debian/pull/2
- Change: generate missing host keys before validating the SSH daemon configuration.
- Hardware evidence exists for repairing SSH on the running device. A fresh installation using the patched image remains to be demonstrated.

### Security blocker

The current root filesystem build script supplies a known default Samba password unless overridden. The Samba account is created with that password, and the share is writable with root-level file ownership. The root account is configured to require a password change on first login, but the Samba account does not have an equivalent forced-change mechanism.

Before distributing images or deploying this firmware on a company network:
1. Remove the fixed Samba password default.
2. Require an explicit per-build secret or implement a secure first-boot credential enrollment flow.
3. Ensure generated credentials are not printed into public build logs or committed to the repository.
4. Review the initial root credential and first-boot access path.
5. Test the final provisioning flow on a disposable device or image.

**Disposition:** Keep the fork. Do not merge the SSH patch into upstream on the user's behalf; upstream review and a fresh-image validation remain outstanding. A separate Draft remediation PR has been prepared to remove the shared default credentials: https://github.com/navidhalalzad/wdmycloud-gen1-debian/pull/1. The firmware repository has Issues disabled, so the security blocker could not be recorded as a GitHub issue; it is tracked in that Draft PR and this audit.

## Repository 3: Rynas Legacy

The repository has three relevant branches:
- `main` — upstream-derived baseline.
- `legacy/armv7-foundation` — active ARMv7 development branch.
- `docs/armv7-status-and-recovery-2026-12-28` — documentation-only Draft PR branch.

The active ARMv7 branch is at `a2cf67f4b183af3bc6a851955d79e628e8102224` at audit time. Recent commits include worker compatibility changes, vendored compatibility crates, ARMHF packaging support and Debian Trixie OpenSSL package-name corrections.

The latest commit has no reported check runs and its commit status is pending with no status entries. This is not evidence of a passing build. The GitHub review cannot inspect uncommitted files in the maintainer's external build VM; those changes must be committed or otherwise made available before the repository can be considered fully audited.

### Documentation PR #1

Draft PR #1 contains useful work:
- Hardware and memory profile strategy.
- Reference-system inventory and read-only evidence checklist.
- System-recovery backup record and limitations.
- Project status and roadmap corrections.

However, its status narrative still describes the ARMv7 build as not started, while the active branch now contains ARMHF compatibility and packaging work. The documentation must be reconciled with the actual branch state before merge.

The PR branch also contains hardware identifiers and internal backup-network details in its documentation history. Redact those values and review the branch history before merging. Editing only the latest file versions does not remove values from earlier commits.

**Disposition:** Keep the PR in Draft until documentation is synchronized, sensitive identifiers are redacted, and the branch history is reviewed. Do not merge it into `main`; its intended base is `legacy/armv7-foundation`.

## Updated Execution Order (2026-12-30)

The maintainer has chosen to finish documentation and Git reconciliation in all three existing repositories before creating any new unified repository. No new repository should be created during this phase.

Documentation pull requests now in preparation:

- Rynas Legacy ARMv7 status and deployment documentation: https://github.com/navidhalalzad/rynas-legacy/pull/3
- Debian Gen1 firmware architecture, status and security documentation: https://github.com/navidhalalzad/wdmycloud-gen1-debian/pull/2
- Hardware validation update for the Rynas panel deployment: https://github.com/navidhalalzad/wdmycloud-gen1-debian13-hardware-validation/pull/1

Existing work remains open:
- Rynas PR #1 contains recovery and inventory documentation, but its branch includes internal network addresses in current file versions and requires sanitization. Its history also requires review before any merge.
- Rynas PR #2 contains this repository audit and consolidation plan.
- Firmware PR #1 contains the unique-credential remediation. It must pass a clean full build and fresh-image test before merge.
- Upstream SSH PR #2 remains awaiting upstream review and fresh-image first-boot validation.

## Documentation Completion Gate

Do not create a new unified repository until:

1. All three existing repositories have complete English README and documentation indexes.
2. Project status, architecture, build, install, recovery, security and validation documents agree with the actual implementation.
3. All completed and pending tests are distinguished explicitly.
4. Every local source change is reconciled with Git and tied to a validated build revision.
5. Existing pull requests are merged, superseded or explicitly retained with a documented reason.
6. Public documentation and branch history have been reviewed for private addresses, serials, credentials, host keys and local paths.

Only after this gate is met should the maintainer create a new repository and begin the unified project.

## Consolidation Architecture

Keep the three repositories separate, with explicit ownership boundaries:

- **Hardware validation repository:** factual test evidence, reproducible procedures, sanitized logs, and device-specific validation results.
- **Debian firmware repository:** boot chain, kernel, device tree, root filesystem, installer, recovery and hardware enablement.
- **Rynas Legacy repository:** shared NAS product code, hardware abstraction, compatibility profiles, feature selection, UI, packaging and product documentation.

Rynas Legacy should consume validated platform facts and documented firmware interfaces; it should not absorb a second copy of the complete firmware build tree. Device-specific code should be isolated behind hardware adapters and reproducible platform definitions.

## Required Work Before Declaring the Portfolio Clean

### Priority 0 — Security and publication hygiene
- Remove the fixed Samba credential default from the firmware build.
- Redact internal network and hardware identifiers from the Rynas documentation PR.
- Review historical commits in the public documentation branch; rewrite history or restrict visibility if necessary.

### Priority 1 — Close existing contributions
- Obtain upstream review of firmware PR #2.
- Validate SSH startup on a fresh patched image using a safe test target.
- Reconcile Rynas PR #1 with the current ARMv7 branch and keep it Draft until safe to merge.

### Priority 2 — Rynas build evidence
- Capture the exact upstream base commit and compatibility patch inventory.
- Commit all pending ARMv7 work from the external build VM.
- Add a reproducible ARMHF build and smoke-test workflow.
- Record build logs, artifact hashes, target architecture and runtime results.
- Do not claim ARMv7 runtime support until the actual device tests pass.

### Priority 3 — Ongoing project governance
- Keep `main` stable.
- Use focused branches and English-only commit messages.
- Link related repositories rather than duplicating their full contents.
- Keep unverified tasks explicitly marked as pending.
- Archive or delete repositories only after their contents, history, releases and external references have been preserved and reviewed.

## Suggested Commit Message Conventions

- `fix(ssh): generate host keys before validating sshd`
- `fix(security): remove shared default Samba credentials`
- `docs(armv7): reconcile project status with build evidence`
- `build(armhf): fix Debian Trixie dependency detection`
- `test(armv7): add reproducible cross-build smoke tests`
- `docs(platform): define hardware and memory profiles`

All repository-authored documentation, source comments, issues, pull request descriptions and commit messages must remain in English.
