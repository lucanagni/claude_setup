# Plan: physics notes + rewrite of Ex 6–7 in SpheroidalToSphericalTutorial.nb

## RESUME after crash (2026-11-20) — what is left
State: phase 1 done; notebook rewrite saved (sections 6–7 new, old Ex 6 attempt in closed group, section 8 item updated, no `Visible` left). The crash came from my verification step, which evaluated **every** input cell of the tutorial headless (incl. your attempt cells and the expensive Ex 1–5 cells) with no memory cap. The culprit cell was not isolated (suspects: Ex 1 attempt `FullSimplify` over l = 2..10, Ex 4 attempt `muMatrix` at a = 0.998). Scratchpad was wiped by the reboot (backup gone; not needed, content is in the .nb).

Remaining steps:
1. **Verify sections 6–7 only, with hard limits.** Script extracts from the .nb only: the `Needs` cell, the Ex 4 *solution* cell (`muCol`/`muMatrix`), and the Input cells inside sections 6–7 *solution groups* + toolbox (not your attempt cells, not Ex 1–5). Limits:
   - outer: `systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 timeout 300 wolframscript …` (kernel is killed at 3 GB instead of freezing the PC); if `systemd-run --user` is unavailable in the sandbox, fall back to `prlimit --as=6G` and tell you before running.
   - inner: each cell wrapped in `MemoryConstrained[…, 2*10^9]` and `TimeConstrained[…, 120]`; `$HistoryLength = 0`.
   - single kernel, no parallel kernels; run in the foreground (no background job left behind).
   Same code ran in 43 s / normal memory yesterday as plain scripts, so this is a check that the notebook cells parse and run as written.
2. `CLAUDE.md` → map edits as planned (note, dataset, tutorial line), plus one Gotcha line: "Do not evaluate `SpheroidalToSphericalTutorial.nb` whole headless: it froze a 15 GB machine (2026-11-19); evaluate selected cells under `MemoryConstrained` / a `systemd-run` memory cap."
3. Show `git diff --stat` + summary; stop.

Check: step 1 prints per-cell time and memory (`MaxMemoryUsed[]`), no `$Aborted`, outputs matching yesterday's numbers (Ex 7d table 1.1e-2, 3.9e-5, 4.0e-7, 1.6e-9, 6.5e-12).

## Context
Exercises 1–3 worked; from 4 onward the tutorial became plumbing (index bookkeeping, padding vectors) with little physics, and Mathematica's rendering of ℓ/primes makes the text hard to read. Goals: (1) a short LaTeX note that explains the logic of the whole tutorial, why each exercise exists, its takeaway, with citations, and a clear account of **where and why truncation in ℓ hurts**; (2) Ex 6–7 rewritten around physical questions, with all extraction/padding code given, so the time goes into understanding what feeds the interpolated grid. Ex 1–5 stay as they are (Ex 5 already done).

## Where
Branch `main`, working tree, no commit. Two phases (4 files), pausing after each with `git diff --stat`.

## Phase 1 — numbers + notes
1. scratch `…/scratchpad/sphd_data.wls` → computes C^up_{ℓ'm} (`md["Amplitudes"]["ℐ"]`), ω, γ for a small set of orbits, saves `Mathematica/data/sphdAmps_examples.m` → so Ex 6–7 and the note's numbers run in seconds instead of waiting on Teukolsky solves.
2. `notes/spheroidal_to_spherical.tex` (new, repo root `notes/`) + compiled PDF → the explanatory note (outline below).

## Phase 2 — notebook
3. `Mathematica/SpheroidalToSphericalTutorial.nb` → replace sections 6–7 (text, exercises, solutions); update section 8 to use the Δℓ' found in Ex 7; add a given "toolbox" cell; move the user's existing Ex 6 attempt cells into a closed group "Your attempt (old Ex 6)" (not deleted). Edited via headless front end per CLAUDE.md conventions.
4. `CLAUDE.md` → map: add `notes/spheroidal_to_spherical.tex` and `Mathematica/data/sphdAmps_examples.m` lines; update the tutorial line ("Ex 6–7 use precomputed amplitudes").

## Note outline (`notes/spheroidal_to_spherical.tex`, ~6–8 pages)
1. **The problem.** Teukolsky separates in ₋₂S_{ℓ'm}(θ; γ), γ = aω, because Kerr's angular equation knows the frequency; PN uses ₋₂Y_{ℓm}. Physical meaning of γ: (BH spin length a) / (reduced wavelength 1/ω). γ_m = mχΩ̂ ≈ mχv³ → mixing is a spin–orbit (1.5PN-counted) effect, vanishes for χ=0 or v→0. Honet (A24)–(A25).
2. **Why a matrix, and why it is banded.** μ orthogonal, one per m; cosθ couples ℓ↔ℓ±1 (coefficient ∝ γ), cos²θ couples ℓ↔ℓ±2 (∝ γ²) → |μ_{ℓ,ℓ±k}| ~ (γ/ℓ)^k from first-order perturbation theory (derived in 5 lines, not quoted). Honet's small-γ (A26) as a worked example.
3. **Which modes care about the basis.** C_{ℓm} ~ v^ℓ (ℓ+m even), v^{ℓ+1} (ℓ+m odd) (Honet A28–A29 rescaling). Hence the (3,2) spherical mode receives γ·C_{22} ~ mχv³·v² — same order as its own C^up_{32} ~ v⁴: odd-parity subdominant modes are changed at O(χv) relative, the (2,2) only at O(γ²). Energy flux is basis-independent (Σ|C|² per m), so the flux grid is unaffected; amplitudes and phases are not.
4. **Truncation in ℓ — three different cuts** (the core section):
   - T1 internal (`NumTerms` of each S's expansion): exponentially convergent, controlled, harmless.
   - T2 rows (keep spherical ℓ ≤ L): a modelling choice, identical to the PN side's ℓ cut; does *not* change any kept C_{ℓm}. Why the reconstructed profile/norm checks fail with rows ≤ L, and why that is not an error.
   - T3 columns (spheroidal ℓ' ≤ L'): the real error. δC_{ℓm} = Σ_{ℓ'>L'} μ_{ℓℓ'} C^up_{ℓ'm}; leading term estimate |μ_{ℓ,L'+1}| |C^up_{L'+1}| / |C_ℓ|. Grows toward ℓ = L', with m, χ (prograde), and v. With L' = L = 8 (current flux grid) the top spherical modes at high-spin ISCO get O(1) errors. Fix: compute ℓ' ≤ L + Δ, keep ℓ ≤ L; choose Δ(m) from the estimate at the worst node.
   - Table of measured relative errors from the dataset (step 1) vs the estimate.
5. **Exercise map.** For Ex 1–7: one paragraph each — what it computes, why it is needed for the grid, takeaway.
6. **What the grid rerun needs** (Honet A27–A31): per node and m, C^up up to L+Δ, μ(γ_m), rescale, interpolate.
References (inline `thebibliography`): Honet+2025; Cook & Zalutskiy PRD 90 124021 (2014); Hughes PRD 61 084004 (2000); Teukolsky ApJ 185 635 (1973); Press & Teukolsky ApJ 185 649 (1973); Berti, Cardoso, Casals PRD 73 024013 (2006); Stein JOSS 4 1683 (2019); Pound & Wardell arXiv:2101.04592; Chapman-Bird+ arXiv:2506.09470; Teukolsky package (Zenodo 10.5281/zenodo.14788956). I'll verify each citation's journal/volume before writing.

## New Ex 6 — "What the change of basis does at one orbit"
Given (toolbox cell, not an exercise): `amps[orbitKey, m]` → `<|"gamma","omega","lp","Cup"|>` from the data file; `toSpherical[m, γ, Cup, lRowMax]` → spherical C_ℓ list (wraps `muMatrix`); `ells[m, lmax]`.
- (a) a=0.9, r0=4, m=2: `ListLogPlot` |C^up_{ℓ'}| and |C_ℓ| vs ℓ. Which ℓ change most? Explain via the parity/PN scaling of note §3.
- (b) Check Honet (A26) to O(γ) for C_{22} and C_{32}: the leakage is visible as a single term you can compute by hand.
- (c) Scaling: relative change |C_ℓ − C^up_ℓ|/|C_ℓ| for (2,2) and (3,2) across the stored orbits vs γ_m; read off the powers (expected γ² and γ/v²·… per note §3).
- (d) Flux: Σ_ℓ|C|² per m in both bases → the flux grid needs no redo.
## New Ex 7 — "Where truncation in ℓ' hurts"
- (a) Fix L = 6; compute C_ℓ with ℓ' ≤ L, L+1, L+2, L+4 (rows ≤ L only, so T2 is out of the picture). Plot relative change vs ℓ.
- (b) Compare with the one-term estimate of note §4 (computed from μ and C^up, two lines).
- (c) Repeat over the stored orbits and m = 2, 4, 6, 8; plot the error at ℓ = L vs γ_m. Identify the worst Honet node and extrapolate with the γ-scaling.
- (d) Decide Δ(m) for the grid rerun at a target relative error.
Solutions in closed groups as now. Notebook prose kept to 1–3 lines per cell, pointing to note equation numbers; I write "l" (plain) in notebook text and put all real math in the PDF.

## Decisions
- Dataset orbits (prograde x=1 unless noted): (χ, r0) = (0.9, 4) [current example], (0.9, 10), (0.9, 1.05 r_ISCO), (0.5, 1.05 r_ISCO), (0.9 retrograde, 1.05 r_ISCO); m ∈ {2,4,6,8}; ℓ' = max(2,m)…14; precision 40 (fallback 60). ~200 modes, run with 4 parallel kernels, expected ≲15 min; reason: covers weak→strong field, two spins, retrograde, while avoiding χ=0.998 (needs prec 90, can hang per CLAUDE.md). The χ=0.998 ISCO worst case is reached by γ-scaling extrapolation, flagged as such in the note.
- ℓ' cap 14: enough for L=8 with Δ up to 6; Ex 4's plot showed band width of a few at γ≈3.4.
- Target error for Δ(m) in Ex 7d: user's choice in the exercise; the note suggests 1e-6 relative (below Honet's quoted interpolation errors — I'll check the value in the PDF before stating it).
- Note location `notes/` at repo root (next to `biblio/`), PDF built alongside.
- Old Ex 6 attempt cells kept (closed group); old Ex 6/7 text and solutions removed (mine, superseded).

## Check
- Phase 1: `latexmk -pdf -interaction=nonstopmode notes/spheroidal_to_spherical.tex` builds without errors (log grep); dataset `Get` returns the expected keys; numbers in the note's table regenerated from it.
- Phase 2: headless evaluation of all solution cells in order (harness per CLAUDE.md Commands), with the new Ex 6–7 solutions running in < 1 min from the data file and no messages beyond the known Teukolsky warnings; re-open the saved .nb to confirm `Visible` reset.

## Docs
CLAUDE.md map: two new lines (note, dataset) + tutorial line update (step 4).
