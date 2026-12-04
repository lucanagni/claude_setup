# Why h22 − h*_{2−2} = 0 in NewtMultipoles.nb ("For Paper")

## Context
`CurrNorm[l]` (Normalizations section, In[170]) has the minus sign *inside* the square root:
`-8/l! Sqrt[-l(l+2)/(2(l+1)(l-1))]`, so `CurrNorm[2] = -8 i/√3` (Out[15]).
So `V[l,m] = CurrNorm[l]·V2[l,m]` already carries a factor i. Then in
`h22 = (U[2,2] - i V[2,2])/√2` you get `-i·(-8i/√3) = -8/√3`, and h22 is a combination of U2 and V2 with
real coefficients (Out[213] shows it: `(2√3 U22 - 8/√3 V22)/√2`). U2 and V2 are each conjugate-symmetric,
so h is too, and the difference is 0. With a real normalization (Kidder 2008, eq. 5) you get the
expected −√2 i V22.

## Where
master, working tree, no commit.

## Steps
- `Mathematica/NewtMultipoles.nb`, cell In[170] → `CurrNorm[l_] := -8/l! Sqrt[l(l+2)/(2(l+1)(l-1))]`
  (delete the `-` before `l` inside the Sqrt) → makes the current normalization real (CurrNorm[2] = −8/√3).
  Done by the user in the Mathematica front end; I shouldn't edit the .nb text directly.

## Decisions
- Overall sign stays −8/l!, as in the notebook; only the i goes.

## Check
Re-evaluate the notebook: `CurrNorm[2]` → `-8/Sqrt[3]`; `h22 - ComplexExpand[Conjugate[h2m2]] // FullSimplify`
→ `-Sqrt[2] I V[2,2]` (nonzero once z ≠ 0).
Before relying on it, check whether later cells or exported expressions (e.g. `DB_Multipoles_l2to4.m`)
were built with the imaginary CurrNorm.

## Docs
None.
