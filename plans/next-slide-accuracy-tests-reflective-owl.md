# Plan: add "Speed Tests" slide (outline slide 9) to the Slides artifact

## Context
Outline slide 9: Figs 4–5 plus Tab 1, no text needed. Accuracy slides sit at deck positions 10–11 (`accuracy-tests`, `accuracy-tests-2`); the new slide goes at position 12, right after them, before `mlgw-bns`, which becomes 13. Follow their layout: `light` section, eyebrow `3 · IMPLEMENTATION`, h2, two 693×520 images with small `.tag` labels, `.foot`, and a bottom band.

## Where
Artifact https://claude.ai/artifact/26SPhhKr5BCgsuKduhZtRm, working folder in the scratchpad (`artifact-files/08db8169-.../`, already holds the saved copies). No local project files change. No commit.

## Steps
1. Upload `slides/web/assets/fig4_exec_time_cpu_8192.png` and `fig5_exec_time_cpu_22.png` as assets (Artifact publish, `asset: true`, `file_paths`) → `/_blob/<id>` urls.
2. `project/slides/speed-tests.html` (new): h2 "Speed Tests"; left image Fig 4 labelled "8192 HZ · ALL MODES · VS MLGW, SEOBNRV5HM(_ROM)", right image Fig 5 labelled "2048 HZ · (2,2) MODE · VS RIPPLE"; bottom band (same box style as the accuracy slides, `top:895px`) holding Tab 1 as three compact columns, tag "GPU L40S · BATCH 10⁵ · FD": ripple XAS 30 µs, mlgw-jax (2,2) 28 µs, mlgw-jax 7 modes 86 µs. Aside with the setup facts (CPU i7-10700, 10⁴ waveforms, 10 s, serial, JIT excluded; GPU numbers per waveform).
3. `project/deck.json`: insert `"speed-tests"` in `order` after `accuracy-tests-2`. Nothing else changes.
4. Publish with `url`, `root`, `file_path` = the new slide, `files` = deck.json and the two blobs not needed (blobs are referenced by url).

## Decisions
- Tab 1 as a band of text, not a `<table>`: a 3-row table would not fit under 520px images (y 895–1016 band is the only space left); a one-row band keeps the 10–11 geometry. Fallback if too tight: shrink images to 480px height.
- Images 693×520, `object-fit:contain`, white background, same as slides 10–11.
- Eyebrow kept as `3 · IMPLEMENTATION` to match the neighbouring slides (the deck's section list is unchanged).
- Slide id `speed-tests`; no text beyond labels and the table, per outline.

## Check
Re-read the published artifact's `deck.json` order, then open `#slide-12` in the viewer preview (viewer.md) to check the band and image fit.

## Docs
None; CLAUDE.md map needs no change.
