# B2-4 Held-cel long-form — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-batch2-20261123/RE-<id>.md`).
Conventions as in the batch-2 sheets. A hold run is a maximal run
where every adjacent mean luma change stays ≤ 0.20/255 at 96 × 64.

| Post | Raster / rate | Frames / span | Hold runs | Longest runs | Exact repeats / unique |
| --- | --- | --- | --- | --- | --- |
| 2568009 | H264 854 × 480, 30 fps | 532 / 17.733 s | 127 | 36 f (#43), 28 f (#7), 20 f (#79) | 58 / 474 |
| 5765968 | H264 1184 × 864, ~22.13 fps | 1061 / 47.955 s | 231 | 65 f (#606, #964), 47 f (#672) | 21 / 1040 |
| 7465583 | H264 1920 × 1080, 30 fps | 841 / 28.033 s | 243 | 3 f (many) | 1 / 840 |

| Post | Local period | Seam | Camera | Principal beat |
| --- | --- | --- | --- | --- |
| 2568009 | none cleared | non-closing, MAE 34.650 | 0.0% nonzero | #85 (2.833 s, luma 20.959) |
| 5765968 | none cleared | closes, MAE 0.591; closest #1060 | 0.0% nonzero | #672 (30.433 s, luma 6.685) |
| 7465583 | 6 f, 0.200 s, r = 0.727 | non-closing, MAE 10.071 | 21.3% nonzero, max 1 px | #517 (17.233 s, luma 33.188) |

Audio: 2568009 — none. 5765968 — none. 7465583 — AAC 48 kHz
stereo, RMS −25.0 dBFS, peak −0.8, L/R correlation 0.999; 68
onsets (39 mid transient, 29 mid-high transient); median onset
interval 0.320 s vs 0.200 s visual cycle — not cycle-locked; no
voiced spans listed. First cue row: 3.427 s, frame 103, 0.138 s,
mid transient, 3617 Hz, flatness 0.005.

| Post | Palette (top bins) | Dark runs 25/50/75 | Shading |
| --- | --- | --- | --- |
| 2568009 | `#B8B8B8` 24.65%, `#E8D8D8` 7.82%, `#F8E8E8` 5.48%, `#8898B8` 4.46% | 2/3/6 px (27,315 crossings) | hard-edged drawn, neutral field |
| 5765968 | `#080808` 26.05%, `#C89878` 10.31%, `#989898` 5.86%, `#48A888` 3.84% | 3/4/6 px (12,952 crossings) | smooth gradient, dark field; edges 99.99% `#080808` |
| 7465583 | `#F8F8F8` 16.51%, `#989898` 9.02%, `#F8B898` 9.0%, `#E8C898` 7.71% | 1/2/4 px (4,572 crossings) | broad flat fields, warm field |

Keypose rows: 2568009 — longest hold begins #43 (1.433 s);
mid pose #266 (8.867 s). 5765968 — longest holds begin #606
(27.400 s) and #964; mid pose #530 (23.933 s); closest return
#1060 (47.910 s). 7465583 — mid pose #420 (14.000 s); closest
return candidate #25 (0.833 s, MAE 2.674).
