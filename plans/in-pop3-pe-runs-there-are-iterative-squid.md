# Overplot POPIII vs Default PE runs + Bayes factors

## Context
`POP3/PE_runs/` holds paired runs `POPIII_output_<tag>` (flow prior, `<label>_result.pkl`) and
`DefaultPOPIII_output_<tag>` (analytic prior, `<label>_result.json`) for 5 injections
(M189/265/288/412/428). `POPIII_…M288…` failed (only `resume.pickle`), and `POPIII_…M420…` is an old run
with no Default partner. Goal: one script that overlays each valid pair and reports ln BF.
`plotting/corner_overplot.py` does one pair with hard-coded `NewTests/` paths; the new script reuses its
loading and styling but loops over pairs.

## Where
Current branch `main`, working tree, no commit. One new file.

## Steps
- `POP3/plotting/compare_PE_pairs.py` (new):
  1. Scan `--runs_dir` (default `POP3/PE_runs`, resolved relative to the script) for `POPIII_output_*`; pair each
     with `DefaultPOPIII_output_<same tag>`. Skip a pair, with a printed reason, when either result file is
     missing → drops M288 and M420 automatically (no hard-coded skip list).
  2. Load POPIII via `pickle.load` (needs the bilby fork for `ZukoJointPrior*`), Default via
     `bilby.result.read_in_result`.
  3. Per pair: corner overlay of `mass_ratio, chirp_mass, luminosity_distance` (dL in Gpc), truths from
     `result.injection_parameters`, same colours/styling as `corner_overplot.py` (Default filled slateblue,
     POPIII black dashed, orange truths). Save `corner_<tag>.png` (dpi 300).
  4. Bayes factor: `lnB = lnZ_POPIII − lnZ_Default`, `σ = sqrt(σ₁² + σ₂²)` from `log_evidence_err`, plus `log10 B`.
  5. Write `bayes_factors.csv` (tag, M, q, z, lnZ each, lnB, σ, log10B) and print the table;
     save `bayes_factors.png` (lnB ± σ per injection, horizontal line at 0).
  6. Sanity checks, printed as warnings: `log_noise_evidence` differs between the two runs of a pair (would
     mean different noise realisations → BF not comparable); any `Constraint` in either `result.priors`
     (would need the `+ ln f` correction from `reports/prior_truncation/`).

## Decisions
- Plot only q, Mc, dL: spins and the other 9 params are `DeltaFunction` in these runs, so constant columns would break corner.
- Sign convention `lnB > 0` favours the POPIII flow prior, matching `corner_overplot.py`'s printout.
- No `ln f` correction: the PE script deletes `mass_1`/`mass_2` constraints, so no `Constraint` priors remain (checked at runtime, step 6).
- Output dir default `POP3/Plots/PE_comparison/` (`--out_dir` to override); `--show` flag to display figures, off by default.
- Pairs found by directory name, so new runs are picked up without edits.

## Check
```bash
cd POP3 && ~/miniconda3/envs/dingo/bin/python plotting/compare_PE_pairs.py
```
(`dingo` env has the bilby fork at `/home/luca/repos/bilby`.) Expect 4 pairs processed, M288 and M420 reported as
skipped, 4 PNGs + CSV + summary PNG in `Plots/PE_comparison/`.

## Docs
`POP3/CLAUDE.md` Commands: add one line `python3 plotting/compare_PE_pairs.py  # overlay all POPIII/Default pairs in PE_runs + ln BF`;
Pipeline step 3: mention it next to `corner_overplot.py`.
