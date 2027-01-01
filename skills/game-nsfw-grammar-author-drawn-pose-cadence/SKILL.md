---
name: game-nsfw-grammar-author-drawn-pose-cadence
description: >-
  Author original animation in the drawn pose cadence grammar measured by WS1 family B1-1:
  rhythm from discrete drawing substitution on a fixed base grid (never interpolation),
  a small bank of extended poses interrupted by long anchor exposures, dark contour runs
  (median 2–6 px) separating field and figure, and accent elements (iris state, hair,
  particles, graphic accents, late colour-state changes) running on independent timing
  tracks. Use when authoring or reviewing a short drawn loop or one-shot that should step
  between poses rather than tween. Trigger keywords: drawn pose cadence, drawing
  substitution, pose stepping, discrete cadence, accent track, B1-1. Do not use for tweened or interpolated motion — this grammar steps between drawings; a single held drawing with layered cycles is game-nsfw-grammar-author-held-composition-2d's surface (the Owner declined merging the families).
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Drawn Pose Cadence — discrete drawing substitution as rhythm

WS2 skill for WS1 family **B1-1 · Drawn pose cadence**, admitted by the
Owner at the D2 pass (2026-11-23). The family's measured claim: the
rhythm is in the *choice and exposure of drawings*, not in interpolated
motion. A pose-cadence piece spends its frame budget on a handful of
drawings held for unequal times, with secondary elements moving on
their own clocks.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. This
  skill stays in the local custom-skills tree; it never enters a
  qompassai repo or caller (Bloch lane law).
- Members (provenance post IDs only): 1657354, 2532309, 4595063,
  5939859, 6153201.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-20261122/`; family document
  `FAMILY-drawn-pose-cadence.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch1/`.
- Clean-room: this skill carries measured grammar and method only.
  No source frames, designs, or audio are reproduced; every work
  authored under it is an original estate creation.

## 1. The grammar (measured)

**Substitution, not interpolation.** Across the family, motion is a
sequence of distinct drawings: 1657354 steps between poses on a
100 ms base grid; 5939859 carries only **6 unique drawings across 21
displayed frames** (14 exact adjacent repeats); 6153201 changes
drawings on a **6-frame grid** at 60 fps, with changes often paired
across adjacent indices (a short blend at the change, not a tween).
Where a local period exists it is a *drawing* period: 7 images
(2532309, r = 0.598), 9 frames (4595063, r = 0.579), 36 frames /
0.600 s (6153201, r = 0.872).

**Anchor exposures break the grid.** The base cadence is deliberately
interrupted by long holds: 1657354 places two 500 ms anchors and two
1 000 ms terminal exposures against its 100 ms base; 4595063 carries
**30 individual exposures ≥ 0.250 s** (longest 1.900 s) inside a
74.0 s one-shot. The anchors are where the eye rests; everything else
is transit.

**Loop shapes vary; know which one you are building.** 5939859 closes
exactly (seam MAE 0.000 at the 96 px gray measure); 2532309 returns
its opening image at #60 (closest-state MAE 0.000) inside a 105-image
bank; 6153201 near-returns after five 36-frame subcycles (#180,
MAE 1.179) then extends partially; 1657354 and 4595063 are one-shots
ending on black (terminal holds / end cards), not loops.

**Independent accent tracks.** Secondary elements never share the
body's clock: 2532309 tracks iris colour state independently of its
~7-image body cadence, with hair and body follow-through on separate
phases; 5939859 puts a sharp accent change against duplicate-heavy
holds, hair and particles carrying the follow-through; 6153201 keeps a
saturated graphic accent on its own layer; 4595063 reserves a late
colour wash and pale grade as a separate state change near the end.

**Image grammar.** Dark contours separate field and figure: dark-run
medians run 2 px (1657354, 2532309, 5939859) to 6 px (6153201), with
4595063 at 4 px. Fields are flat and hue-committed — blue-violet
(1657354: `#080808` 19.59%, `#281838` 10.04%, `#085888` 7.29%),
dark red (2532309), cool blue over pale figure tones (4595063),
neutral grey with a single rose accent (5939859: `#D84888` 2.98%),
muted mauve (6153201: `#C8A8B8` 6.40%). Cel and painted members use
different shade ramps; both keep the contour.

**Camera.** Locked in four of five members (0% nonzero phase-
correlation shifts). The exception is 4595063's mild global shake
(5% nonzero, max 7 px at the 96 px raster) — a texture, not a move.

**Audio.** Four members are silent. The one track (6153201) is quiet
and sparse: RMS −35.5 dBFS, ~0.5 s voice phrases (f0 median 216 Hz),
4 broadband onsets whose 1.21 s spacing is ~2 visual cycles. In this
family audio decorates the cadence; it never drives it.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Fix the base grid first.** Choose the substitution grid
   (100 ms steps, a 6-frame grid at 60 fps, or an image-index bank)
   and the drawing count. If the piece needs more than ~1 unique
   drawing per 3 displayed frames at its busiest, it is leaving this
   family — see §3.
2. **Cast the poses.** Draw the extended poses the piece will spend
   its time in (4 extended poses carried 1657354's 28 frames). Poses
   must read as silhouettes at judging size before any accent work.
3. **Place the anchors.** Assign the long exposures (0.5–1.9 s) to
   the poses that carry the beat — a turn, a held look, the terminal
   state. Anchors interrupt the grid; do not space them evenly.
4. **Decide the loop shape explicitly**: exact closure, bank return,
   phrase near-return with extension, or one-shot to black. Write it
   into the scene spec (D-1397: shipped animation is code; the spec
   is frozen and hashed).
5. **Add accent tracks on separate clocks.** Iris/eye state, hair,
   particles, a graphic accent layer, a late colour-state change —
   each gets its own timing track, phase-offset from the body track.
   One accent track is the minimum; the family signature is that the
   accents can move while the pose holds.
6. **Grade and field.** Commit to one flat field hue family and a
   dark contour of median 2–6 px at delivery raster. Keep any
   saturated accent under ~3% of sampled pixels.
7. **Audio last, if at all.** Silence is the family default. If a
   track exists, keep it sparse and quiet (family reference:
   RMS ≈ −35 dBFS, onsets at ~2-cycle spacing).

## 3. Discriminators — do / don't

- **Do** substitute drawings; **don't** tween between poses. A
  smooth interpolation anywhere in the body track exits the grammar.
- **Do** let holds be unequal and structural; **don't** quantize
  every drawing to the same exposure — that reads as a slideshow,
  not cadence.
- **Do** run accents independently; **don't** sync iris/hair/accent
  changes to pose changes frame-for-frame.
- **Do** keep the camera locked (or shake ≤ ~7 px as texture);
  **don't** pan or zoom — camera movement is another family's
  grammar.
- **Don't** confuse this with held-cel limited animation
  (`game-nsfw-grammar-author-held-cel-animation`): there the hold is the economy of a
  long scene; here substitution density is high and the piece is
  short. And **don't** merge with `game-nsfw-grammar-author-held-composition-2d` (W-7):
  the Owner admitted them as separate families — pose cadence moves
  through poses, held composition sustains one.

## 4. Gates (measure against the family's own numbers)

- Unique-drawing ratio and hold structure match the declared shape:
  count unique decoded frames and exact adjacent repeats; compare
  with the member table in the reference file.
- Seam measure (96 px gray MAE) matches the declared loop shape:
  exact ≈ 0.000, near-return ≲ 1.2, one-shots exempt (they must end
  on their terminal state instead).
- Accent independence: at least one accent element changes state
  during a body hold.
- Dark-run median within 2–6 px at the delivery raster's measure;
  field's top bin is a committed field hue, not figure tone.
- Deterministic render: the scene spec double-renders byte-identical
  (D-1397 twin criterion).

## Accent-as-motion-substitute extension (added 2026-11-29)

This family's accent elements run on independent timing
tracks over pose substitution. The hentai video corpus
harvest (census + mapping: `~/workspace/hypnosis-video-
corpus-20261128/STYLE-HARVEST-20261129.md`) shows the
accent layer doing heavier work at scene scale: speed
lines, sweat, and expression stills REPLACE motion on a
held drawing entirely (okusama-wa-michael-2). Codified as
an extension of this family in `local-animation-grammar-
atlas` §14, entry HV-8. The family's measured claims are
unchanged; the corpus records are visual reads from
paused stills, not measurements.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original pose-cadence piece with its pose bank, exposure plan, and accent-track timings, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
