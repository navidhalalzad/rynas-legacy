# Git Workflow: Fork, Upstream and ARMv7 Branch

## Repository roles

| Remote | Repository | Purpose |
|---|---|---|
| `origin` | `navidhalalzad/rynas-legacy` | Personal fork; all ARMv7 pushes go here |
| `upstream` | `rylos/rynas` | Developer's original repository; fetch updates only |

The local workstation currently has `origin` configured to the personal fork
using SSH. Add the upstream remote only if it is not already configured:

```sh
git remote -v
git remote add upstream git@github.com:rylos/rynas.git
git remote -v
```

If `upstream` already exists, do not add it again.

## Branch policy

- `main` in the fork tracks the fork's copy of the upstream default branch.
- `legacy/armv7-foundation` contains the isolated ARMv7 compatibility work.
- Future work should use focused branches, for example
  `legacy/armv7-runtime-smoke-test`.
- Never use the upstream repository as the push destination for this work.

## Safe daily routine

```sh
cd ~/rynas-legacy

git status --short
git branch -vv
git remote -v

# Work only on the intended feature branch.
git switch legacy/armv7-foundation

# Review before committing.
git diff --check
git diff
git status --short

# After creating a reviewed commit:
git push origin legacy/armv7-foundation
```

Push the baseline tag once:

```sh
git push origin armv7-foundation-0.1
```

The tag should not be moved or force-pushed. It is the permanent baseline
checkpoint.

## Fetch upstream without merging

```sh
git fetch upstream
git log --oneline --decorate --graph --all -20
```

Fetching downloads upstream references but does not merge them into the
working branch.

Before integrating anything, compare the relevant upstream branch with the
ARMv7 branch and inspect the changed files. Integrate upstream changes only
on a deliberate integration branch or after creating a recovery point.

## Verify the push destination

Before every push:

```sh
git remote get-url origin
git branch --show-current
```

Expected origin:

```text
git@github.com:navidhalalzad/rynas-legacy.git
```

Expected work branch:

```text
legacy/armv7-foundation
```

Never run `git push upstream` for this workstream. Never push the ARMv7
branch to `main`.

## Recovery references

- Baseline branch: `origin/legacy/armv7-foundation`
- Baseline tag: `armv7-foundation-0.1`
- Baseline commit:
  `9a5c77a343ff809361c0f5224951b18563f35ef9`

To inspect the baseline without changing the working tree:

```sh
git show --stat --oneline armv7-foundation-0.1
git diff armv7-foundation-0.1^ armv7-foundation-0.1
```

Do not reset or force-push a shared branch as a routine recovery method.
Prefer a new corrective commit or a new branch from the baseline.
