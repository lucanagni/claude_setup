# Restore deleted working-tree files on main

## Context
On `work_in_progress` the 51 tracked files (CLAUDE.md, Mathematica/{BindingEnergy,Fluxes,Modes,tuorials}, benchmarks.md, findings.md) were deleted in the working tree only, unstaged. `git checkout main` carries uncommitted changes over when the file is identical on both branches, so the deletions came along. They show as ` D`, not committed. `main` == `origin/main` == 6dde2fb and still contains every file. `work_in_progress` (facd809) is main plus 2 added files, so she has no stale copies to worry about either way.

## Where
Branch `main`, working tree. No commit, no stash, no branch change.

## Steps
1. `git restore -- CLAUDE.md Mathematica` → re-checks out the 51 deleted tracked files from HEAD (6dde2fb) → recovers them exactly as last committed.

## Decisions
- Path-limited restore, not `git restore .` → cannot touch anything else. Untracked files (`.dump.txt`, `Mathematica/Waveform computation vacuum.nb`, `Mathematica/fluxesGrid_lmax=5.dat`) are left alone; `restore` never deletes untracked files.
- Not `git reset --hard` / `git clean` → destructive and not needed.

## Check
`git status -s` shows only the 3 `??` entries; `git diff --stat HEAD` is empty.

## Docs
None. Restoring CLAUDE.md brings back the project map.

## Caveat (not fixable by git)
Uncommitted edits made to those files before deletion are gone. Only the last committed version returns. Check editor backups or Mathematica autosaves if anything was unsaved.

## Advice on the original goal
Don't commit the deletions on `work_in_progress`. If that branch is ever merged into main, main loses the files. To keep her copies from going stale, leave them alone or move your live work to a separate directory.
