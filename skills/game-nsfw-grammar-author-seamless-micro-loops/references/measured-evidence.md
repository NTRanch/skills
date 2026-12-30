# B2-2 Seamless micro-loops — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-batch2-20261123/RE-<id>.md`).
Conventions as in the batch-2 sheets: 16-wide palette bins, 3 px
sampling grid, dark-run percentiles over 1–12 px runs, seam MAE on
the 96 px gray raster. All members silent, camera-locked (0.0%
nonzero phase-correlation shifts), 0 exact adjacent repeats, 0
measured hold runs.

| Post | Raster / rate | Frames / span | Local period | Seam MAE | Closest return |
| --- | --- | --- | --- | --- | --- |
| 4644314 | GIF 800 × 600, 25 fps | 72 / 2.880 s (40 ms × 72) | 3 f, 0.120 s, r = 0.721 | 1.938 | #71 (2.840 s) |
| 4794200 | H264 1080 × 1080, 60 fps | 601 / 10.027 s | 3 f, 0.050 s, r = 0.684 | 0.350 | #600 (10.017 s) |
| 4915233 | H264 720 × 720, 30 fps | 212 / 7.066 s | 3 f, 0.099 s, r = 0.886 | 0.212 | #211 (7.033 s) |

| Post | Palette (top bins) | Edges | Dark runs 25/50/75 |
| --- | --- | --- | --- |
| 4644314 | `#F8F8F8` 59.52%, `#F8F8E8` 5.19%, `#E8C8B8` 4.37%, `#887878` 3.21% | 99.98% `#F8F8F8` | 2/3/5 px (3,840 crossings) |
| 4794200 | `#281818` 9.49%, `#180808` 7.91%, `#F8E8E8` 5.73%, `#F8F8E8` 3.66% | no single bin dominates (largest `#281818` 7.55%) | 2/2/4 px (16,149 crossings) |
| 4915233 | `#383838` 31.91%, `#F8E8E8` 10.18%, `#E8C8C8` 5.46%, `#F8E8C8` 3.85% | 99.85% `#383838` | 1/2/4 px (10,850 crossings) |

Shading register: 4644314 hard-edged drawn, flat share 0.76, mean
gradient 2.74; 4794200 hard-edged drawn, flat share 0.79, mean
gradient 3.43; 4915233 broad flat fields, flat share 0.89, mean
gradient 2.06.

Beats (largest incoming luma change): 4644314 #35 (1.400 s,
12.554); 4794200 #7 (0.117 s, 7.789) with mid pose #300 (5.000 s);
4915233 #6 (0.200 s, 12.254) with mid pose #106 (3.533 s). In all
three the principal beat lands inside the first cycle phases —
consistent with a single sustained micro-cycle rather than a
narrative arc.
