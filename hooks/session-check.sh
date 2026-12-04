#!/bin/bash
# SessionStart: warn when a sandbox dependency is missing (Bash then runs unsandboxed), warn when a session
# starts in ~ or / (the sandbox can then write anywhere under it), and keep each repo's
# .claude/settings.local.json out of git.
missing=$(for c in bwrap socat; do command -v "$c" >/dev/null || printf '%s ' "$c"; done)
[ -n "$missing" ] && echo "Sandbox dependency missing: ${missing% }. Bash runs UNSANDBOXED: the deny list still covers Read/Edit but not Bash. Tell the user first; fix: sudo apt install bubblewrap socat."
cwd=$(jq -r '.cwd // empty')
dir=$(realpath "${CLAUDE_PROJECT_DIR:-${cwd:-.}}" 2>/dev/null) || exit 0
if [ "$dir" = "$(realpath ~)" ] || [ "$dir" = / ]; then
  echo "Session started in $dir: the sandbox can write anywhere under it, so bash-guard prompts for every Bash command and outside-repo-guard for every edit outside /tmp. Tell the user once and suggest restarting Claude in the project directory."
  exit 0
fi
root=$(git -C "$dir" rev-parse --show-toplevel 2>/dev/null) || exit 0
git -C "$root" check-ignore -q .claude/settings.local.json 2>/dev/null && exit 0
exclude=$(git -C "$root" rev-parse --path-format=absolute --git-path info/exclude) || exit 0
mkdir -p "$(dirname "$exclude")" && echo ".claude/settings.local.json" >> "$exclude"
exit 0
