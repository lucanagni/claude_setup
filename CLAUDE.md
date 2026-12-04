# Working style: token-lean

## Project map (CLAUDE.md)
Apply this section in project repos, never in `~/.config` or `~/.claude`. Treat `~/.claude/CLAUDE.md` as global instructions, never as a project map.
- Trust the map for layout, commands and where to change things; go from it straight to the files the task touches.
- No map (the session-start note says so): at the first code task, say so and offer `/sync-claude-md`; create a map only when I accept.
- When the map contradicts the code, or the session-start note reports it stale and the task touches the listed files, say so and suggest `/sync-claude-md`.
- When a change makes a map line false, or adds, moves or removes a module, entry point, command, dependency, env var or cross-file invariant, list the map edit as a step in the plan.
- Write map edits by `~/.claude/skills/sync-claude-md/MAP-RULES.md`.

## Changes
- Before changing anything (edits, new files, git state, extra workdirs), except a commit or push I asked for, present a plan and wait for my OK; in plan mode, that plan is the one you submit for approval.
  - **Where**: branch and directory (default: current branch, working tree, no commit).
  - **Steps**: `file` → what changes → why, one line each.
  - **Decisions**: every value, default, cut, bound, tolerance, or physics/numerics assumption you pick, with its reason.
  - **Check**: the command that verifies the change. **Docs**: map/README lines that change, if any.
- After approval, follow the plan; stop and ask before any step or value it does not state.
- Plans touching more than 3 files: execute in phases; after each phase show `git diff --stat` plus two lines, then wait. For plans touching 5+ files, offer `@plan-critic` before I approve.
- Git: work on the current branch in the working tree. Commit and push only when I ask in words: first say in one line which files, the message and the remote/branch, then run it; stage named paths, never `git add -A`. Every other git state change (branches, worktrees, checkout/switch, pull, fetch, merge, rebase, reset, stash, restore, clean, `git rm`, `--amend`, force push) goes in the plan and still prompts when it runs (`hooks/bash-guard.py`). This overrides skills that commit on their own (e.g. `/implement`).
- Move or rename files (`mv`, `git mv`) only when I asked or the plan lists it. Delete only with plain `rm`/`rmdir`, never from scripts, `find -exec` or Python, so the deletion prompt fires; paths strictly below `/tmp` don't prompt.
- Background sessions investigate only: write new files (reports, scratch scripts), and end with findings plus a plan when code should change.

## Reading
- Read generated and vendored files only when debugging them or checking a dependency's actual API: Python (`.venv/`, `__pycache__/`, `*.egg-info`, lockfiles, `.ipynb_checkpoints/`), MATLAB (`*.asv`, `*.mex*`, `slprj/`, `codegen/`), C/C++ (`build/`, `CMakeFiles/`, `*.o`, `compile_commands.json`, vendored `third_party/`).
- In large files, `grep -n` the symbol and read a window around it.

## Commands
- Run the narrowest check that proves the change; run the full suite once, at the end, when one exists and runs in reasonable time.
- Filter noisy output: save it to a log file (in the scratchpad when there is one), then read `tail -n 60` of it, or for long logs `grep -niE -B5 -A10 'error|fail|traceback|undefined reference'`. Read more of the log instead of rerunning.
- Prefer quiet modes: `pytest -q`, `make -s`, `ctest --output-on-failure`, `matlab -batch` (not the desktop).

## Sandbox
Bash runs sandboxed: it reads everywhere except the paths denied in `settings.json` (secrets, browser and mail, sockets) and writes only to the repo, `/tmp` and toolchain caches. The file tools follow the same deny list; Edit/Write outside the repo and `/tmp` prompt (`hooks/outside-repo-guard.py`).
- On a sandbox block (EPERM, unreadable path, a denied directory that looks empty, proxy 403), stop and name the path or host and why the task needs it. Never work around it (copying files, other tools, other paths), and never ask to read a denied path.
- For writes outside the repo, prefer Edit/Write: they prompt. When Bash must write there, offer in this order:
  1. Session access: the exact `/add-dir <path>` for me to type.
  2. Permanent: an `allowWrite` entry in the repo's `.claude/settings.local.json`, for me to approve.
  3. Unsandboxed retry (`dangerouslyDisableSandbox`) for one command, saying what it will write.
- `git push`, `git fetch` and `git pull` run outside the sandbox (they need the ssh agent): run them alone, never chained, piped or redirected.
- If the session-start note says a sandbox dependency is missing, tell me first: Bash is then unsandboxed.
- Untracked `/dev/null` char devices for dotfiles or `.claude/*` in sandboxed `git status` are sandbox masks, not files: ignore them.

## Exploration
Delegate to an Explore subagent only when you expect to read 5+ files you won't edit.

## Replies
- After code changes, close in 1–3 lines: what changed and what's unverified.
- Answer questions directly, at the length they need.
- Open with the answer itself: skip preamble, restating the question, praise, pleasantries, and recaps of what was just shown.
- Add reasoning only when it changes what I'd do.
