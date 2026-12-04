# Plan: build the Beamer deck for the Mascioli+ (arXiv 2609.31118) talk

## Context
Talk workspace `/home/luca/Documents/PhD/BHMeals` (no git). `Outline.txt` is the source of truth for slide order and content; the user will hand-edit the deck afterwards, so aim for a clean, editable first draft, not polish. This plan records every decision taken with the user (two grilling rounds) so an agent can build the deck without re-asking. Read `CLAUDE.md` and `Outline.txt` first; this plan only adds decisions on top of the outline.

Audience: GW-literate, JAX-naive; ~20–25 min; English; sparse text; **no speaker notes**.

## Where
- Current tree, no VCS. New: `slides/` (deck), `extracted/` (tarball sources). Do not edit `Slides_template/`, `slides/deck_template/`, `figs/`, `docs/`.
- After approval, first copy this plan to `slides/PLAN.md`.

## Inputs (already located)
| Use | Source |
|---|---|
| Slide 1 image (already highlighted by user) | `figs/2026-11-25_14-53-28_grim.png` |
| Paper figs | `docs/Mascioli+/arXiv-2609.31118v1.tar.gz` → `figures/` |
| Fig 1 | `mismatch_histo_cumul_v5HM.png` |
| Fig 2 (2 panels) | `mismatch_q_chieff.png`, `mismatch_q_fstart.png` |
| Fig 3 | `mismatch_histo_cumul_JAX_vs_NOJAX.png` |
| Fig 4 | `execution_time_comparison_CPU_cumulative_8192_v5HM.png` |
| Fig 5 | `execution_time_comparison_CPU_cumulative_22_v5HM.png` |
| Tab 1 | `main.tex` `tab:gpu_comparison` → retype: ripple XAS 30 µs; mlgw-jax (2,2) 28 µs; mlgw-jax all 7 modes 86 µs (GPU L40S, batch 10⁵, FD) |
| Fig 6 | `Fmismatch_cdf.png` |
| Fig 7 | `exec_time_cdf_repro.png` |
| Fig 8 (GW150914 corner) | `corner_fig_no_incl_faster_final_2.png` |
| Fig 9 (GW170817 corner) | `corner_plot_GW170817.png` |
| mlgw-bns residuals fig | `docs/mlgw/arXiv-2210.15684v2.tar.gz` → `fig02.pdf` ("Residuals of 100 EOB waveforms to their PN counterparts") |
| Tissino numbers | `docs/mlgw/Jacopo_Tissino_mlgw_bns_presentation.pdf` p.11 & p.13 (values below) |
| Template | `slides/deck_template/` (user places it; expected = copy of `Slides_template/`, `final.tex` preamble) |

## Decisions
- **Format**: Beamer, `\documentclass[10pt,aspectratio=169]{beamer}`, preamble copied verbatim from `deck_template/final.tex` (metropolis, GSSI orange, Fira Sans, `alertblock` style, rotated `background.png` watermark, logo title graphic). Change only `\title`, `\date`, add packages. Retune watermark `xshift`/`yshift` and `\titlegraphic` `\hspace` for 16:9 (by eye from rendered page).
- **Engine**: XeLaTeX (template uses `fontspec`) + `-shell-escape` (minted). `slides/latexmkrc`: `$pdf_mode = 5; $xelatex = 'xelatex -shell-escape -synctex=1 -interaction=nonstopmode %O %S';`
- **Code font**: `\setmonofont{JetBrainsMono-Regular}[Path=/home/luca/Desktop/fonts/ttf/, Extension=.ttf]`; if the path is unreadable (sandbox), drop that line, use default mono, and say so. Code via `minted` (python, small font).
- **Graphics**: `\graphicspath{{figures/}{deck_template/figs/}}`. Copy needed figs into `slides/figures/` with descriptive names (e.g. `fig1_mismatch_cdf_v5HM.png`, `abstract_highlighted.png`, `mlgwbns_residuals.pdf`).
- **Tarballs**: extract into new empty dirs `extracted/Mascioli+/` and `extracted/mlgw-bns/` (repo convention: never into `docs/` root or next to PDFs). Only copy figure files out; run no Python from them (if any Python is needed, `python3 -I`).
- **Citations**: small footer cite per slide (e.g. `\tiny Tissino+ 2023, arXiv:2210.15684`); no bibliography slide.
- **Extra frames**: unnumbered title frame (paper title; author/institute from template; `\date{}` left as placeholder for user) + final "Takeaways" frame. Content frames keep outline numbering 1–13.
- **Title**: "Architecture Acceleration of Machine Learning Gravitational Waveform Surrogate Models" — subtitle "Frattale Mascioli, Piccari, Albuquerque et al., arXiv:2609.31118" (verify title against `extracted/Mascioli+/main.tex` `\title`).
- **Diagrams**: TikZ, simple nodes/arrows, colours from template palette; keep code readable (user edits by hand).

## Slide spec (content per `Outline.txt`; below = decisions + facts to use)
1. **Goal of the paper** — `abstract_highlighted.png` at `\textwidth`; one cite line below. Nothing else.
2. **Waveform models & surrogates** — TikZ sketch: x = cost, y = accuracy; Phenom (cheap, closed-form FD ansatz, calibrated to NR; less accurate outside calibration), EOB (ODE evolution, benchmark accuracy e.g. SEOBNRv5HM/TEOBResumS-Dalì; costly), NR (exact; prohibitively expensive, limited coverage). Arrow "surrogates: EOB/NR accuracy at a fraction of the cost". Bottom strip: $t_\text{gen}\approx t_\text{overhead}+N_\text{points}\,t_\text{point}$; surrogates cut $t_\text{overhead}$ (and $N_\text{points}$); $t_\text{point}\sim$ few 100 ns, varies little between models (paper Sec. II).
3. **mlgw** — TikZ flow in two boxes. *Offline*: training set (any TD approximant) → PCA (amp & phase per $(\ell,m)$) → ANN regression on augmented $\tilde{\vartheta}$. *Online* (highlighted, label "waveform generation interface → ported to JAX"): ANN eval → interpolate to user grid → inverse PCA → $h_{\ell m}$ → $\sum {}^{-2}Y_{\ell m}h_{\ell m}$. Footnote: "mlgw-bns works differently (FD, PN residuals) → later". Do **not** mention SEOBNRv5HM here (that's slide 7).
4. **How well does this work?** — label clearly "mlgw-bns, GW170817 PE (Tissino)". Small table (Tissino p.13): TEOBResumS no ROQ ∼57h30m; TEOBResumS + ROQ ≳40h (not measured); mlgw_bns no ROQ ∼49h20m; mlgw_bns + ROQ ∼4h20m. One line (Tissino p.11): eval time mlgw-bns 2.4 ms + 217 ns×N vs TEOBResumSPA 65.5 ms + 204 ns×N (link to slide 2 formula). Then outline's limitations: far from machine code, no autodiff, no GPU.
5. **JAX** — outline's quote (cite JAX docs). `minted` side-by-side: same 3–4-line function with `import numpy as np` vs `import jax.numpy as jnp` (only import changes).
6. **JAX transformations** — 2×2 grid: `jit` (XLA compile; remove Python overhead), `vmap` (batch over parameter sets / likelihood evaluations), `grad` (gradients for HMC/gradient samplers, Fisher), GPU (dashed border, labelled "hardware, not a transformation"). Each cell: one-line what, one-line code call, one-line why-for-GW.
7. **Implementation (mlgw → mlgw-jax)** — per paper Sec. III.A.1: TF/Keras `GW_generator` translated; dynamic/runtime definitions removed; `jnp` + vmap; ANNs converted with `tf2jax`; augmented-input and inverse-PCA rewritten; new `GW_FD_generator` (JAX FFT of TD output). Training set: SEOBNRv5HM (K=4 amp / 6 phase PCs, same hyperparams as mlgw paper). **Alertblock**: port is only at the waveform generation interface → training untouched → works for any (non-precessing) template, not just EOB.
8. **Accuracy (BBH)** — one slide: left Fig 1 over Fig 3, right Fig 2's two panels stacked. Compact def: $\mathcal F_\text{sym}=1-\mathcal M_\text{sym}$ (match maximised over $t_c$, accounts for $h_+,h_\times$ with HMs; noise-weighted inner product); full Eq. only if it fits. Minimal labels: "vs SEOBNRv5HM (10⁴)", "vs original mlgw (10³)".
9. **Speed (BBH)** — Figs 4 and 5 side by side, Tab 1 retyped (booktabs) below. No prose beyond tiny labels (CPU i7-10700 / GPU L40S).
10. **mlgw-bns** — bullets, differences: FD-native; regresses residuals vs TaylorF2 ($\Delta A=\log A/A_\text{PN}$, $\Delta\phi$); multibanding → greedy downsampling → PCA; $\theta=(q,\chi_{1z},\chi_{2z},\Lambda_1,\Lambda_2)$, (2,2) only. JAX port: scikit-learn NN, PCA, TaylorF2 in `jnp` (double precision); scipy splines → JAX-native differentiable cubic spline (old bottleneck). Figure: `mlgwbns_residuals.pdf` (mlgw-bns paper Fig 2). **No paper Fig 10.**
11. **Speed & accuracy (BNS)** — Figs 6 and 7 side by side. One text line: CPU gain modest (~0.2 dex); on GPU ~10⁻⁶ s/waveform for batches of 3×10⁵ (≈3 orders of magnitude vs serial CPU). Note: plain mismatch (not symphony), median 10^-10.28 vs original.
12. **GW150914** — corner (Fig 8, ~60% width) + side alertblock: BlackJAX = JAX-native Bayesian inference library, acceptance-walk nested sampler (`blackjax_ns_gw`), linked via `gwgpu_jax`; mlgw-jax (SEOBNRv5HM surrogate); 1× A100, **~12 min**, 2500 live points, 4 s @ 4096 Hz; aligned-spin caveat (small $\theta_{JN}$ bias vs precessing GWTC-2.1). Red = this work, black = GWTC-2.1.
13. **GW170817** — corner (Fig 9) + side block: mlgw-bns-jax (TEOBResumS surrogate), H1/L1/V1, 128 s @ 4096 Hz; relative binning + analytic $t_c,\phi_c$ marginalisation; free sky → 23 deg² incl. NGC 4993; **~17 min** on 1× A100 (cf. 4h20m on slide 4). Red = this work, black = GWTC-1.
- **Takeaways** — (i) JAX port of online step only → any non-precessing template, accuracy unchanged (10⁻⁹ / 10⁻¹⁰ mismatch vs originals); (ii) BBH ×17 CPU, ~2 dex GPU batched; BNS ~0.2 dex CPU, ~3 dex GPU; (iii) full PE in 12 / 17 min on one GPU; outlook: autodiff → gradient-based samplers (`sharpy`).

## Steps (phased; after each phase list changed files + 2 lines, then wait)
**Phase 0 – scaffolding**
- `slides/PLAN.md` ← copy of this plan.
- `extracted/Mascioli+/`, `extracted/mlgw-bns/` ← `tar -xzf` (each into its own new dir).
- `slides/figures/` ← copy the 10 paper PNGs, `mlgwbns_residuals.pdf`, `abstract_highlighted.png`.
- **STOP**: ask the user to place `slides/deck_template/`. Do not continue until it exists.

**Phase 1 – preamble + slides 1–4**
- `slides/latexmkrc` ← XeLaTeX + shell-escape config above.
- `slides/main.tex` ← template preamble (16:9, monofont, minted, booktabs, graphicspath), title frame, slides 1–4.
- Build and visually check.

**Phase 2 – slides 5–9** in `slides/main.tex`. Build/check.

**Phase 3 – slides 10–13 + Takeaways** in `slides/main.tex`; `CLAUDE.md` map update. Build/check.

One `\begin{frame}` per outline slide, each preceded by `% === Slide N: <title> (Outline.txt) ===` so the user can navigate.

## Check
```
cd slides && latexmk > $SCRATCH/build.log 2>&1; grep -niE -B3 -A8 '^!|error|undefined|overfull \\vbox' $SCRATCH/build.log
pdftoppm -r 50 -png main.pdf $SCRATCH/page   # then Read each page PNG: no overflow, figures legible
```
Pass = PDF builds, 15 pages (title + 13 + takeaways), no `!` errors, no content running off-frame.

## Docs
`CLAUDE.md` (per `~/.claude/skills/sync-claude-md/MAP-RULES.md`): Tooling line "No deck file or format … ask before creating one" → deck is Beamer/XeLaTeX at `slides/main.tex`, build `cd slides && latexmk` (needs `-shell-escape` for minted, set in `slides/latexmkrc`); Layout gains `slides/` (deck, `figures/`, `deck_template/` = user's style, do not edit), `extracted/` (tarball sources), `figs/` (user-made assets, e.g. highlighted abstract), `Slides_template/` (older talk, style reference).
