# Remove slide number from title slide

**Where**: current dir, `slides/main.tex`, no commit.

**Context**: line 136 `\frame{\titlepage}` is a normal frame, so metropolis draws the footline (number + progress bar) on it, despite the "unnumbered" comment.

**Steps**
- `slides/main.tex:136` → replace `\frame{\titlepage}` with `\begin{frame}[plain,noframenumbering]\titlepage\end{frame}` → `plain` hides the footline/headline on this frame; `noframenumbering` keeps it out of the counter so the Outline stays slide 1.

**Decisions**
- Using `plain` (also hides the progress bar on the title; metropolis' standard look for a title). Alternative: `\setbeamertemplate{footline}{}` before the frame, but it persists until reset — not needed.
- `noframenumbering` included so numbering of later slides doesn't shift by one; drop it if you want the Outline to be slide 2.

**Check**: `cd slides && latexmk -quiet` then `pdftotext -f 1 -l 1 main.pdf - | tail -n 5` (no page number) or view page 1.

**Docs**: none.

Note: the main deck is now the Slides artifact (edit there separately); this only fixes the Beamer fallback.
