# Fix PN/SF flux assembly in Fig14.nb

## Context
Fig14.nb's final plots should reproduce Honet+ Fig. 9 (χ̊=0 and +0.5, q̊=14, normalized ∞-flux). Evaluating the notebook's cells headless found four bugs (cross-checked against Cho/Cunningham tex sources):

1. **Spurious spin-independent 3.5PN term (main χ=0 discrepancy).** Cell "Cunningham 3.5 PNSS": `Fi35SS = Coefficient[Fi35Tot, S^2] - ...` returns the *coefficients* only; `F3p5SSblanch` never multiplies them back by S², Σ², SΣ. Result: `+206.9 x^{7/2}` in the normalized flux even at χ=0 (≈ +0.065 at x=0.1, +0.12 at 0.12, +0.27 at 0.15). PN curve at χ=0, x=0.12: 1.108 now vs 0.984 correct.
2. **4PN spin-orbit counted twice.** `FSO25` (in `FluxSO`) and `F4SO` (in `FluxSpin4`, Cho) are the identical 4PN SO tail term; both enter `FullHorFluxPN`. ≈ −0.013 at x=0.15, −0.04 at x=0.2 for χ=0.5.
3. **Wrong x → r0 map for the SF flux (χ≠0).** `FluxHorSF` uses r0 = 1/x and no (r0 x)^{-5} factor. Honet §IV A sets m1Ω = x^{3/2}, so r0 = (x^{-3/2} − χ)^{2/3} and normalized flux = FluxInf[r0,χ]/(32/5 x^5). At χ=0.5, x=0.15: 0.836 now vs 0.922 correct. (Cell 29 attempted this but used exponent 2/3 instead of 10/3.)
4. **Plot range.** χ=0.5 plot stops at x=1/6; ISCO is at x=0.2276.

Everything else checked out: nonspinning 4.5PN, SO 1.5–4PN, SS 2/3PN (Blanchet), 3.5PN SS (Cunningham = Cho), 4PN SS (Cho), 3.5PN SSS (Marsat = Cunningham with κ=λ=1), spin variables S=m1²χ, Σ=−M m1χ, δ=√(1−4ν), κ+=2, κ−=0.

**Independent validation (already run, scratch):** with fixes 1–3, PN(ν→0) − SF matches to ≈ 103 x⁴ for χ=0.5 and ∝ x^5 for χ=0 (the unknown 4PN SSS/S⁴ and 5PN terms) → spin sectors to 3.5PN agree with Teukolsky data. Fixed q=14 values: χ=0 PN {0.948, 0.984, 1.083}, hybrid {0.939, 0.962, 1.022} at x={0.1,0.12,0.15}; χ=0.5 PN {0.900, 0.980, 1.251}, hybrid {0.887, 0.894, 0.931} at x={0.1,0.15,0.2}.

## Where
main, working tree, no commit. Single file `Mathematica/Fig14.nb` (has uncommitted edits → copy to scratchpad backup first). Edited through headless front end per CLAUDE.md conventions (`NotebookWrite` with parsed boxes, reset `Visible -> Inherited`, `NotebookSave`).

## Edit style (user request)
Delete nothing. In each touched cell, wrap the faulty lines in `(* BUG: <few words> ... original code ... *)` and put the corrected code right below with a `(* FIX: ... *)` tag. "Delete cell 29" in step 5 means: comment out its whole content the same way. Brand-new code (step 7) goes in a new cell tagged `(* NEW: ... *)`.

## Steps (all in `Mathematica/Fig14.nb`)
1. Cell "Cunningham 3.5 PNSS" → replace extraction by
   `F3p5SSblanch[ν_, x_, M_, S_, Σ_, Δ_] := 32/5 ν^2 x^5 x^(7/2) Coefficient[Expand[Fi35[ν, Log[x], ε S/M^2, ε Σ/M^2, Δ]], ε, 2]` → restores S², SΣ, Σ² factors.
2. Cell "Total" → call `F3p5SSblanch[ν, x, M, S, Σ, Δ]` (new signature).
3. Cell "Cho 4PN" → `F4Spin := F4SS` only (keep `F4SO` defined, comment it is already in `FluxSO` as `FSO25`) → removes double count.
4. Cell "Cunningham+ 3.5PN" → rename the 7-arg `FluxInf` to `FluxInfCunningham` → stops overloading the package's `FluxInf`.
5. `FluxHorSF` cell → `FluxHorSF[x_, χ_] := FluxInf[(x^(-3/2) - χ)^(2/3), χ]/(32/5 x^5)` (package `FluxInf`, no KerrGeodesics); delete cell 29 (the χ=0.5 mapping experiment, superseded). Name kept (it is the ∞ flux; renaming touches 4 cells — say if you want it).
6. Final plot cell → x range `{x, 0.08, xISCO}` with `xISCO = (rISCO[a]^(3/2) + a)^(-2/3)`, plus a vertical ISCO gridline as in Fig. 9.
7. New cell after the hybrid definition, "Check: test-mass limit": table of `FluxHorSF[x,χ] − FullHorFluxPNSFvars[x,0,1,χ]` for χ∈{−0.5,0,0.5}, x∈{0.02,…,0.1}, expected small and ∝ x^4–x^5.

## Decisions
- κ+=2, κ−=0, λ+=2, λ−=0 kept (BH primary; secondary spin zero so κ2 irrelevant).
- Keep `FSO25` (Blanchet) as the 4PN SO source, drop Cho's copy — same numbers, fewer edits.
- Horizon flux still omitted (your choice); `FluxHor[r0,χ]` with the same r0(x) map would add the SF part later.

## Check
`wolframscript -file $TMPDIR/verify.wls`: loads edited notebook input cells (harness context, skip plot/limit cells), prints (a) PN normalized at χ=0 equals FluxOrb-only values above, (b) the test-mass residual table, (c) q=14 PN/hybrid values above; exports the two final plots to scratchpad PNGs for visual comparison with Fig. 9.

## Docs
CLAUDE.md map has no Fig14.nb line; propose adding one: "`Mathematica/Fig14.nb` - PN ∞-flux assembly (nonspinning 4.5PN + SO/SS/SSS) and SF+PN hybrid vs Honet Fig. 9."
