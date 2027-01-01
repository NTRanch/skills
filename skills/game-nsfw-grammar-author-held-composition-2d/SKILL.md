---
name: game-nsfw-grammar-author-held-composition-2d
description: >-
  Author original animation in the held-composition 2D grammar measured by WS1
  walk family W-7: one drawn composition is never replaced — the entire motion
  budget goes to small-amplitude secondary cycles (breathing, hair, cloth,
  blink) layered over the held drawing, at spans from a 9.2 s single-
  illustration piece to a 115.9 s slow build on one keypose family. Admitted
  standalone; the Owner explicitly declined merging it into the pose-cadence
  family. Trigger keywords: held composition, single illustration, secondary
  cycles, layered cycles, slow push-in, W-7. Do not use for pose-substitution pieces — the composition is never replaced in this grammar; drawing substitution is game-nsfw-grammar-author-drawn-pose-cadence's surface (the Owner declined merging the families).
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Held-Composition 2D — one drawing, only the small cycles move

WS2 skill for WS1 walk family **W-7 · Held-composition 2D**,
admitted standalone by the Owner at the D2 pass (2026-11-23),
with the merge into B1-1 explicitly declined. The family's
claim: the composition is the piece. Nothing is substituted,
nothing is re-posed; life comes from layered secondary cycles
running at small amplitude over a drawing that never changes.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 7386771, 6610673.
  Clearance: Owner walk rulings 4 and 14 (record:
  `~/workspace/danbooru-walk-20261123/WALK.md`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, primo `~/.local/share/pax/favs-re-ws1-20261122/`; D2 pack
  at `~/workspace/d2-eye-20261123/families/walk/`.
- Clean-room: measured grammar and method only; no source
  drawings reproduced. Estate work is original art under
  identity lock (D-1410).
- Walk measurement caveats: synthesized uniform timestamp grid;
  f0 yin heuristic; camera estimates foreground-contaminated.
  **Audio caveat specific to 7386771:** its track is near-silent
  (RMS −58.2 dBFS, peak −23.8); the walk's GAPS record states
  the track is unattributable — 213 onsets were detected at that
  level but no f0 track cleared threshold. Do not build cue
  claims on it.

## 1. The grammar (measured)

**The composition never changes.** 7386771: a drawn composition
held for 115.947 s at 60 fps (6954 frames, every one unique,
0 exact repeats, 0 hold runs at the stillness threshold — the
image is *moving*, just never re-posing). 6610673: a single
painted illustration held for 9.237 s (552 decoded frames,
551 unique).

**The motion budget goes to secondary cycles.** Both sheets say
it the same way: breathing, hair, cloth (7386771); breathing,
blink, hair sway plus a slow push-in (6610673). These are
*layered cycles over the drawing* — the cadence lives in the
tween/cycle layer, not in drawn frames.

**Cycles are slow.** 7386771 carries a 68-frame / 1.134 s local
candidate (r = 0.575) — the secondary-cycle period. 6610673
cleared no period (its cycles don't phase-lock into a single
recurrence).

**Beats are whispers.** Accent beats: 3.338–3.746 across
7386771's five listed beats in 116 s; 7.594–9.086 in 6610673's
closing passage. A slow build on a single keypose family
(7386771) accumulates intensity without ever changing the pose.

**Endpoints differ by span.** The long member is a one-shot
(seam MAE 14.264 — it ends near, not on, its opening state);
the short member ends hard (seam MAE 156.544, the walk batch's
largest) — a held illustration simply stops. Neither is built
as a loop; if an estate piece must loop, the cycles must be
phase-closed deliberately (that construction belongs to
`game-nsfw-grammar-author-seamless-micro-loops` discipline applied at cycle level).

**Camera.** 0.0% nonzero in both. The short member's slow
push-in is a scale tween on the layer, below the phase-
correlation threshold at this raster — author it as a layer
transform, not a camera move.

**Image.** Hand-drawn 2D: soft cel shading, one shadow step,
painterly background (7386771: deep-green foliage, dappled
light painted onto the figure as static shapes); single painted
illustration, soft blurred shadow edges, pastel palette with
one saturated accent (6610673). Dark-run medians 4 px and 3 px.

**Sound.** 6610673: AAC, RMS −38.8 dBFS, 30 onsets, f0 median
341 Hz, two short voiced spans at the end (7.62 + 0.15,
7.85 + 0.26). 7386771: near-silent track — treat as **no usable
audio evidence** (see §0 caveat); an estate piece in this
grammar declares its audio state (silent / ambient / scored)
rather than inheriting one.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Finish the composition first** — a complete drawing that
   can carry the whole span unaided. This is the family's real
   cost centre; budget for it.
2. **Decompose into cycle layers**: breathing, hair, cloth,
   blink — each an independent small-amplitude cycle with its
   own period (corpus reference ~1.1 s for the principal cycle);
   layers must not phase-lock into a visible machine rhythm
   unless intended.
3. **Amplitude discipline**: keep every cycle small enough that
   the accent-beat series stays whisper-scale (≤ ~4 luma over a
   long span; ≤ ~9 in a short piece's closing passage).
4. **Build, don't cut**: intensity accumulates by cycle
   amplitude/frequency drift over the span (the long member's
   slow build), never by re-posing.
5. **Optional slow push-in** as a layer scale tween on short
   pieces.
6. **Declare the endpoint**: near-return one-shot, hard stop,
   or a deliberately phase-closed loop.
7. **Freeze the spec (drawing + cycle layers) and
   double-render** (D-1397).

## 3. Discriminators — do / don't

- **Don't** substitute a pose — that single move exits into
  `game-nsfw-grammar-author-drawn-pose-cadence` (B1-1), the family the Owner
  declined to merge this into. The boundary is exact: B1-1
  changes the drawing on a grid; W-7 never changes it.
- **Don't** confuse with `game-nsfw-grammar-author-held-cel-animation` (B2-4):
  held-cel parks cels *between motion events* at scene scale;
  here there are no events — the cycles are continuous and the
  composition is singular.
- **Don't** fake stillness with repeated frames: both members
  have ~every frame unique. The drawing is held; the *render*
  never is.
- **Don't** cite 7386771's track for any SFX pattern; it is
  measured near-silent and formally unattributable.

## 4. Gates

- Composition identity across the span: one drawing (verified
  by the closest-state series — no state departs at pose scale).
- Accent-beat maximum ≤ ~9 luma; long-span builds ≤ ~4.
- Exact adjacent repeats ≈ 0 (corpus: 0 and 1).
- Cycle layers enumerated with periods in the spec; principal
  cycle ~1.1 s or declared otherwise.
- Audio state declared; no cue claims sourced from a
  near-silent track.
- Deterministic double-render, byte-identical (D-1397).


## Amendment — 2026-11-23 (stage-3 W-7 eye pass)

The stage-3 pool's 39 held W-7 proposals plus cluster C-30's 3 items
(42 total) were eye-verified by the Owner at the W-7 eye pass
(2026-11-23; record: `~/workspace/stage3-walk-20261123/WALK.md`,
sheets: `~/workspace/w7-eyepass-20261123/`): **18 admitted** to W-7,
24 rejected; C-30 did not fold in. Applied as assignments-v5
(primo `~/.local/share/pax/favs-mass-re-20261123/`, APPLY-V5.md).

Gate lesson, now standing doctrine for this family: the accent-luma
gate is known to fire on fade-from-black, slow brightness ramps,
static backlight, framing (the same video scored 2.18 wide vs 6.29
close-up), and static scene contrast (a constant ~11.7 level read as
a maximal accent). **The gate number alone admits nothing** — W-7
membership by proposal requires eye verification against the trait
(a genuine recurring accent beat), never the luma value by itself.

## Span extension evidence (added 2026-11-29)

This family's slow push-in over a held composition is
evidenced to 115.9 s. The hentai video corpus harvest
(census + mapping: `~/workspace/hypnosis-video-corpus-
20261128/STYLE-HARVEST-20261129.md`) extends the same
device to ≈260 s as a dialogue carrier — one near-still
frame held 6:10–10:30 in heartful-maman-the-animation-1 —
codified in `game-motion-extract-grammar-atlas` §14, entry
HV-2. Same grammar, longer span; the corpus record is a
visual read from paused stills, not a measurement, and
this family's admitted-member evidence is unchanged.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original held-composition piece with its layered secondary-cycle specification over the held drawing, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
