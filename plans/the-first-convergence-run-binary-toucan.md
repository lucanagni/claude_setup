# Plan: self-convergence plots for the iota = 30° angular campaign

## Context
The iota30 campaign is complete in `angconv/iota30/a{0,0.5,0.9}/`: 36 runs (ny ∈ {161,241,321,481,641,961},
m ∈ {2,4}), all `exit code 0`, empty `.err`. Each run has `out0d/h_Yl<l>m<m>_x{10.0000,1.2556}.dat`
(scri / horizon; columns t, Re, Im; t = n·0.1 up to 998.7, the same grid at every ny), l = |m|..8.
`angconv/iota<i>/a<a>/manifest.csv` maps (a, iota, ny, m) → outdir (cluster paths, so match on the basename).
Goal: show self-convergence, (high − mid)·n^p = (mid − low) with p = 2 expected, for several triplets/ratios,
with scripts kept inside `angconv/` so the convergence test stays self-contained.

Angular grid (from the parfiles): staggered, dy = π/ny. Resolution ratios are therefore ny_hi/ny_lo
(e.g. 321/161 = 1.994, 961/481 = 1.998), never exactly 2. For unequal steps the scaling factor is
C(p) = (dy_lo^p − dy_mid^p)/(dy_mid^p − dy_hi^p), which reduces to n^p when dy_lo/dy_mid = dy_mid/dy_hi = n.
I use C(p) everywhere and label each triplet with its two ratios.

## Where
master, working tree, no commit. New dir `angconv/scripts/` (untracked, like the rest of `angconv/`).

## Steps
1. `angconv/scripts/convergence.py` (new) → self-convergence analysis and plots; numpy + matplotlib only.
   - CLI: `--iota 30 [--a 0 0.5 0.9] [--m 2 4] [--x scri|hor|both] [--p 2] [--tmin 100]
     [--triplets 161,241,321 ...] [--abs] [--out angconv/plots]`; `--root` defaults to the dir above the script,
     so it runs from anywhere.
   - Loader: manifest.csv → `<root>/iota<i>/a<a>/runs/<basename(outdir)>/out0d/h_Yl<l>m<m>_x<x>.dat`; cache per
     (iota, a) as `.npz` in the output dir; check that the t columns are identical across ny (error otherwise).
   - Fig 1, one PDF per (iota, a, m, radius, triplet): one panel per l, curves Re(h_lo − h_mid) and
     C(p)·Re(h_mid − h_hi) vs t (they overlap if the order is p); `--abs` switches to |Δh| on a log axis.
     Title gives the triplet, its ratios and C(p).
   - Fig 2, one PDF per (iota, m, radius): measured order p per triplet, from
     ‖h_lo − h_mid‖ / ‖h_mid − h_hi‖ = C(p) (L2 norm over t ≥ tmin, solved for p by bisection on [0, 10]);
     one panel per a, x = triplet, one line per l, dashed line at the expected p.
   - CSV `p_measured.csv` (iota, a, m, radius, triplet, l, ratio, p) and a printed summary table.
2. `CLAUDE.md` (map) → Layout, `angconv/` line: add "`angconv/scripts/` holds the convergence analysis
   (`convergence.py`), self-contained".

## Decisions
- Default triplets: the consecutive ones (161,241,321), (241,321,481), (321,481,641), (481,641,961)
  (ratios ≈ 1.5 and 1.33, alternating) plus the ≈2 ones (161,321,641), (241,481,961). That gives n ≈ 1.33, 1.5 and 2.
- Expected p = 2 (from you), adjustable with `--p`.
- tmin = 100 M for the norms: skips the initial junk (the pilot analysis used t > 100). Fig 1 shows all t.
- Default plot: signed Re parts on linear axes (the usual way to see the overlap). Im is not plotted.
- Radii: scri (x = 10) by default; horizon (x = 1.2556) with `--x hor|both`.
- Only the h modes; Psi4, fluxes and the `lsum` point probes are left out.
- Output to `angconv/plots/iota<i>/`, PDF.
- Caveat, not corrected for: dt changes with ny (dt ≈ dt_stable ∝ dy at large ny), so the time error also changes
  with resolution. With RK4 it should stay below the O(dy²) angular error.

## Check
`conda run -n KerrInclinedOrbits python angconv/scripts/convergence.py --iota 30 --x both`
→ PDFs + CSV in `angconv/plots/iota30/`. I'll look at one Fig 1 (a = 0.9, m = 4, scri) and the Fig 2 for m = 4, and
report the measured-p table without drawing physics conclusions from it.

## Docs
CLAUDE.md Layout (+ part of one line). README unchanged (it does not cover `angconv/`). Progress log: via
`/sync-angconv` afterwards, not here.
