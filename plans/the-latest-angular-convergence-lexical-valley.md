# Record the KO-dissipation pilot results

## Context
The pilot with `fd_kodiss_use = yes` (a=0.9, iota=80, 3201x{161,961}, m=2,4, tmax=300) finished. All 4 runs exited 0.
Neither 961 run blew up, and KO changes h_lm by ≤ 8e-7 before the old onset. 161 is far from converged
(m=4: 0.5–15× difference after t=100; m=2: 100–300× bursts). Run time extrapolates to ≈30 h for 1000 M, which fits in 72 h.

## Where
master, working tree, no commit.

## Steps
1. `/sync-angconv` → `.claude/progress/teuk-angular-convergence.md`: add the KO pilot to the timeline and Results: pilot,
   close the stability and 72 h questions, set Next to `prepare` + `submit` (run on the cluster by the user).

## Decisions
- No code change. The 161 rung stays in the ladder unless the user asks to drop it.

## Check
Read the updated log section.

## Docs
Only the progress log.
