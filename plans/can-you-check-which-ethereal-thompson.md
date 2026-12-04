# Unused figures in Latex/NewPaper/Figs

## Context
Audit of `Latex/NewPaper/wfs.tex` (the only .tex, no \input/\include). A figure counts as "invoked" if its
path/stem appears anywhere in wfs.tex, commented lines included. Result: 191 of 261 PDFs in `Figs/` are never mentioned.
All 262 files in `Figs/` are tracked in git, so deletion is recoverable.

## Unreferenced (191 files, ~20 of 21 MB)
- `Figs/catalog/`: 144 of 160. Only the 16 `a00i{0,30,45,60}_h{22,21,2-1,2-2}.pdf` appear (commented block, wfs.tex:1263-1281). Not referenced: all a02/a05/a09 files, all `a00i{120,135,150,180}`, all `*_geod`.
- `Figs/IotaExp/`: all 35 files.
- `Figs/` top level (10): `a02i60_dyn`, `a02i60_UlmVlm`, `a02i60_Newt21`, `a02i60_Newt22` (only the `_Source` variants are cited, in comments), `a05i20_geod_ell_dyn`, `a05i45_h21Newt`, `a05i60_elliptic`, `a05i60_elliptic_plunge`, `a0i30_h22`, `th0_60_a09_h{20,21,22}_imr_compare_hlm` (count: 4+3+3 = 10 with the th0_60 trio; Newt21/22 included).

## Only referenced in comments (kept under the "even commented" rule)
`iotafig.pdf`, `a02i60_Newt{21,22}_Source.pdf`, `th0_45_a05_{U,V}_coprec_30_*.pdf`, the 16 catalog a00 files.
Delete these too if you want to prune commented-out figures.

## Proposed step (needs your OK)
`git rm` the 191 files (list in scratchpad `unref.txt`, plus IotaExp stragglers), no commit. Verify: `latexmk -pdf wfs.tex` still builds with no missing-file errors.
Stray non-PDF: `Figs/iotafig_triad.tex` is the source of a used figure; keep.
