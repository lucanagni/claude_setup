#!/usr/bin/env python3
"""PreToolUse (Edit|Write|NotebookEdit): edits outside the project, and edits to files that can run code
outside the sandbox, always reach the user.

Free: the session's project (its git root, or the start dir when that isn't a repo), /tmp, Claude's
memory and plans. A session started in ~ or / has no free project zone. The project comes from
$CLAUDE_PROJECT_DIR, so a `cd` elsewhere doesn't move it. Paths inside a .git dir or in Claude's own
hooks/settings/skills/agents/CLAUDE.md get permissionDecision "ask" anywhere: git hooks and config run
unsandboxed on the no-prompt `git push`, Claude's hooks on every session. "ask" also overrides auto
mode's classifier. Fails closed: a crash asks."""
import json
import os
import subprocess
import sys


def under(p, d):
    return p == d or p.startswith(d.rstrip(os.sep) + os.sep)


def ask(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": reason}}))
    sys.exit(0)


def main():
    ev = json.load(sys.stdin)
    inp = ev.get("tool_input") or {}
    path = inp.get("file_path") or inp.get("notebook_path") or ""
    if not path:
        return
    cwd = ev.get("cwd") or os.getcwd()
    path = os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))

    claude = os.path.realpath(os.path.expanduser("~/.claude"))
    runs_code = [os.path.join(claude, p) for p in
                 ("settings.json", "settings.local.json", "hooks", "skills", "agents", "CLAUDE.md")]
    if ".git" in path.split(os.sep) or any(under(path, d) for d in runs_code):
        ask(f"{path} can run code outside the sandbox (git hooks/config, Claude hooks/settings); "
            "edits there need your approval.")

    home = os.path.realpath(os.path.expanduser("~"))
    proj = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
    try:
        top = subprocess.run(["git", "-C", proj, "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        top = ""
    root = os.path.realpath(top) if top else proj
    free = ["/tmp", os.path.join(claude, "projects"), os.path.join(claude, "plans")]
    if root not in (home, "/"):
        free.insert(0, root)
    if any(under(path, d) for d in free):
        return
    where = root if root not in (home, "/") else f"none: the session started in {root}"
    ask(f"{path} is outside the project ({where}); edits there need your approval.")


try:
    main()
except SystemExit:
    raise
except Exception as e:  # fail closed
    ask(f"outside-repo-guard failed ({e!r}); approve only if you expected this edit.")
