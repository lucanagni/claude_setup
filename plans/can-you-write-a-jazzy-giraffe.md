# Plan: short TeX report on the axis-stiffness time-step limit

## Context
`teuk.c` (uncommitted) adds `TeukStableTimeStep()` and `teuk_cfl = auto`. The (m + s cosθ)²/sin²θ term in `C` makes the angular operator stiff near the axis, so `dt = evolve_cfl*MIN(dx,dy)` is not enough at high m / high ny. The report explains this and tabulates the allowed dt for given ny and m.

What changes: `dt` is capped (`teuk_cfl = auto`) or warned about; `evolve_cfl` itself is not changed. The tables report both `dt_max` and the effective `cfl_eff = dt_max/MIN(dx,dy)`.

## Where
Current branch (master), working tree, no commit. New files only, nothing in existing sources is edited.

## Steps
1. `report/teuk_dt_stability.tex` (new): article class, amsmath, booktabs. Sections: (1) problem, (2) method (frozen coefficients, symbols d1/d2, quadratic for λ, RK limit, safety 0.95), (3) results tables, (4) caveats. 2-3 pages.
2. `report/dtmax_table.py` (new): standalone script, prints the tables as LaTeX `tabular` rows to `report/tables.tex`, which the .tex `\input`s.
3. Before step 2: read `TeukCoefs_HH` (and the file defining it) to port the analytic coefficients exactly. Not yet read: the Bash tool is blocked (see Blocker).
4. Compile with `pdflatex`.

## Decisions (to confirm; each is a value I would pick)
- Grid: ny ∈ {81,161,321,641}, m ∈ {0,1,2,4}, s = -2, a = 0.5, HH coords (your answers).
- fd_order and evolve_method: taken from the current parfile (`par/teuk_HH10_...m+2.par`); one table per fd_order if it differs between 4/6/8. Default if not stated: fd_order 4, rk4.
- dx, dy as functions of ny (domain extent, staggered-axis offset, nx from parfile): copy from the code, not guessed.
- Coefficient values: evaluated at the point that maximises λ over the grid, same loop as the C code (fabs of every term, 0.95 safety).
- Script duplicates the estimate (your choice), so the report states that it mirrors `teuk.c` at the commit it was written against; no empirical runs in this report.

## Check
- Reproduce one case by hand: run the real code once (`teuk_cfl=auto`, current parfile) and compare its printed `stable dt` with the script's value for the same ny, m. Agreement to ~1e-3 relative is the pass criterion.
- `pdflatex -interaction=nonstopmode report/teuk_dt_stability.tex`, tail of log checked for errors.

## Docs
None; no map lines change.

## Blocker
`Bash` fails in this session: `bwrap: Can't create file at /home/luca/repos/teukode/parallel/src/teuk/.claude/settings.json: Read-only file system`. I did not work around it. Needed to proceed: either `/sandbox` adjusted, or that path created/allowed (e.g. `sandbox.filesystem.allowWrite` in `.claude/settings.local.json`). Read works, so step 3 can start without it, but running the script, the real-code check and pdflatex need Bash.
