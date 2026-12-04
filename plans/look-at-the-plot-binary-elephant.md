# Phase fixes and α_ℓm(ν) in the PNModes.nb "Hybrid" chapter

## Context
The amplitudes now check out: SF and PN agree to 1e-6–2e-4 at x = 0.01 for (2,2), (2,1), (3,3), (3,2) and (4,4), with a = 0 and ±0.5. Three things are left, and all of them are in the phases or in eq. 55:
1. The `-(1/m)` factor is missing from the phase in `hybPN`/`hybPNSF`, while `hybSF` still has it.
2. In the comparison at x = 0.01–0.1, `Arg[(-1)^(m+1) C_lm] = Arg[h^PN_lm] − m c(x)` held for every mode.
   - The (−1)^(m+1) is a convention sign. It does not cancel in δψ (it leaves an offset of π/2 − π/m).
   - m·c(x) is a phase-origin shift (tail/tortoise log) that cancels only in δψ_ℓm = δϕ_ℓm − δϕ_22 (eq. 15). The hybrid therefore has to combine δψ (eq. 56), not raw δϕ. As written, c(x) enters through the SF term but not through the SF|PN term.
3. α_ℓm(ν) is missing from the SF and SF|PN terms of eq. 55.

**Why α should not go in `hHatPN`:** `hHatPN` = h/ν feeds two things.
- PN term: it must keep α inside, which it already does because the leading PN term carries it.
- SF|PN term: this is `Limit[ν→0]`, where α→1, and eq. 38 defines it as the expansion of ĥ/(να) at ν⁰. That equals `Limit[h/ν, ν→0]` unchanged.

Dividing `hHatPN` by α would strip α from the PN term. So α only needs to multiply the SF and SF|PN amplitudes inside `HybridInfAmplPhase`.

The cheapest option is to compute α once per mode from the leading PN term and memoise it as a pure function of ν. Each later call is then a numeric evaluation.

## Where
Branch `main`, working tree, no commit. Only `Mathematica/PNModes.nb` changes. The edits go through a headless front end (`UsingFrontEnd` / `NotebookWrite` with parser boxes / `SetOptions[nb, Visible -> Inherited]` / `NotebookSave`). Following the notebook edit style, buggy lines become `(* BUG: ... *)` comments and the fix goes below them.

## Steps
- `PNModes.nb`, cell `hHatPN` (In[351]): add a memoised α below the `hHatPN` definition.
  ```
  alphaLM[l_, m_] := alphaLM[l, m] = Module[{x, ν, n0, lead},
    n0 = If[EvenQ[l + m], l/2, (l + 1)/2];
    lead = Simplify[Limit[hPN[l, m][x, ν, 0]/(ν x^n0), x -> 0], 0 < ν <= 1/4];
    Function[{nu}, Evaluate[Simplify[lead/Limit[lead, ν -> 0], 0 < ν <= 1/4] /. ν -> nu]]]
  ```
- `PNModes.nb`, cell `hybSF/hybPN/hybPNSF` (In[478]):
  - `hybSF`: change the phase to `-(1/m) Arg[(-1)^(m+1) cSF]`, to align with the PN convention.
  - `hybPN` and `hybPNSF`: change the phase back to `-(1/m) ComplexExpand[Arg[hPN]]`.
- `PNModes.nb`, cell `HybridInfAmplPhase` (In[602]):
  - Amplitude: `alphaLM[l,m][ν] (hlmSF − hlmSFPN) + hlmPN`, per eq. 55.
  - Phase: return δψ^H per eq. 56. The (2,2) pieces come from extra calls of the three functions with (2,2):
    `δψH = (phiPN − phiPN22) + wrap[phiSF − phiSFPN, m] − wrap[phiSF22 − phiSFPN22, 2]`,
    with `wrap[φ_, m_] := Mod[φ + π/m, 2π/m] − π/m`.

## Decisions
- **α formula.** α_ℓm is defined as the leading PN term of `hPN[l,m]` at χ = 0, divided by ν x^n0 and normalised to 1 at ν = 0.
  - n0 = ℓ/2 for ℓ+m even and (ℓ+1)/2 for odd. This is the same parity rule as `ModePrefactor`.
  - χ = 0 guards against a spin term entering at leading order.
  - For ν ≤ 1/4 this gives α > 0 for every mode, so it does not touch the phases.
- **Branch handling.** `wrap` resolves the 2π/m ambiguity of `-(1/m) Arg` on the small SF − SF|PN differences. Modes like (4,4) have Arg ≈ ±π, so a principal-value jump in only one term would add 2π/m. δψ^PN is not wrapped, because it is the base phase.
- **Return value.** `HybridInfAmplPhase` now returns `{ĥ^H, δψ^H}` instead of `{amp, δϕ}`. δψ_22 ≡ 0 by definition. The plot uses only `[[1]]`, so it is unaffected. Cell In[377] (the `p1 − p2` test) uses `hybPN`/`hybPNSF` directly and still works.
- **No speed-up for `hHatPN`.** It still re-simplifies on every numeric call. Memoising its symbolic form per (ℓ,m) would speed up `Plot` a lot, but it is out of scope unless you want it.

## Check
Headless script in the scratchpad (reuse `chk2.wls`, with cells 1–41 evaluated in order):
- `alphaLM` should give 1 for (2,2); √(1−4ν) for (2,1), (3,3), (3,1); 1−3ν for (3,2).
- For (2,1), (3,3), (3,2), (4,4) at x = 0.01, 0.1 and a = 0, ±0.5:
  - `wrap[δψ^SF − δψ^SF|PN]` should be ≲ 1e-3 at x = 0.01 and grow with x.
  - δψ^H at x = 0.01 should be ≈ δψ^PN.
  - `HybridInfAmplPhase[2,2,...][[2]]` should be 0.
- The hybrid amplitude at ν = 0.01 for (2,1) should be ≈ the PN amplitude at small x, about 2% below the ν→0 value.

## Docs
None.
