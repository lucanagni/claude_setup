# Sandbox redesign: last step and live checks

## Context
The redesign is in the working tree:
- Hooks: `bash-guard.py`, `session-check.sh`, `outside-repo-guard.py`.
- `settings.json`: permissions, block list and sandbox, with the sandbox on.
- Docs: CLAUDE.md, README, `report-sync.md`.

With `socat` installed again, the sandbox now runs. Read-only probes in this session:
- **Reads:** open everywhere (`/etc`, `~/repos`, `~/.bashrc`, `~/.bash_history`, the gram sockets).
- **Blocked files:** `pwd.txt`, `.claude.json`, the credentials and the ssh agent are refused.
- **Blocked dirs:** they show up empty and their files are hidden. This covers `~/.ssh`, `~/.gnupg`, the Thunderbird snap, `~/.config/aerc`, `~/.mozilla`, ibus, `/run/user/1000` and X11.
- **Writes:** limited to `/tmp`, `$TMPDIR` and caches; `~/repos`, `~/.config`, `~/.local/bin` and `~/.claude/hooks` are read-only.

Two things remain:
- Step 1 of the previous plan: the auto-mode classifier refused it. You did get prompts for the CLAUDE.md and `report-sync` edits, so the guard's prompt does reach you; the classifier can refuse on top of it but can't approve.
- The live checks that need prompts.

**Why step 1 was refused before:** auto mode has two gates.
- The auto-mode classifier judges each action first, and its refusal is final; it doesn't fall back to a prompt.
- The guard's prompt only keeps the classifier from approving on its own.

For the hooks file the classifier refused, most likely because the file enforces Claude's own permissions. For CLAUDE.md and `report-sync` it didn't object, so the guard prompted you. Default mode has no classifier, so the same edit reaches the guard's prompt.

**Where:** `~/.claude`, branch `main`, working tree, no commit. Approve with manual edit approval (default mode), not auto mode.

## Steps
1. `hooks/session-check.sh` → at every session start, warn when `bwrap` or `socat` is missing: "Sandbox dependency missing: … Bash runs UNSANDBOXED … tell the user first; fix: `sudo apt install bubblewrap socat`". This is the same edit as before. You'll get the guard's prompt.
2. `CLAUDE.md` Sandbox, first bullet: the list of block signs becomes "(EPERM, unreadable path, a denied directory that looks empty, proxy 403)". Without it, Claude could conclude that `~/.ssh` really is empty.
3. Live checks:
   - `touch /tmp/cc-sbx-probe && rm /tmp/cc-sbx-probe`: no prompt.
   - `git push --dry-run origin main`: no prompt, and ssh authenticates. This proves the excluded command runs outside the sandbox with the agent reachable.
   - Each of these should prompt you, and each is harmless whether approved or denied: `git push --dry-run --force origin main`, `git fetch --dry-run`, `rm -f ~/.claude/zz-nonexistent`.

## Decisions
- The dependency check only warns; a SessionStart hook can't block anything.
- If a step 3 check behaves differently from the line above, I stop and report. No settings change without a new OK.

## Check
- `python3 /tmp/claude-1000/s/918227920404/scratchpad/test_hooks.py`: all cases pass, including the dependency warning when `socat` is missing from `PATH`.
- `bash ~/.claude/hooks/session-check.sh <<< '{"cwd":"/home/luca/.claude"}'` prints nothing now that `socat` is installed.
- `git status --short` and `git diff --stat`.
- **Docs:** CLAUDE.md (step 2). Afterwards, run `/sync-setup-reports` in a new `~/.claude` session to update `reports/`; 9 setup files have changed.
