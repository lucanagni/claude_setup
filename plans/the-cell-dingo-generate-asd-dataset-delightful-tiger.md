# Fix dingo_generate_asd_dataset SSL error

## Context
The tutorial cell (DINGO_Tutorial.ipynb cell 18) fails with `SSLCertVerificationError: Hostname mismatch, certificate is not valid for 'www.gw-openscience.org'`. Cause: dingo (`/home/luca/repos/dingo/dingo/gw/noise/utils.py:28-51`, `URL_DIRECTORY`) hard-codes the old GWOSC host `www.gw-openscience.org`, which no longer serves a valid cert. `get_time_segments` (utils.py:111) calls `requests.get` on it. Verified with curl: old host fails TLS; `https://gwosc.org/timeline/segments/O1/H1_BURST_CAT2/1126051217/1137254417/` returns HTTP 200.

Note: cell 21 (GW150914 ASD) passes `--time_segments_file`, which skips the request entirely, so it already works. Only the full-O1 cell 18 needs the network.

## Options (recommend A)
A. **Edit dingo source** (editable install at /home/luca/repos/dingo, a separate repo): in `dingo/gw/noise/utils.py` replace `www.gw-openscience.org` with `gwosc.org` in all `URL_DIRECTORY` entries (sed, ~10 lines). Why: root-cause fix; same URL path verified live.
B. **Skip cell 18**: the tutorial only uses `asd_GW150914.hdf5` (cells 21+, 34), so run cell 20-21 instead. No code change.

## Where
Working tree of /home/luca/repos/dingo (outside this repo; edit will prompt), current branch, no commit.

## Steps
- `dingo/gw/noise/utils.py` → `www.gw-openscience.org` → `gwosc.org` in URLs → old host cert broken.
- (Optional) rerun cell 18 after restarting the kernel.

## Decisions
- Host `gwosc.org` (not `www.`): both resolve, `www.` redirects to it.
- No `verify=False`: would silence a real cert problem.
- Do not run the cell locally from here (it downloads many hours of O1 strain data); user runs it.

## Check
`curl -sS -o /dev/null -w '%{http_code}' https://gwosc.org/timeline/segments/O1/H1_BURST_CAT2/1126051217/1137254417/` → 200 (done). Then re-run cell 18; expect no SSL traceback (next possible failure: strain download, also via gwosc/gwpy).

## Docs
None.
