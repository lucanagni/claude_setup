# Verify the iota run-ID naming now that kerrorbits3d is editable

## Context
The th0 → iota rename of the run ID (`Python/kerrorbits3d/teukode.py`: `run_id`, `_legacy_th0_run_id`,
the check in `extend_teukode_input`; tests in `Python/tests/test_teukode.py`) is already in the working tree
(uncommitted). With the old regular install the env loaded the stale site-packages copy, so outputs were still
`th0…`. The env `KerrInclinedOrbits` now has an editable install pointing at `/home/luca/repos/teobiresumsprecessing/Python`,
and `tk.run_id(...)` already returns `geod_a0.9000_iota80.000_r008.000_q1e+03`. No code edit is needed; this plan only verifies.

## Where
master, working tree, no commit. Files are written only in the scratchpad.

## Steps
1. `cd Python && conda run -n KerrInclinedOrbits pytest -q tests/test_teukode.py`: the new/updated run_id and
   legacy-folder tests pass against the working-tree code.
2. Scratchpad dry run of the launcher's naming: write a fake `dt_stable.csv` (a ∈ {0.9}, ny ∈ {161, 961}, m ∈ {2, 4},
   dt_stable = 1.4e-3) under `<scratchpad>/angconv/`, then run
   `python scripts/teuk_angular_convergence.py pilot --dry-run --root <scratchpad>/angconv`, and check that
   `pilot/trajectories/DB_dyn_*`, `pilot/par/*` and `manifest.csv` all say `iota80.000`, with no `th0`.

## Decisions
- Fake dt_stable = 1.4e-3: just below the earlier DT = 0.45π/961 ≈ 1.471e-3, so k = ceil(0.1/dt) is sensible. It only exercises the naming, not physics.
- No code edits: the rename is already implemented, and old th0 folders are still accepted by `extend_teukode_input`.

## Check
Steps 1 and 2 above. Out of scope: the cluster needs its own editable (or fresh) install of kerrorbits3d from this
working tree, or it will keep writing th0 names.

## Docs
None. The CLAUDE.md map is unaffected (no module, command, or env changes).
