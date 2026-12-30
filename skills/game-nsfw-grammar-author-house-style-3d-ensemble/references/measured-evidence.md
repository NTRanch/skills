# W-4 House-style 3D ensemble — measured evidence

Per-member digest from the WS1 walk RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`, with
`walk-evidence/<id>.json`). Walk caveats as in the W-1 evidence
file.

| Post | Raster / rate | Frames / span | Local candidate | Seam |
| --- | --- | --- | --- | --- |
| 11659413 | 1280 × 720, 60 fps | 7652 / 127.552 s | 9 f, 0.150 s, r = 0.912 | one-shot, MAE 45.014 |
| 10109114 | 1920 × 1080, 30 fps | 3057 / 101.931 s | 9 f, 0.300 s, r = 0.845 | one-shot, MAE 50.913 |
| 11284579 | 1280 × 720, 30 fps | 2594 / 86.467 s | 12 f, 0.400 s, r = 0.929 | one-shot, MAE 52.366 |
| 12049087 | 1280 × 720, 30 fps | 1501 / 50.048 s | 15 f, 0.500 s, r = 0.916 | one-shot, MAE 31.62 |
| 12319047 | 1920 × 1080, 30 fps | 2257 / 75.302 s | none (search floor) | one-shot, MAE 48.386 |
| 12394113 | 1920 × 1080, 24 fps | 2941 / 122.544 s | none (search floor) | one-shot, MAE 95.366 |
| 11690148 | 1080 × 1920, 60 fps | 1200 / 20.020 s | 28 f, 0.467 s, r = 0.91 | near-seamless, MAE 0.469; closest = endpoint |

Exact repeats / hold runs: 0 / 4; 55 / 51 (longest 81 f,
2.701 s); 0 / 6; 0 / 8 (longest 46 f, 1.534 s); 0 / 0; 86 / 2
(longest 60 f, 2.500 s); 0 / 0. Camera (nonzero % / max px):
4.4% / 1; 31.1% / 14; 11.1% / 1; 14.4% / 2; 37.8% / 2; 2.8% / 44;
0.0% / 0.

Accent beats (incoming luma): 11659413 — one listed, 23.097
(beats carried by lighting washes). 10109114 — 86.195, 66.849,
60.064, 83.768. 11284579 — 11.201, 64.313, 75.790, 70.133,
42.414. 12049087 — 31.617, 39.617, 49.556, 16.713, 5.877.
12319047 — 58.879, 55.818. 12394113 — one listed, 8.822.
11690148 — 2.026, 2.023, 2.004, 1.995, 1.986.

| Post | Audio | Onsets | f0 median (p10–p90) |
| --- | --- | --- | --- |
| 11659413 | AAC, RMS −34.8 dBFS, L/R 0.475 | 313 | 315 Hz (76–472) |
| 10109114 | AAC, RMS −25.5, L/R 0.829 | 128 | 157 Hz (70–442) |
| 11284579 | AAC, RMS −28.0, L/R 0.993 | 177 | 350 Hz (258–477) |
| 12049087 | AAC, RMS −31.2, L/R 0.972 | 110 | 237 Hz (96–332) |
| 12319047 | AAC, RMS −32.5, L/R 0.931 | 212 | 70 Hz (70–486); dialogue-length spans 2.45–4.22 s from 32 s in |
| 12394113 | **MP3** 48 kHz, RMS −35.0, L/R 1.0 | 248 | 225 Hz (76–453) |
| 11690148 | **none** | — | — |

Palettes (top bins) and dark runs (25/50/75): 11659413 —
`#281818` 5.87%, `#381818` 5.25%; runs 2/5/8 px; saturated stage
gels over a bar interior. 10109114 — `#080808` 42.52%; runs
5/8/9 px; chiaroscuro, spotlight beams, screen glow. 11284579 —
`#C8A8A8` 19.27%; runs 1/3/7 px; bright retail interior, pink
accents. 12049087 — `#080808` 38.27%, `#080818` 6.95%; runs
1/3/5 px. 12319047 — `#E8C8B8` 6.6%, `#887878` 5.44%; runs
1/2/3 px. 12394113 — `#080808` 14.5%, `#382828` 7.59%; runs
3/5/8 px. 11690148 — `#485888` 6.16%, `#B8A8D8` 6.08%; runs
1/1/2 px; vertical frame.

Sheet construction notes: 11659413 — "choreographed pose phrases
at a bar counter, punctuated by full-frame lighting-state changes
(green/blue/magenta washes) that act as the beat markers instead
of cuts; camera alternates frontal and rear framings."
10109114 — "opening title-card beat on a CRT screen, then
alternating coverage… beat changes carried by camera reframes
and lighting, not set changes." 11284579 — "coverage alternates
between two standing configurations and the beats are marked by
reframes; secondary motion in hair and tail runs throughout."
