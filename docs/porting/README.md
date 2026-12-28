# ARMv7 Porting Documentation

This directory records the ARMv7 compatibility work maintained in the
`legacy/armv7-foundation` branch of the
[rynas-legacy fork](https://github.com/navidhalalzad/rynas-legacy).

## Documents

- [Foundation and implementation notes](FOUNDATION.md) — what changed in
  the first compatibility checkpoint, why the changes exist, and what they
  do not prove.
- [Validation checklist](VALIDATION-CHECKLIST.md) — repeatable checks to run
  on the build host and on real ARMv7 hardware.
- [Git workflow and safety rules](GIT-WORKFLOW.md) — how this fork stays
  separate from the upstream developer repository.

## Baseline checkpoint

- Branch: `legacy/armv7-foundation`
- Tag: `armv7-foundation-0.1`
- Commit: `9a5c77a343ff809361c0f5224951b18563f35ef9`
- Commit subject: `feat(portability): establish ARMv7 compatibility foundation`

The tag is an immutable reference to the first published foundation
checkpoint. Follow-up fixes should be committed after this point rather than
rewriting the tag.

## Scope and status

This is a portability workstream, not a claim that every Rynas feature is
already supported on ARMv7. The first checkpoint contains source-level
compatibility changes, pinned vendored dependency patches, and a preparation
script. The detailed status document at
[docs/porting/ARMV7-STATUS.md](ARMV7-STATUS.md) records the build and target
evidence captured for this checkpoint.

Keep confirmed results, pending tests, and assumptions clearly separated.
Never mark a hardware test as passed unless its command output or other
reproducible evidence has been recorded.
