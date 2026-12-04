# Fix m=3 Indeterminates in HybridModes amplitude grid

## Context / diagnosis
- Bad entries: m=3 only, nodes (i=0..3, j=0) = 4 nodes nearest ISCO at χ=0.998; all ℓ=3..8 Indeterminate there.
- Root cause: a single spheroidal mode, **ℓ'=10, m=3** (ℓ' = lmax+nExtra), fails `amplOkQ` at every rung of `precLadder={40,60,90}`.
  `modeAdaptive` returns Indeterminate → `μ . spheroidalModeVec` spreads it to every ℓ of the node.
- Measured precision of A^∞ for m=3, ℓ'=10 at prec 90: i=0 → 3.2, i=1 → 3.5, i=2 → 5.4, i=3 → 7.6 digits (< precGoal 12). ℓ'=9 passes (14–17 digits).
  At prec 60, ℓ'≥8 returns Indeterminate/ComplexInfinity/exact 0.
- Loss is inside Teukolsky MST (R_In/R_Up at r0 and asymptotic amplitudes keep 5–6 of 90 digits; λ and ν are fine, ν 73 digits). Same node, m=2 / m=4, ℓ'=10 keep 62–76 digits; m=3 at i=4 keeps 70. Why m=3 specifically is not established.
- Higher precision recovers cleanly: i=0, ℓ'=10 at prec 120 → 32 digits, 150 → 62, 200 → 111; values agree to the available digits. Cost ≈ 2 s/mode.

## Where
Current branch `main`, working tree, no commit.

## Steps
1. `Mathematica/HybridModes.nb` (definitions cell, via headless FE per CLAUDE.md conventions) → comment out `precLadder = {40, 60, 90};` with a `(* BUG: m=3 l'=10 near ISCO chi=0.998 keeps <8 digits at prec 90 *)` note, add `precLadder = {40, 60, 90, 120};` below → lets the 4 failing modes pass; all other modes stop at the same rung as before, so other data are unchanged.
2. Regenerate `Mathematica/data/m3/*.m` (6 files, overwritten): run the notebook's input cells headless with the last cell restricted to `m = 3` (scratch harness in scratchpad, under `systemd-run --scope -p MemoryMax=3G`). → only m=3 is affected; m=1,2,4–8 files untouched.
3. `Mathematica/benchmarks.md` → append the precision measurements above (MST loss for m=3, ℓ'=10 at (0..3,0); prec 120 needed).
4. `CLAUDE.md` Gotchas → one line: HybridModes m=3, ℓ'=10 at nodes (0..3,0) needs prec 120 (MST keeps <8 digits at 90).

## Decisions
- Add rung 120 (not 150/200): worst node gets 32 digits, 20 above precGoal=12; cheapest rung that passes. Ladder order means modes passing earlier are unaffected.
- Keep `nExtra=2`, `precGoal=12`: failure is numerical, not a truncation choice.
- Rerun m=3 only rather than the whole grid; other m had 0 bad nodes.

## Check
- Re-run the Indeterminate scan over `data/m3/*.m` (scratchpad `ind.wls`): expect no non-numeric entries.
- Diff regenerated m3 files vs old ones at the 482 good nodes: expect identical values.
- Spot-check (0,0) c̄_{ℓ3} are finite and smooth versus neighbours (1,0)…(4,0).

## Docs
benchmarks.md append; CLAUDE.md one Gotchas line.
