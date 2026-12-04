# Context
M-dependence audit of the hybrids (fluxes, binding energy, modes). Notebooks are being fixed by the user; `Hybrids.wl` is regenerated once at the end from `tools/make_Hybrids_wl.wls`.

# Audit conclusions
- Fluxes: ∞ and horizon fluxes M-free (verified `FreeQ[..., M]`, M=1 vs M=2 equal). Only the angular-momentum flux needs M: `HybHorAngMomFlux[x,ν,M,χ] = M HybridHorFlux/x^(3/2)`.
- Binding energy: `EhatGeo`/`EhatPN`/`EhatPN0` are full E/(νM) with the x/2 already inside `EOrb` (checked numerically); hybrid `EhatGeo + EhatPN − EhatPN0` is correct. Physical `E = M ν EhatHyb`, `dE/dx = M ν dEhat/dx`.
- Modes: nothing to fix. PN spins are s=S/M², σ=Σ/M² (dimensionless), `hHatPN = hPN/ν`, `hybSF` uses `Omg = x^(3/2)` = MΩ and the M=1 `ModeAmp`. Physical strain is `h_lm = (M ν / R) ĥ_lm e^{-imφ}`; M ν/R belongs to the caller. The user already renamed the argument `a` to `chi` in `HybridModes.nb` (checked: consistent); the generator must follow.

# Steps for the single regeneration (Where: current branch, working tree, no commit)
1. `Mathematica/tools/make_Hybrids_wl.wls`
   - `fluxCells` → `{4,5,6,8,10,11,13,14,15,22,23,24}` (recount if the notebooks change again).
   - `fInfPN1 = FullInfFluxPNSFvars[x, ν, χ]/...`; `fHorN2`, `fHorN2c` use `FullHorizonFluxPN[x, ν, χ]` (drop the `1`).
   - `HybHorAngMomFlux[x_, ν_, M_, χ_] := M HybridHorFlux[x, ν, χ]/x^(3/2)`.
   - `HybridBindingEnergy[x_, ν_, M_, χ_] := M ν EhatHyb[x, ν, χ]`; `dHybridBindingEnergydx[x_, ν_, M_, χ_] = M ν D[...]`.
   - Rename `a` → `χ` in the hand-written `r0Of`, `hybSF`, `hybPN`, `hybPNSF`, `HybridInfAmplPhase` and its usage string (identical behaviour).
   - Usage strings/header: say which functions take M (angular-momentum flux, energy, dE/dx); all others are M-free.
   - Recheck `enCells`/`modeCells` indices against the edited notebooks.
2. Run `wolframscript -file Mathematica/tools/make_Hybrids_wl.wls` (several minutes) → regenerates `Mathematica/Hybrids.wl`.
3. `Mathematica/HybridsDemo.nb`: add `M` to the `HybHorAngMomFlux`, `HybridBindingEnergy` and `dHybridBindingEnergydx` calls (headless front end per CLAUDE.md).
4. `CLAUDE.md` line 19: replace "(M=1)" and update the signatures.
5. User-side notebook leftovers (not edited by me): stale 4-arg calls in `HybridEnFluxes.nb` cells 20, 21, 29, 31; `FhatHorFluxPN` uses `m1^2` (use `(m1/M)^2`).

# Decisions
- M becomes an explicit argument (not a default) so the dimension stays visible; breaking change, only `HybridsDemo.nb` calls these.
- Everything else stays M-free; no M in `r0Of` (uses dimensionless χ).

# Check
Before regenerating, save the current values of `HybridInfFlux`, `HybridHorFlux`, `HybridBindingEnergy`, `HybridInfAmplPhase` at 3 (x, ν, χ) points. After regenerating, they must agree to machine precision (energy times M=1), and `HybHorAngMomFlux`, `HybridBindingEnergy`, `dHybridBindingEnergydx` at M=2 must equal 2× the M=1 values.
