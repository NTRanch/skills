# W-2 Cinematic locked-camera 3D — measured evidence

Per-member digest from the WS1 walk RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`, with
`walk-evidence/<id>.json`). Walk caveats as in the W-1 evidence
file. All members H264 1920 × 1080 at 60 fps, AAC 48 kHz, 0 exact
adjacent repeats, one-shot spans.

| Post | Frames / span | Phrase candidate | Camera | Seam MAE |
| --- | --- | --- | --- | --- |
| 9228588 | 4551 / 75.861 s | 18 f, 0.300 s, r = 0.94 | 0.6% nonzero, max 1 px | 15.013 |
| 9716703 | 3848 / 64.149 s | 9 f, 0.150 s, r = 0.806 | 0.0%, max 0 px | 48.508 |
| 10073831 | 5476 / 91.285 s | 30 f, 0.500 s, r = 0.919 | 0.0%, max 0 px | 37.882 |
| 11554261 | 5039 / 83.989 s | 33 f, 0.550 s, r = 0.57 | 0.0%, max 0 px | 12.985 |
| 12093101 | 5914 / 98.581 s | 18 f, 0.300 s, r = 0.853 | 0.0%, max 0 px | 18.534 |

Accent beats (incoming luma): 9228588 — 5.760, 6.523, 6.760.
9716703 — 4.141, 11.678. 10073831 — 4.042, 4.546, 3.844.
11554261 — 1.645, 1.762, 1.674, 1.644, 1.743. 12093101 — 2.365,
2.604, 2.420, 3.052.

Near-still runs (≤ 0.20/255 adjacent change): 9228588 — 103 runs;
18 f runs at #72–#89, #360–#377, #990–#1007, #1188–#1205,
#1206–#1223, #3474–#3491; terminal 123 f (#4428–#4550, 2.050 s).
9716703 — 33 runs, longest 4 f. 10073831 — 55 runs; 18 f runs
tiling #5112–#5417. 11554261 — 26 runs; 18 f runs tiling
#4896–#5038. 12093101 — 87 runs; 18 f runs tiling #5634–#5777.

| Post | Audio | Onsets | f0 median (p10–p90) |
| --- | --- | --- | --- |
| 9228588 | RMS −30.4 dBFS, L/R 0.977 | 173 | 301 Hz (77–432) |
| 9716703 | RMS −26.6, L/R 0.993 | 124 | 367 Hz (94–466) |
| 10073831 | RMS −25.0, L/R 0.984 | 182 | 268 Hz (71–473) |
| 11554261 | RMS −27.7, L/R 0.984 | 165 | 304 Hz (84–485) |
| 12093101 | RMS −29.9, L/R 0.993 | 265 | 369 Hz (178–463) |

Palettes (top bins) and dark runs (25/50/75): 9228588 —
`#F8A898` 7.52%, `#D88878` 4.51%; runs 1/1/1 px; sunlit interior,
warm window light. 9716703 — `#F8A898` 6.3%, `#F89888` 3.7%;
runs 1/2/6 px; night festival street, lantern bokeh. 10073831 —
`#482858` 3.34%, `#F8C8F8` 3.11%; runs 1/1/10 px; magenta/cyan
neon street, emissive signage rims figures. 11554261 —
`#281848` 5.37%, `#180828` 4.98%; runs 1/3/6 px; dark interior
(stated from bins). 12093101 — `#D88888` 3.22%, `#F8D8D8` 2.83%;
runs 1/1/1 px (stated from bins).

First cue rows (form reference): 9228588 — 0.608 s, frame 36,
0.203 s, mid-high transient, 4000 Hz, 0.057. 9716703 — 0.064 s,
frame 4, 0.021 s, mid-high, 5990 Hz, 0.099. 10073831 — 0.181 s,
frame 11, 0.011 s, mid-high, 4527 Hz, 0.062. 11554261 — 0.213 s,
frame 13, 0.011 s, mid-high, 6331 Hz, 0.136. 12093101 — 0.363 s,
frame 22, 0.011 s, mid-high, 6150 Hz, 0.118.
