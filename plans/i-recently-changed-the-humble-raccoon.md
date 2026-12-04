# Plan: label Python Teukode run folders by iota (port of DB_write_kerr_dynamics.m)

## Context
`DB_write_kerr_dynamics.m` now names the run `a%.3f_i%.1f_r0%.3f_q%.0e` (was `a%.4f_th0%.3f_...`).
Python's single source of the label is `run_id(dyn)` in `Python/kerrorbits3d/teukode.py:146`; folder
`DB_dyn_<ID>`, trajectory `DB_OneCol_<ID>.dat`, parfile names, `.sub` names, `outdir` and the collect/compare
scripts all derive from it. Eccentric runs already use `iota`, and spherical retrograde (iota>90) already
uses `iota`; only the prograde/legacy spherical branch (`teukode.py:166-168`) still uses `th0`.

## Where
Current branch (master), working tree, no commit.

## Compatibility check (done, read-only)
- `iota` is always set on `Dynamics` (`dynamics.py:119-137`), including a<0 legacy (iota = 90 - th0), so labelling by iota never fails.
  Same label as Matlab in all cases (Matlab uses `obj.iota`).
- Consumers of the ID are all derived from `run_id`, none parse `th0` out of it: `parfile_name`, `write_parfiles`,
  `existing_parfiles` (takes ID from folder name), `extend_teukode_input` (`teukode.py:492`), `scripts/eccentric_dynamics.py`.
- Readers of run names: `scripts/compare_hlm.py:run_params` already accepts `i`, `iota` and `th0` (th0 -> iota), so old and new
  names both load. `compare_asym.py`, `compare_nr.py` use `iota` already.
- **Break risk 1**: `extend_teukode_input` (`teukode.py:490-493`) raises if the folder's `dynamics.npz` gives a run_id different
  from the folder name -> folders created with the old `th0` names can no longer be extended. (Fix choice below.)
- **Break risk 2**: tests with hard-coded old IDs (below).
- Not affected: catalog paths `scripts/data/th0_*/a*/wf.mat` (NR data, `conftest.py`, many tests/scripts) - unrelated to the run label, keep.
  `Python/build/lib/` is a stale build copy, ignore.
- Collision: `%.1f` (Matlab) loses inclinations finer than 0.1 deg (33.33 and 33.30 -> same folder), `%.3f` does not.

## Steps
1. `Python/kerrorbits3d/teukode.py:run_id` - spherical branch: always `a{a}_i{iota}_r0{r0}_q{q}`, drop the th0/iota `if`;
   update the docstring (lines 147-153).
1b. `teukode.py` - add `_legacy_th0_run_id(dyn)`; in `extend_teukode_input` relax the check to `ID not in (run_id(dyn), legacy)`.
2. `Python/tests/test_teukode.py:187-188` (`test_run_id_spherical_retrograde`) - new expected IDs for pro (60 deg) and ret (120 deg).
3. `Python/tests/test_teukode.py:139` - replace the hand-written `a0.5000_th045.000_...` ID with the new format (string only, cosmetic).
4. Add tests: (i) `extend_teukode_input` on a folder renamed to the old th0 name still works and keeps the old file names; (ii) spherical a<0 legacy (th0 given) gives iota = 90 - th0 in the ID, and the ID equals the Matlab format string.
5. README.md / `scripts/compare_hlm.py` help text (`..._th045.000`, lines 48, 139): update the example names if they refer to the generated ID.

## Decisions (settled)
- Token/precision: Python convention, `a{a:.4f}_iota{iota:.3f}_r0{r0}_q{q:.0e}` (not Matlab's `a%.3f_i%.1f`).
- Old `th0`-named folders stay usable: `extend_teukode_input` (`teukode.py:492`) accepts `ID == run_id(dyn)` or `ID ==` the legacy th0 ID.
  The legacy ID comes from a small private helper `_legacy_th0_run_id(dyn)` (the old spherical-prograde formula, kept only for this check).
  Everything else in that function already uses the folder's own `ID` for file names, so old folders extend under their old names.
- r0 zero-padding for geodesics and `geod_`/`ecc_` prefixes unchanged.

## Check
```bash
cd Python && conda run -n KerrInclinedOrbits pytest -q tests/test_teukode.py
cd Python && conda run -n KerrInclinedOrbits pytest -q        # full fast suite once at the end (~1.5 min)
grep -rn "th0[0-9{]\|_th0" Python/kerrorbits3d scripts README.md   # no leftover references to th0-labelled IDs
```
Unverified without Matlab data: the `wf.mat` reference tests are skipped (data absent), but they do not use `run_id` for naming.

## Docs
README.md lines mentioning the run-folder name (if any) and the `run_id` docstring. No CLAUDE.md map change (no module/command/invariant moves).
