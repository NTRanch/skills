# W-1 Smooth 3D interpolation — measured evidence

Per-member digest from the WS1 walk RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`, with
`walk-evidence/<id>.json`). Walk caveats: timestamps synthesized
on a uniform grid (all second figures derive from it); f0 is a
yin heuristic, voice/music not separated; camera is phase
correlation over 180 adjacent pairs, foreground-contaminated.
All members H264, AAC 48 kHz, 0 exact adjacent repeats.

| Post | Raster / rate | Frames / span | Local candidate | Hold runs | Seam / closest |
| --- | --- | --- | --- | --- | --- |
| 5193229 | 1280 × 720, 30 fps | 3622 / 120.766 s | 9 f, 0.300 s, r = 0.907 | 2 (longest 4 f) | one-shot, MAE 50.901; closest #1504 MAE 30.887 |
| 4637817 | 1280 × 720, 30 fps | 3081 / 102.700 s | 9 f, 0.300 s, r = 0.951 | 54 (longest 72 f / 2.400 s) | one-shot, MAE 41.239; closest #196 MAE 1.08 |
| 9116062 | 1280 × 720, 30 fps | 242 / 8.085 s | none (search floor) | 0 | full-span loop, seam MAE 1.5; closest = endpoint #241 |
| 11705779 | 1920 × 1080, 30 fps | 606 / 20.224 s | none (search floor) | 1 (2 f) | one-shot, MAE 53.501; closest #144 MAE 22.788 |
| 11206203 | 1920 × 1080, 30 fps | 740 / 24.683 s | none (search floor) | 1 (2 f) | one-shot, MAE 55.634; closest #37 MAE 39.835 |

Accent beats (incoming luma): 5193229 — six beats, 54.722–62.935.
4637817 — six beats, 39.821–55.676. 9116062 — one beat, 2.855.
11705779 — six beats, 41.131–60.886. 11206203 — five beats,
20.761–73.688.

Camera (nonzero % / max px): 5193229 41.7% / 18; 4637817 8.9% / 1;
9116062 0.0% / 0; 11705779 13.9% / 18; 11206203 13.3% / 4.

| Post | Audio | Onsets | f0 median (p10–p90) | Voiced spans |
| --- | --- | --- | --- | --- |
| 5193229 | RMS −12.4 dBFS, L/R 0.893 | 59 | 303 Hz (70–478) | one whole-track span 0.13 + 120.30 s — detector artifact |
| 4637817 | RMS −20.4, L/R 0.999 | 113 | 354 Hz (82–472) | 183 total, 0.11–0.68 s (first 24 listed) |
| 9116062 | RMS −33.9, peak −21.1 | 3 | 482 Hz (261–500) | 12 listed, 0.11–0.23 s |
| 11705779 | RMS −31.5, L/R 0.946 | 16 | 424 Hz (198–496) | 18 listed, 0.11–0.79 s |
| 11206203 | RMS −37.1, peak −17.7 | 19 | 201 Hz (70–435) | 5 listed, 0.11–0.17 s |

Palettes (top bins) and dark runs (25/50/75): 5193229 —
`#380868` 3.14%, `#481878` 2.99%; runs 4/6/8 px; warm practical
interior light. 4637817 — `#C89898` 7.87%, `#B89898` 4.62%; runs
1/1/1 px; cool tile/porcelain against warm skin, hard speculars.
9116062 — `#280828` 9.02%, `#380838` 5.82%; runs 4/6/9 px; dark
violet set, wet specular sheen, purple ambient. 11705779 —
`#280828` 4.17%, `#380828` 3.58%; runs 2/5/8 px; candle-lit
violet/teal set, glossy translucent emissive accents. 11206203 —
`#180818` 4.75%, `#280818` 3.34%; runs 2/5/8 px; matched set
grammar with 11705779.

Construction notes from the sheets: 5193229 — phrases separated
by repositioning beats, secondary motion on its own offset cycle.
4637817 — coverage alternates wide/close on one set. 9116062 —
single-pose cycle, no cuts, no camera move. 11705779 /
11206203 — slow positional cycle, secondary motion on an
independent offset, camera drifts close ↔ medium.
