# Plan: initialize BHMeals for first use (CLAUDE.md)

## Context
`/home/luca/Documents/PhD/BHMeals` is not a code repo: it is a workspace for a talk on Mascioli, Piccari, Albuquerque et al., "Architecture Acceleration of Machine Learning Gravitational Waveform Surrogate Models" (arXiv 2609.31118v1). It holds `Outline.txt` (13-slide plan) and `docs/` (reference PDFs and arXiv source tarballs). There are no build, lint or test commands, no git repo, and no Cursor/Copilot/Codex/Gemini configs. A CLAUDE.md should therefore describe the talk workflow and the source material, not code.

## Where
`/home/luca/Documents/PhD/BHMeals/CLAUDE.md`. No branch (not a git repo), no commit, nothing else touched. Tarballs are not extracted.

## Steps
1. `CLAUDE.md` (new) → write with the required header, then:
   - **Purpose**: presentation on the Mascioli+ paper. `Outline.txt` is the source of truth for slide order, and each slide names the paper figures/tables or other sources to use (e.g. slide 8 → figs 1–3, slide 9 → figs 4–5 + Tab 1, slide 11 → figs 6–7, slide 4 → Tissino slide 13).
   - **Layout**: `docs/Mascioli+/` (main paper PDF + tarball with `main.tex`, `Bibliography.bib`, `figures/*.png`), `docs/mlgw/` (mlgw paper 2011.01958, mlgw-bns paper 2210.15684, Tissino's mlgw-bns slides; tarballs hold PDF figures and `.tex`), `docs/JAX/` (4 JAX doc PDFs backing slides 5–6).
   - **Tooling present**: `pdftotext`, `pdftoppm`, `pdfinfo`, `pdflatex`/`latexmk`, `libreoffice`, `python3`. Use these for text/figure extraction and for building the deck. No deck file or format has been chosen yet.
   - **Conventions** (non-obvious):
     - Tarballs are untrusted downloads: extract each into its own new directory (e.g. `/tmp`-free scratch or `docs/<x>/src/`), never into `docs/` root, and read with `python3 -I`.
     - The paper figures needed for slides are `figures/*.png` inside the Mascioli tarball. Match them to the paper's figure numbers via `main.tex` `\includegraphics`/captions.
     - Outline structure: slides 1–7 are background and mlgw, 8–9 are mlgw results, 10–11 are mlgw-bns, 12–13 are the GW150914/GW170817 analyses. Keep that mlgw-before-mlgw-bns ordering, as the outline states.
     - Fixed facts from the outline: the training set is SEOBNRv5HM; the JAX port is only at the waveform-generation (online) step, so it applies to any waveform template; BlackJAX-NS is used for the inference runs.
2. Optional offer, not executed: after approval, extract the Mascioli tarball into a scratch directory to map figure filenames to figure numbers and record the mapping in CLAUDE.md. Do this only if you want it.

## Decisions
- No commands section: nothing to build, lint or test. Listing tools only as "available".
- No git init, no extraction, no slide scaffolding: not requested, and the deck format (Beamer / PPTX / Google Slides) is yours to pick.
- Outline content is summarized by pointer, not copied, to avoid drift between the two files.
- Slide-to-figure pointers use the outline's numbering and are unverified against the paper until the tarball is extracted.

## Check
`ls -la /home/luca/Documents/PhD/BHMeals/CLAUDE.md` and a read-through that every path named exists (`ls docs/*`).

## Docs
This creates the project map. No existing map or README lines change.
