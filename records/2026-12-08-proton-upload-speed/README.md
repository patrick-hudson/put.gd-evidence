# Proton Drive upload speed: kept helper, realistic sizes, slow transfer mode

Measurement reports behind put.gd-desktop pull request #2457 (Proton Drive
capture-to-link speed: earlier warm-up, a kept helper, overlapped reads) and
issue #2456 (slow transfer mode in Proton storage uploads).

Every measurement ran on 2026-12-08 (UTC) on the lab builder d69 (Debian 13,
native Plasma Wayland, four CPUs) against the dedicated put.gd Proton test
account, uploading synthetic payloads to an isolated lab folder. Every link
created was revoked; the reports give the counts and the one share whose outcome
stayed unknown (final-benchmark.md, earlier attempts).

## Files

| File | What it is |
| --- | --- |
| [DESIGN.md](DESIGN.md) | The diagnosis of the capture-to-link path and the design (P1, P2, H1, H2, H3b, N1) the measurements served, with the owner decisions of 2026-12-08. |
| [baseline.md](baseline.md) | Nightly's baseline (04:19–04:34 UTC): helper request trace, resident timeline per RPC, History commit cost, idle helper memory. |
| [helper-benchmark.md](helper-benchmark.md) | Helper-level before/after of the helper changes: BASE, V1 and V2 alternating, 72 publishes. |
| [final-benchmark.md](final-benchmark.md) | Resident-level three-variant run (BASE, CPP, ALL) at small sizes, 120 timed uploads, and the 39 kept-helper behaviour runs. |
| [realistic-sizes.md](realistic-sizes.md) | Resident-level three-variant run at 3 MB, 5 MB and a 4.7 MB desktop capture, 96 timed uploads. |
| [kept-helper-upload.md](kept-helper-upload.md) | Helper-level comparison of a new helper against the kept helper for the second upload, 160 publishes, with TCP socket samples. |
| [slow-mode-traces.md](slow-mode-traces.md) | Trace analysis of the slow storage-transfer mode for issue #2456, from the traces above; no new uploads. |
| [slow-mode-assets/](slow-mode-assets/) | The analysis's charts (PNG and SVG), derived per-request JSON extracts, the scripts that made them, and `sha256.json` covering the report and assets. |
| [proton-speed.png](proton-speed.png) | Summary card of the small-file resident run (final-benchmark.md, section A). |
| [proton-speed-realistic.png](proton-speed-realistic.png) | Summary card of the realistic-size resident run (realistic-sizes.md). |

## Builds measured

The reports name these builds; full SHAs are in each report's identity table.

| Name in reports | Source | Bundled helper SHA-256 |
| --- | --- | --- |
| Nightly baseline, BASE (small run) | `597cde259` (nightly 26.1208.8157) | `148d4c62…` |
| CPP (small run) | `9fc9d03d6` | `148d4c62…` |
| BASE (realistic run, kept-helper run) | `9a327ea79` | `148d4c62…` |
| CPP (realistic run) | `6b4affa25` | `148d4c62…` |
| ALL (both resident runs) | CPP tree with helper sources from `054d7fcf3` | `f785a6e6…` |

Helper hashes in full: `148d4c6234bb26cd7b3173a03120aa45ae160781d8439d011a930e170187183b`
and `f785a6e6787bc99f004464381da4d7c70a4b48f4d33dd43551a5e79a3130a757`.
helper-benchmark.md also names its intermediate helper sources V1 (`b2c523fa3`)
and V2 (`0dc745874`), run from source rather than compiled.

## Results in brief

- Small files through the real resident: with the changes, a second upload 10 s
  after the first is about 1.4 s faster (median), a text-checked desktop capture
  about 1.2 s faster, a cold first upload about 0.3 s faster.
- At 3–5 MB the storage transfer dominates and its spread (single runs 4.5–33.5 s)
  is larger than any gain; no consistent end-to-end improvement is measured there.
- The kept helper's second upload is not consistently slower than a new helper's;
  the run's intervals are too wide to settle a small penalty either way.
- The slow mode is in the storage POST itself and is not explained by storage
  host, connection reuse or block count in these traces; early retransmissions
  align with it. Its cause is not located.

## Raw traces are not part of this record

Raw HTTP, TCP, socket and strace files stay on d69 under the scratch paths the
reports name: `~/work/tmp/pbs.AEDdDe` (baseline), `~/work/hb.LpbDmJ` (helper
benchmark), `~/work/h2live`, `~/work/tmp/pf.KPsmHV` (small resident run),
`~/work/tmp/pr.EZhJjz` (realistic run) and `~/work/tmp/kh.dQdWLp` (kept-helper
run). Workstation copies (`kept-evidence/`, `~/work/tmp/pff.Ki1iyG`) are not
published either.

The reports keep their original text. Their local absolute links and paths, such
as `/home/patrick/work/put.gd-proton-speed/kept-evidence/analysis.json` in
kept-helper-upload.md, point to those private copies and do not resolve here.

## Secret check before publishing

Each file was read, or for JSON parsed field by field, and the images viewed,
for credentials, tokens, session contents, keychain values, account names, email
addresses, share links, capability URLs, Proton account file names, node or share
identifiers and private keys. None was found; nothing was redacted or withheld.
What the files do hold: lab host names, paths under the lab user's home, process
IDs, commit SHAs, helper hashes, synthetic trace tags, d69's LAN address, and the
public addresses of Proton's API (185.70.42.43) and storage hosts (185.205.70.10,
176.119.200.8). gitleaks 8.30.1, the version the source repository pins, ran over
the record at publish time.
