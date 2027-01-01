---
name: game-nsfw-grammar-author-full-cadence-scenes
description: >-
  Author original animation in the full-cadence grammar measured by WS1 family
  B2-5: motion on essentially every frame — 0–4 measured hold runs per piece,
  near-zero exact repeats — usually over a 3-frame local cycle, at spans from
  8.0 s one-shots to a 51.3 s exactly-closing loop. Sound ranges from dense onset
  fields to a digitally silent track. Use when a scene must never park.
  Trigger keywords: full cadence, no holds, continuous motion, 3-frame cycle,
  one-shot, B2-5. Do not use for economical or held animation — nothing parks in this grammar; the hold economy is game-nsfw-grammar-author-held-cel-animation's surface.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Full-Cadence Scenes — the frame never parks

WS2 skill for WS1 family **B2-5 · Full-cadence scenes**, admitted
by the Owner at the D2 pass (2026-11-23). The family's claim is
the negative of the held-cel grammar: nothing is held, ever.
Cadence is continuous, and structure comes from the local cycle
and from whether the span closes.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 10913701, 11094078,
  3842459, 4985424, 5283101, 6384168, 6598357, 7666234.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-batch2-20261123/`; family document
  `FAMILY-full-cadence.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch2/`.
- Clean-room: measured grammar and method only. Original estate
  work only.
- Provenance note: the family document's period count ("six of
  eight") is a gloss; the sheets govern — seven of eight members
  carry a 3-frame local candidate (r = 0.511–0.919) and one
  (10913701) carries none.

## 1. The grammar (measured)

**No holds.** Measured hold runs per member: 2, 0, 0, 0, 1, 4, 2,
1 — against hundreds-to-thousands of frames. Exact adjacent
repeats: 0 in six members; 38 of 1840 in 6598357 (≈ 2%, its
opening state) is the family maximum. Unique images ≈ frame
counts throughout.

**The 3-frame local cycle.** Seven of eight members autocorrelate
at 3 frames: 0.100 s at 30 fps (11094078 r = 0.511; 3842459
r = 0.919; 4985424 r = 0.836; 5283101 r = 0.760), 0.050 s at 60 fps
(6384168 r = 0.914; 6598357 r = 0.902), and 7666234 in image time
(r = 0.619, a 68-image GIF). 10913701 — a one-shot — has no stable
period: continuous cadence does not require the cycle, but the
cycle is the family's default clock.

**Structure is closure, chosen per piece.** Loopers: 4985424
closes near-exactly over 51.333 s (seam MAE 0.070 — the batch's
most exact long closure); 6598357 closes at 2.402. One-shots:
10913701 (seam MAE 49.922) and 6384168 (MAE 150.619, the largest
in the batch) run continuous cadence to a terminal state that
shares nothing with the opening. 7666234's GIF delays carry the
structure: 80–90 ms working images, four 500 ms beats, one
2.000 s terminal hold.

**Camera** locked (0.0% nonzero) in six of eight; ≤ 6.7% nonzero,
max 1 px, in the rest.

**Sound spans the full range.** Dense onset fields (10913701: 72
onsets, median interval 0.139 s; 4985424: 108; 6598357: 64),
sparse (6384168: 22; 11094078: 28, onsets measured on the cycle),
none (7666234, no stream), and the control case: **5283101's AAC
track is digital silence** — RMS and peak at the −240 dBFS floor,
0 onsets. A full-cadence piece may carry a null track; the
grammar does not require sound, and a silent track must be
declared, not filled.

**Image.** No single register: dark fields (10913701, 4985424,
6598357, 7666234 — the last with 100% single-bin edges), warm
fields (11094078, 3842459, 5283101), one dark dispersed palette
(6384168). Dark-run medians 2–4 px. Shading splits smooth
gradient and hard-edged drawn. Timing, not shading, defines the
family.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Set the clock**: a 3-frame local cycle at the delivery rate
   (or declare the one-shot exception: no cycle, continuous
   cadence only).
2. **Forbid holds in the spec**: every frame changes; the hold-run
   count is a gate metric (target 0–4 per piece, none structural).
   Stillness, if wanted, is another family's grammar.
3. **Declare the structure**: exact/near loop (author the terminal
   state as the opening state), one-shot (terminal state free),
   or image-timed GIF structure (working delays + scored long
   exposures, family reference 500 ms beats and a 2 s terminal).
4. **Beats are amplitude, not pauses**: the principal beat is the
   largest state change inside continuous motion (corpus luma
   peaks 4.104–57.206).
5. **Sound by declaration**: dense onset field in neemu cue form,
   sparse commentary, no stream, or a declared null track. Never
   ship an accidental silent track — 5283101's is a *choice* the
   sheet can prove (−240 dBFS floor); yours must be too.
6. **Camera locked.**
7. **Freeze the spec and double-render.**

## 3. Discriminators — do / don't

- **Don't** park a pose for emphasis — that single move exits the
  family into `game-nsfw-grammar-author-held-cel-animation`. Emphasis here is a
  larger step inside the cadence.
- **Don't** confuse with `game-nsfw-grammar-author-seamless-micro-loops` (B2-2): the
  micro-loop's whole span *is* one cycle and closes at ≤ ~2 MAE
  over 3–10 s; a full-cadence loop sustains the 3-frame cycle
  across narrative spans (up to 51.3 s) and a full-cadence
  one-shot does not close at all.
- **Don't** invent SFX for a null-track piece, and don't "fix" a
  −240 dBFS track in QC — verify it was declared.
- **Don't** read the 3-frame cycle as a hold pattern: adjacent
  frames differ; the cycle is phase, not repetition (exact
  repeats ≈ 0).

## 4. Gates

- Hold-run count ≤ 4 and no run structural; exact-repeat share
  ≤ ~2%.
- Autocorrelation: 3-frame candidate present (r reported), or the
  one-shot exception declared.
- Seam MAE matches the declared structure (loop ≲ 2.5; one-shot
  exempt, declared).
- Audio state declared one of: cue-sheeted field / sparse / none
  / null track; a null track measures at the −240 dBFS floor.
- Deterministic double-render, byte-identical (D-1397).

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original full-cadence scene with its hold-run and repeat-share measurements, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
