# Per-spin launch for teuk_angular_convergence.py

## Context
`prepare` + `submit` produce all 3 spins x 5 iotas x 6 ny x 2 m = 180 jobs in one `ROOT/manifest.csv`, above the
cluster job limit. Add a `--spin` option so each spin is prepared and submitted on its own (60 jobs), into its own folder.

**Where**: master, working tree, no commit.

## Steps
- `scripts/teuk_angular_convergence.py` `main()` → add `--spin A` (float); required for `prepare` and `submit`
  (exit with a message if missing); ignored by `probe`/`pilot` → explicit per-spin launch, no accidental 180-job submit.
- `main()` → spin folder `sroot = ROOT/a{A:.4f}` (e.g. `angconv/a0.9000`); `prepare(sroot, [A], IOTAS, NY_LADDER, MS,
  dt_stable_table(root))` and `submit(sroot, ...)`. `prepare`/`submit` themselves are unchanged (they already take a root).
- `main()` → exit if `A not in SPINS`, listing SPINS (the probe only covered those; `prepare` would also catch it via
  the missing-dt check, but with a less direct message).
- docstring → usage lines become `prepare --spin A` / `submit --spin A [--dry-run]`; layout section: `probe/`,
  `dt_stable.csv`, `pilot/` stay at ROOT; `trajectories/ par/ jobs/ logs/ runs/ manifest.csv` move under `ROOT/a<A>/`.
- `README.md:80` → command line shows `prepare|submit --spin A`.

## Decisions
- Folder name `a{A:.4f}`: same format as the `a0.9000` in the run IDs, so folders and run names grep alike.
- `dt_stable.csv` stays shared at ROOT (one probe already covers all spins; table is keyed by a).
- Probe and pilot behaviour unchanged.
- Per-spin batch is 60 jobs; if that is still over the limit, a further split (e.g. by iota) would be needed — not done here.

## Check
`cd scripts && conda run -n KerrInclinedOrbits python teuk_angular_convergence.py prepare --spin 0.9 --root <scratch>`
with a copy of `angconv/dt_stable.csv` in `<scratch>` → expect 60 jobs in `<scratch>/a0.9000/`; then
`submit --spin 0.9 --dry-run --root <scratch>` lists 60 sbatch lines; `prepare` without `--spin` exits with the message.

**Docs**: README.md:80 (above). CLAUDE.md map unaffected.
