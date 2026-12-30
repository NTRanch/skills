# B1-3 Pixel staging — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`). Palette bins
are 16-wide channel bins on a 3 px sampling grid. Dark-run
percentiles are 25th/50th/75th over 1–12 px runs with mean channel
value < 70 and ≥ 24 levels of contrast on both sides. Seam MAE is
the 96 px gray first↔last (or closest-state) measure. All four
members are silent and camera-locked (0% nonzero phase-correlation
shifts).

| Post | Format | Frames / span | Clocks | Closure |
| --- | --- | --- | --- | --- |
| 2528513 | GIF 600 × 534 | 348 f / 46.200 s | no stable local period; delays 100 ms ×327, 500 ms ×10, 1000 ms ×3, 1500 ms ×3 | near-seamless ensemble reset; seam MAE 0.538; closest #347 |
| 8477205 | GIF 256 × 256 | 1987 f / 122.160 s | 5 f idle, median 0.300 s, r = 0.831; delays 60 ms ×1986 + one 3000 ms | near-return to door state #1977, MAE 1.519; seam MAE 21.800 |
| 8665422 | GIF 512 × 448 | 465 f / 29.840 s | 16 f idle, median 0.960 s, r = 0.472; delays 60 ms ×464 + one 2000 ms | opening reprise with residual differences; seam MAE 8.105 at #464 |
| 8665423 | GIF 576 × 512 | 549 f / 40.480 s | 140 f stage spacing, median 9.340 s, r = 0.346 (low strength — stage spacing, not a motion period) | partial reprise; seam MAE 19.774; closest #401 MAE 18.291 |

| Post | Palette (top bins) | Dark runs 25/50/75 | Holds / structure |
| --- | --- | --- | --- |
| 2528513 | `#480818` 35.39%, `#580818` 7.36%, `#581818` 5.61%, `#482818` 4.67% | 3/6/9 px (8,541 crossings) | 303 unique images, 9 exact repeats, 26 near-still runs; 17 exposures ≥ 0.250 s (three at 1.500 s); ensemble on one plane, three independent tracks |
| 8477205 | `#384818` 17.06%, `#383888` 8.38%, `#D8C8D8` 8.08%, `#080808` 7.91% | 1/3/5 px (23,539 crossings) | 1929 unique, 2 exact repeats, 52 near-still runs (longest 10 f / 0.600 s); fixed interface frame, inner panel changes opacity/state; door-state bookend |
| 8665422 | `#383868` 18.81%, `#080808` 15.74%, `#8878B8` 15.44%, `#484888` 12.32% | 2/4/8 px (24,627 crossings) | 286 unique, 9 exact repeats, 40 near-still runs; staged phases: background-only #62, reticle #116–155, reveal inset #218; 2.000 s end exposure at #460 |
| 8665423 | `#281828` 17.30%, `#080808` 14.41%, `#383848` 12.39%, `#484858` 8.34% | 2/4/6 px (31,361 crossings) | 133 unique, 0 exact repeats; three stepped states (initial #0, second #137 at 12.760 s, third #274 at 21.920 s); exposures 2.000 s (#545), 1.000 s (#132, #272) |

Beats:

- 2528513: ensemble idle #0 → hand enters #46 (8.600 s) → extended
  cue hold #60 (11.300 s) → graphic cue and hand #208 (29.700 s) →
  trigger beat #301 (39.000 s) → wake stage #324 (42.100 s) →
  near-opening reset #347 (46.100 s).
- 8477205: closed-door outer state #0 → overlay sequence sample
  #662 (39.720 s) → late door/overlay comparison #1324 (79.440 s)
  → door state return #1977 (118.620 s) → long end exposure #1982
  (118.920 s, 3.000 s).
- 8665422: opening idle #0 → background-only phase #62 (3.720 s)
  → reticle phase #116 (6.960 s) → end of reticle region #155
  (9.300 s) → reveal inset #218 (13.080 s) → late inset #435
  (26.100 s) → long end exposure #460 (27.600 s).
- 8665423: initial dark state #0 → late first state #110
  (9.320 s) → second state #137 (12.760 s) → third state #274
  (21.920 s) → late converted state #511 (36.140 s) → terminal
  hold #545 (38.180 s).
