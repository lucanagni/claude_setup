# Fix: minted code not filling grey box (PDF page 6, "Introducing: JAX")

## Context
`slides/main.tex:271-285`: `minted` block sits in a `minipage[c]{.50\textwidth}` inside an `alertblock`. `\setminted{bgcolor=examplebg}` (line 70) paints the box over the full minipage width, but the code does not span it.

Cause: the source lines inside `\begin{minted}` are indented 4 spaces (lines 272-284). Minted keeps them, so the code starts ~4 characters in from the left edge of the grey and the right side is left empty. The longest line (`fast_batch = jax.jit(jax.vmap(waveform))`) is also shorter than the minipage.

## Plan
Where: current working tree, no commit. Only `slides/main.tex`.

Steps:
1. `slides/main.tex:271-285` → remove the 4 leading spaces of the code lines (or add `autogobble` to `\begin{minted}[autogobble]{python}`) → code starts at the left edge of the grey.
2. Optional (decision for you): to also fill the right edge, widen the minipage (`.50` → `.52\textwidth`, shrink the left one to `.46`) or raise `fontsize` to `\small` for this block only → `\begin{minted}[autogobble,fontsize=\small]{python}`. I recommend `autogobble` + `\small`, no width change.

Check: `cd slides && latexmk -quiet`, then `pdftoppm -f 6 -l 6 -r 80 -png main.pdf` and view page 6.
Docs: no map/README lines change.
