# Rynas — Hardware / Memory Profiles

**Status:** Agreed architectural direction; exact feature matrix still to be derived from workspace manifests and runtime requirements.

## Purpose

Rynas Legacy must scale across constrained NAS hardware without creating separate products or forking the application into unrelated implementations. Keep one shared Rust codebase and core architecture, and select optional capabilities at build/package/runtime boundaries according to the device profile.

## Three target profiles

| Profile | RAM target | Design intent |
|---|---:|---|
| Low-memory / Legacy | Includes the 128 MiB class; intended for constrained ARMv5 and ARMv7 devices | Minimum NAS management and storage functions; avoid optional high-memory services |
| Standard | NAS devices above 512 MiB RAM | Enable a broader set of services where measured resource budgets allow |
| Advanced | NAS devices above 1 GiB RAM | Full feature set where hardware, kernel and external dependencies support it |

The profile names and exact boundary treatment (especially devices at or below 512 MiB) remain to be finalized. Do not silently reinterpret the stated thresholds.

## Constraints already agreed

- ARMv7 on WD My Cloud Gen1 is the first implementation and validation target.
- ARMv5 is a later target, after ARMv7 is proven.
- The low-memory design must remain usable in the 128 MiB RAM class.
- Preserve one shared Rust core; avoid maintaining separate product forks.
- Heavy or nonessential capabilities must be excluded from the constrained profile or made explicitly optional. Previously identified examples include Docker integration, Photos, AI/ONNX inference and image-processing workloads.
- Keep changes staged, documented, measurable and reversible.
- Do not remove capabilities merely because a crate appears in Cargo.toml; first establish whether it is linked into a target binary, enabled by a feature, required transitively, or only built as an independent optional component.

## Cargo workspace observations

The inspected workspace manifest (Cargo.toml on legacy/armv7-foundation) declares a broad workspace including core NAS crates and optional/heavy areas such as:

- rynas-docker
- rynas-photos and rynas-photos-ui
- rynas-surveillance and rynas-surveillance-ui
- rynas-mp4
- tract-onnx, image codecs and image resizing dependencies

The root manifest's workspace membership alone does not prove that every crate is compiled into the production daemon. The workspace also has shared dependencies and feature selections. A correct profile design must be based on the dependency graph of each deliverable binary, default features, feature unification, build scripts and native/system library requirements—not a simple deletion list from the root manifest.

## Required next analysis

1. Pin the exact upstream/base commit used for the audit.
2. Trace the dependency graph from each shipped binary (at minimum rynasd and rynas-web).
3. For each crate/dependency, record: core vs optional, direct vs transitive, default features, native/system dependencies, compile-time RAM/disk impact, runtime RAM/CPU impact, and whether it can be disabled cleanly.
4. Define a feature matrix across Low-memory, Standard and Advanced profiles.
5. Check Rust target support and ABI/toolchain compatibility for ARMv7/armhf first; ARMv5 feasibility is a separate later gate.
6. Build the unmodified baseline before making profile changes.
7. Measure idle and representative workload memory on the WD My Cloud Gen1 before accepting the low-memory profile.

## Safety / decision gate

No Cargo feature, workspace member, dependency, service or package is to be removed or disabled solely on the basis of this planning document. First produce the dependency inventory and profile matrix, review them, then implement the smallest reversible changes with build/test evidence.
