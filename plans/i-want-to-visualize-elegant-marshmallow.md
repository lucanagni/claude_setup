# Animation: Euler frames {α,β,0} vs minimal rotation {α,β,γ}

## Context
Visual comparison of two co-precessing frames that share the same z-axis direction
ẑ' = ẑ'' = R_z(α) R_y(β) ẑ but differ in the third Euler angle:
- `'`  frame: γ = 0
- `''` frame: minimal rotation, γ̇ = −α̇ cos β (Boyle 1110.2965; Schmidt 1012.2879 Eq. 1; ABFO 0810.5336 Eq. 3.10)

Convention matches the code base (`Python/kerrorbits3d/ringdown.py:568`):
R = R_z(α) R_y(β) R_z(γ), γ = −∫ α̇ cos β dt.

## Where
Current branch (master), working tree, no commit. One new file.

## Steps
- `Python/examples/euler_minimal_rotation.py` (new) → standalone numpy + matplotlib script:
  1. Build α(t), β(t) on a time grid; γ''(t) by `scipy.integrate.cumulative_trapezoid` of −α̇ cos β (numeric, so nutating β also works).
  2. Rotation matrices per frame; axes = columns of R.
  3. Figure: left 3D panel — fixed (x,y,z) thin grey, `'` frame dashed, `''` frame solid, shared z' tip trace on the unit sphere, plus tip traces of x' and x'' (the visual difference: x'' never spins about z'', x' does). Right column: α, β, γ vs t with a moving time marker, and ω·ẑ for both frames (= α̇ cos β for `'`, ≡ 0 for `''`: the defining property of minimal rotation).
  4. `FuncAnimation`; CLI: `--beta`, `--nutation`, `--periods`, `--save out.mp4|out.gif` (otherwise `plt.show()`).

## Decisions
- α(t) = 2π t/T, uniform precession, T = 1 (units arbitrary); default 2 periods so the accumulated γ drift (−2π cos β per period) is visible.
- β default 40° (large enough that cos β ≠ 1 and the frames clearly separate; far from 90° where γ̇ → 0).
- Optional nutation β(t) = β₀ + δβ sin(2π·3t/T), default δβ = 0 (off).
- 400 frames, 30 fps; mp4 via ffmpeg (`/usr/bin/ffmpeg` present), gif via Pillow.
- Both frames start aligned at t = 0 (γ(0) = 0).
- No dependency on `kerrorbits3d` (self-contained example).

## Check
```bash
cd Python && conda run -n KerrInclinedOrbits python examples/euler_minimal_rotation.py --save /tmp/claude-1000/-home-luca-repos-teobiresumsprecessing/b9ef25d9-7ac1-47cf-acf3-0ad86641f543/scratchpad/rot.mp4
```
plus an assertion in the script that ω''·ẑ'' ≈ 0 (computed from finite-difference RᵀṘ) to verify the minimal-rotation frame numerically. I'll also grab one frame as PNG to inspect it.

## Docs
None required (examples/ isn't in the CLAUDE.md map); can add one README line if you want.
