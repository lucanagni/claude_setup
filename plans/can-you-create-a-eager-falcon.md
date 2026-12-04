# Plan: `ModeInterpolation.wl` — Chebyshev interpolant of the c̄_ℓm grid

## Context
`HybridModes.nb` wrote one grid per (ℓ,m) to `Mathematica/data/m<m>/amplGrid_nR18_nA27_l<l>m<m>.m` (35 files, m=1..8, ℓ=max(2,m)..8, 18×27 nodes of `{rC, chi, c̄_ℓm}`, all entries numeric with ≥12 digits). We want the counterpart of `FluxInterpolation.wl`: load the grids, build 2D Chebyshev (DCT-II) coefficients, and evaluate the modes at any (rC, χ) or (r0, χ).

What is stored (from `modeSphericalVec`): c̄_ℓm = C^sph_ℓm · pref, with pref = r0^(ℓ/2)/Ω² (ℓ+m even) or r0^((ℓ+1)/2)/Ω² (ℓ+m odd), Ω = 1/(χ + r0^{3/2}), r0 = 2 r*/(rC+1).

**Where**: branch `main`, working tree, no commit.

## Steps
1. `Mathematica/ModeInterpolation.wl` (new) → package `ModeInterpolation`` that mirrors `FluxInterpolation.wl`:
   - Before `BeginPackage`, load `FluxInterpolation.wl` from the same directory if it isn't loaded yet, then `BeginPackage["ModeInterpolation`", {"FluxInterpolation`"}]`. This reuses its public `rISCO`/`rCOf` and avoids two clashing `rISCO` symbols.
   - Private `chebCoeffs`/`chebEval`: a copy of the ~8 lines from the flux package, because those are private there.
   - `LoadModeGrid[dir]`: reads every `m*/amplGrid_nR*_nA*_l*m*.m` under `dir` and parses ℓ and m from the filename. It fills `ModeGridData[{l,m}]` (raw grid) and `ModeChebCoeffs[{l,m}]` (complex nR×nA matrix), and returns the list of available modes.
   - `ModeList[]`: the sorted list of loaded `{l,m}` pairs.
   - `cBar[l, m, rC, chi]`: the interpolated compactified c̄_ℓm, for rC and χ in [-1,1].
   - `ModeAmp[l, m, r0, chi]`: the physical spherical amplitude, c̄_ℓm(rCOf[r0,χ], χ) / pref(ℓ, m, r0, χ).
   - `ModePrefactor[l, m, r0, chi]`: exposes pref so the normalisation can be checked.
   - Requesting a missing (ℓ,m) gives a `Message` and `$Failed`.
   - On load, it runs `LoadModeGrid[<pkgdir>/data]`.
2. `CLAUDE.md` → one Layout line for `ModeInterpolation.wl` (functions, the stored-vs-physical normalisation, depends on `FluxInterpolation.wl`).

## Decisions
- **Complex data**: run the DCT directly on the complex matrix. It is linear, so this equals interpolating the real and imaginary parts separately. I don't interpolate |c̄| and the phase separately, because the phase can wrap.
- **Precision**: convert to machine precision with `N`, as the flux package does. The data has ≥12 digits, so the interpolation error dominates anyway.
- **Same grid and basis as the fluxes**: Chebyshev-Gauss nodes, nR=18, nA=27, and the same compactification. Nothing new is chosen.
- **Only m ≥ 1**: m<0 isn't provided (the grid has no m≤0). The symmetry c̄_ℓ,−m = (−1)^ℓ c̄*_ℓm can be added later if needed.
- **No domain extension**: like `chebEval`, it evaluates only for rC and χ in [-1,1], so r0 ≥ r*(χ) and |χ| ≤ 0.998. Outside that range the call returns unevaluated.

## Check
A scratch `wolframscript` (in the scratchpad, not the repo) that runs three tests:
1. **Node reproduction**: at all nodes, max |cBar − stored| / |stored| per mode should be about 1e-12.
2. **Spectral tail**: max |coeff| in the last 2 rows and the last 2 columns relative to |c₀₀|, per mode, as an estimate of the interpolation error. This is reported, not asserted.
3. **Physics cross-check at χ=0**, where spherical = spheroidal: compare 2 Σ_{ℓ≤8, m≥1} |ModeAmp|²/(4π (mΩ)²) with `FluxInf[r0, 0]` at a few off-node r0 values. They should agree to the interpolation accuracy. This fixes the normalisation of the "ℐ" amplitude (flux = |Z|²/(4πω²)); if it fails by a constant factor, I'll report that rather than tune it.

## Docs
`CLAUDE.md` gets the one Layout line above. The results of check 2 can go into `benchmarks.md` if you want; it is not part of this plan.
