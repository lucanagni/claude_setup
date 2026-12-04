# Plan: write the handoff note

Write the note below to `.claude/handoffs/2026-11-10-teukode-auto-dt-convergence.md`. It is the only change.

---

# Teukode angular convergence with teuk_cfl = auto (per-run dt)
2026-11-10 · branch master @ 8f9905e

## Goal
Find the angular resolution (grid_ny at grid_nx = 3201) at which Teukode converges for inclinations up to 80°.
The runs use the cluster launcher `scripts/teuk_angular_convergence.py`; the analysis script comes later.

## State
- Done: the first campaign blew up on every run (`teuk_cfl = cart`, common DT = 0.45·π/961, above the
  axis stability limit).
- Done: script rewritten to use `teuk_cfl = auto` with stages `probe | prepare | pilot | submit`.
  Committed by the user in 80c35c9. README.md:78 updated (still uncommitted).
- Done on the cluster (per the user): `probe` and then `pilot`. `pilot` parsed the probe logs into
  `ROOT/dt_stable.csv`, deleted `ROOT/probe/` and submitted the pilot. So far the pilot works.
- Not done: `prepare` (the full 180-run campaign) and `submit`.
- Uncommitted, not part of this task: Python/kerrorbits3d/teukode.py + tests/test_teukode.py
  (the user's work in progress on run_id naming by iota).

## Decisions
- Each run has its own dt: `dt = OUT_DT/k`, `k = ceil(OUT_DT/(dt_stable·(1 − 1e-6)))`.
  With OUT_DT = 0.1, every run writes at the same times t = n·0.1, so the comparison needs no interpolation.
  The RK4 time error, ~(ω·dt)⁴ ≈ 1e-12, is negligible next to the angular error.
- dt_stable for each (a, ny, m), 36 in total, from a probe: `evolve_tmax = 0`, `evolve_cfl = PROBE_CFL = 10`.
  Teukode prints "reducing dt = … to stable dt = X". The limit doesn't depend on iota, so there is one probe
  per (a, ny, m), all run in one 32-task job.
- The real runs keep `teuk_cfl = auto` as a safety net. evolve_tmax is rounded DOWN to a multiple of
  OUT_DT, so geodesic runs never go past the end of the trajectory.
- Order: probe → pilot → prepare → submit. `submit` reads `ROOT/manifest.csv`, which only `prepare` writes.
- Rejected: one common dt from the finest grid (too costly); per-run auto dt with interpolation
  (interpolation error ~1e-6 at OUT_DT = 0.1, comparable to the finest-grid differences); a Teukode
  change making auto round dt to OUT_DT/k (one more uncommitted Teukode change).

## Open questions
- Pilot: does 3201x961 stay stable over tmax = 300? Is 72 h enough for the full runs (dt down to ~5e-4)?
  The pilot logs and run times will answer this.
- Run IDs on the cluster are `th0…` or `iota…`, depending on the kerrorbits3d install there.
- Swap `pilot` and `prepare` in the script's docstring usage so it shows the order above (the user hasn't
  asked for it yet).

## Next step
Check the pilot's logs on the cluster: no blow-up, the Teukode output looks sane, and the run time
extrapolates to under 72 h for tmax ≈ 1000. Then run `python teuk_angular_convergence.py prepare`
followed by `submit`. After that, write the analysis script (read the runs with `collect_teukode_run`
in teukode.py).

## Pointers
- scripts/teuk_angular_convergence.py: the docstring describes usage, layout and the time-step rule.
- /home/luca/repos/teukode/parallel/src/teuk/teuk.c:138-280 (TeukStableTimeStep, auto);
  src/main/main.c:75-105 (main loop, output every itout steps).
- Previous note: .claude/handoffs/2026-11-08-teukode-angular-convergence.md.
