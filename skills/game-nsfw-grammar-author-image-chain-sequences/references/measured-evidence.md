# B2-1 Image-chain sequences — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-batch2-20261123/RE-<id>.md`).
Palette bins are 16-wide channel bins on a 3 px sampling grid.
Dark-run percentiles are 25th/50th/75th over 1–12 px runs with mean
channel value < 70 and ≥ 24 levels of contrast on both sides. Seam
MAE is the 96 px gray first↔last (or closest-state) measure. No
member carries audio.

| Post | Format | Images | Timing | Closure |
| --- | --- | --- | --- | --- |
| 1884200 | ZIP, 600 × 600 | 60 ordered, 34 unique | no delay table; 11-image local candidate, r = 0.832 (elapsed time unverified) | does not close; seam MAE 19.301; closest #10 MAE 0.000 |
| 1991961 | GIF 300 × 420 | 8 decoded frames, 8 unique | flat 100 ms × 8; span 0.800 s; no period cleared | non-closing; seam MAE 8.051 |
| 6744272 | ZIP, 400 × 500 | 148 ordered, 121 unique | no delay table; no period cleared | closes on opening state; seam MAE 2.438; closest #65 MAE 0.147 |
| 7123705 | GIF 450 × 450 | 358 decoded frames from 93 unique images; span 43.360 s | delays 80 ms ×155, 120 ms ×90, 60 ms ×54, 100 ms ×34, 140 ms ×11, 160 ms ×7; long exposures #344 3.800 s, #0 2.000 s, #341 1.800 s, #7/#8/#357 1.000 s | exact seam closure, MAE 0.000 |

| Post | Palette (top bins) | Dark runs 25/50/75 | Camera (phase-corr., foreground-contaminated) |
| --- | --- | --- | --- |
| 1884200 | `#989898` 29.46%, `#F8E8B8` 17.90%, `#E8C8A8` 8.60%, `#681838` 6.71% | 4/4/8 px (108,150 crossings) | 61.0% nonzero, max 2 px (small reframing between images) |
| 1991961 | `#A8A8A8` 48.10%, `#D87868` 9.08%, `#F8B898` 8.32%, `#F8E8C8` 7.92% | 3/3/6 px (21,339 crossings) | 14.3% nonzero over 7 samples, max 1 px |
| 6744272 | `#281818` 9.15%, `#E8A8A8` 3.18%, `#682828` 3.06%, `#483838` 2.97% | 1/1/2 px (38,897 crossings) | 26.5% nonzero, max 4 px |
| 7123705 | `#F8E8C8` 9.22%, `#F8D8B8` 8.49%, `#281858` 8.13%, `#E8A898` 6.70% | 3/3/6 px (10,197 crossings) | 84.7% nonzero, max 19 px — sheet flags foreground motion as a contributor; do not read as camera travel |

Beats:

- 1884200 (image indices): opening #0 → principal beat #2
  (incoming luma 31.800) → closest return candidate #10 → mid
  pose #30.
- 1991961: opening #0 → mid pose #4 (0.400 s) → principal beat #6
  (0.600 s, luma 11.622).
- 6744272 (image indices): opening #0 → closest return #65 →
  mid pose #74 (luma 25.002) → principal beat #123 (luma 25.277).
- 7123705: opening #0 → longest held pose begins #8 (3.940 s) →
  mid pose #179 (21.980 s) → principal beat #342 (36.820 s, luma
  75.373) → closest return #357 (42.360 s).
