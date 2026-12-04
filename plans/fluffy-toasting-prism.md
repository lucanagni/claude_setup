# compare_PE_pairs.py: one flag to pick the comparison run (Default or POPIIIzero)

## Context
`POP3/PE_runs/test_bf/runs/` now has POPIII, DefaultPOPIII and POPIIIzero runs for all 5 injections. You want POPIII compared separately against Default and against POPIIIzero, with a single flag choosing which. POPIIIzero dirs store files labelled `POPIII` (`POPIII_result.pkl`), so the reference run's dir prefix and file label differ.

**Where**: `main`, working tree, no commit.

## Steps
1. `POP3/plotting/compare_PE_pairs.py`:
   - Replace `--default_prefix` with `--compare_to {default,zero}` (default `default`). It maps to the reference run's (dir prefix, file label): `default` → (`DefaultPOPIII`, `DefaultPOPIII`), `zero` → (`POPIIIzero`, `POPIII`).
   - Use that dir prefix when pairing, and that label in `load_result`. Use the dir prefix in the legend, ln B text, y-label and skip messages. Each place that hard-codes "Default" or uses `args.default_prefix` (lines 126, 133, 149, 157, 165, 203) gets the new name.
   - `--flow_prefix` stays as it is (POPIII). ln B is still ln Z_POPIII − ln Z_ref.
2. `POP3/CLAUDE.md` line 36: add "`--compare_to zero` compares against `POPIIIzero` runs instead of Default."

## Decisions
- `runs_dir` and `out_dir` defaults are unchanged, so each run gets its own `--out_dir`, which avoids overwriting the CSV.
- The CSV columns `lnZ_default*` keep their names (they hold the reference run) so the schema stays stable. Say if you'd rather have them renamed to `lnZ_ref*`.
- Caveat (report only): I can't tell whether Default used the zero-waveform flag. If it didn't, ln B(POPIII − Default) and ln B(POPIII − POPIIIzero) use different likelihood definitions on the reference side.

## Check
```
cd POP3
PY=~/miniconda3/envs/dingo/bin/python
$PY plotting/compare_PE_pairs.py --runs_dir PE_runs/test_bf/runs --out_dir Plots/PE_comparison_test_bf/default > $SCRATCH/default.log 2>&1
$PY plotting/compare_PE_pairs.py --runs_dir PE_runs/test_bf/runs --compare_to zero --out_dir Plots/PE_comparison_test_bf/zero > $SCRATCH/zero.log 2>&1
```
Expect 5 `[ok]` lines each with no `[warn]`, and tail the logs for the ln B tables.

**Docs**: `POP3/CLAUDE.md` line 36.
