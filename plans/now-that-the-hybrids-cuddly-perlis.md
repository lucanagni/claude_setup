# Plan: importable hybrid package for the ODE right-hand sides

## Context
The hybrid fluxes, binding energy and mode amplitudes/phases live inside three notebooks that each start with `Clear["Global`*"]` and mix definitions with plots/checks, so they can't be loaded from another notebook. Goal: `Get["…/Hybrids.wl"]` (one line) in any notebook gives fast, numeric-ready hybrid functions for the ODE system (24). I do NOT build the ODEs.

Findings from reading the notebooks:
- Hybrids needed: `HybridInfFlux[x,ν,χ]`, `HybridHorFlux[x,ν,χ]`, `HybHorAngMomFlux[x,ν,χ]` (HybridEnFluxes.nb cells 16, 18, 23, 27, 28), `HybridBindingEnergy[x,ν,χ]` (HybridBindingEnergy.nb cells 6–11), `HybridInfAmplPhase[l,m,x,a,ν]` (HybridModes.nb cells 2–9, 12–33, 37–40). Existing packages (`FluxInterpolation.wl`, `ModeInterpolation.wl`, `BindingEnergy.wl`) already load by `Get` and are reusable.
- Not ODE-ready as written: `HybridHorFlux` calls `Simplify`/`SeriesCoefficient` on every call; `hybPN`/`hybPNSF`/`HybridInfAmplPhase` call `Limit`/`ComplexExpand`/`Simplify` on every call; helpers (`δOf`, `sOf`, `xISCO`, `pnDir`, `r0`) are redefined in several notebooks and would collide in `Global``.

## Where
Current branch `work_in_progress`, working tree, no commit.

## Steps
1. `Mathematica/tools/make_Hybrids_wl.wls` (new) → opens the three notebooks, pulls the definition-only input cells by index (skips plots, FullSimplify/Series exploration, Checks, PNpedia reads), writes them as InputForm into the package below → keeps the notebooks the single source; rerun after any notebook change.
2. `Mathematica/Hybrids.wl` (new, generated + small hand header) → `BeginPackage["Hybrids`"]`, `Get`s the three existing packages by path relative to `$InputFileName`, exports `HybridInfFlux`, `HybridHorFlux`, `HybHorAngMomFlux`, `HybridBindingEnergy`, `dHybridBindingEnergydx`, `HybridInfAmplPhase`, `xISCO`, `rISCO`; everything else in `` `Private` ``.
3. Same file, precomputation block (done once at load, not per call): horizon-flux ν² coefficient and ν-dependent PN piece assigned with `=`; `hHatPN[l,m]` and its ν→0 limit memoised per (l,m); `HybridBindingEnergy` x-derivative via `D` on the closed-form `EhatGeo`+PN polynomial, assigned with `=`.
4. `CLAUDE.md` map → add Hybrids.wl / make_Hybrids_wl.wls lines and the "regenerate after notebook edits" invariant.

## Decisions
- One package, one `Get` line, rather than three: the ODE needs all of them together. Context `Hybrids`` so nothing collides with notebook `Global`` symbols.
- Generated from notebook cells (not hand-copied) to avoid drift; trade-off: cell indices in the script must be updated if cells are added/removed.
- Same names and argument order as the notebooks, so notebook plots and the package agree.
- Precompute with `=` and memoisation (decision 3) instead of compiling; values must not change, only speed.
- `dHybridBindingEnergydx` is new and added because dx/dt in the ODEs needs dE/dx. Say if (24) needs something else (e.g. a 1PA redshift term, not yet implemented).
- PNpedia is not needed at load time (PN expressions are embedded; only the Checks chapters read it).
- Modes: only m ≥ 1, ℓ = 2..8 (what the grids cover); m < 0 by symmetry is the caller's job.

## Check
`wolframscript -file` a scratch script (in the scratchpad) that: `Get`s `Hybrids.wl`; compares all five hybrids at ~5 (x, ν, χ) points against values obtained by evaluating the notebook cells with the headless recipe from CLAUDE.md (agreement to ~1e-12); times 1e4 calls of each (target: well under 1 s total for fluxes/energy); and loads the package twice to confirm no `::shdw` warnings.

## Docs
CLAUDE.md map: add `Hybrids.wl`, `tools/make_Hybrids_wl.wls`; note that notebooks remain the source. `benchmarks.md`: append the timing measurement.

## Usage once done
```mathematica
Get["/home/luca/repos/hyb_env_model/Mathematica/Hybrids.wl"];
rhsX = -(Hybrids`HybridInfFlux[x, ν, χ] + Hybrids`HybridHorFlux[x, ν, χ]) / Hybrids`dHybridBindingEnergydx[x, ν, χ];
```
