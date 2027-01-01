---
name: game-nsfw-grammar-author-voiced-long-form-scenes
description: >-
  Author original animation in the voiced long-form scene grammar measured by WS1
  family B2-3: narrative scenes of 41–109 s that do not cycle, built on stepped
  (held-cel) cadence inside a continuous picture span, with full AAC tracks —
  detected voiced spans plus a dense spectral-flux onset field written as a neemu
  cue sheet (onset, frame, decay proxy, spectral class, centroid, flatness).
  Use when authoring or reviewing a minute-scale voiced scene. Trigger keywords:
  long-form scene, voiced spans, neemu cue sheet, narrative scene, onset field,
  B2-3. Do not use for short loops or cycling pieces — a non-cycling narrative scene of 41–109 s with a scored cue field is this grammar; short cyclic work belongs to the loop families.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Voiced Long-Form Scenes — narrative span, cue-sheet sound

WS2 skill for WS1 family **B2-3 · Voiced long-form scenes**,
admitted by the Owner at the D2 pass (2026-11-23). The family's
claim: at scene scale the structure is narrative, not cyclic —
what repeats is local (a 3-frame or 23-frame motion candidate),
never the span. The sound is a scored cue field, and the WS1 cue
tables are the neemu raw material for writing one.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 3351581, 3351617, 5562642,
  7491914, 8294856, 11686434.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-batch2-20261123/`; family document
  `FAMILY-voiced-long-form.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch2/`.
- Clean-room: measured grammar and method only; no dialogue,
  voices, or audio content reproduced. Original estate work only.
- Audio analysis was silent (files only); any estate render under
  this skill is likewise auditioned by the Owner's ear only.

## 1. The grammar (measured)

**Span and structure.** 41.100–108.667 s per scene. Seams do not
close narratively: 11686434 ends 83.891 MAE from its opening;
5562642 and 7491914 are non-closing (12.073, 5.348). Where a seam
reads 0.000 (3351581, 3351617), the sheet shows closure *through a
black state* — the closest true return sits near the end (#2583,
#1378) — not a loop point. Treat end states as composed, not
cycled.

**Cadence inside the scene is stepped.** Hold runs (adjacent luma
change ≤ 0.20/255): 273 (3351581, longest run 152 frames),
92 (3351617), 35 (5562642), 24 (8294856), 40 (11686434); only
7491914 is mostly continuous (4 runs). Long scenes are still built
from held cels — the hold economy of
`game-nsfw-grammar-author-held-cel-animation` at narrative scale. Local motion
candidates where present: 3 frames (3351617 r = 0.575; 5562642
r = 0.895) and 23 frames / 0.958 s (3351581, r = 0.502); two
members cleared no stable period.

**Camera.** Locked or near: 0.0% nonzero in three members;
≤ 15.3% nonzero with max shift 1–2 px in the rest (foreground-
contaminated estimate; read as near-locked).

**Sound — the cue field.** Every member carries AAC 48 kHz stereo
with detected voiced spans. Onset counts (spectral flux): 342,
286, 183, 72, 133, 168. Class mix is transient-led: mid transient
is the largest class in five of six (e.g. 238 of 286 in 3351617);
voiced/tonal onsets are a minority (28, 1, 5, 19, 0, 4) — voice
rides *spans*, SFX rides *onsets*. Voiced spans are short phrases:
mostly 0.20–0.82 s (one 8.83 s span in 8294856 is a heuristic
outlier; span detection is a band-energy/flatness heuristic, so
treat span edges as approximate). Track level: RMS −22.8 to
−37.9 dBFS.

**Cue-to-cycle relation varies — measure, don't assume.** On-cycle
members: 3351617 (median onset interval 0.107 s vs 0.125 s cycle),
5562642 (0.138 s vs 0.100 s). Not locked: 3351581 (0.192 s vs
0.958 s), 7491914 (0.384 s vs 0.100 s). 8294856 and 11686434
report median intervals (0.661 s, 0.394 s) with no stable visual
cycle to lock to.

**Image.** Four of six on dark fields (`#080808` dominant 11.96–
51.8%); line register is the heaviest in batch 2 — dark-run
medians 4, 4, 4, 6, 2, 7 px. Shading splits smooth-gradient
(3351581, 7491914, 11686434) and hard-edged/flat drawn (3351617,
5562642, 8294856).

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Block the scene narratively**: opening phase, principal beat
   (the largest state change — in the corpus it lands anywhere
   from 5.5 s to 97.4 s in; place it deliberately), mid-scene
   poses, composed end state. No loop point.
2. **Build motion from held cels** at scene scale: hold runs are
   the default connective tissue; continuous passages are the
   exception (one member of six). Long holds (tens of frames, up
   to ~150) belong at act boundaries.
3. **Keep the camera locked** or near-locked (≤ ~2 px drift).
4. **Write the sound as a neemu cue sheet** in the WS1 form — one
   row per event: onset time, frame, decay-duration proxy (12 dB
   fall or next onset), spectral class (mid transient / mid-high
   transient / voiced-tonal), centroid, flatness. Density guide
   from the corpus: ~2–5 onsets/s in active passages, transient
   classes dominant.
5. **Place voiced spans as short phrases** (0.2–0.8 s typical)
   against the picture beats; SFX onsets carry the rhythm between
   phrases. Decide per scene whether onsets sit on the local
   motion cycle or float — both are in-family; write the choice
   into the spec.
6. **End on a composed state.** If the scene fades through black,
   say so in the spec; do not present a black-state seam as a
   loop.
7. **Freeze the spec (picture + cue sheet) and double-render**
   picture; the audio render is a file for the Owner's ear, never
   played back by tooling.

## 3. Discriminators — do / don't

- **Don't** force a loop. A closed seam here is either black-state
  punctuation or an error; the family is narrative.
- **Don't** write SFX as a continuous bed: the measured tracks are
  discrete onset fields with class structure. A cue sheet with no
  classes is not this grammar.
- **Don't** treat voiced-span edges as frame-exact; the detector
  is heuristic. Score phrases to beats, not to span boundaries.
- **Don't** confuse with `game-nsfw-grammar-author-full-cadence-scenes`: that family
  forbids holds and runs a 3-frame cadence wall-to-wall; this one
  *requires* the hold economy inside the span.
- **Don't** confuse with `game-nsfw-grammar-author-dialogue-ensemble-scenes` (W-6):
  that family is 3D-rendered multi-character dialogue scenes;
  this one is drawn, single-scene, cue-field sound.

## 4. Gates

- Span 40–110 s; seam state matches the spec's declared end
  (composed / black-state), with no unplanned near-return.
- Hold-run count and longest run reported; stepped cadence
  present unless the scene is the declared continuous exception.
- Cue sheet complete in neemu form (every event: time, frame,
  decay proxy, class, centroid, flatness); onset count and class
  distribution reported against the density guide.
- Voiced spans listed with durations; phrase placement tied to
  named picture beats.
- Deterministic double-render of picture, byte-identical
  (D-1397); audio delivered as file only.

## Amendment — 2026-11-23 (stage-3 walk, ruling 2)

The still-run floor is **dropped as a gate**. The stage-3
classification evidence showed this family's admitted members
already span hold runs 273 down to 4 (the 4-run member annotated
"mostly continuous"), and the near clusters' hold counts overlap
that range with no regime gap — holds are B2-4's defining trait,
not this family's. Hold-run count is now a **recorded variation**
(annotation in the assignment record), not an admission
condition. Voice, span, and onset density remain the family's
identity. Under the widened test, clusters C-05/C-08/C-16/C-25
(33 items) and C-11/C-21/C-23 (15 items) folded in at the walk;
the §4 gate "hold-run count reported" stands as a reporting
requirement, not a threshold. Record: `~/workspace/stage3-walk-20261123/WALK.md`;
apply: APPLY.md in primo `~/.local/share/pax/favs-mass-re-20261123/`.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room — measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original voiced long-form scene with its neemu cue sheet (onset, frame, decay proxy, spectral class) and span measurements, in the commissioning production's record.
- Verification: the family's gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
