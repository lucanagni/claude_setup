## Context
`HybridsDemo.nb` "Dephasing Plot" section (cell In[328]) evolves Hybrid, PN, SF with `ODESolve` from x0=0.085, ν0=q0/(1+q0)² (q0=15), χ0=0.5, giving `{Hyb,PN,SF}{Psi,Omg,Chi,Nu}` and end times `tfH,tfP,tfS`, `end=Min[...]`. Add a plot of Re h22(t) for these three runs, one plot, three lines.

## Where
Current branch, working tree, no commit. File: `Mathematica/HybridsDemo.nb` only.

## Steps
1. `HybridsDemo.nb` → append one new Input cell at the very bottom (last cell of the "Dephasing Plot" section, after the Grid-of-plots cell) → define `h22Of[model, psiF, omgF, chiF, nuF][t]` and plot. Same formula as the existing `h22` (A·e^{-2i(ψ+Δψ)}, x=ω^{2/3}), using `Symbol[model<>"InfAmplPhase"][2,2,x,ν,χ]` (`HybridInfAmplPhase`, `PNInfAmplPhase`, `SFInfAmplPhase`, all already loaded in "Reproduce with generic model"). Plot `Re` of the three with `ConditionalExpression[..., t<=tf_i]`, same style as the dephasing plot (Dotted/Dashed, legends from `labs`, `icLabel`, `Frame->True`, FrameLabel {"t/M","Re h22"}).
2. Edit via headless front end per CLAUDE.md (boxes from `FrontEnd`UndocumentedTestFEParserPacket`, `SetOptions[nb, Visible->Inherited]`, `NotebookSave`). Output is not cached unless I evaluate; cached output from a headless run is optional (will not run the ODEs unless you want it).

## Decisions
- Plot window: last 500 M before `end` (= Min of end times) i.e. `{t, end-500, end}`; the dephasing is O(1) rad only late, so the lines separate visibly there; one-line change if you want another window. Hmm: showing t up to `Max[tfs]` would add the tail where only some models exist; I stop at `end` so all three lines are present.
- Reuses existing `labs`, `icLabel`, `tfs`; the plot is not normalised (ĥ_ℓm, physical strain = Mν/R ĥ), consistent with the earlier `h22` plot.
- Phase convention unchanged (relative to 22 phase, e^{-2iψ} as in existing `h22`).
- `PlotPoints`/`MaxRecursion` raised (e.g. `PlotPoints->200, MaxRecursion->3`) so the oscillations are resolved.

## Check
Run the cell headless: `ToExpression` the Dephasing section's inputs in order, then the new cell, shrinking nothing (ODEs are fast); confirm 3 curves, no `::shdw`/unevaluated `InfAmplPhase` messages.

## Docs
No CLAUDE.md map line changes (HybridsDemo.nb description is unchanged in substance).
