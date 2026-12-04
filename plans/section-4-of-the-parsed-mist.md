# Rewrite Section 4 prose of SpheroidalToSphericalTutorial.nb

## Context
Section 4 ("μ by the spectral method") is terse and jumps straight to c1/c2 without saying what they are or why they appear. Goal: replace its explanatory Text cells with a plainer, step-by-step derivation. Input cells, formulas and exercises stay unchanged.

**Where**: `main`, working tree, no commit. Only file: `Mathematica/SpheroidalToSphericalTutorial.nb`.

## Steps
Edit via headless front end (CLAUDE.md convention: `UsingFrontEnd`, `NotebookOpen`, locate cells in Section 4 by their current text, `NotebookWrite` new `Cell[..., "Text"]`, `SetOptions[nb, Visible -> Inherited]`, `NotebookSave`). Keep DisplayFormula cells 58, 59, 61, 63, 64 as they are; replace/insert Text cells around them:

1. Replace cell 57 ("Insert S_ℓ' = …") with three cells, before formulas 58/59:
   - *Idea*: Section 3 got μ from integrals of S. The spectral method never evaluates S: it rewrites the angular Teukolsky equation as a matrix eigenvalue problem in the Y basis; the eigenvectors are the columns of μ.
   - *Split the operator*: the angular operator is L₀ + γ² cos²θ − 2γs cosθ. L₀ (the γ = 0 part) is diagonal on Y: L₀Y_ℓ = −(ℓ(ℓ+1) − s(s+1)) Y_ℓ. The γ terms multiply by cosθ and cos²θ, which mix neighbouring ℓ. Their matrix elements in the Y basis are called c1 and c2:
   - (after the two formulas) *What c1, c2 are*: c1 is the matrix of cosθ, c2 the matrix of cos²θ, at fixed m and s. Real, symmetric, γ-independent; all γ dependence sits in the explicit γ and γ² factors.
2. Replace cell 60 with: insert S_ℓ' = Σ μ_{ℓ''ℓ'} Y_ℓ'' into the equation, multiply by Y_ℓ*, integrate → (formula 61). Then a new cell after 61: "In words: M = diag(ℓ(ℓ+1) − s(s+1)) − γ² c2 + 2γs c1; eigenvalues are A_ℓ', eigenvectors the columns of μ. At γ = 0, M is diagonal and μ = 1."
3. Replace cell 62 with: c1 in closed form — cosθ = √(4π/3) ₀Y₁₀, and the integral of three spin-weighted harmonics is a product of two Clebsch–Gordan coefficients, one with m, one with the spin weight −s → (formula 63). New cell after 63: the first CG vanishes unless |ℓ−ℓ''| ≤ 1, so c1 is tridiagonal; diagonal c1_ℓℓ = −ms/(ℓ(ℓ+1)), nonzero because s ≠ 0. Then: cos²θ = cosθ·cosθ, so c2 = c1·c1 with a complete set of Y_k inserted → (formula 64).
4. Replace cell 65 with: c2 reaches ℓ±2, so M is pentadiagonal. Caution: on a truncated range ℓmin…ℓmax, squaring the truncated c1 matrix gives wrong last row/column (intermediate k = ℓmax+1 missing); compute each c2 entry with k up to max(ℓ,ℓ'')+1, as the solution's `c2` does.
5. Replace cell 66 with: two bookkeeping choices. *Labels*: for real γ the eigenvalues are non-degenerate (1D Sturm–Liouville) so they cannot cross as γ grows from 0; at γ = 0 they are ordered by ℓ, so sorting ascending gives ℓ' = ℓmin, ℓmin+1, … *Signs*: each eigenvector has an arbitrary overall sign; the package takes μ_ℓ'ℓ' > 0 (S_ℓ' → +Y_ℓ' as γ → 0). Section 5 checks this matches the S of the Teukolsky amplitudes.
6. Replace cell 67 with: the package's `SWSHSSpectral` (SpinWeightedSpheroidalHarmonics.m ~l.519) builds −(M + s(s+1)·1) — same eigenvectors; `kHat` = diagonal, `kTilde2` = ±1, `k2` = ±2 entries. For S_ℓ' it uses the window ℓ' − nDown … ℓ' + nUp instead of a fixed range from ℓmin.

## Decisions
- Prose only; no Input/DisplayFormula/exercise cell changes, so the memory rule "comment out buggy code, never delete" does not apply (no code touched). Old Text cells are replaced, not kept.
- Dropped the old claim "its Leaver method fixes the sign by continuity": not verified in the package source; the spectral sign rule is (l.547: sign of the ℓ'=ℓ entry).
- Verified against package source: diagonal of −(M+s(s+1)) equals `kHat` (−ℓ(ℓ+1) + 2ms²γ/(ℓ(ℓ+1)) + γ²·…), consistent with c1_ℓℓ = −ms/(ℓ(ℓ+1)).
- Plain-string Text cells (as the rest of the notebook), no new typeset formulas.

## Check
`wolframscript` dump of Section 4 cells (same export script used for reading) to confirm order and text; open notebook once to confirm it is visible and formulas render. Optionally re-run Exercise 3 solution cells (unchanged) — not needed since no code changes.

**Docs**: none (CLAUDE.md map line for the tutorial stays true).
