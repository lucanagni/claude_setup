# Reinstall kerrorbits3d as editable in KerrInclinedOrbits

## Context
`kerrorbits3d` 0.1.0 is installed as a regular copy in
`~/miniconda3/envs/KerrInclinedOrbits/lib/python3.12/site-packages/kerrorbits3d/`, so edits under
`Python/kerrorbits3d/` are not seen. Switch to an editable install.

## Where
Conda env `KerrInclinedOrbits` only; no repo files, no git changes.

## Steps
1. `conda run -n KerrInclinedOrbits pip uninstall -y kerrorbits3d` → remove the copied package (explicit, so no stale copy is left behind).
2. `conda run -n KerrInclinedOrbits pip install -e "./Python[test]"` (from repo root) → editable install, as in CLAUDE.md.

## Decisions
- Keep `[test]` extras, matching the documented install command.
- Uninstall first: `pip install -e` would also replace it, but this makes it explicit.

## Check
`conda run -n KerrInclinedOrbits python -c "import kerrorbits3d; print(kerrorbits3d.__file__)"`
→ should print `.../teobiresumsprecessing/Python/kerrorbits3d/__init__.py`.

## Docs
None.
