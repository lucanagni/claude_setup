# Plan: distinguishable waveform curves in the convergence plots

## Context
In `angconv/plots/iota<i>/conv_h*_*.png`, the top row draws Re h for the three resolutions all as thin solid lines, so
where they overlap (almost everywhere for M and H) only the last one drawn is visible. The convergence rows
(|ΔA/A|, |Δφ|) are fine and stay as they are.

## Where
Current branch (master), working tree, no commit. One file: `angconv/scripts/convergence.py` (untracked, in `angconv/`).

## Steps
1. `convergence.py`, top-row loop in `plot()` (lines ~115-116): draw each resolution with its own line style, width and
   draw order, so that overlapping curves stay visible:
   - H (finest, blue): solid, lw 2.2, drawn first (bottom), so it shows as a wide band under the others.
   - M (red): dashed `--`, lw 1.3, on top of H.
   - L (coarsest, black): dotted `:`, lw 1.2, on top.
   Via a `LS_RES = ['-', '--', ':']`, `LW_RES = [...]` next to `C_RES` (line 49), plus `zorder`. Legend picks up the styles.
2. Regenerate all the plots into `angconv/plots/` with the same command as before, so the PNGs and the merged PDFs get
   the new styles (same file names, they are overwritten):
   `python scripts/convergence.py --iota <i> --root <scratchpad root> --out angconv/plots --cache <scratchpad cache> --tmin 200 --ncycles 4 --auto`
   for the 11 inclinations. The scratchpad root (symlinks + the extracted iota110) is gone or not needed now: iota110 is a
   normal folder in `angconv/`, so the default `--root` works.

## Decisions
- Only the waveform row changes; the |ΔA/A| and |Δφ| rows keep their solid/dashed scheme (the dashed SF(2) curve
  deliberately overlaps the L−M one).
- Colour order kept (L black, M red, H blue), as the existing legend and docs use it.
- Styles `--` for M and `:` for L, `-` for H as the thick base layer, rather than `-./--`: with a wide solid curve underneath,
  dashes on top stay visible even when the three curves coincide. If it does not read well on iota 80, I try `-`/`--`/`-.`.
- No change to windows, triplets, p, dpi, or the CLAUDE.md text (it doesn't describe line styles).

## Check
Regenerate iota 80 and 30 into the scratchpad first, read the PNGs, adjust widths if needed, then regenerate everything.
Confirm that the new PNG/PDF files are in all 11 `plots/iota<i>/` and that `p_measured.csv`/`triplet_chosen.csv` are
unchanged (the styling does not touch the numbers).

## Docs
None.
