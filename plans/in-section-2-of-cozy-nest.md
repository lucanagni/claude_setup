# Context
Section 2 of `Mathematica/Asymmetries/Asym_Newtonian_content.nb` says the Matlab `DB_Multipoles.m` currN[3,m] (all m) and massN[4,0] are wrong off the equatorial plane. Checked: the statement is true for both, but the cause is in the Mathematica source, and "right on planar orbits" is false for currN[3,0].

# Findings (verified numerically in scratchpad/chk.py and symbolically with wolframscript)
1. currN[3,m]: `Mathematica/NewtMultipoles.nb`, Octupole > Current, `C3` has `KroneckerDelta[i,k]` in the 3rd term; it must be `KroneckerDelta[i,j]` (1st term uses [j,k], 2nd [i,k]). The trace part is then not symmetric, so it no longer drops out against the traceless Alm3, and `r`, `rdot`, ... terms survive in the exported Matlab.
   - With the typo, Mathematica gives r-terms in V3[3,0]. With [i,j] they vanish identically (`Expand` difference = 0).
   - Matlab with r-terms zeroed (r=0) equals `multipoles_fix.currN3` to 1e-15 for m=0..3. Matlab with r=|x| differs from the definition by 3-22% on a generic 3D orbit; the fix agrees to the finite-difference noise (1e-3).
   - Not planar-safe in general: on a planar orbit m=2 agrees, but m=0 is off by 13% (fix vs definition 4e-6).
2. massN[4,0]: not a Mathematica error. `DB_Multipoles.m` has the hand-written placeholder `MassEsadecupole = 0; %should be added` for l=4, m=0. `x4hat`/`n4hat` in the notebook are correct.

# Proposed follow-up (not executed; needs OK)
- `Mathematica/NewtMultipoles.nb`: change the 3rd `KroneckerDelta[i,k]` to `[i,j]` in `C3`, re-run and re-export current octupole to Matlab; export U40 and replace the placeholder in `Matlab/BD_precessing/DB_Multipoles.m`.
- Then `python tools/matlab2py.py`; `multipoles_fix.py` stays valid as the independent definition-based reference (test must still pass).
- `Asym_Newtonian_content.nb` section 2 text: say the cause (C3 typo; U40 placeholder) and that currN[3,0] is wrong also on planar orbits.
- Check: `cd Python && pytest -q tests/test_rotated.py tests/test_generated.py`.
