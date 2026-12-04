# Short talk deck: hybrid SF+PN as a base for environmental effects

## Context
The deck at `talks/2026-11-23/slides.tex` is too detailed for an audience that works on dense astrophysical environments rather than waveform modelling. You want a few support slides with few equations, as a **claude.ai Slides artifact** (chosen over beamer). Content: (1) what a hybrid PN+SF model is (Honet eq. 39 + Fig. 1), (2) why start from it (environmental effects enter as PN-like corrections; Barausse 2007 + Paris work, placeholder), (3) next steps.

## Where
- Deck: new private Slides artifact (type `Slides`, https://claude.ai/artifact/8jTsAFQMFDb2oA8MsPJ2eL), no design system (the account lists none). Opens after the first write.
- Image assets: `talks/2026-11-23/figs/` (new files only); `slides.tex` and the existing figures stay untouched as a backup. Current branch, no commit.

## Steps
1. `talks/2026-11-23/figs/honet_fig1.png`: crop Fig. 1 from page 4 of the Honet PDF (`pdftoppm -r 300 -f 4 -l 4` + crop to the figure box, without the caption) so the waveform comparison is on the slide.
2. `talks/2026-11-23/figs/eq_hybrid.svg`: render the schematic hybrid equation with LaTeX (`standalone` → `pdftocairo -svg`), only if the Slides type can't typeset math itself. The type's instructions decide that.
3. `talks/2026-11-23/figs/hybrid_flux.png`: rasterize the existing `figs/hybrid_flux.pdf` (`pdftoppm -png -r 200`) for the backup slide.
4. Create the artifact from the type, read its instructions, upload the 2–3 images as assets, write the slides below.

## Slides (16:9, about 3 content slides + 1 backup)
1. **Title**: "Hybrid self-force + post-Newtonian waveforms: a starting point for binaries in dense environments"; Luca Nagni, GSSI, 23 Nov 2026.
2. **What is a hybrid PN + SF model**
   - Two expansions: PN (weak field/slow motion, any mass ratio, series in x ~ v²) and self-force (any separation, series in mass ratio ν).
   - Schematic eq. 39 only: `f_hybrid = f_PN(x; ν) + f_SF(x; ν) − (terms in both)`, with one short label per term. The triple-sum form stays out.
   - Right: Honet Fig. 1 (q=1, χ=0.9; hybrid on top of NR, 0PA and 4PN dephase). Caption: works even at comparable masses, no NR calibration.
3. **Why start from this model**
   - Evolution is flux balance: `dE/dt = −(F_GW + F_env)`, the only equation on the slide.
   - Environmental forces (dynamical friction, accretion) are local and velocity-dependent. Relativistic DF (Barausse 2007): Newtonian force × γ²(1+v²)², expandable in v = x^{1/2}, so it slots into the PN part of the hybrid as extra terms.
   - Effective-one-body or numerical relativity would need the environment built into the Hamiltonian or the simulations. Here it is an extra term in the forcing.
   - Paris work: placeholder `[TODO: Paris group / ref]` in visible accent colour.
4. **Next steps**
   - Done: Teukolsky flux grid (0PA), PN fluxes, hybrid energy flux reproduced (link to backup).
   - Finish the vacuum model: horizon flux, binding energy → phase, mode amplitudes → waveform.
   - Add the environment: dynamical friction and accretion for AGN disks and DM cusps, dephasing vs vacuum, where it's detectable (ET, LGWA, LISA).
5. **Backup**: my reproduction of Honet Fig. 9 (`hybrid_flux.png`, q=14, χ=0.5/0).

## Decisions
- One equation per slide at most. Eq. 39 is shown schematically because its triple sums mean nothing to this audience.
- Honet Fig. 1 used as published, with "Honet+ 2025, Fig. 1" credited on the slide. It is a copyrighted figure in a private deck for an internal group talk; you decide whether to share it further.
- Barausse 2014 (the 'spoil precision' paper) is still cited in the old deck. The new deck cites Barausse 2007, as you said the 2014 one was the wrong file.
- No dynamical-friction scaling derivation (the −5.5PN argument) on the slides; you can say it out loud. Keep it if you want one quantitative hook.
- Assets kept in the repo (`figs/`) so they survive scratchpad cleanup.

## Check
- `pdftoppm` and `pdftocairo` outputs exist and look right (view the PNG with Read).
- After publishing, read the artifact back and page through it: every image renders, equations display, the TODO placeholder is visible, nothing overflows at 16:9.

## Docs
None. `CLAUDE.md` doesn't map `talks/`.
