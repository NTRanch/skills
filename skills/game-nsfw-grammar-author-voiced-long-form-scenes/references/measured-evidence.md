# B2-3 Voiced long-form scenes — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-batch2-20261123/RE-<id>.md`).
Conventions as in the batch-2 sheets. Onsets are spectral-flux
detections; the decay-duration proxy is a 12 dB fall or the next
onset. Voiced-span detection is a band-energy and flatness
heuristic — edges approximate. Full 48-row cue tables live in the
primo sheets; this file carries the family-level aggregates.

| Post | Raster / rate | Frames / span | Local period | Hold runs (longest) | Seam |
| --- | --- | --- | --- | --- | --- |
| 3351581 | 1092 × 1080, 24 fps | 2608 / 108.667 s | 23 f, 0.958 s, r = 0.502 | 273 (152 f) | MAE 0.000 via black state; closest true return #2583 |
| 3351617 | 1920 × 1080, 24 fps | 1628 / 67.833 s | 3 f, 0.125 s, r = 0.575 | 92 (23 f) | MAE 0.000 via black state; closest #1378 MAE 0.000 |
| 5562642 | 720 × 1016, 30 fps | 2231 / 74.367 s | 3 f, 0.100 s, r = 0.895 | 35 (7 f) | non-closing, MAE 12.073 |
| 7491914 | 1280 × 720, 30 fps | 1233 / 41.100 s | 3 f, 0.100 s, r = 0.650 | 4 (20 f) — mostly continuous | non-closing, MAE 5.348 |
| 8294856 | 854 × 480, 30 fps | 3122 / 104.067 s | none cleared | 24 (85 f) | MAE 2.328; closest #3030 MAE 0.077 |
| 11686434 | 1920 × 1080, 60 fps | 3805 / 63.417 s | none cleared | 40 (280 f) | non-closing, MAE 83.891 |

| Post | Audio (AAC 48 kHz stereo) | Onsets by class | Median interval vs cycle | Voiced spans |
| --- | --- | --- | --- | --- |
| 3351581 | RMS −22.8 dBFS, peak 0.2, L/R 0.802 | 342 = 209 mid + 105 mid-high + 28 voiced | 0.192 s vs 0.958 s — not locked | 12 listed, 0.21–0.33 s |
| 3351617 | RMS −33.0, peak −4.4, L/R 0.991 | 286 = 238 mid + 47 mid-high + 1 voiced | 0.107 s vs 0.125 s — on cycle | 2 listed (59.43 + 0.2, 59.67 + 0.34) |
| 5562642 | RMS −34.7, peak −11.8, L/R 0.999 | 183 = 126 mid + 52 mid-high + 5 voiced | 0.138 s vs 0.100 s — on cycle | 3 listed, 0.20–0.28 s |
| 7491914 | RMS −37.9, peak −2.5, L/R 0.902 | 72 = 28 mid + 25 mid-high + 19 voiced | 0.384 s vs 0.100 s — not locked | 12 listed, 0.20–0.82 s |
| 8294856 | RMS −37.5, peak −4.8, L/R 0.876 | 133 = 111 mid + 22 mid-high | 0.661 s; no stable cycle | 12 listed incl. one 8.83 s span (heuristic outlier) |
| 11686434 | RMS −23.4, peak −0.0, L/R 0.949 | 168 = 83 mid + 81 mid-high + 4 voiced | 0.394 s; no stable cycle | 12 listed, 0.21–1.41 s |

| Post | Palette (top bins) | Dark runs 25/50/75 | Shading |
| --- | --- | --- | --- |
| 3351581 | `#080808` 51.8%, `#080818` 2.88%, `#181848` 2.5% | 3/4/7 px | smooth gradient; edges 76.57% `#080808` |
| 3351617 | `#080808` 19.37%, `#F8F8F8` 4.39%, `#F8A888` 2.88% | 2/4/5 px | hard-edged drawn |
| 5562642 | `#582848` 4.4%, `#986868` 3.8%, `#F8F8F8` 3.59% | 2/4/8 px | hard-edged drawn, neutral field |
| 7491914 | `#484848` 13.29%, `#181818` 12.27%, `#282828` 8.47% | 3/6/8 px | smooth gradient, neutral field |
| 8294856 | `#080808` 20.45%, `#F8E8E8` 11.4%, `#F8D8E8` 4.22% | 1/2/6 px | broad flat fields, dark field |
| 11686434 | `#381838` 13.8%, `#080808` 11.96%, `#E8D8D8` 4.59% | 4/7/10 px | smooth gradient, dark field |

Principal beats (largest incoming luma change): 3351581 #2337
(97.375 s, 96.724); 3351617 #133 (5.542 s, 16.965); 5562642 #1207
(40.233 s, 9.619); 7491914 #347 (11.567 s, 5.396); 8294856 #1224
(40.800 s, 166.625); 11686434 #1039 (17.317 s, 53.412).

First cue rows (form reference only; full tables in the sheets):
3351581 — 2.688 s, frame 65, 0.352 s, mid transient, 3373 Hz,
0.039. 3351617 — 6.187 s, frame 148, 0.298 s, mid transient,
5129 Hz, 0.179. 5562642 — 2.016 s, frame 60, 0.096 s, mid
transient, 4334 Hz, 0.013. 7491914 — 0.395 s, frame 12, 0.032 s,
mid-high transient, 2526 Hz, 0.035. 8294856 — 24.544 s, frame 736,
0.960 s, mid-high transient, 1753 Hz, 0.005. 11686434 — 0.203 s,
frame 12, 0.021 s, mid transient, 7396 Hz, 0.122.
