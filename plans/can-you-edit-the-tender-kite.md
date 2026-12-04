# Combined corner-plot PDF in compare_PE_pairs.py

## Context
`POP3/plotting/compare_PE_pairs.py` writes one `corner_<tag>.png` per valid POPIII/reference pair. Goal: also write a single one-page PDF with all corners in a 2x2 grid (user choice: one page, raster tiles).

**Where**: `main`, working tree, no commit. One file.

## Steps
- `POP3/plotting/compare_PE_pairs.py`:
  1. After the BF table is built (`df` sorted by M), read back each `corner_<tag>.png` (in `df` order) with `plt.imread`.
  2. Tile them in a `plt.subplots(nrows, 2)` figure, `nrows = ceil(n/2)`, `figsize=(16, 8*nrows)`, axes off, unused axes hidden, `wspace=hspace≈0.02`.
  3. Save to `<out_dir>/corner_all.pdf` (`bbox_inches="tight"`, `dpi=300`), close unless `--show`, print the path.
  4. Update the module docstring to mention `corner_all.pdf`.

## Decisions
- Reuse the PNGs already saved (300 dpi) instead of re-drawing: corner.corner builds its own figure, so it can't be placed in a subplot grid directly; tiling images is simplest. Result is raster inside the PDF.
- Order follows `df` (sorted by M), same as the BF summary plot.
- Grid generalises to any n (2 columns), so it still works if a pair is skipped.
- Filename `corner_all.pdf`.

## Check
`cd POP3 && python3 plotting/compare_PE_pairs.py` → `Plots/PE_comparison/corner_all.pdf` exists with the 4 corners in a 2x2 grid (needs the bilby fork env).

**Docs**: `POP3/CLAUDE.md` Pipeline step 3: add "plus a combined `corner_all.pdf`".
