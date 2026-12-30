# W-3 Multi-animator 3D set — measured evidence

Per-member digest from the WS1 walk RE sheets (primo
`~/.local/share/pax/favs-re-ws1-20261122/RE-<id>.md`, with
`walk-evidence/<id>.json`). Walk caveats as in the W-1 evidence
file. All members H264, AAC 48 kHz.

| Post | Type | Raster / rate | Frames / span | Local candidate | Seam |
| --- | --- | --- | --- | --- | --- |
| 11811164 | A (long pair) | 1280 × 720, 30 fps | 1875 / 62.549 s | none (search floor) | one-shot, MAE 71.431 |
| 11711694 | A (long pair) | 1280 × 720, 30 fps | 1874 / 62.528 s | none (search floor) | one-shot, MAE 62.366 |
| 12471724 | B (void short) | 1330 × 720, 60 fps | 1135 / 18.944 s | none (search floor) | one-shot, MAE 98.766 |
| 11998440 | C (closing 4:3) | 1440 × 1080, ~59.86 fps | 1308 / 21.850 s | 54 f, 0.902 s, r = 0.571 | near-seamless, MAE 0.898; closest = endpoint |

Exact repeats / hold runs: 0 / 0; 0 / 1 (5 f); 6 / 1 (7 f);
0 / 0. Camera (nonzero % / max px): 42.8% / 7; 2.2% / 1;
47.8% / 2; 9.4% / 1.

Accent beats (incoming luma): pair A — 9.156, 55.384, 55.867,
9.811 (11811164); 61.570, 59.768, 62.695, 7.002 (11711694).
Type B — 17.053, 13.664, 13.717, 13.648, 29.876. Type C — one
beat, 4.705.

| Post | Audio | Onsets | f0 median (p10–p90) |
| --- | --- | --- | --- |
| 11811164 | RMS −31.7 dBFS, L/R 0.986 | 70 | 203 Hz (70–363) |
| 11711694 | RMS −37.8, peak −8.8 | 67 | 228 Hz (99–380) |
| 12471724 | RMS −29.6, L/R 0.878 | 52 | 279 Hz (82–450) |
| 11998440 | RMS −38.8, peak −15.9 | 43 | 266 Hz (211–313) |

Palettes (top bins) and dark runs (25/50/75): 11811164 —
`#F8E8D8` 22.43%, `#F8D8D8` 6.63%; runs 1/5/11 px; pale skin
against dark interior, soft even light. 11711694 — `#282828`
10.09%, `#383838` 6.79%; runs 3/7/10 px; matching production.
12471724 — `#080808` 17.45%, `#D8A8A8` 6.8%; runs 2/3/5 px; pure
dark background, rim light and glossy speculars, magenta hair
accent bins. 11998440 — `#282828` 4.13%, `#383838` 3.78%; runs
1/2/3 px; the batch's only 4:3 frame besides W-4's vertical
member.

Sheet construction notes: pair A — "beat structure carried by
framing changes between body-region close-ups and one wide
establishing shot"; the two are companion pieces, same session
grammar. Type B — "one sustained configuration… no camera move;
all rhythm is in the body phrase." Type C — "phrase carried in
one sustained setup."
