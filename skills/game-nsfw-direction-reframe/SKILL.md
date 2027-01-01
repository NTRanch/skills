---
name: game-nsfw-direction-reframe
description: >-
  Translate plain-language direction for an NSFW build into the estate's
  expert vocabulary, then rewrite the direction in those terms: start
  from the operator's own words and the artefact in front of them, teach
  8–12 terms drawn only from estate taxonomies of record (the face-state
  channels and named states, the S0–S4 stage scale, the kink-mechanism
  catalogue, full-body motion channels, contact anchors, the vox
  catalogue), each ranked by how much it changes what gets built, then
  rewrite the direction so a lane can spec against it. Trigger when
  direction for an adult scene, face, voice, or mechanic arrives vague
  or in lay terms — "barely any movement", "the face is wrong", "make
  her sound more into it", "more like the source" — or before any NSFW
  brief is frozen into a spec. Do not use for SFW direction or plain bug reports.
compatibility: Requires the estate taxonomies of record (face-state channels and named states, the S0–S4 stage scale, the kink-mechanism catalogue, full-body motion channels, contact anchors, the vox catalogue); no external tooling.
metadata:
  domain: writing
  content_label: adult
  category: animation-motion
---

# NSFW Reframe — teach the words, then rewrite the direction

Provenance: derived 2026-12-17 from the `reframe` skill in Lauren
Tan's pstack (MIT, Copyright (c) 2026 Lauren Tan; cursor/plugins),
re-authored onto the estate's NSFW taxonomies under the Owner's
2026-12-17 derivation ruling. The baseline is domain-neutral; nothing
of its text survives except the move itself — supply the words, then
rewrite — because the estate's gap is not the move, it is that NSFW
direction kept arriving without the words the build actually keys on.

## 1. Plain-English version

You can only spec what you can name. The Prima production failure of
2026-12-17 was a naming failure before it was an animation failure:
the direction named the act, so the frozen specs keyed two arm chains
and left legs, pelvis, spine, and head as constants — and the Owner's
verdict ("barely any actual movement") had to be reverse-translated
into spec channels by a cure lane after the renders were already
burned. This skill performs that translation *before* the build:
take the operator's plain words, teach the estate terms that name
what they are pointing at, and hand back a rewritten direction a lane
can freeze into a spec without inventing scope.

## 2. The move

1. **Start from the operator's own material** — their words verbatim,
   the reference clip/still, the current artefact. Never from a
   summary of their words; the lay phrasing carries the intent the
   rewrite must preserve.
2. **Teach 8–12 terms, ranked by consequence.** For each term: the
   word, one plain sentence of meaning, the part of the operator's
   direction it names, and what it lets them ask for that they could
   not ask for before. Rank by how much the term changes what gets
   built, not by sophistication.
3. **Rewrite the direction with the new words.** The rewrite is the
   deliverable: a direction in which every load-bearing noun and
   verb is an estate term of record, ready to become spec channels,
   stage segments, or verdict criteria.
4. **Read-back check.** The operator confirms the rewrite still says
   what they meant. A rewrite that drifts from intent is a failed
   reframe, however expert it sounds.

## 3. The term banks (only sources allowed)

Every term taught must exist in an estate taxonomy of record. Do not
invent vocabulary, borrow from fan wikis, or import the baseline's
game-design bank — an estate term is one a gate can measure.

- **Faces** — the eight channels (lids, iris, pupils, brows, mouth,
  surface, fluid, gaze) and the named states of
  `game-nsfw-face-specify-nsfw-face-states` / `game-nsfw-face-author-ahegao-scenes` (iki-gao,
  ahegao, mesugao, trance, …), each with numeric bands.
- **Stage** — the shared S0–S4 scale (composed, warming, aroused,
  peak, afterglow) that drives face, body, voice, and SFX together
  (`game-nsfw-voice-stage-nsfw-vocalization`, `game-nsfw-face-author-ahegao-scenes`).
- **Motion** — full-body channel names: pelvis (bob/pitch/roll/sway),
  spine, chest, head (nod/tilt/turn), shoulders, thighs, shins, feet,
  plus the hands/device channels — the channel set spec-v3 of the
  Prima motion cure enumerates — and the fluidity tiers F1–F4.
- **Contact** — declared anchor relations and the two-body vocabulary
  of `game-nsfw-scene-author-nsfw-intimate-scenes` (contact is authored, never
  physics-hoped).
- **Mechanisms** — the kink catalogue's mechanism IDs and four-axis
  classification (`game-mechanics-design-kink-systems`): induction form, trigger
  type, wakener, progression shape.
- **Voice** — the vox.* / sfx.* catalogue entries and the
  dynamic-range vocabulary of the audio cure: floor, steady, surge,
  crest, per-segment RMS bands (`game-nsfw-sfx-voice-ftune`).

## 4. The standing example

"Barely any movement, like the source" reframes to: *the source's
flow census reads pelvis+hands ×4.2, legs ×3.1–4.7, torso ×2.7 over
ours; spec the pelvis, spine, head, thigh, shin, and foot channels
phase-lagged to the stroke cycle under the frozen energy envelope,
acceptance band 0.8×–1.25× of source per region.* The first sentence
is a verdict; the second is a build. This skill exists to turn the
first into the second before the render, not after.

## 5. Boundaries and gates

- **No term without a gate.** If a word names nothing the estate can
  measure or key, it is decoration — leave it out.
- **§3 and canon are not reframed.** A rewrite that would change a
  work's §3 posture, a character's canon, or identity never rides
  through as vocabulary; it stops and goes to the Owner as a decision.
- **The rewrite is a brief input, not a spec.** Freezing is D-1397
  discipline in the owning workflow skill; this skill ends at a
  direction that *can* be frozen without scope invention.
- **One authority per vocabulary.** Terms are cited from their owning
  skills above; if a needed concept has no estate term, name the gap
  — that naming is itself a deliverable (it is how RD-1, the missing
  finger chain, stayed visible instead of being silently specced
  around).

## Guardrails

- Preconditions: the operator's own words and the artefact in front of them are identified, and the direction concerns an NSFW build (scene, face, voice, or mechanic).
- Forbidden: inventing vocabulary outside the term banks of record; reframing canon or a §3 determination (direction language never re-opens either); teaching terms the artefact does not call for.
- Stop conditions: no term bank covers the direction — the gap is named rather than filled with invented vocabulary.
- Owner escalation: canon and §3 questions raised by a reframe go to the Owner; this skill rewrites direction only.

## Outputs

- Artefacts and homes: the rewritten direction in estate expert vocabulary, with the 8–12 taught terms ranked by how much they change what gets built, recorded in the commissioning brief/record.
- Verification: every taught term traces to a taxonomy of record (§3 term banks are the only sources allowed), checked against the standing example's shape (§4).
- Failure output: an uncoverable direction is reported as a named taxonomy gap — no term is invented to cover it.
