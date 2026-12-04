# Plan: local skill `/sync-angconv`

## Context
`.claude/progress/teuk-angular-convergence.md` is the running results log for the campaign. `/sync-angconv`
should bring it up to date from whatever is new: newer handoffs, new cluster output copied into `angconv/`,
new commits to the launcher, and the current session. The run numbers come from a bundled read-only scanner,
so each sync computes them the same way (the pilot numbers in the log came from ad-hoc snippets).

## Where
Branch master, working tree, no commit. Project-local skill in `.claude/skills/sync-angconv/`. Like the log, it is
not git-ignored.

## Steps
1. `.claude/skills/sync-angconv/SKILL.md` → new. Frontmatter: `name: sync-angconv`, a description,
   `argument-hint: "[what to focus on, e.g. 'pilot2' or 'full campaign']"`, `disable-model-invocation: true`
   (only you invoke it, like /handoff and /pickup). Body:
   1. Read the log and its `Last synced: <date> · <sha>` line.
   2. Collect what's new since then:
      - handoffs in `.claude/handoffs/` dated on or after the stamp;
      - `git log <sha>..HEAD -- scripts/teuk_angular_convergence.py`;
      - the scanner output (step 3 of the skill);
      - results from the current conversation.
   3. Run `python .claude/skills/sync-angconv/scan_runs.py [ROOT]` (ROOT default `angconv`). Compare its table with
      the log's tables.
   4. Present the changes before editing: timeline lines to add, table rows that are new or changed, open
      questions that are resolved or new. Wait for OK (your plan-first rule). Then edit the log:
      - append dated timeline lines; update the result tables in place;
      - move resolved questions into the timeline as "resolved: …";
      - bump `Last synced`.
   5. Rules for the skill:
      - never delete earlier results; when a number changes, keep the old value with its date;
      - numbers only from the scanner, files or logs, never estimated;
      - state when `angconv/` is missing or older than the handoffs (the cluster output wasn't copied back).
   6. Close with 1–3 lines: what changed in the log, and what is still missing (e.g. runs not copied back).
2. `.claude/skills/sync-angconv/scan_runs.py` → new, read-only, about 80 lines, numpy only.
   - For every `manifest.csv` under ROOT (ROOT itself, `pilot/`, later campaigns), it maps each row to
     `<manifest dir>/runs/<basename outdir>` and `<manifest dir>/logs/<parfile stem>.out`. The manifest stores
     cluster paths, so it matches by basename.
   - It prints a markdown table, one row per run: campaign, a, iota, ny, m, MPI, dt, k, cfl, wall (from the log's
     start/end stamps), exit code, status (`missing | running | done`), max |dE/dt| for t < 150, dE/dt at the end,
     onset t, verdict (`stable | unstable | blow-up`).
   - It also prints the dt_stable grid if `ROOT/dt_stable.csv` exists.
3. `.claude/progress/teuk-angular-convergence.md` → add the line `Last synced: 2026-11-10 · 8f9905e` under the title,
   and add one line under the "Instability criterion" bullet: "computed by `.claude/skills/sync-angconv/scan_runs.py`".

## Decisions
- Data source is `dEdt_scr_td_lsum_m<m>.dat` (lsum flux), the one the pilot analysis used.
- Onset: the first t > 100 with |dE/dt| > 10× the median over (100, 120]. Same as the log; the log calls it
  approximate. 100 M is past the junk radiation.
- Verdict:
  - `blow-up` when the last value is non-finite or > 1e6× max|E|(t < 150);
  - `unstable` when it is > 10× that max;
  - `stable` otherwise.
  - Check against the pilot: 961 m4 → blow-up (2.8e65 vs 0.19), 961 m2 → unstable (6.1 vs 0.60),
    161 m2/m4 → stable.
- `status = running` when the log has no `end:` line; `missing` when the run folder is absent.
- The skill writes only the log. It never commits, never touches handoffs, and never runs anything on the cluster.

## Check
`conda run -n KerrInclinedOrbits python .claude/skills/sync-angconv/scan_runs.py angconv` gives 4 pilot rows that
match the log's pilot table (dt, k, cfl, wall 1h10/1h07/6h03/8h53, finals 4.8e-1/3.0e-4/6.1/2.8e65, verdicts as
above) and the 6×6 dt_stable grid. `/sync-angconv` then shows up in the skill list after a restart.

## Docs
None. CLAUDE.md is the code map and the skill lives under `.claude/`.
