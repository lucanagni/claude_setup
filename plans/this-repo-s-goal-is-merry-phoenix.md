# Run GENERATE_DATASET.md steps 1-2 (IMBH prior bundle + yaml check)

## Context
dingoNP tests the NeuralFlowsGW astrophysical priors inside dingo. Steps 1-2 of `npe_model/GENERATE_DATASET.md` save the Zuko flow as a prior bundle and check the yaml that references it.

## Blocker (user is fixing)
`ZukoJointPriorTransformedFromFile` (with `save_bundle`, `keep=`) is not in /home/luca/repos/bilby (only `ZukoJointPriorTransformed` in `bilby/core/prior/joint.py`). User will push/pull the fork first. Nothing runs until then.

## Where
Current branch `main`, working tree, no commit. Env: `/home/luca/miniconda3/envs/dingo/bin/python` (has torch, zuko, editable bilby).

## Steps
0. Verify: `python -c "from bilby.core.prior import ZukoJointPriorTransformedFromFile"` succeeds.
1. `npe_model/save_zuko_prior_bundle.py --prior IMBH` → writes `NeuralFlowsGW/trained_flows/zuko_IMBH_prior_bundle.pt`; reads `converted_params_logit_flow_bounds_IMBH.npz` and `zuko_IMBH_logit.pt` (both present). Pass `--trained_dir` explicitly.
STOP after step 1 (user instruction): do steps 0 and 1 only, report the output, do not do step 2.

2. (NOT executed in this round) Yaml check (`npe_model/waveform_dataset_settings.yaml:18-21`): it already matches the md (path `../../NeuralFlowsGW/trained_flows/zuko_IMBH_prior_bundle.pt`, `keep`, `dist=` first, `zuko_prior` defined first). Confirm the resolved path exists from `dingoNP/npe_model` and has no spaces. No edit expected.

## Decisions
- The md says run from `NeuralFlowsGW/IMBH/PE_runs`, but the script lives in `dingoNP/npe_model` (absent from PE_runs). Run from `dingoNP/npe_model` with `--trained_dir ../../NeuralFlowsGW/trained_flows`, the same relative base the yaml uses. No file is copied into NeuralFlowsGW except the output bundle.
- IMBH only; POPIII is a later run (`--prior POPIII` plus a yaml path change).
- Writing the bundle outside the repo (NeuralFlowsGW, added via /add-dir) may prompt.

## Check
Script prints `bounds equal: True` and 3 samples (q, Mc, dL) with 0<q<1, Mc>0, dL>0. Then `ls -l` the bundle and resolve the yaml path.

## Docs
None. No CLAUDE.md map exists; offer `/sync-claude-md` afterwards.
