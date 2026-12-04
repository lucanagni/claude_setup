# Plan: Fig2_SymAsym.m — Newtonian mirror test, 2-panel layout

## Context
Test Eq. (3) of the draft, `h_lm = (-1)^l h*_{l,-m}`, on the full Newtonian waveform: for equatorial orbits the two
sides coincide, for inclined ones there is a residual. Earlier versions of `NewPaper/Fig2_SymAsym.m` (untracked, mine)
had numerical + Newtonian in 3 tiles; the user now wants a simpler Newtonian-only figure.

## Where
Current branch/working tree, no commit. Only file changed: `Matlab/BD_precessing/NewPaper/Fig2_SymAsym.m`
(rewritten in place). `Fig2.m` untouched.

## Steps
1. `Fig2_SymAsym.m` → drop the numerical waveform (no wf.mat `emm`/`emminus` use, no `spline`); keep loading
   `s.dyn`, `finddir`, `DB_Multipoles(dyn,l,±m)`, `h = (U - iV)/√2`.
2. Layout: `tiledlayout(3,1,'Padding','compact','TileSpacing','tight')`; top panel `nexttile(tl,[2,1])` (2/3 of height),
   bottom `nexttile`, same as `PlotRelDiffs.m:23-60` (which I take to be the "Fig. 3" layout; the draft's Fig. 3 PDFs
   are `*_hlm.pdf`, produced by that style). Shared x-axis, top tick labels removed.
3. Top: `Re[h_lm]/ν` (black solid) and `Re[(-1)^l h*_{l,-m}]/ν` (red dashed), `xline(tLR)`.
4. Bottom (single panel): relative amplitude difference
   `ΔA/A = (|h_lm| - |h_{l,-m}|)/|h_lm|` and phase difference
   `Δφ = arg(h_lm / ((-1)^l conj(h_{l,-m})))`, plotted together with `PlotRelDiffs.m`'s colors/linestyles
   (`Δφ` teal solid, `ΔA/A` orange dashed), linear y-axis, y-limits `ys*1.25`.
5. Keep console print of max |ΔA/A| and max |Δφ|.

## Decisions
- Window `[tLR-350, tLR+15]` as before.
- "Relative amplitude difference" taken as the signed `(|h_lm|-|h_{l,-m}|)/|h_lm|` (as `DeltaA` in `PlotRelDiffs.m`),
  not the complex residual `|h_lm - mirror|/|h_lm|` used in the previous version (that one mixes amplitude and phase).
  Both vanish for equatorial orbits. Tell me if you'd rather keep the complex residual.
- Linear (not log) bottom axis, since both quantities can be signed/zero.
- No numerical curves; the `(l,m)` defaults and `0<m<=l` check stay.

## Check
Waveforms aren't in this sandbox, so you run `Fig2_SymAsym(a,iota,2,2)` and I read errors. Equatorial inclination
(iota=90) should give residuals at round-off level.

## Docs
None.
