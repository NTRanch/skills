# B2-5 Full-cadence scenes — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-batch2-20261123/RE-<id>.md`).
Conventions as in the batch-2 sheets. Onset/cue conventions as in
the B2-3 evidence file.

| Post | Raster / rate | Frames / span | 3 f period (r) | Hold runs | Seam |
| --- | --- | --- | --- | --- | --- |
| 10913701 | 1920 × 1080, 30 fps | 515 / 17.167 s | none | 2 | non-closing, MAE 49.922 (one-shot) |
| 11094078 | 720 × 720, 30 fps | 241 / 8.033 s | 0.100 s (0.511) | 0 | non-closing, MAE 18.215 |
| 3842459 | 1018 × 720, 30 fps | 540 / 18.000 s | 0.100 s (0.919) | 0 | non-closing, MAE 5.429 |
| 4985424 | 1280 × 720, 30 fps | 1540 / 51.333 s | 0.100 s (0.836) | 0 | closes, MAE 0.070 |
| 5283101 | 960 × 540, 30 fps | 300 / 10.000 s | 0.100 s (0.760) | 1 | non-closing, MAE 8.546 |
| 6384168 | 508 × 700, ~60 fps | 552 / 9.200 s | 0.050 s (0.914) | 4 | non-closing, MAE 150.619 (one-shot) |
| 6598357 | 1620 × 1140, 60 fps | 1840 / 30.667 s | 0.050 s (0.902) | 2 | closes, MAE 2.402 |
| 7666234 | GIF 897 × 790 | 68 images / 9.230 s | 3 images (0.619) | 1 | non-closing, MAE 14.661 |

Exact adjacent repeats: 0 in all but 6598357 (38, ≈ 2%, at its
opening state). Camera: 0.0% nonzero except 11094078 (6.7%, max
1 px) and 5283101 (0.7%, max 1 px).

Audio:

| Post | Track | Onsets (classes) | Median interval |
| --- | --- | --- | --- |
| 10913701 | AAC 48 kHz, RMS −32.9 dBFS | 72 (39 mid, 29 mid-high, 4 voiced) | 0.139 s |
| 11094078 | AAC 44 kHz, RMS −14.8 | 28 (all mid transient) | 0.070 s — on the 0.100 s cycle |
| 3842459 | AAC 48 kHz, RMS −21.4 | 52 (32 mid, 12 mid-high, 8 voiced) | 0.224 s — not locked |
| 4985424 | AAC 48 kHz, RMS −31.1 | 108 (58 mid-high, 48 mid, 2 voiced) | 0.416 s — not locked |
| 5283101 | AAC 44 kHz, **digital silence** | 0 | — (RMS/peak −240.0 dBFS floor) |
| 6384168 | AAC 48 kHz, RMS −36.6 | 22 (21 mid, 1 mid-high) | 0.245 s — not locked |
| 6598357 | AAC 48 kHz, RMS −21.8 | 64 (39 mid, 25 mid-high) | 0.426 s — not locked |
| 7666234 | none | — | — |

7666234 delay structure: 80 ms × 35, 90 ms × 27, 500 ms × 4,
2000 ms × 1 (frame #67), plus one 0 ms entry; long exposures at
#44, #49, #56, #57 (500 ms) and #67 (2.000 s).

| Post | Palette (top bins) | Dark runs 25/50/75 | Shading |
| --- | --- | --- | --- |
| 10913701 | `#180818` 8.01%, `#280818` 6.52%, `#280828` 6.32% | 2/3/6 px | smooth gradient, dark field |
| 11094078 | `#F8D8C8` 20.57%, `#F8E8D8` 3.78%, `#D8A898` 3.37% | 3/3/5 px | broad flat fields, warm field |
| 3842459 | `#F8E8C8` 8.54%, `#F8E8D8` 7.97%, `#A80838` 5.73% | 1/2/5 px | hard-edged drawn, warm field |
| 4985424 | `#080808` 19.92%, `#383848` 2.68%, `#282838` 2.64% | 2/3/5 px | broad flat fields, dark field |
| 5283101 | `#F8D8C8` 5.49%, `#F8C8B8` 3.65%, `#485888` 3.24% | 2/3/6 px | hard-edged drawn, warm field |
| 6384168 | `#180808` 4.35%, `#080808` 2.93%, `#382828` 2.86% | 2/3/6 px | broad flat fields, dark field |
| 6598357 | `#080808` 19.88%, `#C8B8D8` 5.87%, `#482868` 3.9% | 2/4/6 px | smooth gradient, dark field |
| 7666234 | `#080808` 38.97%, `#281818` 12.98%, `#F8D8C8` 9.98% | 1/2/3 px | broad flat fields, dark field; edges 100% `#080808` |

Principal beats: 10913701 #152 (5.067 s, luma 57.206); 11094078
#78 (2.600 s, 16.800); 3842459 #245 (8.167 s, 11.099); 4985424
#32 (1.067 s, 4.104); 5283101 #53 (1.833 s, 11.537); 6384168 #371
(6.200 s, 5.400); 6598357 #1781 (29.683 s, 5.076); 7666234 #9
(0.720 s, 16.037).
