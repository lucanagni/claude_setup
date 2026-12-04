# Rename biblio PDFs

## Context
8 PDFs in `biblio/` have spaces, `:`, `.` and ` - ` in names. Make them shell-safe.

## Plan
**Where**: current branch `main`, working tree, no commit, nothing staged. Rename with `mv -n`.

**Rule**: replace each run of whitespace by `_`; delete `:` and every `.` except the `.pdf` extension; collapse ` - ` to `_` (no `_-_`); drop trailing `_` before `.pdf`. Hyphens inside words kept. `*.tar.gz` untouched.

**Steps** (`biblio/` →):
1. `Barausse - 2007 - Relativistic ...fluid.pdf` → `Barausse_2007_Relativistic_dynamical_friction_in_a_collisional_fluid.pdf`
2. `Blanchet - Post-Newtonian ...waves.pdf` → `Blanchet_Post-Newtonian_theory_for_gravitational_waves.pdf`
3. `Cho et al. - ...objects:.pdf` → `Cho_et_al_Gravitational_radiation_from_inspiralling_compact_objects.pdf`
4. `Cook et al. - ...: High-accuracy study.pdf` → `Cook_et_al_Gravitational_perturbations_of_the_Kerr_geometry_High-accuracy_study.pdf`
5. `Cunningham et al. - ...memory: new results...pdf` → `Cunningham_et_al_Gravitational_memory_new_results_from_post-Newtonian.pdf`
6. `Honet et al. - 2025 - ...pdf` → `Honet_et_al_2025_Hybrid_waveform_model_for_asymmetric_spinning_binaries_Self-force_meets_post-Newtonian_theory.pdf`
7. `Marsat - Cubic order ... wave .pdf` → `Marsat_Cubic_order_spin_effects_in_the_dynamics_and_gravitational_wave.pdf`
8. `Saketh et al. - ...pdf` → `Saketh_et_al_Modeling_horizon_absorption_in_spinning_binary_black_holes.pdf`

Implemented as a loop; dry-run `echo` first, then `mv -n`.

**Docs**: `CLAUDE.md` line 3 `biblio/Honet et al. - 2025 - ...pdf` → `biblio/Honet_et_al_2025_...pdf`. Grep `notes/spheroidal_to_spherical.tex` and `.claude/handoffs/*.md` for old names; report hits, fix only with OK.

**Check**: `ls biblio | grep -E '[ :]|\.[^.]*\.pdf'` empty; 8 pdfs present.
