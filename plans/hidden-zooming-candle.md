# Sync CLAUDE.md maps after campaign Phase 1

## Context
`/sync-claude-md` on the root map. The root `CLAUDE.md` is untracked and has no `verified` sha,
so it was checked line by line against the code. One line was already false: the IMBH PE script
is **identical** to the POP3 script at 7dda2f4 (no injection-default or `--duration` difference),
and since a566638 the POP3 copy has the campaign flags. The root map delegates POP3 to
`POP3/CLAUDE.md`, which a566638 made stale in 4 places (`-M` frame, flow selection, the
`.npz` gotcha, wrapper behaviour). That edit is PLAN.md Phase 2 step 9, pulled forward here.

**Where:** `tests/POP3`, working tree, no commit (both files untracked; commit left to you).

## Steps
1. `CLAUDE.md` (root):
   - add `<!-- verified: a566638 2026-11-29 -->` as line 1;
   - Cross-project, replace the "copies that differ only in injection defaults…" bullet with:
     `- IMBH/PE_runs/nested_gw_Universal.py is the POP3 script as of 7dda2f4; the POP3 copy adds the campaign flags (--sampler_seed, --flow, --mc_cut, --outdir, --nlive/--npool/--dlogz, run_info.json). Apply general PE-script fixes to both; keep the campaign flags POP3-only until IMBH gets its own campaign.`
2. `POP3/CLAUDE.md`:
   - add `<!-- verified: a566638 2026-11-29 -->` as line 1;
   - Commands: `-M` comment → "`-M` is the DETECTOR-frame chirp mass"; add
     `./launch_campaign.sh <all|E1|E1b|E2|E3|E4> [--dry]` (SLURM array over `campaign/runs.tsv`)
     and `python campaign/preflight.py [--heavy_tail]` (SNR / chirp time / flow rank of the injections);
   - Pipeline 2: "The logit flow … is used whenever its `.npz` exists, else the box-uniform one" →
     "`--flow logit|boxuniform` (default logit) picks the flow; missing files abort the run.";
   - Pipeline/reports line: add `PE_runs/campaign/` (PLAN.md: campaign plan and predictions);
   - Conventions: campaign runs write `campaign/outputs/<run_id>/` (ignored), each with `run_info.json` (commit, seeds, fork sha1s, ln Z);
   - Gotchas: delete "Dropping a logit `.npz` … silently switches"; `npool=32` line → "`--npool` (default 32) must match `--ntasks-per-node`; …";
     `lal_bbh_in_band` line → it always counts waveform calls (`<label>_waveform_counts.txt`) and returns the zero waveform only with `--assign_zero_to_outband_signals`;
     add "Local runs with `DISPLAY` set: export `MPLBACKEND=Agg`, otherwise bilby's checkpoint plots abort (`Tcl_AsyncDelete`)."

## Decisions
- Pull Phase 2 step 9's POP3/CLAUDE.md edit forward: the stale `-M` frame and flow-selection lines would mislead the next session (and the cluster run).
- "Never run PE locally" stays in memory (user/machine preference), not in the map.
- No README change: it documents neither commands nor flags.

## Check
- Every path named exists (`launch_campaign.sh`, `campaign/preflight.py`, `campaign/runs.tsv`, `IMBH/PE_runs/nested_gw_Universal.py`); flags match `--help` of the POP3 script.
- Both maps stay well under 150 lines. Show `git diff --no-index /dev/null <file>` (untracked) afterwards.

## Docs
These are the docs. PLAN.md step 9 becomes done; mark it in the next Phase 2 handoff.
