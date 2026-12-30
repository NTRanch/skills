# B1-4 Tweened panel motion — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`). Palette bins
are 16-wide channel bins on a 3 px sampling grid. Dark-run
percentiles are 25th/50th/75th over 1–12 px runs with mean channel
value < 70 and ≥ 24 levels of contrast on both sides. Seam MAE is
the 96 px gray first↔last (or closest-state) measure. All three
members are camera-locked (0% nonzero phase-correlation shifts).

| Post | Format | Frames / span | Period | Graphic layer |
| --- | --- | --- | --- | --- |
| 8926342 | MP4 1566 × 1080 | 1807 f / 30.117 s @ 60 fps | none cleared threshold | held graphic beats (95 f / 1.583 s run); blackout ~6.0 s; recurring state icon; terminal cut #1805 |
| 8927034 | MP4 640 × 450 | 699 f / 23.300 s @ 30 fps | none cleared threshold (unconfirmed) | full-frame exposure layer: dim beats #239/#418; 102 f black tail (#562–#698, 137 f run); near-return #537 MAE 6.527 |
| 9099617 | MP4 720 × 980 | 398 f / 6.633 s @ 60 fps | 40 f / 0.667 s, r = 0.842, shared across triptych | three fixed panels, one clock, follow-through offset; phrase near-return after 5 cycles, #200 MAE 1.109 |

| Post | Palette (top bins) | Dark runs 25/50/75 | Unique / repeats | Audio |
| --- | --- | --- | --- | --- |
| 8926342 | `#080808` 6.57%, `#885858` 5.58%, `#B88888` 4.61%, `#F8D8D8` 3.21% | 2/3/5 px (38,128 crossings) | 1742 unique, 63 exact repeats | AAC 48 kHz (L/R 0.74); RMS −49.1 dBFS, peak −25.8; tonal bands 1.4/3.6/5.8 kHz 0–4.5 s; near-silent gap at blackout; 28 onsets ~1.0 s spacing after 6.6 s; voiced chirps from 19.7 s, 10 segments, f0 median 640 Hz |
| 8927034 | `#080808` 18.75%, `#E8B8A8` 5.61%, `#C8B8B8` 5.05%, `#E8C8B8` 4.38% | 1/2/5 px (3,637 crossings) | 563 unique, 136 exact repeats (mostly the black tail) | AAC 48 kHz (L/R 0.84); RMS −28.3 dBFS, peak +0.59 (inter-sample over); 31 onsets ~0.60 s spacing; full dropout ~8.1 s matching dim at 7.97 s; voice from 9.2 s, 12 segments, f0 median 364 Hz |
| 9099617 | `#382828` 9.39%, `#F8D8C8` 6.18%, `#483838` 5.83%, `#180818` 5.44% | 2/3/6 px (5,342 crossings) | 398 unique, 0 exact repeats | none |

Beats:

- 8926342: setup #0 → late setup #241 (4.017 s) → black transition
  sample #361 (6.017 s) → persistent accent begins #452 (7.533 s)
  → late sustained state #1354 (22.567 s) → terminal cut region
  #1805 (30.083 s, incoming luma 123.659).
- 8927034: opening #0 → first dim #239 (7.967 s) → second dim #418
  (13.933 s) → closest return #537 (17.900 s) → black tail starts
  #597 (19.900 s) → terminal black #698 (23.267 s).
- 9099617: aligned opening #0 → half-period #20 (0.333 s) →
  one-period #40 (0.667 s) → near return of full phrase #200
  (3.333 s) → terminal phase #397 (6.617 s).
