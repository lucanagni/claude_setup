#!/usr/bin/env python3
"""PreToolUse (Bash|Agent): prompt before git state changes, deletions and risky pushes.

- git is an allowlist: read-only queries, add, mv, commit (not --amend) and a plain push run freely;
  every other subcommand prompts, aliases and unknown ones included.
- git push runs outside the sandbox (sandbox.excludedCommands), so it is free only as a bare
  `git push [-u|-n|-v|-q|--no-verify|--atomic] [<configured remote> [<refspec>...]]` from the
  session's repo: no shell operators, no force/delete refspec, no pre-push hook or core.hooksPath.
- Deletions (rm, rmdir, unlink, shred, find -delete, git rm) prompt unless every target is strictly
  below /tmp.
- A session started in ~ or / prompts for every command: the sandbox's write root is all of it.
- A session started outside a git repo prompts for commands that mention a .git dir: hooks planted in
  nested repos run outside the sandbox later.
- Agent with isolation "worktree" prompts.
Parse failures and crashes prompt (fail closed)."""
import json
import os
import re
import shlex
import subprocess
import sys

HOME = os.path.realpath(os.path.expanduser("~"))
PUNCT = set("();<>|&")
ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
GITDIR = re.compile(r"\.git(?![\w-])")
WATCH = re.compile(r"(?<![\w.-])(?:git|rm|rmdir|unlink|shred)(?![\w.-])|(?<![\w-])-delete\b")
EMBED = re.compile(r"(?:^|[\s;&|(`'\"]|\$\()\s*(?:sudo\s+)?(?:git|rm|rmdir|unlink|shred)(?=$|[\s'\"`;)])")

WRAPPERS = {"sudo", "env", "nice", "nohup", "time", "command", "exec", "timeout", "xargs", "stdbuf", "eval"}
WRAPPER_ARG = {"xargs": {"-I", "-n", "-P", "-L", "-d", "-E", "-s", "-a"}, "timeout": {"-s", "-k"},
               "sudo": {"-u", "-g", "-C", "-D", "-h", "-p", "-U"}, "nice": {"-n"}, "env": {"-u", "-C", "-S"}}
SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
DATA_CMDS = {"grep", "egrep", "fgrep", "rg", "ag", "ack"}  # their arguments are patterns, never run
DELETERS = {"rm", "rmdir", "unlink", "shred"}
RELOCATORS = {"cd", "pushd", "popd", "ln", "mv"}  # make deletion targets unresolvable in advance

GIT_GLOBAL_SKIP = {"--no-pager", "-P", "-p", "--paginate", "--no-replace-objects", "--literal-pathspecs",
                   "--glob-pathspecs", "--noglob-pathspecs", "--icase-pathspecs", "--no-optional-locks",
                   "--bare", "--version", "--help", "-v", "-h"}
GIT_GLOBAL_RELOC = {"-C", "--git-dir", "--work-tree", "--namespace"}
GIT_READ = {"status", "diff", "log", "show", "blame", "annotate", "grep", "ls-files", "ls-tree", "ls-remote",
            "rev-parse", "rev-list", "describe", "shortlog", "cat-file", "show-ref", "for-each-ref",
            "merge-base", "check-ignore", "check-attr", "name-rev", "whatchanged", "count-objects", "cherry",
            "range-diff", "diff-tree", "diff-files", "diff-index", "show-branch", "verify-commit",
            "verify-tag", "version", "help", "var"}
LIST_QUERY = {"--list", "--contains", "--no-contains", "--merged", "--no-merged", "--points-at"}
BRANCH_LONG = LIST_QUERY | {"--all", "--remotes", "--verbose", "--show-current", "--color", "--no-color",
                            "--column", "--no-column", "--sort", "--format", "--abbrev", "--no-abbrev",
                            "--ignore-case", "--omit-empty"}
TAG_LONG = LIST_QUERY | {"--sort", "--format", "--column", "--no-column", "--color", "--ignore-case",
                         "--omit-empty"}
CONFIG_READ = {"--get", "--get-all", "--get-regexp", "--get-urlmatch", "--list", "--get-color",
               "--get-colorbool"}
CONFIG_LONG = CONFIG_READ | {"--global", "--local", "--system", "--worktree", "--show-origin", "--show-scope",
                             "--null", "--name-only", "--includes", "--no-includes", "--type", "--default",
                             "--file", "--blob", "--bool", "--int", "--path", "--bool-or-int", "--expiry-date"}
CONFIG_WRITE_SUB = {"set", "unset", "rename-section", "remove-section", "edit"}
PUSH_LONG = {"--set-upstream", "--dry-run", "--verbose", "--quiet", "--no-verify", "--atomic"}


def ask(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": reason}}))
    sys.exit(0)


def git(d, *args):
    """stdout of `git -C d args`, or "" on failure."""
    try:
        r = subprocess.run(["git", "-C", d, *args], capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return ""
    return r.stdout.strip() if r.returncode == 0 else ""


def git_root(d):
    top = git(d, "rev-parse", "--show-toplevel")
    return os.path.realpath(top) if top else ""


class Ctx:
    def __init__(self, raw, cwd, proj):
        self.raw, self.cwd, self.proj = raw, cwd, proj
        self.relocates = False
        self._root = None

    def proj_root(self):
        if self._root is None:
            self._root = git_root(self.proj)
        return self._root


def short_flags(args, letter):
    return any(a.startswith("-") and not a.startswith("--") and letter in a for a in args)


def options(args, long_ok, short_ok):
    """(every option allowed, positional args). Short options may be bundled (-av)."""
    pos, ok = [], True
    for a in args:
        if a.startswith("--") and a != "--":
            ok = ok and a.split("=", 1)[0] in long_ok
        elif a.startswith("-") and len(a) > 1:
            ok = ok and set(a[1:]) <= short_ok
        elif a != "--":
            pos.append(a)
    return ok, pos


def split_segments(tokens):
    """Simple commands from shlex tokens; redirections and their targets are dropped."""
    segs, seg, skip = [], [], False
    for tok in tokens:
        if skip:
            skip = False
            continue
        if tok and set(tok) <= PUNCT:
            if ("<" in tok or ">" in tok) and not set(tok) & set("()"):
                if seg and seg[-1].isdigit():  # the fd in 2>file
                    seg.pop()
                skip = True
                continue
            if seg:
                segs.append(seg)
            seg = []
            continue
        seg.append(tok)
    if seg:
        segs.append(seg)
    return segs


def command_word(seg):
    """Index of the command word, and whether nothing (env prefix, wrapper) precedes it."""
    i, plain = 0, True
    while i < len(seg) and ASSIGN.match(seg[i]):
        i, plain = i + 1, False
    while i < len(seg) and os.path.basename(seg[i]) in WRAPPERS:
        w, i, plain = os.path.basename(seg[i]), i + 1, False
        while i < len(seg) and (seg[i].startswith("-") or (w == "env" and ASSIGN.match(seg[i]))):
            i += 2 if seg[i] in WRAPPER_ARG.get(w, ()) else 1
        if w == "timeout" and i < len(seg):
            i += 1  # the duration
    return i, plain


def under_tmp(p, cwd):
    """True when p resolves strictly below /tmp. Variables, substitutions and braces can't be resolved."""
    if any(c in p for c in "$`{}"):
        return False
    p = os.path.expanduser(p)
    m = re.search(r"[*?\[]", p)
    if m:  # a glob: judge the directory it expands in
        p = os.path.dirname(p[:m.start()])
    return os.path.realpath(os.path.join(cwd, p or ".")).startswith("/tmp/")


def embedded(tokens):
    for t in tokens:
        if (any(c in t for c in " \t`;") or "$(" in t) and EMBED.search(t):
            ask(f"This command embeds a git or delete command in a string ({t[:60]!r}); the guard can't check it.")


def check_delete(name, args, ctx):
    if ctx.relocates:
        ask(f"{name} in a command that also uses cd, pushd, ln or mv: its targets can't be resolved in advance.")
    paths, opts = [], True
    for a in args:
        if opts and a == "--":
            opts = False
        elif opts and a.startswith("-") and a != "-":
            continue
        else:
            paths.append(a)
    if not paths:
        ask(f"{name} with no explicit target (e.g. fed by xargs): deletions outside /tmp need your OK.")
    for p in paths:
        if not under_tmp(p, ctx.cwd):
            ask(f"{name} {p}: deletes outside /tmp.")


def check_find(args, ctx, depth):
    starts = []
    for a in args:
        if a.startswith("-") or a == "!":
            break
        starts.append(a)
    for k, a in enumerate(args):
        if a in ("-exec", "-execdir", "-ok", "-okdir"):
            sub = []
            for b in args[k + 1:]:
                if b in (";", "+"):
                    break
                sub.append(b)
            analyze_segment(sub, ctx, depth)
    if "-delete" in args:
        check_delete("find -delete", starts or ["."], ctx)


def check_push(rest, plain, ctx):
    if not plain:
        ask("git push behind an env prefix, wrapper, nested shell or -C/--git-dir: it runs unsandboxed, "
            "so it needs your OK.")
    if ctx.relocates:
        ask("git push in a command that also uses cd, pushd, ln or mv.")
    raw = re.sub(r"(?<!\S)2>&1(?!\S)", "", ctx.raw.strip())
    if re.search(r"[$`<>|;&()\n]", raw):
        ask("git push with shell operators, redirections or substitutions: the whole command line would run "
            "outside the sandbox.")
    ok, pos = options(rest, PUSH_LONG, set("unvq"))
    if not ok:
        ask("git push option outside the free set (-u, -n, -v, -q, --no-verify, --atomic): force, delete, "
            "mirror, tags and the like need your OK.")
    here = git_root(ctx.cwd)
    if not here or here != ctx.proj_root():
        ask(f"git push from {ctx.cwd}, which isn't this session's repo.")
    if pos:
        if pos[0] not in git(ctx.cwd, "remote").split():
            ask(f"git push to '{pos[0]}': not a configured remote name.")
        bad = [r for r in pos[1:] if r.startswith(("+", ":"))]
        if bad:
            ask(f"git push {bad[0]}: force or delete refspec.")
    hook = git(ctx.cwd, "rev-parse", "--git-path", "hooks/pre-push")
    if git(ctx.cwd, "config", "core.hooksPath") or (hook and os.path.exists(os.path.join(ctx.cwd, hook))):
        ask("A pre-push hook or core.hooksPath is set: it would run outside the sandbox.")


def check_git(args, plain, ctx):
    i, relocated = 0, False
    while i < len(args) and args[i].startswith("-"):
        opt = args[i].split("=", 1)[0]
        if opt in ("-c", "--config-env", "--exec-path"):
            ask(f"git {opt} sets config or the exec path inline, which can run arbitrary commands.")
        if opt in GIT_GLOBAL_RELOC:
            relocated = True
            i += 1 if "=" in args[i] else 2
        elif opt in GIT_GLOBAL_SKIP:
            i += 1
        else:
            ask(f"git {args[i]}: unknown global option.")
    if i >= len(args):
        return
    sub, rest = args[i], args[i + 1:]
    if sub in GIT_READ:
        for a in rest:
            if a.startswith("--ou") or (sub == "grep" and (a.startswith("--open") or short_flags([a], "O"))):
                ask(f"git {sub} {a}: writes a file or runs a pager command.")
        return
    if sub in ("add", "mv"):
        return
    if sub == "commit":
        if any(len(o) >= 4 and "--amend".startswith(o) for o in (a.split("=", 1)[0] for a in rest)):
            ask("git commit --amend rewrites the last commit.")
        return
    if sub == "push":
        return check_push(rest, plain and not relocated, ctx)
    if sub == "rm":
        ask("git rm deletes files.")
    if sub in ("branch", "tag"):
        ok, pos = (options(rest, BRANCH_LONG, set("lavri")) if sub == "branch"
                   else options(rest, TAG_LONG, set("lin0123456789")))
        query = any(a.split("=", 1)[0] in LIST_QUERY for a in rest) or short_flags(rest, "l")
        if ok and (not pos or query):
            return
    elif sub == "stash":
        if rest[:1] in (["list"], ["show"]):
            return
    elif sub == "worktree":
        if rest[:1] == ["list"]:
            return
    elif sub == "remote":
        if not rest or rest in (["-v"], ["--verbose"]) or rest[0] in ("show", "get-url"):
            return
    elif sub == "config":
        ok, pos = options(rest, CONFIG_LONG, set("lz"))
        reads = any(a.split("=", 1)[0] in CONFIG_READ for a in rest) or short_flags(rest, "l")
        if ok and (reads or pos[:1] in (["get"], ["list"]) or (len(pos) == 1 and pos[0] not in CONFIG_WRITE_SUB)):
            return
    elif sub == "submodule":
        if not rest or rest[0] in ("status", "summary"):
            return
    elif sub == "reflog":
        if rest[:1] not in (["expire"], ["delete"]):
            return
    elif sub == "notes":
        if not rest or rest[0] in ("list", "show"):
            return
    ask(f"git {sub}: changes git state or isn't on the free list; it needs your OK even if the plan listed it.")


def analyze_segment(seg, ctx, depth):
    i, plain = command_word(seg)
    if i >= len(seg):
        return
    word, args = os.path.basename(seg[i]), seg[i + 1:]
    if word == "git":
        check_git(args, plain and depth == 0, ctx)
    elif word in DELETERS:
        check_delete(word, args, ctx)
    elif word == "find":
        check_find(args, ctx, depth)
    elif word in SHELLS and (k := next((n for n, a in enumerate(args)
                                        if a == "-c" or (a.startswith("-") and not a.startswith("--") and "c" in a)),
                                       None)) is not None:
        if k + 1 < len(args):
            if depth >= 3:
                ask("Shell commands nested too deep to check.")
            analyze(args[k + 1], ctx, depth + 1)
    elif word not in DATA_CMDS:
        embedded(seg[i:])


def analyze(cmd, ctx, depth):
    try:
        lex = shlex.shlex(cmd.replace("\n", " ; "), posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        tokens = list(lex)
    except ValueError:
        if WATCH.search(cmd):
            ask("Couldn't parse this command, and it mentions git or a deletion.")
        return
    segs = split_segments(tokens)
    for seg in segs:
        i, _ = command_word(seg)
        if i < len(seg) and os.path.basename(seg[i]) in RELOCATORS:
            ctx.relocates = True
    for seg in segs:
        analyze_segment(seg, ctx, depth)


def main():
    ev = json.load(sys.stdin)
    tool, inp = ev.get("tool_name"), ev.get("tool_input") or {}
    if tool == "Agent":
        if inp.get("isolation") == "worktree":
            ask("Subagent would run in a new git worktree.")
        return
    cmd = inp.get("command") or ""
    if not cmd.strip():
        return
    cwd = ev.get("cwd") or os.getcwd()
    proj = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
    if proj in (HOME, "/"):
        ask(f"Session started in {proj}: the sandbox can write anywhere under it, so every Bash command needs "
            "your OK. Restart Claude in the project directory.")
    ctx = Ctx(cmd, cwd, proj)
    if GITDIR.search(cmd) and not ctx.proj_root():
        ask("Session started outside a git repo, and this command mentions a .git dir: hooks there would later "
            "run outside the sandbox.")
    analyze(cmd, ctx, 0)


try:
    main()
except SystemExit:
    raise
except Exception as e:  # fail closed
    ask(f"bash-guard failed ({e!r}); approve only if you expected this command.")
