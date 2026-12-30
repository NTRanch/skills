# B1-1 Drawn pose cadence — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`). Every number
in the SKILL.md traces to a row here or to the family document
`FAMILY-drawn-pose-cadence.md` in the same workdir. Palette bins are
16-wide channel bins measured on a 3 px sampling grid; hex values are
bin midpoints. Dark-run percentiles are 25th/50th/75th over 1–12 px
runs with mean channel value < 70 and ≥ 24 levels of contrast on both
sides. Seam MAE is the 96 px gray first↔last (or closest-state)
measure used by the lane.

| Post | Format | Frames / span | Cadence measure | Closure | Holds / repeats |
| --- | --- | --- | --- | --- | --- |
| 1657354 | GIF 640 × 456 | 28 f / 5.400 s | 100 ms base; delays 100 ×24, 500 ×2, 1000 ×2; no stable period | one-shot, black terminal hold; seam MAE 86.363; closest #14 MAE 20.598 | 0 exact repeats; 4 extended poses; long exposures #0/#15 0.500 s, #26/#27 1.000 s |
| 2532309 | ZIP, 105 ordered JPEGs | 30 unique images; census 3.465 s | 7-image local candidate, r = 0.598 (elapsed time unverified — no delay table) | opening returns at #60, closest MAE 0.000; seam MAE 6.581 | 0 exact repeats; iris state tracked independently of body cadence |
| 4595063 | MP4 430 × 602 | 481 f / 74.000 s | 9 f local candidate, median 1.300 s, r = 0.579; delays 100 ms ×382 + tail to 1900 ms | one-shot, wash + black endpoint; seam MAE 117.953; closest #320 MAE 6.281 | 30 exposures ≥ 0.250 s, longest 1.900 s; 33 near-still runs, longest 10 f |
| 5939859 | GIF 1280 × 720 | 21 f / 0.700 s | delays 30 ms ×14, 40 ms ×7; no stable period | exact seam closure, MAE 0.000 at #20 | 6 unique drawings; 14 exact adjacent repeats; longest run 5 f |
| 6153201 | MP4 720 × 1016 | 286 f / 4.767 s @ 60 fps | drawings on 6 f grid, paired changes; 36 f local period, r = 0.872 | near-return after 5 subcycles at #180, MAE 1.179; seam MAE 41.157 | 0 exact repeats; 16 near-still runs of 3–5 f |

| Post | Palette (top bins, sample share) | Dark runs 25/50/75 | Camera (phase-corr.) | Audio |
| --- | --- | --- | --- | --- |
| 1657354 | `#080808` 19.59%, `#281838` 10.04%, `#085888` 7.29%, `#382868` 6.83%, skin `#F8C8B8` 5.49% | 1/2/4 px | 0% nonzero, max 0 px | none |
| 2532309 | `#280808` 8.23%, `#480808` 7.78%, `#580808` 7.21%, `#180808` 5.53% | 1/2/4 px | 0% nonzero, max 0 px | none (JPEG members only) |
| 4595063 | `#F8D8D8` 6.28%, `#080808` 5.37%, `#A8C8D8` 4.33%, `#182858` 4.23% | 2/4/6 px | 5% nonzero, max 7 px (mild shake) | none |
| 5939859 | `#B8B8B8` 4.70%, `#484848` 4.21%, `#A8A898` 3.21%, accent `#D84888` 2.98% | 1/2/3 px | 0% nonzero, max 0 px | none |
| 6153201 | `#C8A8B8` 6.40%, `#F8F8F8` 5.30%, `#F8E8E8` 4.77%, `#C8B8C8` 3.21% | 2/6/9 px | 5.6% nonzero, max 3 px | AAC 48 kHz, effectively mono; RMS −35.5 dBFS, peak −14.2; voice phrases ~0.5 s, f0 median 216 Hz; 4 onsets, spacing 1.21 s ≈ 2 visual cycles; 1 voiced span listed (3.00 + 0.26 s) |

Keypose beats (from the sheets' beat tables):

- 1657354: starting pose #0 → last pose before turn hold #14
  (1.800 s) → held turn #15 (1.900 s) → final pose #26 (3.400 s) →
  black end card #27 (4.400 s, incoming luma change 84.175).
- 2532309: opening pose/iris #0 → alternate iris #20 → mid iris
  comparison #52 → eye-track boundary #59 → first-pose return #60 →
  late iris #99. Times are image indices; the archive has no delay
  table.
- 4595063: opening #0 → near return #320 (50.100 s) → wash region
  #384 (59.700 s) → wash comparison #416 (63.200 s) → late pale
  grade #448 (66.600 s) → black end card #480 (73.900 s).
- 5939859: seam pose #0 → pre-accent #5 (0.160 s) → smear/hair whip
  #10 (0.330 s) → recovery #15 (0.500 s) → exact seam pose #20
  (0.660 s).
- 6153201: opening #0 → first grid change #6 (0.100 s) → grid change
  #24 (0.400 s) → period boundary #36 (0.600 s) → phrase near-return
  #180 (3.000 s) → partial-cycle endpoint #285 (4.750 s).
