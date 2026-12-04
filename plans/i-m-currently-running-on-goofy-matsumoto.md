# Plan: make the dingo tutorial notebook run with the bilby fork (notebook-only fix)

## Context
Tutorial cell 11 (`dingo_generate_dataset`) crashes with `ValueError: non-broadcastable output operand with
shape () ...` in bilby's `PriorDict.evaluate_constraints`. Cause: upstream bilby #1028 (v2.8.0, inherited by
the fork) sizes `prob` from the *first* parameter after conversion; cell 9's `yaml.dump` sorts keys, so the
first key is `a_1`, a fixed (DeltaFunction) value that becomes a scalar → crash. Older bilby (≤2.7) didn't
have #1028, which is why it ran before. You want no bilby changes beyond the zuko work, so the fix goes in
the notebook: keep the written key order (`chirp_mass` before the fixed parameters).

## Where
`POP3/dingo/tutorial-dingo-introduction/DINGO_Tutorial.ipynb` (its own nested git clone, already showing
your earlier local modifications; working tree, no commit). Outputs of other cells untouched.

## Steps
- `DINGO_Tutorial.ipynb` cell 9 (NotebookEdit, source only) → `yaml.dump(..., default_flow_style=False,
  sort_keys=False)` plus a comment above it:
  ```python
  # NOTE: sort_keys=False works around a bilby>=2.8.0 bug (PR #1028): PriorDict.evaluate_constraints sizes its
  # output from the first parameter, which crashes when that one is fixed (e.g. a_1 after alphabetical sorting).
  ```
  → settings file keeps `mass_1, mass_2, chirp_mass, ...` order, so the first converted parameter is an array.

## Decisions
- Only cell 9: cells 16 (ASD) and 27 (train settings) also sort keys, but those priors have no `Constraint`,
  so `evaluate_constraints` is never reached.
- No bilby edit (your call); the workaround is order-dependent, which the comment states.

## Check
In the scratchpad (not the tutorial dir): run cell 9's code to write the yaml, then
`nice -n 19 conda run -n dingo dingo_generate_dataset --settings 01_training_data/waveform_dataset/waveform_dataset_settings.yaml --out_file 01_training_data/waveform_dataset/waveform_dataset.hdf5`
(10k IMRPhenomPv2 waveforms, 20–256 Hz, the tutorial's own step) → expect it to finish and the hdf5 to exist.

## Docs
None.

---

# Saved for later (NOT part of this approval): POP3 zuko flow as dingo training prior

User choices: flow as **training** prior (A); tutorial-sized toy first, then ET. Previous "Phase 1 bilby
constraint fix" is dropped. The toy yamls avoid the bug because the first prior key after parsing is a
flow `JointPrior` (array samples); keep them hand-ordered.

Key findings:
- dingo stores priors only as strings and rebuilds them via bilby `PriorDict.from_dictionary` everywhere
  (dataset gen, training, `GWSampler`, `Injection`, IS `Result._build_prior`) → the flow needs a
  string-constructible class. bilby parses a `BaseJointPriorDist` key followed by `JointPrior(dist=<key>, ...)`.
- dL is extrinsic in dingo; a joint prior can't be split across intrinsic/extrinsic dicts → dL from the flow
  at dataset time, not resampled at train time (`d_new = d_ref`). All merge sites go through
  `get_extrinsic_prior_dict`. Cost: no distance augmentation.
- POP3 flow support (detector frame): Mc 13–15000, dL 0.2–350 Gpc, q 0.01–1 → toy needs truncation via
  derived-key Constraints (`total_mass`, `symmetric_mass_ratio`).
- ET: dingo keys ASDs/strains by raw detector name, but bilby expands `"ET"` to ET1/2/3 → needs a dingo fix;
  ASDs only from GWOSC → hand-built `ASDDataset`.

Phases (sketch):
1. bilby fork `joint.py`: `ZukoJointPriorTransformedFile(names, flow_path, bounds_path)` subclass, repr
   round-trips with paths only.
2. dingo fork: `gwutils.get_extrinsic_prior_dict` accepts `luminosity_distance: intrinsic` (drops key);
   `ProjectOntoDetectors` uses `pop("luminosity_distance", d_ref)`.
3. `POP3/dingo/flow_prior_toy/`: `make_asd_dataset.py` (bilby noise curve → ASDDataset), dataset/train
   yamls (H1+L1 aLIGO_O4_high, 20–512 Hz, M_tot 70–250, q ≥ 0.125, 20k waveforms, inference params
   q/Mc/dL), `check_prior_recovery.py` (posterior ≈ truncated flow prior for weak signals; IS efficiency, ln Z),
   README. Smoke: dataset gen + 1-epoch train (nice/timeout); full train + check by user.
4. Docs: POP3/CLAUDE.md pipeline stage 4 + gotchas; root CLAUDE.md dingo fork note.
