# Data-creation section for `HybridModes.nb`

## Context
The definitions are fixed and tested. `modeSphericalVec[i, j, 8, m, 2]` returns c̄_ℓm (A28/A29) for ℓ = max(2,m)..8 at one node in about 4 s.
The notebook still has no full-grid run, unlike the flux notebook. This plan adds one, following the pattern of `FluxGrid_nonspinning.nb` cell 7.

## Where
`main`, working tree, no commit. One new section is inserted before the "Interpolate" section of `Mathematica/HybridModes.nb`. Existing cells are not touched.
The edit goes through a headless FE (`UsingFrontEnd`, `NotebookWrite` with parsed boxes, `Visible -> Inherited` before `NotebookSave`), per the CLAUDE.md conventions.

## Steps
1. `HybridModes.nb`: new Section "Amplitude grid", cell A (setup).
   - `If[$KernelCount == 0, LaunchKernels[]]`.
   - `ParallelEvaluate[Needs` for `KerrGeodesics`, `Teukolsky` and `SpinWeightedSpheroidalHarmonics``.
   - `DistributeDefinitions[s, nR, nA, lmax, precLadder, precGoal, numTerms, node, nodeOrbit, modeAt, amplOkQ, modeAdaptive, muCol, muMatrix, modeSphericalVec]`.
   - `nExtra = 2`.
   - `dataDir = Quiet@Check[FileNameJoin[{NotebookDirectory[], "data"}], FileNameJoin[{Directory[], "data"}]]`.
2. `HybridModes.nb`: cell B (run), `Do` over `m` from 1 to `lmax`:
   - `tasks = Flatten[Table[{i, j}, {i, 0, nR-1}, {j, 0, nA-1}], 1]`.
   - `res = ParallelMap[modeSphericalVec[#[[1]], #[[2]], lmax, m, nExtra] &, tasks, Method -> "FinestGrained"]`.
   - Split the vectors by ℓ. For each ℓ = max(2,m)..lmax, `grid = Table[{rC, chi, c̄_ℓm}, {i, 0, nR-1}, {j, 0, nA-1}]`: an nR×nA array, the same layout as the flux grid (rows i = rC nodes, columns j = χ nodes). `rC` and `chi` come from `nodeOrbit[i, j, 40]`.
   - Create the directory `dataDir/m<m>` if it does not exist.
   - Write each ℓ with `Put[grid, FileNameJoin[{dataDir, "m" <> ToString[m], "amplGrid_nR" <> ToString[nR] <> "_nA" <> ToString[nA] <> "_l" <> ToString[ℓ] <> "m" <> ToString[m] <> ".m"}]]`.
   - `Print` m, the elapsed time, and the count of nodes containing `Indeterminate`.

## Decisions
- **One file per (ℓ, m), grouped in one directory per m:** `data/m<m>/amplGrid_nR18_nA27_l<ℓ>m<m>.m`, which gives 35 files in 8 directories. All ℓ of one m come from a single vectorial computation. The files for an m are written when that m finishes, so a crash loses at most one m.
- **Parallelize over nodes (486 tasks per m), not over (node, ℓ') modes.** This reuses the tested `modeSphericalVec` unchanged. 486 tasks is enough to balance 4 kernels.
- **N = 2**, so spheroidal modes run up to ℓ' = 10, per the note's truncation table.
- **Values are stored at their working precision**, as in the flux grid. Each entry is `{rC, chi, c̄_ℓm}`.
- **Cost estimate:** 51 Teukolsky modes per node, against 35 for the flux grid, which took 36 min. Expect roughly 1–1.5 h on 4 kernels, longer if high ℓ' near ISCO needs prec 90.

## Check
- Headless (`wolframscript`, scratchpad, under `systemd-run … MemoryMax=3G`): load the notebook's input cells, override `nR = 2; nA = 3`, set `dataDir` to the scratchpad and run cell B with m restricted to {1, 8}.
  - Expect 7 files in `m1/` (ℓ = 2..8) and 1 file in `m8/`.
  - Each file has dimensions {2, 3, 3}, with no `Indeterminate`.
- `Get` one file back and compare an entry with a direct `modeSphericalVec` call.

## Docs
`CLAUDE.md` Layout gets two new lines:
- `Mathematica/HybridModes.nb`: spherical-basis mode amplitudes c̄_ℓm (A27–A29). Retrograde orbits use a<0 with x=1 (Honet frame).
- `Mathematica/data/m<m>/amplGrid_nR18_nA27_l<l>m<m>.m`: one file per (ℓ, m), a nR×nA array of `{rC, chi, c̄_ℓm}`.
