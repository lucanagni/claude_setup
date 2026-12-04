# Plan: short Beamer deck for tomorrow's meeting (vacuum hybrid → environmental effects)

## Context
Meeting on 2026-11-23. The deck presents the current work, a vacuum SF+PN hybrid flux following Honet+2025, as step 1 of the PhD project ("Memoirs of the Environment", `notes/Research_Project_Nagni_signed.pdf`). It then sets up step 2: adding environmental effects at leading order (Chandrasekhar dynamical friction, accretion, as in Barausse+2014 §XI–XII). The format is Beamer with 2 figures made from existing cached results (no Teukolsky recomputation).

## Where
New directory `talks/2026-11-23_meeting/` in the working tree, current branch `main`. Only new files, no edits to existing files, no commit.
(If the session's edit guard refuses writes in the shared checkout, I'll create a worktree and give you the path to copy the folder from.)

## Steps
1. `talks/2026-11-23_meeting/make_figs.wls` → `Get` `Mathematica/HybridEnFluxes.nb`, evaluate input cells 1–18 in order with harness variables in context `harness`` (cell 1 is `Clear["Global`*"]`). Then export two PDFs to `figs/`. → reuses your definitions (`fInf`, `FhatInfSF`, `FhatInfPN`, `HybridInfFluxNewtNorm`, `rISCO`) and avoids duplicating code.
   - `figs/fInf_grid.pdf`: the cell-3 `DensityPlot[fInf[rC, chi]]` over [-1,1]², with the 18×27 Chebyshev nodes overlaid as dots.
   - `figs/hybrid_flux.pdf`: the cell-20 plot: hybrid / 0PA / PN, normalized flux F/(32/5 ν² x⁵) vs x for q=14 at χ=0.5 and χ=0 (two panels), with an ISCO line.
2. `talks/2026-11-23_meeting/slides.tex` → Metropolis 16:9, about 6 frames:
   1. **Title**: "Toward hybrid self-force + PN waveforms in astrophysical environments", Luca Nagni, GSSI, 23 Nov 2026.
   2. **Motivation & roadmap**: IMRIs/EMRIs in ET/CE/LGWA/LISA spend many cycles in band; AGN disks and DM cusps; vacuum templates → bias. Roadmap: (1) vacuum hybrid [now], (2) LO environmental forcing, (3) EOB comparison and population (from the proposal).
   3. **Hybrid model (Honet+2025)**: composite expansion eq. (39); the ∞-flux hybrid eq. (43) written schematically as F_H = ν² F_SF^(0)(x,χ) + F_PN(x,χ,ν) − ν² F_PN|_{ν→0}; flux balance drives x(t). Why it works: SF is exact in x as ν→0, PN is exact in ν at small x.
   4. **What's built (with fig 1)**: 486-node Teukolsky grid (nR=18 × nA=27, ℓ≤8, adaptive precision 40/60/90); 2D Chebyshev interpolant reproduces the nodes to 4×10⁻¹², Newtonian limit 6.4 ✓; PN ∞-flux to 4.5PN + SO/SS/SSS; spherical mode amplitudes c̄_ℓm (ℓ'≤10). Open: convergence near χ→0.998 (log(1−χ) variable, A12), m=3 high-ℓ' precision, horizon flux/binding energy still to add.
   5. **Hybrid vs 0PA vs PN (fig 2)**: reproduction of Honet Fig. 9 (q=14).
   6. **Next: environments at leading order**: Ė = −(Ė_GW^hyb + Ė_env). Dynamical friction F_DF = 4πρ(Gm)² I(𝓜)/v² (Chandrasekhar/Ostriker); Ė_DF = F_DF v. For uniform ρ: Ė_DF/Ė_GW ∝ ρM² x^{-11/2}, i.e. −5.5PN and ν-independent, so it enters at the same SF order as 0PA. Bondi-Hoyle accretion ṁ ∝ ρ m²/v³; disk/cusp ρ(r) profiles; Barausse estimates (thin disks matter for EMRIs at r̃ ≳ 40, thick disks negligible). Plan: add to the flux-balance ODE, compute the dephasing Δφ vs vacuum over the LISA/LGWA band, and decide which regimes are distinguishable. 1–2 open questions for discussion.
   7. Backup: references (Honet+2025, Barausse+2014, Chandrasekhar 1943, Ostriker 1999, BHPToolkit).
3. `talks/2026-11-23_meeting/.gitignore` → ignore LaTeX aux files (`*.aux *.log *.nav *.out *.snm *.toc *.fls *.fdb_latexmk`), keeps the folder clean.

## Decisions
- **Format**: Beamer + Metropolis (installed); 16:9; ~6 frames for "just a few slides".
- **Figures**: reuse `HybridEnFluxes.nb` cells 1–18 rather than rewriting the PN flux. Cells 21+ (horizon/mass evolution) are skipped. q=14 and χ ∈ {0.5, 0} are the values already in cell 20.
- **Safety**: run the script under `systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0` with a `TimeConstrained` of 300 s. It is expected to take seconds to about a minute: only cached grids and symbolic PN simplification.
- **Physics on slide 6**: the −5.5PN scaling comes from my own derivation from Barausse eqs. (98)–(101) for constant ρ, with v = x^{1/2}, Ė_DF ∝ ρν²M²/v and Ė_GW ∝ ν²x⁵. I'll show it on one line so you can check it. The Coulomb log I(𝓜) is kept symbolic.
- **Numbers quoted** come from `Mathematica/benchmarks.md` (no new runs except the figures).
- **Supervisors** are not named on the title slide (add them if you want).

## Check
`cd talks/2026-11-23_meeting && wolframscript -file make_figs.wls && latexmk -pdf -interaction=nonstopmode slides.tex > build.log; grep -niE 'error|undefined|overfull' build.log`. Then I'll render and inspect each PDF page (Read on `slides.pdf`) for overflowing boxes and legible figures.

## Docs
Nothing changes in CLAUDE.md for the deck itself. Separate finding: the map lists `Mathematica/Fig14.nb`, which no longer exists; its content (and more) is in `Mathematica/HybridEnFluxes.nb`. I suggest `/sync-claude-md` afterwards (not part of this plan).
