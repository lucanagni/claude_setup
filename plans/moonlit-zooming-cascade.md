# Pick p from an r–θ resonance (z, w, v) in euler_minimal_rotation_elliptic.py

## Context
Huang et al. label r–θ periodic orbits by (z, w, v) with q_θ = Ω_θ/Ω_r − 1 = w + v/z (Eq. 2.22) but give no p for figs 3–4. The goal is to let the user pass either p (`--sr0`, as now) or the triad, and have the script solve for the resonant p at the given (a, ι, e). If no solution exists, the script exits with an error. An inline prototype already reproduces the 4:12:13 orbit (Ω_θ/Ω_r = 2.99997 at p = 5.9614).

**Where**: master, working tree, no commit. One file: `Python/examples/euler_minimal_rotation_elliptic.py` (untracked).

## Steps
- **Imports**: add `math.gcd`, `scipy.integrate.quad`, `scipy.optimize.brentq` and `kerrorbits3d.initial_conditions.kerr_constants`.
- **New `theta_r_ratio(a, p, e, iota)`**: returns Ω_θ/Ω_r = Λ_r/Λ_θ from Mino-time periods.
  - (E, L_z, Q) come from `kerr_constants`, which also raises for an unbound or plunging orbit.
  - r_3, r_4 are the two smallest roots of the quartic R(r).
  - Λ_r = ∫₀^{2π} √(1−e²)/(1+e cos χ) / √((1−E²)(r−r_3)(r−r_4)) dχ, with r = p/(1+e cos χ).
  - Λ_θ = ∫₀^{2π} dψ / √(Q/z_m² − a²(1−E²) z_m² cos²ψ), with z_m = sin ι. This form is also valid at a = 0.
  - It returns NaN where `kerr_constants` fails, i.e. inside the separatrix.
- **New `resonant_p(a, e, iota, z, w, v)`**:
  - Validate the triad as the paper defines it (z ≥ 1, w ≥ 0, 0 ≤ v < z, gcd(v, z) = 1) and require a non-equatorial orbit.
  - Scan p on a log grid and find the first sign change of `theta_r_ratio − (1 + w + v/z)`, then refine it with `brentq`.
  - If there is no sign change, `SystemExit` with the target and the ratio range the scan reached.
- **argparse**: put `--sr0` and a new `--zwv Z W V` (`nargs=3, type=int`) in a mutually exclusive group, so passing both is an argparse error. `--sr0` keeps its default of 5.9614, which applies when neither is given. When `--zwv` is given, p = `resonant_p(...)` and the script prints p and the check Ω_θ/Ω_r.
- **Suptitle**: with `--zwv`, show `(z,w,v)` and the solved p.
- **Docstring**: add a usage line for the Huang fig. 4 case, `--a 0.9 --e0 0.5 --iota 60 --zwv 2 1 1 --norb …`.

## Decisions
- Scan grid: 200 log-spaced points over p ∈ [1, 200]. Points inside the separatrix return NaN and are skipped. As p → ∞, Ω_θ/Ω_r → 1, so any target > 1 should have a root in this range. The paper states q_θ is monotonic, so there is a single root.
- `brentq` tolerance: xtol = 1e-12.
- Equatorial orbits (ι = 0 or 180°) are rejected, because Q/z_m² is 0/0 there.
- `quad` gets `limit=200`. IntegrationWarnings are silenced during the scan only.
- The resonance solve uses the `--e0` given by the user. ICs are not forced: with `--ICs spherical` and e0 = 0, the solved p goes to r0 as now.

## Check
- `conda run -n KerrInclinedOrbits python Python/examples/euler_minimal_rotation_elliptic.py --a 0.5 --e0 0.5 --iota 56.72 --zwv 1 2 0 --frames 5 --norb 13 --save <scratchpad>/t.gif` should print p near 5.9614 for the fully closed 4:12:13 orbit (Ω_θ/Ω_r = 3, so (1,2,0)).
- `--a 0.9 --e0 0.5 --iota 60 --zwv 2 1 1` should print p ≈ 4.848891.
- `--zwv 1 0 0` should exit with the error, since the target ratio 1 is only reached as p → ∞.
- Passing `--sr0` and `--zwv` together should give an argparse error.

**Docs**: none (example script; README does not list it).
