# Reword Exercise 4 item (a) in SpheroidalToSphericalTutorial.nb

## Context
Item (a) of Exercise 4 leaves out what ℓmin is (it reads as the package's l_min), what `Length` refers to, and how to extract the coefficients. Replace it with a step-by-step version.

## Where
`main`, working tree, no commit. Back up the notebook first to `$CLAUDE_JOB_DIR/tmp/SpheroidalToSphericalTutorial.nb.bak2` (untracked file, no git copy).

## Steps
- `Mathematica/SpheroidalToSphericalTutorial.nb`: replace the "Item" cell beginning "(a) muCol[lp, m, γ, lmaxRow, n] returns column" with the text below. Same method as before: headless front end, find the cell by its content (StringStartsQ "(a) muCol["), `NotebookWrite`, `SetOptions[nb, Visible -> Inherited]`, `NotebookSave`. Other cells untouched.

New item text:

> (a) muCol[lp, m, γ, lmaxRow, n] returns column ℓ' = lp of μ on the fixed rows ℓ = ℓmin…lmaxRow, with ℓmin = Max[|s|, |m|] (= Max[2, |m|] for s = -2), the lowest ℓ that exists for this m. Steps: (1) At γ = 0 return the unit vector (1 at ℓ = lp, 0 elsewhere); the package stores no coefficients there. (2) Call SpinWeightedSpheroidalHarmonicS[s, lp, m, γ, Method -> {"SphericalExpansion", "NumTerms" -> n}] and extract the list c of "Coefficients" from its "Method" entry (Sf[[1]]["Method"] is {"SphericalExpansion", "Coefficients" -> …, …}). (3) The list does not start at ℓmin: c[[1]] belongs to ℓ = l0 = lp - Min[lp - ℓmin, n] (the "l_min" in the package's summary box, which differs from ℓmin when lp - ℓmin > n), and c[[k]] to ℓ = l0 + k - 1, so the last entry, k = Length[c], sits at ℓ = lp + n (the package's "l_max"). (4) Build the vector on ℓ = ℓmin…lmaxRow: c[[ℓ - l0 + 1]] where l0 ≤ ℓ ≤ l0 + Length[c] - 1, 0 elsewhere. n sets the accuracy of the package's computation; lmaxRow only sets how many rows you keep.

## Decisions
- Name the package's own bounds "l_min"/"l_max" in quotes, as in its summary box, to keep them distinct from ℓmin.
- Give the extraction path as a hint, since the stored association is not documented.
- Other Exercise 4 items unchanged.

## Check
Reload the .nb; print the Text/Item cells between "Exercise 4" and "Solution"; Input-cell count still 43; no `Visible -> False` stored.

## Docs
None.
