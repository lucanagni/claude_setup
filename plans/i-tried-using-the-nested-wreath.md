# Fix: Huang et al. 4:12:13 orbit does not close in `euler_minimal_rotation_geodesic.py`

## Context
Target orbit (Huang et al., end of p. 8): a = 0.5, e = 0.5, ι = 56.72°, p = 5.9614, fully closed with
Ω_r : Ω_θ : Ω_φ = 4 : 12 : 13 → closes after 13 azimuthal orbits. Paper's ι (x = sin θ_min) = code's iota, so that is fine.

Diagnosis (verified by running Dynamics both ways):
1. **Wrong p (main bug).** `geodesic()` passes p as `r0`, but `ICs='eccentric'` ignores `r0` and reads `sr0`
   (default 7). Result with r0: r ∈ [4.667, 14] = 7/(1±0.5), Ω_φ/Ω_r = 2.06 (not resonant).
   With `sr0=5.9614`: r ∈ [3.974, 11.923], Ω_φ/Ω_r = 3.2500, Ω_θ/Ω_r ≈ 3.02 (= 3 within extrema-estimate error) ✓.
2. **3D panel hides eccentricity.** It plots `rh = X/|X|` on the unit sphere, so radial motion is projected out
   and the trail looks circular; and the trail is only the last azimuthal orbit, so closure is never visible there.
3. Default `--norb 6`; closure needs `--norb 13` (Tmax = 1.1·13·T_per ≈ 1353 M > T_c = 4 T_r ≈ 1293 M, enough).

## Where
Current branch (master), working tree, no commit. One file: `Python/examples/euler_minimal_rotation_geodesic.py`.

## Steps
- `geodesic()` → pass `sr0=p` alongside `r0=p` to `Dynamics` → spherical uses r0, eccentric uses sr0; both get p.
- 3D panels → replace `rh = X/|X|` with `Xs = X/max|X|` (particle dot and trail) → keeps radial oscillation, stays inside the unit sphere.
- 3D panels → add the full trajectory `Xs` as a faint static line (like the grey line in the projection panels) → closure visible at a glance.
- docstring / suptitle → say "particle at r/r_max" instead of "r_hat on the unit sphere"; suptitle shows `p`, `e0`, and drops "spherical" / "r_LSSO + delta" when `--sr0` is given.
- docstring → add the example `--ICs eccentric --a 0.5 --e0 0.5 --iota 56.72 --sr0 5.9614 --norb 13`.

## Decisions
- Scale 1/max|X| (not 1/p): keeps apocentre on the sphere, so frame axes (unit length) and orbit share the plot.
- Keep the moving trail at one azimuthal orbit; the full static orbit shows closure.

## Check
`conda run -n KerrInclinedOrbits python Python/examples/euler_minimal_rotation_geodesic.py --ICs eccentric --a 0.5 --e0 0.5 --iota 56.72 --sr0 5.9614 --norb 13 --save <scratchpad>/huang.gif --frames 120`
plus a printed check that |X[-1] − X[0]| / p is small (orbit closes). Visual check of the GIF.

## Docs
None (README/CLAUDE.md don't describe this example's options).
