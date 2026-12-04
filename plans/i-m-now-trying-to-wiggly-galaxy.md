# Tutorial notebook: spheroidal → spherical mode amplitudes

## Context
Next step after the flux grid is the 0PA mode amplitudes in the spherical basis (Honet+ App. A3, eqs. A24–A31). You want a guided notebook (theory + exercises, same style as `ChebyshevTutorial.nb`) so you can write the production code yourself without digging through Hughes 2000 / Cook–Zalutskiy 2014.

Facts established while planning (these go into the notebook):
- Honet A25: C^up_ℓm = Σ_ℓ' μ_{ℓ,ℓ'}(γ_m) C^up_ℓ'm, with γ_m = m χ Ω̂. In the package's terms, μ_{ℓ,ℓ'} = ⟨Y_ℓm | S_ℓ'm⟩ is the ℓ-th entry of the eigenvector belonging to S_ℓ'.
- `SpinWeightedSpheroidalHarmonicS[..., Method -> {"SphericalExpansion","NumTerms"->n}]` stores those coefficients (`SWSHSSpectral`, package lines 519–549; matrix elements `kHat`, `k2` and `kTilde2` at lines 173–178).
- `TeukolskyPointParticleMode` uses the **Leaver** S. Its amplitude C^up is `md["Amplitudes"]["ℐ"]`, and its angular function is `md[[1]]["AngularFunction"]` (γ = aω, ω = mΩ). Leaver fixes the sign of S by continuity as γ→0; the spectral method makes b_ℓ'=ℓ > 0. The notebook checks that these agree.
- The flux grid stores fluxes only, not amplitudes, so the production run will need a new grid (pointer only, not in this task).
- `Mathematica/HybridModes.nb` (untracked, your scratch file): left untouched.

## Where
Current branch `main`, working tree, no commit.

## Steps
1. `Mathematica/SpheroidalToSphericalTutorial.nb` → new tutorial notebook, built headlessly by a scratch script (`<scratchpad>/build_tutorial.wls`, not in the repo) following the CLAUDE.md `.nb` editing conventions. → This is the deliverable.
2. `CLAUDE.md` → add one Layout line for the new notebook. → The map stays complete.

## Notebook outline
Each section has Text and DisplayFormula cells with the equations, an "Exercise" subsection with an empty Input cell, and a closed "Solution" group.
0. **Roadmap and conventions**:
   - Ψ4 decomposed in −2 S_ℓ'm (Honet A1), h̃_ℓ'm = 2/(mΩ)² C^up_ℓ'm (A24).
   - The change of basis is linear, so the same μ acts on Ψ4, C and h.
   - For circular orbits m is conserved and there is one ω per m, so a single γ_m serves all ℓ' at that m.
1. **Spherical vs spheroidal harmonics**:
   - The angular Teukolsky equation, its γ-dependent terms (−γ²sin²θ, 2γ s cosθ, plus the shift in the eigenvalue).
   - Exercises: S(γ=0) = Y; orthonormality of S at fixed γ (NIntegrate); different ℓ at different γ are *not* orthogonal.
2. **Why a change of basis**:
   - Projecting r h(θ,φ) onto Y_ℓm gives h_ℓm = Σ_ℓ' ⟨Y_ℓm|S_ℓ'm⟩ h_ℓ'm.
   - At infinity ζ→r.
   - Remark on −m modes: γ_{−m} = −γ_m, and the symmetry h_{ℓ,−m} = (−1)^ℓ h*_ℓm for equatorial orbits.
3. **μ by brute force**: μ_{ℓ,ℓ'} = ∫ Y*_ℓm S_ℓ'm dΩ via NIntegrate. This is the ground truth used by later checks.
4. **μ by the spectral method**:
   - Matrix elements of cosθ and cos²θ in the Y basis via `ThreeJSymbol`.
   - The pentadiagonal eigenproblem. Exercise: build the matrix yourself and compare its eigenvalues with `SpinWeightedSpheroidalEigenvalue` and its eigenvectors with section 3.
   - How to read the coefficients from the package, including the column-range padding (`nDown = Min[ℓ'−ℓmin, nUp]`).
   - Convergence in `NumTerms`.
   - Plot of |μ_{ℓ,ℓ'}| against |ℓ−ℓ'| up to the grid's worst case, γ ≈ 3.4.
5. **Consistency with the Teukolsky S**: compare `md[[1]]["AngularFunction"]` (Leaver) with Σ_ℓ μ Y at a few θ, to check sign and normalisation. Include a retrograde orbit to check the sign of ω and γ.
6. **Assembly at one orbit**:
   - Loop ℓ' = max(2,|m|)…lmax and collect C^up_ℓ'm.
   - Build the μ matrix and get C_ℓm = μ·C.
   - Checks:
     - h(θ) reconstructed in both bases agrees.
     - Σ_ℓ|C_ℓm|² ≈ Σ_ℓ'|C_ℓ'm|², because μ is orthogonal up to truncation.
     - μ → identity as a→0.
7. **Truncation**: compare spherical C_ℓm computed with lmax and lmax+2. The top ℓ is affected most.
8. **Toward the grid (no solution)**: what the production code needs per node (i,j) and per m:
   - γ_m = m χ_j Ω̂_ij;
   - the eigenvector matrix;
   - rescalings A28/A29 and reconstruction A30/A31;
   - a new grid run that stores `Amplitudes` instead of fluxes.

## Decisions
- **Demo orbit for Teukolsky calls**: a = 0.9, r0 = 4 (ISCO ≈ 2.32), prograde, 30-digit inputs, lmax = 6, m = 1…6. With Ω ≈ 0.112, γ_m reaches ≈ 0.6 (visible mixing), and the total runtime stays at a few minutes.
- **Worst-case γ for the plot only**: χ = 0.998 at the ISCO (r ≈ 1.237, Ω ≈ 0.421), m = 8, giving γ ≈ 3.36. This is the largest γ on the Honet grid.
- **`NumTerms`**: 10 by default (b decays like γ^|Δℓ|), with an exercise that raises it to 20 to check.
- **Solutions**: shipped as closed cell groups, so you can try each exercise first.
- **Saved unevaluated**: no cached outputs, so the file stays small and clean in git; you run it yourself.

## Check
Run every Input cell, solutions included, headlessly in order (the CLAUDE.md recipe, harness in a non-Global context) and save the log to the scratchpad. Pass criteria:
- no `$Failed` and no unevaluated `Teukolsky`/SWSH heads;
- brute-force and spectral μ agree to 1e-10;
- Leaver S and spectral S agree in sign and value;
- the norm check holds to the truncation level.

Then open the saved notebook again and confirm `Visible` is not `False`.

## Docs
`CLAUDE.md` Layout gains one line: "`Mathematica/SpheroidalToSphericalTutorial.nb` - tutorial: spheroidal→spherical change of basis for Teukolsky amplitudes (Honet A24–A31), exercises + collapsed solutions."
