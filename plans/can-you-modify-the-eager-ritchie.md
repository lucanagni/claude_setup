# Plan: asymmetric-part plot in Fig2_SymAsym.m

## Context
`Matlab/BD_precessing/NewPaper/Fig2_SymAsym.m` (the file is named `Fig2_SymAsym.m`, not `Fig2_SymmAsymm.m`) shows the mirror-symmetry test h_lm vs (-1)^l h*_{l,-m} and their relative amplitude and phase differences. We add a second figure that shows the antisymmetric part of the mode directly.

## Where
Current branch (master), working tree, no commit.

## Steps
- `Fig2_SymAsym.m`, after `mirror = ...` (line 62): compute `hasym = 0.5*(hp - mirror)`, i.e. ½(h_lm − (-1)^l h*_{l,−m}). Also print `max|hasym|/max|hp|`.
- `Fig2_SymAsym.m`, after the existing figure (before `return`, line 104): open a new `figure` with the same size, axes style, `t_in`/`t_end` window and `tLR` xline. One axis, two curves: `imag(hasym)` (solid, `MyColors('r1')`) and `abs(hasym)` (dashed, black). ylabel `$h^{\rm asym}_{lm}/\nu$` (`h^{\rm N,cp,asym}` in the co-precessing case, built from `hlab`). Legend `$\Im[\cdot]$`, `$|\cdot|$`, northwest.
- Header comment: add a line describing the second figure.

## Decisions
- Sign: (-1)^l as in Eq. (3) and in `mirror`. For your formula ½(h_lm − h*_{l,−m}) this is the same for even l (default l = 2) and differs for odd l. Taking the formula literally for odd l would return the symmetric part.
- Component: `imag`, to match the top panel of figure 1, which plots `imag` even though its ylabel says `\Re`. That ylabel mismatch already exists and I leave it unchanged. Say if you want it fixed.
- Separate figure rather than a 4th tile, so figure 1 stays as it is.

## Check
`matlab -batch "cd Matlab/BD_precessing/NewPaper; Fig2_SymAsym(0.9,60,2,2); Fig2_SymAsym(0.9,60,2,2,'coprecessing')"` (needs `/home/luca/waveforms/K/plunge/th0_30/a09`-style data; I'll check which runs exist). It should open two figures without errors.

## Docs
None.
