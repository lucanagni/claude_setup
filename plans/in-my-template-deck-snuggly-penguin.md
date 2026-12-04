# Plan: highlighted PCA equation (slide 22) in the template's TikZ style

## Context
Slide 22 of `slides/main.tex` (Backup 1: PCA, lines ~687–704) shows
`\hat f = \sum_i <f|H_i> H_i` as plain text. The template (`slides/deck_template/final.tex`, lines ~148–299) highlights equation terms with `\tikz[baseline]{\node[fill=colour!20,ellipse,anchor=base](tN){term};}` and draws overlay arrows from `\tikz[na]\node[coordinate](nN){}` markers to the coloured terms. Reproduce that on the PCA equation, labelling f, f̂, H.

## Where
Current branch, working tree, no commit. Only `slides/main.tex`.

## Steps
1. `slides/main.tex`, preamble near line 124 → add `\tikzstyle{na} = [baseline=-.5ex]` (the template defines it per-slide; `main.tex` lacks it) — needed for the coordinate markers.
2. `slides/main.tex`, Backup 1 equation (line ~699) → wrap each symbol in a coloured ellipse node, template-style:
   - `\mathbf{\hat f}` → `t1`, fill `ferblue!25`
   - `\mathbf f` (inside the bracket) → `t2`, fill `ferred!25`
   - both `\mathbf H_i` (bracket and trailing) → `t3`, `t3b`, fill `raygreen!25` (same colour, one label)
   Use the existing palette colours rather than the template's `blue!20/red!20/green!20`, to match the deck. Colour-only ellipses on both H occurrences make clear they are the same object.
3. Same file → under the equation, place three label lines each preceded by a `\tikz[na]\node[coordinate](nN){}` marker ("approximant", "regression target vector", "principal components"), laid out left/centre/right with `\hfill` as in the template.
4. Same file → a `\begin{tikzpicture}[overlay]` after the equation with `\path[->] (nN) edge [bend/out-in] (tN);` arrows (template style), arrow colours matching the ellipses. For the H label, one arrow to the bracket `H_i` (`t3`) and one to the trailing `H_i` (`t3b`).
5. Layout: the equation sits in the left `minipage{0.48\textwidth}`; the equation is wide, so use `\small` for it if needed and shrink the labels to `\footnotesize`. Labels stacked on three lines below, left-aligned, if side-by-side doesn't fit.

## Decisions
- Static (no `\pause`/overlays): backup slide, keeps the slide simple. Say if you want step-by-step reveal like the template.
- Colours from the deck palette (ferblue/ferred/raygreen) at 25% for legibility on the deck's background.
- Ellipses only on f, f̂, H (the three you named); the sum, bra-ket and index are left untouched.
- Label text exactly: "approximant", "regression target vector", "principal components".
- Arrow endpoints use `remember picture` (already globally on via `\tikzstyle{every picture}`), so two LaTeX runs are needed (latexmk handles it).

## Check
`cd slides && latexmk -quiet main.tex > /tmp/claude-1000/-home-luca-Documents-PhD-BHMeals/3f5e1a2a-1dd5-48aa-ac29-7f5d27073a5a/scratchpad/build.log; tail -n 30` of the log, then `pdftoppm -f 22 -l 22 -r 80 -png main.pdf <scratchpad>/p` and view the PNG to confirm positions/overlaps.

## Docs
None: CLAUDE.md map and PLAN.md don't mention slide 22 details.
