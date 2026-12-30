# B1-2 Emissive 3D — measured evidence

Per-member digest from the WS1 RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`). Palette bins
are 16-wide channel bins on a 3 px sampling grid. Dark-run
percentiles are 25th/50th/75th over 1–12 px runs with mean channel
value < 70 and ≥ 24 levels of contrast on both sides. Seam MAE is
the 96 px gray first↔last measure.

| Post | Format | Frames / span | Motion measure | Closure |
| --- | --- | --- | --- | --- |
| 6440352 | MP4 1280 × 720 | 595 f / 19.853 s @ 29.97 fps | 10 f local candidate, median 0.334 s, r = 0.805; secondary motion trails the drive | non-closing; seam MAE 21.224; closest #504 MAE 10.922 |
| 9230690 | MP4 1280 × 720 | 901 f / 30.033 s @ 30 fps | 300 f shot/stage spacing, median 10.000 s, r = 0.429 (edit spacing, not a motion period); three shots | non-matching endpoint; seam MAE 14.682; closest #654 MAE 13.204 |

| Post | Palette (top bins) | Dark runs 25/50/75 | Camera | Audio |
| --- | --- | --- | --- | --- |
| 6440352 | `#181828` 7.69%, `#080818` 7.14%, `#080808` 4.01%, `#182838` 3.18% | 5/7/9 px (753 crossings) | 9.4% nonzero, max 1 px (almost locked) | AAC 48 kHz stereo (L/R 0.935); RMS −34.6 dBFS, peak −8.5; 39 onsets (28 noisy-high, 10 mid-high slap/click, 1 tonal); onset period 0.337 s ≈ visual cycle 0.334 s; constant 1.4–2.2 kHz bed; voice blips ~200 Hz; 1 voiced span 12.62 + 0.58 s, f0 median 222 Hz; energy dropout ~13.5–14 s |
| 9230690 | `#080808` 51.58%, `#180818` 7.40%, `#180808` 5.28%, `#080818` 3.01% | 4/7/10 px (1,380 crossings) | 0% nonzero, max 0 px within shots; cuts at #301 and #601 | AAC 48 kHz stereo (L/R 0.91); RMS −34.4 dBFS, peak −2.5; 18 onsets (13 noisy-high), spacing ~2.9 s; 7 voiced bursts at 0.29, 2.27, 5.40, 8.57, 12.46, 16.22, 19.60 s; f0 median 340 Hz (p10 276, p90 471) |

Beats:

- 6440352: opening #0 → half-period #5 (0.167 s) → one-period #10
  (0.334 s) → mid-clip emission/pose #297 (9.910 s) → closest return
  candidate #504 (16.817 s).
- 9230690: opening wide #0 → emissive pulse sample #225 (7.500 s,
  incoming luma 0.350) → first reframe #301 (10.033 s, luma 26.069)
  → closer emission sample #420 (14.000 s) → low-angle reframe #601
  (20.033 s, luma 24.175) → late emission sample #720 (24.000 s).

Thinness note (from the D2 admission record): Pax flagged this as
the thinnest batch-1 family — two members united by lighting
treatment, with shot and audio pacing differing. The Owner admitted
it anyway. The skill therefore codifies the lighting/emission
treatment as the family grammar and presents pacing as two
member-demonstrated regimes, not a family law.
