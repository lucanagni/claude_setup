# Review of sway-headless-presenting.md and its scripts

## Context
`~/.local/sway-headless-presenting.md` describes `~/.local/bin/present` and `~/.local/bin/xdpw-chooser`, plus the xdpw config. Both scripts match the md. Nothing has been run yet. Checked on this machine: sway 1.9, `wl-mirror`, `jq`, `slurp` and xdpw 0.7.1 are installed, the xdpw config and portals conf exist, and `SWAYSOCK` is present in the xdpw environment.

## Assessment
Chooser and portal config: sound. The `simple` chooser prints only the output name, uses an absolute path, and falls back to slurp.

**Bug 1 (likely): `present start` has a race that can put the mirror window on the virtual output.**
- `wl-mirror &` is launched, then `swaymsg workspace "$WS"` runs immediately.
- The window maps after the focus switch, so it lands on the headless workspace. It would mirror itself and show up in the shared stream, which is the opposite of the goal.
- The md's note "launching wl-mirror before switching workspace keeps it on the real screen" doesn't hold, because the launch is asynchronous.

Fix: `wl-mirror --fullscreen-output eDP-1 "$out"`, or add `for_window [app_id="at.yrlf.wl_mirror"] move to output eDP-1`. The `--fullscreen-output` flag exists in the installed wl-mirror. Also run `swaymsg focus output eDP-1` before launching.

**Issue 2: the setup has two physical monitors, `eDP-1` and `DP-3`.** The md assumes one.
- The virtual output is only needed when presenting from the laptop alone.
- Pick the mirror target explicitly instead of hardcoding `eDP-1`. Use the focused output, or take it as an argument.
- The chooser always prefers HEADLESS when one exists. That is fine as long as `present stop` is always run.

**Minor**
- `pkill -x wl-mirror` kills every wl-mirror instance. That is fine for now.
- `unplug` moves leftover windows to a real output, so slides left open will jump to the real screen. Close or move them first.
- After a sway restart, a long-running xdpw keeps a stale `SWAYSOCK` and the chooser silently falls back to slurp. `systemctl --user restart xdg-desktop-portal-wlr` fixes it.
- Zoom (native) needs `enableWaylandShare=true` in `~/.config/zoomus.conf`. Browsers (Meet) need no change.
- `workspace "$WS" output "$out"` followed by `workspace "$WS"` is fine. `HEADLESS-N` increments, and the scripts never hardcode the name.

## Proposed changes (after approval)
- Where: current files, no git. `~/.local/bin/present` only, plus the md note.
- `present`: before launching the mirror, run `swaymsg focus output "$real"`. `real` is the first non-HEADLESS output, or `eDP-1` by default. Launch `wl-mirror --fullscreen-output "$real" "$out"`, then `sleep 0.3`, then focus workspace `$WS`. Reason: the mirror must map on the real output before focus moves to the virtual one.
- Update the md: fix the "launch order" note and add the two-monitor note.
- Decisions: the mirror target is the first real output reported by sway. The 0.3s sleep is a bound for the window to map.
- Check, in this order:
  1. `present start`, then `swaymsg -t get_tree | jq '..|select(.app_id?=="at.yrlf.wl_mirror")|.output?'` must report the real output.
  2. Start a share in Meet and confirm the headless output is picked with no dialog.
  3. `present stop`, then confirm `swaymsg -t get_outputs` has no HEADLESS output.
  4. If the share picker still appears, run xdpw in debug mode (see the md notes).
