# Review of POP3 progress.txt claims against stale runs in PE_runs/outputs/

## Context
`POP3/progress.txt` lists four remembered conclusions from recent PE tests. The runs in
`POP3/PE_runs/outputs/` (untracked) have no recorded commit or settings. I reconstructed each
run's configuration from its own `.out/.err/.log` (bilby logs the source model, waveform
arguments, prior classes/bounds, constraints, sampler kwargs) and compared with the reports
(`reports/out_of_band_evidence`, `reports/prior_truncation`) and with Monte Carlo fractions of
the two trained flows (local `dingo` env, scratch script
`/tmp/claude-1000/-home-luca-repos-NeuralFlowsGW/9e7dea9d-0c21-45d0-a100-d411b2009258/scratchpad/flow_fractions.py`).

All runs: same injection (Mc_det=420, q=0.9, z=10), noise seed 42 (identical noise evidence
-49908.860 everywhere), nlive=1000, act-walk, dlogz=0.1, duration 16, f_min 5, **sampler
unseeded** (rstate/seed None → repeats are not reproducible).

## Run manifest (reconstructed)
| dir | finished | flow prior | Mc≥50 Constraint | zero-wrapper | catch_wf_errors | ln Z |
|---|---|---|---|---|---|---|
| run_with_M50_cutoff | 10-24 22:15 | **box-uniform (non-logit)**, trained on Mc≥50-clipped data | yes | on | True | -49304.041±0.114 (+ln f → -49304.045); 261 caught LAL fails "q beyond 1000" |
| run_without_M50_cutoff | 10-27 12:51 | logit | no | on | True | -49304.133±0.115 |
| run_without_M50_cutoff_number2 | 10-27 18:45 | logit | no | on | True | -49303.998±0.114 |
| run_without_..._catchwaveformerrors | 10-27 22:14 | logit | no | on | **False** | -49304.129±0.115; 0 LAL fails |
| run_nocutoff_nologit | 10-28 09:37 | box-uniform (clipped-trained) | no | on | **False** | **crashed**: XHM "mass ratio beyond 1000" at q=8.1e-4, during sampling |
| run_Default_wrapper | 10-28 10:51 | Default (old bounds) | – | on | False | -49313.373±0.165; 20% of calls out of band |
| DefaultPOPIII_output (top) | 10-28 14:45 | Default (same bounds) | – | **off** | True | -49310.523±0.152; 1.6M -inf warnings (1.4 GB err) |
| POPIII_output (top) | 10-28 16:52 | logit | no | **off** | True | -49303.996±0.114 |

Code provenance: the Mc≥50 `Constraint` (`chirp_mass_cut`) was never committed; the Oct 24–28
runs used uncommitted cluster edits between 68ed5c8 and e7b1eee. Current script differs
(Default bounds changed later; wrapper now opt-in via `zero`).

## Claim verdicts
1. **Uniform base + padding** — consistent with config (all flows use BoxUniform base, B=5);
   *not tested* by any run in outputs/ (no Gaussian-base comparison there). Open.
2. **logit(q) fixes q>1 spillover at likelihood init** — *partly right, wrong mechanism on
   record*. Box-uniform flow does put mass at q>1 (1.4e-4) **and** q<1e-3 (2.2e-4); logit flow
   has none (q∈[0.0104, 0.999996]). The only recorded failure (outputs/ and older committed
   err files) is the **q<1e-3 end** (IMRPhenomXHM invalid), during sampling, not init.
   No q>1 failure found anywhere.
3. **Out-of-band wrapper is a non-problem** — *true for the POPIII flow, false in general;
   the interpretation contradicts the report and the data.*
   - Flow: measured f_oob=0.073 → predicted bias -ln(1-f)=0.076; observed off–on = +0.09
     vs σ≈0.11 (repeat scatter 0.135). Test can't resolve it; consistent with the report.
   - Default: predicted f_oob=0.959 → bias 3.19; observed off–on = **+2.85±0.22**.
   - So ln BF(flow vs Default) = 9.3 with wrapper vs 6.5 without. -inf does not "remove
     negligible prior"; bilby's `check_draw` drops it from the initial live points and
     renormalises (report §3). Keep the wrapper (or apply +ln(1-f)).
   - Note: the "without wrapper" runs are the top-level pair, not "without_catchwaveformerrors"
     (that one toggled `catch_waveform_errors`, wrapper still on).
4. **Mc cut not needed; logit removed duration errors** — *conclusion plausible, causal story
   wrong*. Duration errors were `validate_prior` raising (Oct 13 err); commit 68ed5c8 introduced
   logit **and** `validate_prior(error=False)` together. Logit flow still reaches Mc=12.6
   (warnings: max duration 102–142 s), Mc<50 mass 0.76% → ≤0.008 nats here.
   The three runs you remember are actually: nologit+nocut (failed, but with catch=False —
   confounded), logit+nocut (4 runs, all fine), **nologit+cut** (the M50 run; there is no
   logit+cut run). Answer to your question: yes, logit-without-cut was run (4×).

Extra flags for the campaign: current Default bounds (q≥6.4e-5, Mc≤13230) give f_oob≈0.986
(bias ≈4.3 nats without wrapper) and 49% of prior at q<1e-3 (XHM-invalid → -inf, same
renormalisation bias even with the wrapper).

## Plan (after OK)
**Where**: main, working tree, no commit.
1. `POP3/PE_runs/reports/stale_runs_review.md` (new) → manifest table + verdicts above +
   numbers → durable record, since outputs/ is untracked.
2. `POP3/PE_runs/reports/stale_runs_review/flow_fractions.py` (new) → scratch flow script plus
   the Default-prior Monte Carlo (old and current bounds) that I ran inline → reproduces every f
   value quoted in the review.
3. No edits to `progress.txt`, scripts, or outputs/.

**Decisions**:
- Out-of-band test on detector-frame M_tot = Mc(1+q)^{6/5}/q^{3/5} of each prior sample:
  LAL threshold f_cut=0.3/(M_tot T_sun) ≤ 5 Hz (M_tot>12181.5, the −∞ region without wrapper);
  wrapper threshold ≤ 5+1/16 Hz (M_tot>12031.1, zero-waveform region). Same as the report.
- Other regions counted: q<1e-3 (XHM validity), q>1, Mc<50.
- Bias prediction: −ln(1−f) for any region whose points get −∞ (report §3).
- N=1e6 flow samples, torch seed 0 (σ_f≈3e-4); Default by inverse-CDF of bilby's analytic
  densities, N=4e6.
- Observed vs predicted ln Z differences: "consistent" = within 2σ, σ=√(σ₁²+σ₂²) of the dynesty
  errors of the two runs.

**Check**: `cd POP3/PE_runs && /home/luca/miniconda3/envs/dingo/bin/python reports/stale_runs_review/flow_fractions.py`
reproduces f_oob(logit)=0.073.

**Docs**: none (POP3/CLAUDE.md gotchas already state the wrapper rationale).

## Campaign (next step, to plan separately)
Seed the sampler; record commit hash + full args in each output; 2×2 {wrapper on/off} ×
{flow, Default} with ≥3 repeats each; logit vs box-uniform with catch=True to isolate the q-edge
issue; Default lower-q bound ≥1e-3.
