# W-7 Held-composition 2D — measured evidence

Per-member digest from the WS1 walk RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`, with
`walk-evidence/<id>.json`). Walk caveats as in the W-1 evidence
file. Both members H264, AAC 48 kHz, camera 0.0% nonzero.

| Post | Raster / rate | Frames / span | Local candidate | Seam |
| --- | --- | --- | --- | --- |
| 7386771 | 1280 × 720, 60 fps | 6954 / 115.947 s | 68 f, 1.134 s, r = 0.575 | one-shot, MAE 14.264; closest #735 MAE 7.558 |
| 6610673 | 508 × 700, ~59.76 fps | 552 / 9.237 s | none (search floor) | one-shot, MAE 156.544; closest #87 MAE 9.52 |

Exact repeats / hold runs: 0 / 0; 1 / 3 (longest 4 f).

Accent beats (incoming luma): 7386771 — #3240 (54.022 s,
3.363), #3600 (60.024 s, 3.746), #3701 (61.708 s, 3.354), #3769
(62.842 s, 3.428), #4177 (69.645 s, 3.338). 6610673 — #478
(7.999 s, 8.631), #492 (8.233 s, 9.086), #506 (8.468 s, 7.594).

Audio: 7386771 — RMS **−58.2 dBFS**, peak −23.8, L/R 0.979;
213 onsets detected at that level; **no f0 track cleared
threshold; track unattributable per the walk GAPS record** —
no cue evidence taken from it. 6610673 — RMS −38.8 dBFS, peak
−11.5, L/R 1.0; 30 onsets; f0 median 341 Hz (p10 226, p90 371);
voiced spans 7.62 + 0.15 and 7.85 + 0.26. First cue row:
0.661 s, frame 40, 0.021 s, mid-high transient, 10690 Hz,
0.146.

Palettes (top bins) and dark runs (25/50/75): 7386771 —
`#788898` 19.12%, `#383848` 5.93%, `#888898` 5.16%; runs 3/4/7
px; hand-drawn, soft cel shading, one shadow step, painterly
deep-green foliage, dappled light painted as static shapes.
6610673 — `#080808` 16.57%, `#886868` 2.1%, `#D8A8A8` 1.71%;
runs 1/3/5 px; single painted illustration, blurred shadow
edges, pastel palette with one saturated accent (teal hair
bins).

Sheet construction notes: 7386771 — "the pose is sustained and
the motion budget goes to small-amplitude secondary cycles
(breathing, hair, cloth) rather than pose changes; beat
structure is a slow build on a single keypose family."
6610673 — "the drawing is held and motion is confined to small
layered cycles (breathing, blink, hair sway) plus a slow
push-in; the cadence is in the tween, not in drawn frames."
(The sheet's prose mentions a high-rate container; the header
figures — 552 frames over 9.237 s at ~59.76 fps — govern.)
