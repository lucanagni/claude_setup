# Reorganize Mathematica/ into Fluxes/ and Modes/

## Context
`Mathematica/` mixes flux and mode-amplitude work in one flat dir. Split into one folder per topic, each with its own `data/`, and fix every path that loads or writes data/packages.

## Where
Current branch `main`, working tree, no commit. Moves via `git mv` (history kept).

## Target layout
```
Mathematica/
  Fluxes/  FluxesGrid.nb  FluxInterpolation.wl  HybridEnFluxes.nb  data/fluxGrid_nR18_nA27_lmax8.m
  Modes/   ModesGrid.nb   ModeInterpolation.wl  HybridModes.nb  tools/make_PNModes_nb.wls  data/m1..m8/
  tuorials/ (stays; data/sphdAmps_examples.m stays)
  benchmarks.md, findings.md (stay, shared)
```
Decision: `data/` goes inside each folder, so `ModesGrid.nb` (`NotebookDirectory[]/data`), `FluxesGrid.nb` (`…/data/…` literal), both `.wl` data loads (`DirectoryName[$InputFileName]/data`), and `make_PNModes_nb.wls` (double `DirectoryName` → `Modes/`) need no change.

## Steps (phase 1: moves; phase 2: path edits; phase 3: docs)
1. `git mv` the files above into `Fluxes/` and `Modes/` (data dirs and `tools/` move with them). `.claude/` dir in `Mathematica/` untouched.
2. `Modes/ModeInterpolation.wl` line 17: load `FluxInterpolation.wl` from `FileNameJoin[{ParentDirectory[dir], "Fluxes", "FluxInterpolation.wl"}]` (only cross-folder dependency; Modes reuses `rISCO`/`rCOf`). Update usage comment line 9.
3. `Fluxes/HybridEnFluxes.nb`: absolute path `…/Mathematica/FluxInterpolation.wl` → `…/Mathematica/Fluxes/FluxInterpolation.wl` (input cell near line 41).
4. `Modes/HybridModes.nb`: absolute path `…/Mathematica/ModeInterpolation.wl` → `…/Mathematica/Modes/ModeInterpolation.wl` (near line 7892). The PNpedia `pnDir` path is external, unchanged.
5. `tuorials/ChebyshevTutorial.nb`: `dir` (Mathematica root, used for `FluxInterpolation.wl` and `data/fluxGrid…`) → point to `dir/Fluxes/…` at the Get calls (~line 17125 and ~23173; I'll grep all uses of `dir` first). `SpheroidalToSphericalTutorial.nb` needs no change (uses `tuorials/data`).
6. Untracked `talks/2026-11-23/figures.wls`, `fig_flux_chi05.wls`: `"Mathematica", "HybridEnFluxes.nb"` → `"Mathematica", "Fluxes", "HybridEnFluxes.nb"`. Also check `.claude/worktrees/meeting-slides` is a separate worktree copy: leave alone.
7. `CLAUDE.md` map: update all `Mathematica/…` paths in Layout, "Where to change X", and Commands; the `make_PNModes_nb.wls` path becomes `Mathematica/Modes/tools/…`. Then offer `/sync-claude-md` (map was already flagged stale).

Notebook edits go through the headless front end (`NotebookOpen`/`NotebookWrite`, reset `Visible -> Inherited`, `NotebookSave`) per project conventions, not text substitution. Each edit is a single string-literal change.

## Check
- `git status --short Mathematica` shows only renames plus the 3 edited notebooks and `ModeInterpolation.wl`.
- `wolframscript -code 'Get["…/Modes/ModeInterpolation.wl"]; {ModeList[][[1]], FluxInf[10., 0.5], ModeAmp[2,2,10.,0.5]}'` loads both packages and returns numbers matching pre-move values (compute baseline before moving).
- `grep -rn "Mathematica/[A-Za-z]*\.\(wl\|nb\)" . --include=*.nb --include=*.wl --include=*.wls --include=CLAUDE.md` finds no stale flat paths.
- Headless-evaluate the path cells of `HybridEnFluxes.nb` (first ~18 input cells, as `talks/*/figures.wls` does) to confirm the package loads.

## Docs
`CLAUDE.md` map only (step 7). `benchmarks.md`/`findings.md` mention no paths needing change (to be confirmed by grep during phase 3).
