# Plan: rebuild the talk as a GUI-editable Slides artifact, "academic editorial" look

## Context
The Beamer deck (`slides/main.tex`, 15 pages) reads cluttered: metropolis bar + watermark + 3–4 boxed blocks per frame, tiny text. Earlier artifact attempts failed the other way: `26SPhh…` looks AI-made (Space Grotesk, eyebrow labels, rounded cards, navy bands, giant stat numbers); the 1:1 Beamer port (`G558…`) has since been deleted. Goal: same content in a Slides artifact (editable in the browser GUI), with a quiet, typeset-paper look. User choices: **Academic editorial** look, **15 slides, trimmed text** (title + outline 1–13 + takeaways), **new artifact** (old ones untouched; the two "Untitled" decks created today are not touched either).

## Where
- New Slides artifact (type `https://claude.ai/artifact/8jTsAFQMFDb2oA8MsPJ2eL`), title "Architecture Acceleration of ML Waveform Surrogates".
- Local deck root: scratchpad `…/scratchpad/deck/project/` (deck.json, deck.css, slides/*.html). The artifact is the source of truth after GUI edits, so no repo copy.
- Images uploaded as assets from the existing `slides/web/assets/*.png` (read only). No change to `slides/main.tex`.

## Design decisions
- **Type**: Source Serif 4 (titles, 600), Source Sans 3 (body), JetBrains Mono (code). All Google Fonts.
- **Scale (px)**: title h2 60 · h3 36 · body 32 · small/labels 26 · footer 24. Nothing under 24.
- **Palette**: paper `#FAF8F3` (content slides), paper2 `#F1EDE4` (title + takeaways), ink `#23373B` (metropolis dark teal, keeps the template link and matches existing math PNGs), body `#3A4448`, muted `#6B7073`, rule/accent strokes `#F58831` (GSSI orange, non-text only), accent text `#A8530F` (dark orange, ≈5:1 on paper). No dark slides, no gradients, no shadows, radius ≤ 4px.
- **Slide frame**: title top-left at the 128px margin, 2px orange hairline under it; footer one 24px row at `bottom:64px`: source left-aligned in muted, page number right. No watermark, no title bar. GSSI logo only on the title slide.
- **Structure idioms**: hairline rules and whitespace instead of filled boxes; tables use the native hairlines; figures on paper (they have white/transparent bg) with a 26px muted caption under them; one orange "key line" per slide max (accent text, e.g. "ported to JAX").
- **Math**: inline math as Unicode text (χ₁z, Λ₁, hₗₘ, ϑ̃, ℱ) so it stays editable; display equations reuse the existing PNGs `budget.png`, `fsym.png`, `inner.png`, `resid.png` (rendered in `#23373B`). Slides can't keep sub/superscript sizing inside a line, so Unicode is the only editable option.
- **Diagrams** (slides 2, 3): editable HTML boxes (hairline border, no fill) + `<x-connector>`; the online/JAX step outlined in orange. No SVG text.
- **No motion, no fragments, no speaker notes** (per PLAN.md "no speaker notes").

## Slide content (trimmed from `main.tex`; order = `Outline.txt`)
0. **Title** — paper2; title, subtitle "Frattale Mascioli, Piccari, Albuquerque et al. · arXiv:2609.31118", Luca Nagni, GSSI, `[date]` placeholder, logo.
1. **Goal of the paper** — highlighted abstract image, full width; cite.
2. **Waveform models and surrogates** — 3 columns along a cost arrow (Phenom / EOB / NR: one-line what, + / − line each); below, one orange line "Surrogates: EOB/NR accuracy at a fraction of the cost" + `budget.png` + one 26px note (t_point ~ few 100 ns).
3. **mlgw** — two-row pipeline: Offline (training set → PCA → ANN) grey hairline; Online (ANN eval → interpolate → inverse PCA → Σ ₋₂Yₗₘ hₗₘ) orange outline, label "waveform generation interface → ported to JAX". One small line: "mlgw-bns differs (FD, PN residuals): later".
4. **How well does this work?** — left: Tissino table (TEOBResumS / mlgw-bns × no ROQ / + ROQ), one line with eval-time formulas; right: "Still to improve" 3-item list.
5. **JAX** — the docs quote (serif italic, 36px), below two code panels NumPy vs JAX (light paper2 panel, mono 28px), caption "only the import changes".
6. **JAX transformations** — 2×2 hairline grid: jit / vmap / grad / GPU (GPU cell dashed + "hardware, not a transformation"); each cell: name in mono, code call, one-line why.
7. **Implementation: mlgw → mlgw-jax** — 5-item list (merge "jnp + vmap" and "dynamic defs removed"); side note "Training set: SEOBNRv5HM, 4 amp / 6 phase PCs"; key line: "Port at the generation interface → any non-precessing template, not just EOB".
8. **Accuracy (BBH)** — 2×2 figure grid (Fig 1, Fig 3 top; Fig 2a, 2b bottom) with 26px labels; narrow left column: `fsym.png`, one line on the symphony match, `inner.png`.
9. **Speed (BBH)** — Figs 4 and 5 side by side; right: GPU table (ripple 30 µs / mlgw-jax (2,2) 28 µs / 7 modes 86 µs); one label line "CPU i7-10700 · GPU L40S, batch 10⁵".
10. **mlgw-bns** — left: two short lists (differences: FD-native (2,2), residuals vs TaylorF2 + `resid.png`, multibanding → PCA, θ = (q, χ₁z, χ₂z, Λ₁, Λ₂); JAX port: NN/PCA/TaylorF2 in jnp, JAX cubic spline); right: residuals figure.
11. **Speed and accuracy (BNS)** — Figs 6, 7 side by side with labels; one key line (GPU ~10⁻⁶ s/waveform at batch 3×10⁵, ≈3 dex) and one 26px note (plain mismatch, not symphony).
12. **GW150914** — corner plot full height left; right, three short labelled lines: BlackJAX (NS, `blackjax_ns_gw`), run (mlgw-jax, 2500 live pts, 4 s @ 4096 Hz), big-ish key line "1× A100 · ~12 min"; caveat line (aligned spins → small θ_JN bias).
13. **GW170817** — same layout: mlgw-bns-jax, H1/L1/V1 128 s, relative binning; sky 23 deg² incl. NGC 4993; key line "1× A100 · ~17 min (vs 4 h 20 m)".
14. **Takeaways** — paper2; three numbered lines with a short serif lead each (port only the online step / speed / inference in 12 & 17 min) + outlook line.

## Steps (phased; after each phase: list files written + 2 lines, then wait)
**Phase 1 — look check**
- Create artifact (type_url, title, `auto_open: after_first_write`).
- Upload assets (one call): abstract_highlighted, fig1–fig9 (11 PNGs), mlgwbns_residuals, logo, budget, fsym, inner, resid → 18 files.
- `project/deck.json` (v5, lists, format, faces ×3, order of all 15 ids, 4 sections: intro / JAX / mlgw-jax / bns+PE) + `project/deck.css` + `title.html` + `s02-models.html` + `s08-accuracy.html` (diagram slide and densest figure slide), published. You look at it before I write the rest.

**Phase 2 — slides 1, 3–7** (3 per publish).
**Phase 3 — slides 9–13 + takeaways**; then `CLAUDE.md` map line.

## Check
- Preview per the type's `viewer.md` (Playwright, JS off, network blocked) for slides 2, 3, 6, 8, 9, 12; look for overflow/wrapping past 952px. If no Playwright/Chromium install is present, skip the preview and say so.
- You open the link and page through; the GUI edits (text, moving boxes) are yours to test.

## Docs
`CLAUDE.md` › Layout: add "`slides/web/assets/`: PNGs (figures + rendered math) uploaded to the Slides artifact <url>; the artifact is the editable deck, `main.tex` the Beamer fallback." (one line, per MAP-RULES).
