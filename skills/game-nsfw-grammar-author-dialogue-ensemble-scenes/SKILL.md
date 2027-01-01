---
name: game-nsfw-grammar-author-dialogue-ensemble-scenes
description: >-
  Author original animation in the dialogue-ensemble grammar measured by WS1
  walk family W-6: 3D ensemble scenes where a shared framing is held and speech
  beats are carried by head turns, expression swaps, and reaction timing across
  the lineup — body motion stays small, in-scene text cards appear as physical
  props, and both measured scenes close near-seamlessly (seam MAE 0.193 and
  1.575). Use for dialogue-led ensemble scenes that must loop. Trigger keywords:
  dialogue ensemble, reaction timing, expression swap, text cards, ensemble
  loop, W-6. Do not use for solo or monologue scenes, or for dialogue carried by cuts — reaction timing across a shared framing is this grammar; a single-figure piece belongs to another family.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Dialogue Ensemble Scenes — the reaction is the edit

WS2 skill for WS1 walk family **W-6 · Dialogue-ensemble
scenes**, admitted by the Owner at the D2 pass (2026-11-23).
The family's claim: in a dialogue scene the cut is replaced by
the *reaction*. Figures share one framing; speech lands as head
turns and expression swaps passed around the lineup, and the
scene is built to loop so the conversation can run indefinitely.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 8688191, 12464192 — one
  production hand, one original cast. Clearance: Owner walk
  ruling 23 and its creator-context extension (record:
  `~/workspace/danbooru-walk-20261123/WALK.md`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, primo `~/.local/share/pax/favs-re-ws1-20261122/`; D2 pack
  at `~/workspace/d2-eye-20261123/families/walk/`.
- Clean-room: measured grammar and method only; no dialogue
  content, cast designs, or sets reproduced. Estate work uses
  estate casts; all shipped text is English (D-472).
- Walk measurement caveats: synthesized uniform timestamp grid;
  f0 yin heuristic, voice/music not separated; camera estimates
  foreground-contaminated.

## 1. The grammar (measured)

**One shared framing, small body motion.** 8688191 (83.093 s,
60 fps): three seated figures hold a shared framing for the
whole span; the sheet's construction note is the grammar in one
line — "speech beats are carried by head turns, expression swaps
and graphic text cards; body motion is small and the edit rhythm
comes from reaction timing across the lineup." 12464192
(29.355 s, 60 fps, 2560 × 1440 — the batch's highest-resolution
item) runs the same production grammar at short span: "reaction-
led beats over sustained framings."

**Both scenes close.** Seam MAE 0.193 (8688191) and 1.575
(12464192); in both, the endpoint is itself the closest state to
the opening. The ensemble returns to its starting arrangement —
a conversation loop, not a scene with an ending. 8688191's only
hold run is its closing one (33 f / 0.551 s at #4946–#4978): the
lineup settles back into the opening arrangement and parks
briefly at the seam.

**Reaction cadence is slow.** Local candidates: 30 f / 0.501 s
(r = 0.774) and 96 f / 1.603 s (r = 0.68) — an order slower than
the action families' phrase clocks, matching speech-turn
spacing.

**Accent beats are tiny — until one isn't.** 12464192's single
listed beat: 2.676 luma. 8688191 runs quiet (8.568, 8.601) until
a late cluster at 74.565 s (42.604) — a single full-size event
deep in the span, readable precisely because everything before
it was reaction-scale.

**Text is diegetic.** In-scene text cards are rendered as
physical props in the set, not overlays. (Estate transfer: card
text is authored English, D-472.)

**Sound is dialogue-shaped.** Voiced spans in 12464192 run
0.21–2.05 s — speech-phrase lengths, against the 0.11–0.3 s
phrases typical of the action families; 8688191 lists dense
short spans (0.13–0.70 s in the listed head) under a 187-onset
field. Onsets: 187 vs 34 — the short scene is far sparser.
f0 medians 246 / 233 Hz (heuristic; voice and music not
separated, and an independent music stem is unconfirmed).

**Image.** Warm interior with bunting and soft orange light
(8688191); flat-shaded outfit graphics against a detailed room;
dark-run medians 7 px and 4 px — heavier than the other 3D walk
families, from the detailed sets.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Stage the lineup**: one shared framing, all speakers in
   frame, arranged so a head turn reads across the group.
   Camera locked (12464192 measures 0.0% nonzero; 8688191's
   17.8% estimate is foreground-contaminated against a sheet
   that describes a held framing — verify visually, trust the
   framing).
2. **Score speech as reactions**: each line is a beat chain —
   speaker's head/expression move, then reactions ripple across
   the lineup with timed offsets. The reaction offsets *are*
   the edit rhythm; write them into the spec.
3. **Keep bodies small**: below reaction scale, bodies stay;
   reserve one full-size event per long scene at most (corpus:
   one, at 74.6 s of 83.1 s).
4. **Close the loop**: the final beat returns the lineup to the
   opening arrangement; a short closing park (≤ ~0.55 s) at the
   seam is the measured shape.
5. **Text cards as props**: any in-scene text is a physical
   object in the set, authored, English.
6. **Sound**: voiced phrases at speech lengths (0.2–2.0 s);
   cue field in neemu form; no stem claims.
7. **Freeze and double-render**; verify the seam across two
   iterations (D-1397).

## 3. Discriminators — do / don't

- **Don't** cut away for dialogue coverage — the shared framing
  is the grammar; coverage cuts route to W-4's architecture.
- **Don't** animate bodies at action scale: a scene whose
  figures gesture continuously has left the family (and its
  reaction beats stop reading).
- **Don't** confuse with `game-nsfw-grammar-author-voiced-long-form-scenes` (B2-3):
  those are drawn, single-scene narratives that do not close;
  these are 3D ensembles that loop by construction.
- **Don't** overlay text: cards are props or they are absent.

## 4. Gates

- Seam MAE ≤ ~1.6 with endpoint as closest state; closing park
  ≤ ~0.6 s if present.
- Beat table: reaction-scale beats (≤ ~9 luma) except at most
  one declared full-size event per long scene.
- Local candidate in the reaction range (0.5–1.6 s) or declared
  aperiodic with reaction offsets still scored in the spec.
- Voiced-span lengths reported; speech-length spans present.
- Deterministic double-render, byte-identical (D-1397).

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original dialogue-ensemble scene with its reaction-beat and seam measurements, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
