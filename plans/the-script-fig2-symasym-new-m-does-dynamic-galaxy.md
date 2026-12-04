# From-scratch Newtonian asymmetry script (independent check of Fig2_SymAsym_new.m)

## Context
`Fig2_SymAsym_new.m` computes the co-precessing asymmetric part h^-_lm of the Newtonian (2,m) modes on
the relativistic dynamics and overlays the linear-in-spin analytic result. You want an independent
re-implementation built only from `Latex/NewPaper/wfs.tex`, then a comparison; on disagreement I report
and change nothing. I have read only lines 1–40 of the original (with your OK): it loads
`~/waveforms/K/plunge/<dir>/wf.mat` and takes `dyn = s.dyn`, `T = dyn.t`.

**Blocker found:** in my session every `wf.mat` under `~/waveforms/{K,S}` loads with `s.dyn = []`
(no load warning; the 26 MB are all `s.ell(2:4).emm/emminus` = {t, hlm, Dhlm}). Not a permission
error: the whole file is read. To tell sandbox from file, please run once:
`! matlab -batch "S=load('/home/luca/waveforms/K/plunge/th0_30/a05/wf.mat'); disp(S.s.dyn)"`.
I write the script against `s.dyn` anyway (as you asked); running it waits on this.

## Where
New files in the scratchpad `/tmp/claude-1000/-home-luca-repos-teobiresumsprecessing/53b97892-c3a6-4310-bffe-172fbe2f2a82/scratchpad/symasym/`. Repo untouched, no git ops.

## Steps (all from wfs.tex)
1. `SymAsym_scratch.m` → `SymAsym_scratch(a, iota, m, [wfpath])`, l = 2 → main driver:
   - Load `s.dyn`; take `t` and either `x,y,z` or BL `r,th,phi` (detected with `isfield`; error lists
     the fields otherwise). BL→Cartesian: x = r sinθ cosφ, y = r sinθ sinφ, z = r cosθ (App. LvsLN;
     Sec. II's "x = r cosθ cosφ" is a typo). Path: `K/plunge/th0_<90-iota>/a<10a>/wf.mat`.
   - Spline onto a uniform t grid (data dt), get v, a, jerk by 6th-order central differences, trim edges.
   - Inertial STF tensors: Ï_ij = STF[2 v_i v_j + 2 x_(i a_j)], J̈_ij = STF[L̈_(i x_j) + 2 L̇_(i v_j) + L_(i a_j)],
     L = x×v (Eqs. testmass_quad/curr, UlmVlm).
   - Project on the co-rotating triad (n̂, λ̂, l̂) of Eq. triad → U^cr_2m = 2√3 α^{2m}_ij U_ij,
     V^cr_2m = −(8/√3) α^{2m}_ij V_ij (STF decomposition, Sec. IV), with α^{2m}_ij x_i x_j = (8π/15) r² Ȳ_2m;
     h = (U − iV)/√2 per unit ν (Eq. hlm).
   - Co-precessing modes: h^cp = e^{−imφ} h^cr, φ = atan2(n̂·ŷ_cp, n̂·x̂_cp), axes from Euler (α, β, γ=0) of L_N.
   - h^±_2m = ½(h_2m ± h*_{2,−m}) (Eq. hSA_split, l = 2).
   - Analytic: v = Ω^{1/3}, Ω = |x×v|/r², â_r = a ẑ·n̂, â_λ = a ẑ·λ̂;
     h^N_22 = −8√(π/5) v², h^N_21 = +(8i/3)√(π/5) v³ (from Eq. V21co);
     ĥ^-_22 = (4/3)(â_λ − 3i â_r)v⁴, ĥ^-_21 = 6i â_r v² (Eq. R_a1); h^cp_20 = −8√(π/5) v² (−8i/√6) â_r v⁴;
     h^-,an = e^{−imφ} h^N ĥ^-.
   - Fig. 1: Re h^cp_2m and Re h^cp*_{2,−m} (grey solid/dashed), Re h^- (red), analytic (black dashed);
     second panel |h^-| numerical vs analytic. Fig. 2: Re/Im of ĥ^- = h^-/(h^N e^{−imφ}) numerical vs analytic. PNGs saved.
2. `SymAsym_checks.m` → internal cross-checks, all printed as max relative differences:
   - (a) Synthetic rigidly inclined Kepler circle (no data needed): h^- ≡ 0 and h^cp_22 = −8√(π/5)v² e^{−2iφ}.
   - (b) Inertial modes, STF route vs the explicit Eqs. h22N–h20N transcribed.
   - (c) Co-precessing modes, triad projection vs Wigner twist Eq. h_QCtwist (inverted, small-d of App. Wigner).
3. Then, and only then: read `Fig2_SymAsym_new.m` and what it calls, run both for a = 0.5, ι = 60°, m = 1, 2
   (and m = 0 if it supports it), compare h^cp_2m, h^-_2m and the analytic overlay. Agree → report.
   Disagree → report where (which check / which quantity) and stop, no edits.

## Decisions
- Matlab: your choice. l = 2 only, m ∈ {0, 1, 2}: wfs.tex gives analytic results only for l = 2.
- Inertial-frame time derivatives taken first, then projected on the instantaneous triad (frame derivatives must not enter).
- Primary co-precessing route = triad projection (convention-free); Wigner twist only as check (c), since App. Wigner flags
  α_here = π − α. γ = 0 as in Sec. coprec_frames. |h^-| and ĥ^- do not depend on γ; Re h^- of odd m flips sign under γ → γ+π
  (the App. LvsLN x̂_cp = (ẑ − cosβ l̂)/sinβ equals −x̂_cp(γ=0)). I'll flag this if it is the only difference.
- 6th-order finite differences; error estimate = difference from 4th order, printed.
- Sign of h^N_21: Eq. V21co (+8i/3) is consistent with Eqs. h21N and R_Newt_21. The sentence after Eq. h20N gives
  h21^(N,1) = −(8i/3)√(π/5)(rΩ)³e^{−iφ}, a sign typo (I checked by hand on an equatorial circle). Reported, not used.
- Analytic overlay holds on spherical, weak-ish orbits: expect agreement in the inspiral, deviation near the plunge.

## Check
`cd <scratchpad>/symasym && matlab -batch "SymAsym_checks; SymAsym_scratch(0.5,60,2); SymAsym_scratch(0.5,60,1)"`
→ checks (a)–(c) at ~1e-6 or below. In the inspiral, ĥ^- numerical tracks ĥ^- analytic.

## Docs
None (scratchpad only).
