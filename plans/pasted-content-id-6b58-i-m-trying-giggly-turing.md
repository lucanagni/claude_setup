# Fix the co-rotating rotation + linear-in-spin overlay for Fig. 3 (asymmetry h22/h21)

## Context
`Fig2_SymAsym_new.m` overlays the linear-in-spin asymmetry (wfs.tex Eqs. UVco / R_a1) on h^-_lm
computed from Newtonian modes rotated by `DB_mode_rotate_timedep.m` with γ = φ + π/2 (meant to give the
co-rotating frame). For m=1 the overlay is real-only (expected: ĥ^-_21 = 6i â_r v², times an imaginary
prefactor) but far larger than the numerical h^-_21 real part.

## Findings (from reading the code)
1. **φ is identically zero (main bug).** `DB_mode_rotate_timedep.m:107-112` projects X on the
   co-rotating triad itself: `xp = X·n̂ = r`, `yp = X·λ̂ = 0` (λ̂ = ℓ̂×n̂ ⊥ X by construction), so
   `atan2(yp,xp) = 0` and γ = π/2 constant. You are in a co-precessing frame with γ=π/2, not the
   co-rotating one. There h^-_21 = −i e^{−iφ} h^-_21,cr, so its real part ≈ −A sin2φ/2: half the
   amplitude of the formula and out of phase, which matches what you see. The ABFO in-plane axes you meant
   are the commented block at lines 68-78: x̂' = ẑ×L̂_N/|ẑ×L̂_N| (line of nodes), ŷ' = L̂_N×x̂'.
   φ must be the angle of **n̂** in that basis.
2. **Sign of γ is probably wrong as well.** The code multiplies mode M by e^{−iMγ}
   (`conj(D)` with D ∝ e^{+iγM}, line 253/288), while h^cr = e^{+imφ} h^cp, so it needs γ = −φ + Δ, not +φ.
   With α = π − φ_L and the non-standard D sign, a hand derivation is unreliable, so the plan fixes the
   sign and offset Δ with a Schwarzschild test (below), not by hand.
3. **m=1 prefactor sign.** The script uses −8i/3 √(π/5) v³ (wfs.tex line 889), but Eq. V21co gives
   h^N_21,circ = −iV/√2 = **+8i/3** √(π/5) v³, so h^-_21 = U^co_21/√2 = −16√(π/5) â_r v⁵ (the script has +16).
   Evaluating Eq. h21N on a circular equatorial orbit also gives +8i/3 (x y⃛ − y x⃛ = −r²Ω³), so line 889 of
   wfs.tex looks like a typo. The test below confirms which sign DB_Multipoles produces.
4. **`check_L` does nothing.** Its whole comparison and `error` sit inside the `%{ ... %}` block
   (lines 326-344), so the L_N check you added never runs.
5. **The γ change affects every caller.** About 18 scripts call `DB_mode_rotate_timedep` (Fig2_SymAsym,
   Paper/DB_asymmetry, twisted_wf, ConsistencyChecks, …) and all of them now get γ = π/2 instead of 0.
6. Minor: v uses r_Ω·Ω with `chi1(3)` (the paper defines v = Ω^{1/3}). The difference is O(a)·O(a) in the
   overlay, but it grows in the plunge. The debug plot `ar.*x.^5/2` is x⁵/2, not x^{5/2}.

Key diagnostic: |h^-| does not depend on γ (γ only multiplies h^-_lm by e^{−imγ}). Comparing
`abs(hasym)` with `abs(hasym_lin)` therefore shows whether the remaining mismatch comes from the
rotation (Re/Im mixing only) or from the formula / v.

## Where
master, working tree, no commit. Scratch test in the session scratchpad.

## Steps
1. `Matlab/BD_precessing/DB_mode_rotate_timedep.m`: add a `'corotating'` flag (default false).
   Default keeps γ = 0, which restores the behaviour for all other callers.
2. Same file: when the flag is set, build x̂', ŷ' from the normalized L (VOmg for iter=3) as in the
   commented block, compute φ = unwrap(atan2(n̂·ŷ', n̂·x̂')), and set γ = s·φ + Δ, with (s, Δ) from step 4.
   Drop the `xp/yp/zp`-on-(n̂,λ̂) projection.
3. Same file, `check_L`: move the `%{` so that only the debug plots are commented and the tolerance
   check runs. Tolerance 1e-4, not 1e-6, because Omg uses the 4th-order numerical derivative DB_D1 while
   VOmg is analytic. Keep the `end-10` trim.
4. Scratch `check_corot.m` (scratchpad): Schwarzschild ι=60° (`/home/luca/waveforms/S/plunge/th0_30`).
   The orbit is planar, so in the true co-rotating frame h22 must be real, negative and non-oscillating,
   h21 purely imaginary with a fixed sign, and h^- ≈ 0. Scan s ∈ {+1,−1} and Δ ∈ {0, π/2, π, 3π/2},
   and print the std of arg(h22) and the mean arg of h22 and h21. Δ is set by h22 (mod π) plus n̂ = x̂^cr,
   and the h21 sign then confirms finding 3.
5. `Matlab/BD_precessing/NewPaper/Fig2_SymAsym_new.m`: pass `'corotating',true`; m=1 overlay →
   `-16*sqrt(pi/5)*ar.*x.^(5/2)` (= U^co_21/√2, sign confirmed in step 4); add a panel or printout of
   max |hasym| vs max |hasym_lin| over [tLR−350, tLR]; remove the debug `figure; plot(T,ar)…` block.

## Decisions
- Flag opt-in, default γ=0: other figures and papers depend on the current co-precessing convention.
- (s, Δ) determined empirically on Schwarzschild, where the co-rotating frame is exact and needs no spin
  expansion.
- check_L tolerance 1e-4: the numerical-derivative error of DB_D1 is above 1e-6 near the plunge.
- v is kept as r_Ω·Ω for now (it matches the rest of the code); I'll report the Ω^{1/3} variant
  side by side in step 4 output rather than switch.

## Check
```bash
cd Matlab/BD_precessing && matlab -batch "addpath(genpath('.')); run('<scratchpad>/check_corot.m')"
matlab -batch "addpath(genpath('.')); Fig2_SymAsym_new(5,60,2,1,'coprecessing','r'); Fig2_SymAsym_new(5,60,2,2,'coprecessing','i')"
```
Pass: Schwarzschild std(arg h22) small and h^- ≈ 0 for exactly one (s, Δ). Kerr a=0.5:
|hasym_lin|/|hasym| → 1 in the early inspiral, and Re/Im of the overlay track h^- for both m.

## Docs
No map/README change. wfs.tex line 889 (h21 sign) is flagged for you, not edited.
