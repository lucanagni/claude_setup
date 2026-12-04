# Plan: create /home/luca/repos/teukode/CLAUDE.md

**Where**: branch `master`, working tree, no commit. One new file: `CLAUDE.md` at repo root (none exists).

**Steps**
1. `CLAUDE.md` (new) → write the project map below, prefixed with the required "# CLAUDE.md / This file provides guidance…" header → future sessions get layout, commands and invariants without re-exploring.

**Decisions**
- Cover `parallel/` (MPI+OpenMP, main code) in detail, `serial/` and `msc/` briefly: parallel is what recent commits touch.
- No lint/unit-test commands are invented: the repo has none. Only `serial/tests/run.sh` (runs every `*.par` in a test dir) is documented.
- README only points to a Bitbucket wiki, so I include just that link.
- No Cursor/Copilot/Codex/Gemini config found in repo; nothing to import.
- Write per `~/.claude/skills/sync-claude-md/MAP-RULES.md` (I have not read it yet; I will read it before writing and trim to its rules).

**Check**: re-read the file; verify every command and path in it exists (`ls`, `grep -n`); `git status` shows only `CLAUDE.md` added.
**Docs**: this is the map itself; no other docs change.

## Draft content

```
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Teukode: time-domain solver for the 2+1 Teukolsky equation with a particle source (C). Docs: https://bitbucket.org/BBHLab/teukode/wiki/Home

## Layout
- `parallel/` – main code: MPI + OpenMP, domain-decomposed grid, checkpointing. `serial/` – older single-core version (also has `scalarwav`, `wave2sph`, PIRK rhs, `doc/manual.tex`). Treat them as separate codebases; changes do not propagate.
- `msc/` – standalone side tools (horizon flux in time domain, MPI/OMP advection tests, trajectory format converters, MATLAB grid script), each with its own readme/makefile.
- `trajectories/` – particle trajectory databases (format: `trajectories/info.txt`).
- `parallel/par/`, `serial/par/` – parfiles. Filenames encode the setup (spin, grid, CFL, tetrad, orbit).
- `parallel/doc/` – dev notes (`notes.txt` types/grid struct, `checkpointing.txt`, `openmpi.txt`).

## Build (run in `parallel/` or `serial/`)
- `make` builds every lib then links `exe/teukode.x`; `make clean`; `make new` = clean + build.
- parallel needs `mpicc`, OpenMP and GSL (`-lgsl -lgslcblas`); compiler/flags are at the top of `Makefile` (`OFLAGS`, `DFLAGS=-DTIMERSON`). serial uses plain `gcc`.
- Run: `mpirun -np N ./exe/teukode.x file.par` (N = `mpi_xsize*mpi_ysize` in the parfile). serial: `./exe/teukode.x file.par`.
- Tests: `serial/tests/run.sh <dir>` runs each `*.par` in that dir, writing `.out`/`.err`. No lint, no unit tests.

## Architecture
- Each `src/<name>/` is a static lib `lib<name>.a`, listed in order in `libpaths` in the top `Makefile` (order matters, `main` last). A new lib needs: dir + `Makefile` (`NAME`, `OBJS`, `include $(TOP)/Makefile.subdirs`), entry in `libpaths`, and a `StartupX()` call in `src/main/main.c`.
- `src/main/main.c` flow: MPI init → par DB + var DB → read `modules = ...` from parfile → `Startup*()` of core libs and modules (each registers its parameters, variables and hook functions) → parse the whole parfile → grid alloc, MPI domain decomposition → `FunRun(INITIALIZE)`, `INITIALDATA`, then the evolution loop calling registered hook functions. Parameters/variables/hooks are looked up by string name through the DBs in `src/main/{pars,vars,funs}.c`; types in `teukodetypes.h`.
- Physics: `kerrbckgrd` (Kerr background, coordinates, tetrads), `teuk` (rhs, initial data, source, flux, modes, spin-weighted harmonics), `particle` (trajectories: from file, CEO/EOB/GEO, spinning MPD variants; delta-function discretization, T4/T0 source terms). `evolve` = time integrators; `numanal` = finite differences; `checkpts` = restart (`checkpoint_*` parfile pars).
- Only the modules named in the parfile `modules =` line are active.
- Parfile parameter prefix = owning lib (`kerr_`, `grid_`, `mpi_`, `fd_`, `evolve_`, `checkpoint_`...). `mpi_comm_*` pars choose which vars are exchanged at which stage.
- Trajectory spin sign: OKS/PIR spin in George's data must be negated to match the TUL convention (`trajectories/info.txt`).

## Gotchas
- `teuk/Makefile` lists `OBJS` explicitly: a new `.c` file is not built until added there.
- Object files depend on `src/main/teukode.h` and the lib's `<name>.h`; a change to other headers does not trigger a rebuild, so use `make new`.
- `Makefile.subdirs` uses the macOS `ar rucs` rule; stale objects stay in the `.a` when a source is removed.
```

(Gotchas are from reading `Makefile.subdirs` and `teuk/Makefile`, not tested by a build; `mpicc` is not installed here, so I could not build to confirm.)
