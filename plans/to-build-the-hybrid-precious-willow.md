# PN mode amplitudes from PNpedia → Honet eq. (55)-(56)

## Context
Hybrid amplitudes (Honet eqs. 55-56) need, per (ℓ,m): the PN real amplitude ĥ^PN_ℓm(x,ν,χ), the PN phase shift
δψ^PN_ℓm, the factor α_ℓm(ν), and the ν→0 re-expansion ĥ^{SF|PN}_ℓm,(0). PNpedia provides the complex h_ℓm
(Wolfram InputForm, `Get`-able, verified) in Blanchet conventions; this plan turns them into Honet's quantities
and cross-checks the ν→0 limit against our SF grid (`ModeInterpolation.wl`).

## Where
Current branch `main`, working tree, no commit. PNpedia read in place (not copied).

## Steps
1. `Mathematica/PNModes.wl` (new package) → loads `h_ℓ_m.txt` (m≥1) from
   `$PNpediaDir/Core post-Newtonian quantities/Circular orbits/Spinning/Nonprecessing/Without tidal effects/Waveform`,
   adds the nonspinning 4PN term of h22 from `Publications/arXiv-2304.11186v4/Equation (6.17).txt`,
   substitutes Honet's spin variables, and exports `hPN[l,m]` (complex), `hHatPN[l,m]`, `dPsiPN[l,m]`,
   `alphaLM[l,m]`, `hHatSFPN[l,m]` (ν→0 coefficients of ĥ/(να)), all as functions of (x, ν, χ).
2. `CLAUDE.md` → layout line for `PNModes.wl`, note PNpedia path/commit (a64de8b).
3. `Mathematica/benchmarks.md` → append the PN-vs-SF ν→0 check table.

## Decisions
- `$PNpediaDir` default `~/repos/PNpedia`, overridable before `Get` — keeps PNpedia typo fixes reachable.
- Spin map (nonspinning secondary, primary = heavier body m1, Honet eq. B6): χ1=χ, χ2=0,
  δ = Sqrt[1-4ν], s = ((1+δ)/2)^2 χ, σ = -((1+δ)/2) χ; G=c=1, m=M.
- h22 = spinning 3.5PN file + 8√(π/5) ν x · [x^4 coefficient of Eq. (6.17)] (NS h_2_2.txt stops at 3.5PN
  despite its README claiming 4PN). Other modes: 3.5PN as given; no quartic-in-spin; m=0 modes skipped.
- ĥ^PN = |h_ℓm| via ComplexExpand (x,ν,χ real), re-expanded in x to the input's PN order (3.5PN; 4PN for 22).
- δψ^PN_ℓm = -(1/m) arg h_ℓm + (1/2) arg h22, arg expanded as Im log of the series; leading constant phases
  (factors I, -I) kept, so offsets of π/(2m) appear — must match SF eq. (54) convention.
- α_ℓm(ν) = leading-order ν-polynomial of h_ℓm divided by ν and normalised to 1 at ν=0
  (reproduces Honet α21=α33=α31=√(1-4ν), α32=1-3ν; generalises to higher ℓ).
- Ignore "With tidal effects" folders (Love-number terms, irrelevant for BH primaries).

## Check
`wolframscript -code` snippet: load `ModeInterpolation.wl` + `PNModes.wl`; for each (ℓ,m), compare
ĥ^{SF|PN}(x,χ) with 2|C_ℓm|/(mΩ)^2 (eq. 53, `ModeAmp`) and the δψ at 0PA, at χ ∈ {-0.9, 0, 0.9} and
r0 ∈ {50, 100, 300}, with x = (MΩ)^{2/3}, Ω = 1/(r0^{3/2}+χ). Pass: relative difference scales like the first
missing PN order (x^4 for 22, x^{7/2+1/2} for others), and no sign flip in odd-m modes.

## Docs
CLAUDE.md layout line (step 2); benchmarks.md entry (step 3).
