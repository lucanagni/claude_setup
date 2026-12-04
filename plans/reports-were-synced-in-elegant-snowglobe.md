# Fix leftover LaTeX aux files after report sync

## Context
`agents/report-sync.md:29-34` says "In each edited dir" and gives commands with bare `<name>.tex`. The build ran inside
`reports/<dir>/` (aux files landed there), but the cleanup evidently ran from `~/.claude`: subagent Bash calls don't
reliably keep `cd`. Reproduced on a scratch copy: `latexmk -c sub/x.tex` from the parent dir removes nothing (rc 0, silent);
with `-cd` it removes .aux/.fdb_latexmk/.fls/.log/.out and keeps the pdf. Run inside the dir, the current command works.

**Where**: `main`, working tree, no commit.

## Steps
1. `agents/report-sync.md` "Build and check" → make every command cwd-independent: use repo-relative paths
   `reports/<dir>/<name>.*`, add `-cd` to both latexmk calls, grep the log at its path, and add a final check
   `ls reports/<dir>` showing only `.tex .dot .pdf .svg` → so cleanup works wherever the shell is.
2. Remove current leftovers with plain `rm` (prompts):
   `reports/sandbox/sandbox-structure.{aux,fdb_latexmk,fls,log,out}` and `reports/setup/setup-overview.{aux,fdb_latexmk,fls,log,out}`.

New block:
```
dot -Tpdf reports/<dir>/<name>.dot -o reports/<dir>/<name>.pdf && dot -Tsvg reports/<dir>/<name>.dot -o reports/<dir>/<name>.svg
latexmk -cd -pdf -interaction=nonstopmode -silent reports/<dir>/<name>.tex > "$TMPDIR/latex.log" 2>&1; grep -niE '^!|overfull|undefined' reports/<dir>/<name>.log
latexmk -cd -c -silent -e '$clean_ext .= " fls fdb_latexmk"' reports/<dir>/<name>.tex
ls reports/<dir>   # only .tex .dot .pdf .svg may remain
```
Intro line "In each edited dir:" → "From `~/.claude`, for each edited report (paths are repo-relative, so cwd doesn't matter):".

## Decisions
- `-cd` + explicit paths rather than "cd first": doesn't depend on shell state persisting between subagent calls.
- Keep `-c` (keeps the pdf), keep the `$clean_ext` extension (fls/fdb_latexmk); `.out` is already covered by latexmk's default.
- No `.gitignore` change: these files are already untracked noise only because cleanup failed.

## Check
`latexmk -cd -c -silent -e '$clean_ext .= " fls fdb_latexmk"' reports/setup/setup-overview.tex` from `~/.claude` (already proven
on scratch copy), then `git status --short reports/` shows no `??` aux files.

## Docs
None (README/CLAUDE.md don't quote these commands; reports describe the agent's role, not its build commands).
