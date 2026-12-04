# Slide 5: overlay image after a pause

## Context
Yes, Beamer can do this. Put the image in a TikZ overlay node anchored to the frame's `current page` and restrict it to `\onslide<2>`. The node is drawn on top of the frame content, like a GIMP layer. No layout shifts, because TikZ overlays take no space.

## Where
Current branch, working tree, no commit. File: `slides/main.tex`, slide 5 frame (lines 328-369).

## Steps
1. `slides/main.tex`, slide 5 frame: before `\end{frame}` (line 369), add:
   ```latex
   \begin{tikzpicture}[remember picture,overlay]
     \node[anchor=center] at (current page.center)
       {\onslide<2>{\includegraphics[height=.8\paperheight]{what_the_hell_is_even_jax.jpg}}};
   \end{tikzpicture}
   ```
   Why: `\onslide<2>` shows it only on subslide 2 and keeps the first subslide unchanged. The overlay draws after the content, so it sits on top. The frame already has `fragile`, which is fine.
2. Same file: the frame needs 2 subslides. `\onslide<2>` inside the node already makes Beamer count 2 slides. A literal `\pause` is not needed, and it would also hide everything below it. Do not add one.

## Decisions
- Centered on the page, height `.8\paperheight`: the image is 699x699 (square), so it fits and leaves a border of slide visible. Easy to change.
- No backdrop dimming. Optional: add `\fill[black,opacity=.5] (current page.south west) rectangle (current page.north east);` inside the `\onslide<2>` to dim the slide behind it. Say if you want it.
- No hiding of the content behind the image on slide 2. It shows through only where the JPG is transparent, and a JPG has no alpha, so it is fully opaque.
- `\onslide<2>` vs `\only<2>`: `\onslide` is used because the node keeps the same layout either way.

## Check
`cd slides && latexmk -quiet`, then `pdftoppm -r 50 -f 5 -l 6 -png main.pdf /tmp/claude-1000/-home-luca-Documents-PhD-BHMeals/8d73352e-295e-4cbe-b364-b443f5413ed2/scratchpad/s5` and view page 5 (no image) and page 6 (image over the content). Subsequent slide numbers shift by one PDF page.

## Docs
None. The CLAUDE.md map does not list per-slide animations. `slides/web/` (the Slides artifact) is the main deck and is not touched by this change. Say if you want the same overlay mirrored there.
