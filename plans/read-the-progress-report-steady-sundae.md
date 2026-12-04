# Pilot blow-up (a=0.9, iota=80, 3201x961): diagnosis and discriminating runs

## Context
The pilot (a=0.9, iota=80, ny 161/961, m 2/4, tmax=300) shows the 961/m=4 run exploding. Findings from `angconv/pilot`:

- **Both ny=961 runs are unstable**, not only m=4. 961/m=2 starts growing at the horizon at t≈240 and reaches scri at t≈280 (|h22| 0.3 → 6 by t=300).
  The ny=161 runs stay bounded.
- Clean exponential, **same rate at every l and at both extraction radii**: 0.575/M (m=4), 0.287/M (m=2). One global unstable eigenmode.
  It shows first at the horizon (m=4: t≈100) and 35–55 M later at scri.
- The growing mode's phase jumps by about 1.5 rad between output samples, so its frequency is at or above the output Nyquist (31/M).
  It is a grid-scale numerical mode, not a physical one.
- The trajectory is clean: r = 5.844 constant, θ ∈ [10°, 170°], C and E conserved. The source is ruled out.
- Time step: dt = 0.986·dt_stable (m=4) and 0.9986·dt_stable (m=2) at 961. The ny=161 runs use 0.977–0.982·dt_stable and are stable.
- `dt_stable` is only an *estimate*: `TeukStableTimeStep` (`teukode/parallel/src/teuk/teuk.c:151`).
  It is a pointwise frozen-coefficient bound, using **centered** stencil symbols and RK4's imaginary-axis limit 2√2, with a 0.95 factor.
  The runs use `teuk_stencils = sided` and `fd_kodiss_use = no`, and the axis parity ghosts and the x_min one-sided closure are not in the bound.
- In dt_stable.csv, the m=4/m=2 ratio is ≈1 at ny=161 (x-limited) but 0.73 at ny=961.
  So at 961 the axis term (m+s)²/sin²θ sets dt: it is the only pilot regime where the estimator's axis bound is the active constraint.
  It is also the only regime that blew up.

**Leading hypothesis**: near the axis (and the horizon–axis corner) the estimator underestimates the true spectral radius.
The launcher's 1e-6 margin then puts dt above the real limit.
**Alternative**: a dt-independent semi-discrete instability (sided stencils / axis BC with the imaginary a·m coefficients).
The growth rate scales exactly ∝ m (ratio 2.00), which hints at this.
The runs below decide between the two.

Aside (not the blow-up): at ny=161, m=2 has |h22| at scri 100–250× larger than at 961, in bursts once per orbit (≈92 M).
The m=4 runs agree within ~20%. A likely cause: for s=−2, m=2 the factor m+s vanishes at θ=0, so the field does not vanish on that axis, and the particle passes θ=10°.
This is a resolution result for the campaign itself; I'm not acting on it now.

## Where
master, working tree, no commit. New untracked file under `angconv/diag/` (mirrors ROOT/diag on the cluster).

## Steps
1. `angconv/diag/make_diag.py` (new, stdlib only, run on the cluster from ROOT) → copies the pilot 961/m=4 parfile and job and writes 5 variants under ROOT/diag/{par,jobs,logs,runs} by replacing single par lines. It calls sbatch unless `--dry-run` is given. This tests dt dependence and the remedies without touching the self-contained launcher.
   - D0 control: pilot dt (k=53), plus 1D output (below), to locate the mode: axis vs horizon.
   - D1: k=59 → dt = 1.695e-3 = 0.885·dt_stable (≈10% margin).
   - D2: k=106 → dt = 0.493·dt_stable.
   - D3: pilot dt, `fd_kodiss_use = yes` (σ = 0.07, the template's value).
   - D4: pilot dt, `teuk_stencils = centered`.
2. Scratch analysis `…/scratchpad/onset.py` (exists) → extend it to read ROOT/diag/runs. Per variant, print onset time, growth rate and the D0 1D profiles near the axis vs at the equator.

## Decisions
- Case: a=0.9, iota=80, 961, m=4. It is the fastest-growing case (0.575/M), so the verdict comes soonest.
- evolve_tmax = 160. With k=53, the horizon field is at 1e7 by t=150 and scri onset is at ≈155.
  Cost ≈ 5 h per run at k=53 (the pilot took 8.9 h for 300 M), ≈ 5.3 h for D1 and ≈ 9.5 h for D2, 32 cores each.
- k values keep dt = 0.1/k, so outputs stay on the t = n·0.1 grid and compare directly with the pilot.
- D0 1D output: `output_1d = rphi iphi`, every 1 M (`output_1d_it = 10k`), `di = 8`, `dj = 1`.
  It writes y-profiles at x = 1.2556 and 10, and x-profiles at y = first staggered point (0.0016) and π/2.
  Full y resolution is needed to see an axis mode.
- Interpretation:
  - D1 stable → estimator too optimistic: add a safety factor to the launcher's `run_step`, size it from D1/D2, re-prepare all runs (961/m=2 needs it too).
  - D1 and D2 grow at ≈0.57/M → semi-discrete instability. D3/D4 show which remedy works, and a=0 would be the next test of the a·m dependence.
- Not run now: a=0 (needs a new trajectory), ny=481/641 thresholds.

## Check
On the cluster: `python angconv/diag/make_diag.py --dry-run`, then diff one variant parfile against the pilot parfile (only the intended lines differ). After the jobs end, copy diag back and run `conda run -n KerrInclinedOrbits python <scratchpad>/onset.py`.

## Docs
No map/README change. After the results, update the progress log with `/sync-angconv`: pilot results, then the diagnosis.
