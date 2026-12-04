# POP3 PE campaign: results and Phase 2 plan (rev. 2, after plan-critic)

## Context
The 43-run campaign (`POP3/PE_runs/campaign/PLAN.md`) ran on the LNGS cluster. **40 runs finished and 3 hit the 24 h wall.**
- The 3 are E1 M288 (flow) and the light E4 pair (cut at 50 and no cut, injection (80, .9, 4)).
- Provenance: all 40 finished runs are at commit a566638 with a clean script, on fork 75ca90f8. The cluster sha1s of `joint.py`/`dynesty.py` equal the local ones.
- This plan (A) resumes the light E4 pair and (B, C) does PLAN.md Phase 2 (steps 6–9). The findings below go into the report.

## Findings (read-only analysis of `run_info.json`, the results and the checkpoints)
Arm means over 5 seeds. The error is the SEM from the seed scatter, with about 8 degrees of freedom.

**E2: claim 3, evidence normalisation**
- **Default, wrapper off minus on: +3.06 ± 0.18** (predicted +3.19, 0.7σ away).
  - This implies f_oob = 0.953 against the predicted 0.959. The earlier unrecorded runs gave +2.85 ± 0.22.
  - Consistent with the mechanism. Caveat: the wrapper-on arm runs over a likelihood plateau, which can bias ln Z itself (Fowlie, Handley & Su 2021).
- **Flow, off minus on: +0.064 ± 0.070** (predicted +0.076). Consistent with both the prediction and 0.
  - 95 % bounds: one-sided < 0.19 (t₈); two-sided < 0.23.
- Posteriors are identical with the wrapper on and off, for both priors.
- **ln BF(flow vs Default):** 9.72 with the wrapper, 6.72 without.
- **Seed scatter against dynesty's logzerr:**
  - Flow arms: 0.12 / 0.10 against 0.114. Match.
  - Default, wrapper off: 0.156 against 0.152. Match.
  - **Default, wrapper on: 0.372 against 0.167.**
    - χ²₄ = 19.8, p = 5e-4; about 2e-3 after correcting for testing 4 arms.
    - The ratio lies in ×1.3–×6.4 (95 %).
    - Per seed: −14.057, −14.217, −13.460, −13.632, −13.373. No single outlier.
  - Suspect: the ≈95 % plateau at an ln L-ratio of exactly 0. Not verified; Phase B adds a diagnostic.

**E4: claim 4, Mc cut**
- **Cut 300:**
  - ln Z_cut − ln Z_nocut = +0.197 ± 0.091 (predicted +0.223); −0.025 ± 0.091 after + ln f.
  - **The data are consistent with the ln f correction and favour it over no correction at about 2.4σ.**
  - The minimum posterior Mc is 375–387, above 330. Posteriors are unchanged.
- **Cut 50 vs no cut (light injection):** timed out at dlogz 0.96 and 1.85. Provisional, from the checkpoints:
  - posteriors are identical (Mc [79.84, 80.15] against [79.80, 80.16]; q and dL match);
  - no crash;
  - partial ln Z (dead points + live points × X_final) 538.11 against 538.18. The live-point term adds about 1.2 nats with an unquantified truncation error, so **no equality claim until the resumed runs finish.**

**E3: claim 2, box-uniform vs logit flow**
- Box-uniform: 318 and 541 failed calls (0.009 % and 0.006 %). **All are "XHM not valid at mass ratios beyond 1000"; there are no q > 1 failures.**
- ln Z and posteriors match the logit runs within the scatter.
- The logit flow's 0 failures follow from its construction: q ≥ sigmoid(y_lo) ≈ 0.0104, so it is not a measured result.
- **Verdict:** the problem the logit flow removes is the q < 1e-3 edge. q > 1 spillover never caused a failure.

**E1 / E1b: flow vs Default** (one noise realisation, seed 1: a per-event diagnostic, not a calibration test)

| injection (rank) | ln BF flow−Default | 90 % width Mc / q (flow vs Default) | inj. percentile Mc/q (flow · Default) |
|---|---|---|---|
| 420,.9,10 (.81, E2 ref) | 9.72 | 12.5 vs 19.4 / .30 vs .35 | .84/.67 · .90/.82 |
| 189,.95,10 (.55) | 10.0 | 4.3 vs 6.8 / .25 vs .34 | .95/.94 · .91/.90 |
| 412,.65,7 (.47) | 8.3 | 25.8 vs 26.4 / .20 vs .19 | .49/.47 · .84/.83 |
| 265,.29,11 (.41) | 8.0 | 71.7 vs 74.8 / .26 vs .23 | **.07/.06** · .25/.23 |
| 428,.11,4 (.04 tail) | 1.9 | ≈ identical | .61/.64 · .67/.71 |
| 60,.12,1.5 (HPD-95, low) | 4.1 | identical (high SNR) | .69/.58 · .68/.57 |
| 1998,.796,3.7 (HPD-95, heavy) | 4.0 | ≈ identical | dL **.036** · .22 |
| 288,.55,2 (rank 0) | — | flow run unconverged after 24 h | — |

- **Bulk:** the flow is favoured by 8–10 nats, with posteriors up to about 38 % narrower in Mc.
- **Tails:** favoured by only 2–4 nats; the likelihood dominates.
- **Visible pull:** Mc and q upward at q = .29; dL upward for the heavy E1b injection.
- **ln BF against Default** mostly measures the Occam factor of the `dp` box bounds.
- **M288:**
  - The Default run finished in 0.9 h. The flow run reached ln X = −14.3.
  - The flow does **not** exclude the truth: ln p_flow(truth) = −27.75, and the mean ln p_dp − ln p_flow over the Default posterior is only +2.9. The expected information is H_flow ≈ 23.1 + 2.9 ≈ 26.
  - Its slowness is therefore sampler efficiency: the late rate is about 100 it/h, and the live points are bimodal. No posterior or ln BF claim is made from it.

**Infrastructure issues**
- `clean=True` turns off bilby's resume.
- `meta_data=cut_meta_data` is filled in place by bilby, which bloats `run_info.json`.
- The LAL C stderr floods (0.6–0.7 GB per Default run with the wrapper off) get a note only.
- The finished runs still hold their `*_resume.pickle`.

## Where
- Branch `tests/POP3`, working tree.
- Phase A: one commit staging only `POP3/PE_runs/nested_gw_Universal.py`, `POP3/PE_runs/launch_campaign.sh` and `POP3/PE_runs/campaign/PLAN.md`, by name. Then push; this is ssh, so it needs `dangerouslyDisableSandbox`.
- Phases B and C stay uncommitted until you ask.

## Phase A: resume the light E4 pair
1. `POP3/PE_runs/nested_gw_Universal.py`
   - `--resume` → `clean=not args.resume`.
   - `meta_data=None if cut_meta_data is None else dict(cut_meta_data)`: a copy, so `run_info.json` keeps only the cut keys, and no crash without a cut.
   - `run_info.json` gets `resumed: bool`.
   - When resumed, the waveform counts are labelled `"waveform_counts_scope": "resumed job only"`.
2. `POP3/PE_runs/launch_campaign.sh`
   - Flags are parsed in a loop: `--dry` and `--resume`, in any order.
   - The selector is an experiment or a comma-separated list of run_ids. If the number of matched rows differs from the number requested, the script exits with an error.
   - `--resume` refuses any run_id whose outdir already has `run_info.json`, so finished runs can't be overwritten.
   - The job name is `pe_ids` for a list.
3. `POP3/PE_runs/campaign/PLAN.md`: a short "Status" section (results pointer, the resume, M288 not resumed).
4. Docs (map edits):
   - `POP3/CLAUDE.md` campaign command line: add `--resume` and the run_id list.
   - Root `CLAUDE.md` Cross-project: add `--resume` to the POP3-only campaign flags.
5. You, on the cluster:
   - `git pull` on `tests/POP3`;
   - keep the venv and the bilby fork unchanged, because the pickles reference fork classes;
   - run `./launch_campaign.sh E4_p3_cut50_M80_q0.9_z4_s1,E4_p3_nocut_M80_q0.9_z4_s1 --resume`.

## Phase B: analysis (PLAN.md step 6)
6. `POP3/plotting/campaign_figures.py` (new) → `PE_runs/reports/campaign/{figs,tables}/`. Contents:
   - E2/E4 ln Z per seed with the prediction bands;
   - a table of seed sd against logzerr, with the per-seed values;
   - Default plateau diagnostic: the fraction of dead points, and of prior volume, at an ln L-ratio of exactly 0, from the `*_dynesty.pickle`;
   - E1/E1b corner overlays (code copied from `compare_PE_pairs.py`), widths, percentiles, ln BF;
   - E3 failure counts;
   - M288 checkpoint diagnostics (ln X reached, live-point modes, H estimate).
   - Until the resumes finish, the unfinished runs are marked "partial".

## Phase C: report and docs (PLAN.md steps 7–9)
7. `POP3/PE_runs/reports/campaign/campaign.tex` (new): provenance, the predictions stated first, results, and a verdict per claim. Limits:
   - the flow arm of E2 gives an upper bound only;
   - the E3 confound (the box-uniform flow was trained on the Mc ≥ 50-clipped catalogue);
   - one shared noise realisation and sampler seed for E1;
   - the Default error underestimate and possible plateau bias;
   - logit q bounds that make the 0 failures hold by construction;
   - M288 unconverged;
   - E4-light waveform counts that cover the resumed job only.
8. `stale_runs_review.md` + `stale_runs_review/flow_fractions.py`: relabel the "current bounds" Default row as `di`, and add one campaign outcome line per claim.

## Decisions
- **E4 resume budget: the same 24 h limit.**
  - At about 360 it/h (cluster log), cut 50 needs about 2700 iterations (≈ 8 h) and no cut about 3900 (≈ 11 h), from Δln X = ln((e^dlogz − 1)/(e^0.1 − 1)).
  - Checkpoints are about 1 h apart.
- **M288: not resumed.**
  - Going from H ≈ 26 down to ln X = −14.3 needs at least about 12 000 more iterations. At the observed late rate of about 100 it/h (falling), that is about 5 days.
  - The report states it as unconverged and makes no posterior claim.
  - Getting it would need different sampler settings (out of scope; listed as follow-up).
- Partial ln Z, (dead) logaddexp (mean L_live × X_final), is used only as a provisional point estimate with no uncertainty quoted.
- Statistics wording: t₈ bounds, a ×4 correction for the χ² test, and "consistent / favoured at Nσ" instead of "validated / confirmed".
- No new runs for the Default-error mismatch.
- IMBH script untouched (campaign flags stay POP3-only).

## Check
- Phase A:
  - `bash -n POP3/PE_runs/launch_campaign.sh`;
  - `./launch_campaign.sh E4_p3_cut50_M80_q0.9_z4_s1,E4_p3_nocut_M80_q0.9_z4_s1 --resume --dry` lists 2 commands with `--resume`;
  - the same with `E2_p3_M420_q0.9_z10_s1` is refused, and with a mistyped id fails;
  - `/home/luca/miniconda3/envs/dingo/bin/python nested_gw_Universal.py --help | grep resume`;
  - a one-line Python check that the `meta_data` expression works for `None` and for a dict.
  - No local PE run.
- Phase B: `MPLBACKEND=Agg /home/luca/miniconda3/envs/dingo/bin/python POP3/plotting/campaign_figures.py`; its tables reproduce the numbers above.
- Phase C: `latexmk -pdf campaign.tex`.
- Phases run one at a time, with `git diff --stat` after each.
