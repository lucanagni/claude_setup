# Plan: index slide after the title slide

## Context
`slides/main.tex` has no `\section` commands; structure comes from three unnumbered transition frames: "Preliminaries and Setup" (l.146), "Results" (l.410), "Proof of Concept" (l.518). Title frame is l.136 (`\frame{\titlepage}`), followed by Slide 1 "Goal of the paper".

## Where
Current branch/working tree (no git), file `slides/main.tex` only, no commit.

## Steps
1. `slides/main.tex` after l.136 → insert a frame `{Outline}` with a 3-item `\begin{enumerate}` (Preliminaries and Setup / Results / Proof of Concept), preceded by `% === Index (unnumbered) ===`. Why: mirrors the existing transition slides so the index matches the deck's actual structure.
2. Hand-written list, not `\tableofcontents`: adding `\section` commands would also touch the three transition frames and the backup slides, and Metropolis would add a section-progress bar. Outline.txt has no index entry; the slide is not added there (it only orders content slides).

## Decisions
- Title "Outline" (Metropolis convention; "Index" if you prefer).
- 3 entries matching the transition titles verbatim; "Conclusions" and backup slides left out (not a section).
- Frame is not wrapped with `footline={}`, so it takes the normal footline; slide numbering is unchanged, as `\frame{\titlepage}` is unnumbered but this frame would take number 1 and shift "Goal of the paper" to 2. Tell me if you'd rather suppress the counter with `[noframenumbering]`; recommended default: use `\begin{frame}[noframenumbering]` so existing numbers stay put.

## Check
`cd slides && latexmk -quiet main.tex > log; tail -n 60 log`, then `pdftoppm -f 2 -l 2 -png -r 50 main.pdf` to look at page 2.

## Docs
None (the CLAUDE.md map does not list slide contents).
