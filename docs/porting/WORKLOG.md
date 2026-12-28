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
