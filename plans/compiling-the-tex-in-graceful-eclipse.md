# Restore missing bib entries in Latex/NewPaper/local.bib and rebuild

## Where
Current branch (master), working tree, no commit. Directory `Latex/NewPaper`.

## Steps
1. `local.bib` → append the 5 entries deleted in 02acd7d (`Gamboa:2026ybr`, `Chandra:2025jfc`, `Poisson:2014book`, `Estelles:2026hsa`, `Gamba:2026fqa`), taken verbatim from `git show 02acd7d -- Latex/NewPaper/local.bib` → they are cited and absent everywhere else.
2. `local.bib` → append `Pompili:2026yxq`, `LIGOScientific:2026wfs`, `LIGOScientific:2021usb`, `Gamboa:2026jht`. These exist nowhere in the repo, so I fetch the BibTeX from INSPIRE by texkey (public API, only the key is sent). Any key INSPIRE does not return is NOT invented: I leave it out and report it.
3. Rebuild: `latexmk -pdf -interaction=nonstopmode wfs.tex`, log to scratchpad.
4. Report remaining errors/warnings from `wfs.log` and `wfs.blg`.

## Decisions
- Append to `local.bib` (not the shared `refs.bib` symlink, which collaborators own).
- No fabricated entries: unresolved keys stay missing.
- Rebuild rewrites `wfs.pdf`/aux files in `Latex/NewPaper` (already untracked/ignored build products).

## Check
`grep -E 'undefined|^!' wfs.log; grep "didn't find" wfs.blg`

## Docs
None.
