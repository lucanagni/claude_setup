# Is the axis instability really a time-step problem?

## Context
`report/` (tables from `report/dtmax_table.py`) matches my earlier numbers. It is a port of the same estimate as `TeukStableTimeStep()`, not an independent check. For example, m=2, ny=641 gives CFL_max = 1.71, and my eigenvalue scan showed ny=561 stable and ny=641 unstable at CFL 2. So the report agrees with me by construction.

The user saw blow-ups at `evolve_cfl` < 1. At every grid in the report, CFL < 1 is below the predicted limit. If those runs used such grids, the explosion is not the RK4 time-step limit. It would have to be a dt-independent instability (an eigenvalue of the semi-discrete operator with Re λ > 0), which my analysis could not see:
- The radial direction was treated as periodic. The horizon one-sided closures (`FD_DS_6`, `FD_DDS_6`, `FD_DLS*_6` with `teuk_stencils = sided`) were never modelled, and the blow-up starts exactly at the horizon near θ=π.
- I ranked modes by |R(z)|/exp(Re z). That metric filters out genuine growth (Re λ > 0) by design.
- Only 3 radii and 4 radial wavenumbers were sampled. Sources and dissipation were ignored.

Increasing nx curing the problem fits both explanations: a smaller dt, or better resolution of the horizon closure region.

## Where
Scratchpad only (`/tmp/claude-1000/-home-luca-repos-teukode/cbb827fd-be2f-4c78-ae42-dadb2cc6c557/scratchpad`). No repo edits, no git operations.

## Steps
1. `scratchpad/teuk_np.py`: a vectorised numpy port of `TeukRHS_SFD_homog` (`parallel/src/teuk/teuk_rhs.c`) for fd_order 6, including:
   - the sided radial closures and the parity ghosts of `TeukGhosts_nnAx`;
   - `TeukCoefs_HH` (reused from `report/dtmax_table.py`);
   - RK4 as in `RK4ls` (`parallel/src/evolve/rk.c`).
   Purpose: reproduce the real discrete operator, boundaries included.
2. `scratchpad/growth.py`: evolve random noise in vacuum and measure the exponential growth rate of max|φ|, and where it peaks, for:
   - the user's failing case (m, nx, ny, CFL);
   - CFL ∈ {2, 1, 0.5, 0.25} at fixed grid. If growth does not drop with dt, the instability is semi-discrete, not RK4.
3. Repeat step 2 with three variants to isolate the cause:
   - (a) `teuk_stencils = centered` plus `EEAx` extrapolation;
   - (b) horizon closure replaced by a lower-order one;
   - (c) the axis potential term dropped near the axis (diagnostic only).
4. Report the findings, and propose a code fix as a separate plan only once the cause is identified.

## Decisions
- **Grid:** reduced nx (e.g. 901) at the same Δθ as the failing run, to keep the numpy runs to minutes. This changes Δx/Δθ, so the user's exact grid is checked last. Noise is 1e-10, and runs last until growth is clear or t = 50.
- **Instability criterion:** "dt-independent" means the growth rate changes by less than 20% when CFL is halved twice.
- **Physics:** M=1, a=0.5, s=-2 and HH coordinates, as in the parfile.

## Needed from the user
The failing run's m, nx, ny, `evolve_cfl`, `teuk_stencils`, whether it was vacuum or sourced, and whether it used the rebuilt executable. Did it print the new stability WARNING?

## Check
`python3 growth.py <m> <nx> <ny> <cfl>` prints the growth rate and the (r, θ) location of the peak. As a sanity check, the CFL=2, m=2, ny=641 case must blow up, matching the earlier eigenvalue result.

## Docs
None. `report/teuk_dt_stability.tex` would need a caveat only if the cause turns out not to be dt.
