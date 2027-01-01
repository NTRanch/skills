---
name: game-nsfw-sfx-voice-ftune
description: >-
  Fine-tune a character's NSFW voice effects: shape her performed voice on the
  S0–S4 stage scale (composed, warming, aroused, peak, afterglow) by writing a
  performance sheet (per-segment level targets and dynamic-range bands, crest
  placement, floor discipline), verifying the generation seat before any take
  (model snapshot present and hashed, runtime importable, pins recorded),
  running directed continuous takes on estate-local voice routes under the
  character's locked voice of record, and accepting or re-taking by measured
  per-second RMS against the sheet — never by ear alone and never by gain-
  riding. Trigger when a character's NSFW voice effects need tuning to her
  arc, when an arc measures flat, when staging continuous takes after a sound-
  design sheet, or when the request is vague — "make her sound more into it",
  "the audio feels flat", "tune her voice". Do not use for stem assembly or
  SFW voice work — this is per-character NSFW voice-effect tuning on the S0–S4
  scale, measured against the sheet.
compatibility: Requires the estate-local voice routes of record and the character's locked voice of record; the generation seat is verified before any take (model snapshot present and hashed, runtime importable, output seat exists, pins recorded).
metadata:
  domain: art-and-media
  content_label: adult
  category: game-voice
---

# NSFW Voice Effects — fine-tune the character's voice, don't assemble the arc

Provenance: derived 2026-12-17 from the `grok-voice` plugin skills
(cursor/plugins, MIT; Eric Zakariasson / Cursor), whose capability —
building voice features on a hosted voice API — the Owner ruled
adaptable once estate routes replace the paid leg (2026-12-17
05:22 PT). Re-authored onto estate voice machinery the same day
under the NSFW derivation ruling, as `local-nsfw-voice-direction`.
The baseline's hosted xAI route does not survive: every capability
below names an estate-local route or stands as a named gap.

**Re-scope (Owner ruling 2026-12-19 06:28 PT):** renamed to
`game-nsfw-sfx-voice-ftune` and scoped to **fine-tuning NSFW voice
effects for characters**. The directing discipline below is
unchanged in substance — it is the tuning mechanism: the performance
sheet is written per character, the takes are that character's
locked voice, and acceptance is the measured fit of her voice
effects to her S0–S4 arc. Where the earlier direction framing read
as scene-level direction in the abstract, this scope governs: the
unit of work is one character's voice effects, tuned.

## 1. Plain-English version

The Prima sound work assembled arcs from admitted renders and
catalogue stems, and the Owner's ear rejected the result: "not
natural or nuanced enough." The measurement agreed — take-1's V2 arc
ran 1.41× dynamic range (steady 0.094 / surge 0.133 / lull 0.049)
against the source's 5–7×, and its floor sat ~4.7× hotter than the
reference floor, so nothing in it *could* swell. Flatness was not a
mixing miss; it was the absence of tuning. Nobody wrote the target
contour for the character's voice, so her voice never performed it.
This skill is the fine-tuning discipline: a sheet per character, a
verified seat, continuous takes, and acceptance by measurement.

## 2. The performance sheet (the tuning target)

Before any generation, the character's stage arc (S0–S4 segments,
from the owning scene skill) is written as a sheet of
**per-segment level targets** at 48 kHz mono, per-second RMS:

- **Floor discipline.** The quiet segments set the range: steady
  ≈ 0.020 ± 0.006 is the standing Prima-derived anchor. An arc whose
  floor is hot has no range left; quieter overall, louder at the
  surge — that inversion *is* the dynamic range.
- **Surge/crest bands.** Surge mean ≥ 0.100 with surge/steady
  ≥ 5.0×; crest placement is named to the second (the V1 crest at
  ~33.6 s is the standing example) with crest/early ≥ 4×.
- **Holes are defects.** No second below 0.004 inside a voiced
  segment (the take-1 V1 s22 hole at 0.0019 and s5 dip are the
  standing counterexamples); the tail decays to ≤ 0.02, never cuts.
- **No gain-riding.** The sheet is met by performance (the take) and
  whole-take constant gain only. Riding gain segment-by-segment to
  fake the contour is the assembly failure this skill replaces —
  tuning adjusts the take's direction, never the fader.

## 3. Routes (estate-local; NO-SPEND binds)

- **Locked voice of record, local TTS** — the character's admitted
  voice (Prima: Design C, D-1485) rendered by the estate-local
  Qwen3-TTS VoiceDesign route; Kokoro and the Chatterbox path serve
  characters whose voice of record lives there. Identity is locked:
  no substitute voice, no timbre processing to fake range — if the
  locked voice cannot hit the sheet's contour, that is a finding
  for the record, not a reason to change the instrument. Fine-tuning
  works on direction and take selection, never on the voice's
  identity.
- **Catalogue stems are ingredients, not the arc** — vox.* / sfx.*
  staging, profiles, and layering live in
  `game-nsfw-voice-stage-nsfw-vocalization`; this skill tunes the performed takes
  the stems support.
- **Grok / realtime leg — DESIGNED, UNVERIFIED.** Interactive and
  realtime voice features (the baseline's home ground) route, once
  verified, through the estate's Azoth/Grok-bot access; until the
  SFW grok-voice lane's route verification lands, no capability in
  this skill may claim that leg. The agent voice-note surface is a
  drafting convenience for the operator, never shipped scene audio.
- **Never** the baseline's hosted api.x.ai route or any new paid
  signup.

## 4. Seat verification (before any take, every sitting)

The 2026-12-17 audio cure found three of its four legs absent on
primo — model snapshot gone, staging seat gone, runtime gone, pins
never recorded — and correctly launched nothing. Verification is
therefore a step of this skill, not a hope:

1. Model snapshot present at its pinned revision, hash-checked.
2. Runtime importable in the env that will run (name the import).
3. Output seat exists and is writable by the lane.
4. Environment pins (model, snapshot, seed, sampling, env versions)
   written into the sitting's record *before* generation — the
   November provenance gap is the counterexample.

Any leg failing stops the sitting; the restore is its own act with
its own record (the LAUNCH.md pattern: seat, runtime, download,
model_gate PASS, wedge pre-flight, then one detached brokered job).

## 5. Takes and acceptance (the tuning loop)

- **Continuous takes** per the sheet — the performance is one pass
  per segment arc, not a stem collage. Seed discipline holds (Prima
  protocol: seed 42, pack sampling, design brief verbatim).
- **Acceptance is measured**: per-second RMS of each take against
  the sheet's bands, segment by segment. PASS / MISS per segment,
  numbers in the record.
- **One re-take lever**: a missed contour earns at most one re-render
  with a strengthened direction delta; the seed stays. A second miss
  is a finding (voice/sheet mismatch), escalated — not a loop. The
  finding is per character: her tuned sheet records what her locked
  voice can and cannot reach.
- **The Owner's ear is the final gate.** Measurement admits a take
  to the verdict set; it does not pass it. Audio files only, always:
  nothing is played aloud on any device, ever.

## 6. Boundaries

- Voice lock and admission: `game-nsfw-voice-build-voice-pipeline`. Staging
  catalogue and layering: `game-nsfw-voice-stage-nsfw-vocalization`. Faces and stage
  display: `game-nsfw-face-specify-nsfw-face-states`. This skill owns only the
  fine-tune loop for NSFW character voice effects: sheet → verified
  seat → takes → measured acceptance.
- Aria discipline binds throughout: synthetic per-character voices,
  no real-person cloning, ever.
- §3 status of the title governs whether the scene may be voiced at
  all; this skill never widens it.

## Guardrails

- Preconditions: the performance sheet is written (per-segment level targets, dynamic-range bands, crest placement, floor discipline) and the seat verification has passed in this sitting.
- Forbidden: accepting a take by ear alone; gain-riding a flat take into shape; tuning on an unverified seat; swapping the character's locked voice mid-tuning — a swap is a fresh admission under the pipeline skill.
- Stop conditions: seat verification fails, or a take cannot measure on the sheet after the directed re-takes — the tuning stops with the measured gap recorded.
- Owner escalation: voice swaps or re-admissions, and the Owner's-ear verdict on a tuned arc, are the Owner's acts.

## Outputs

- Artefacts and homes: the performance sheet and the accepted takes with their per-second RMS readings against the sheet, in the commissioning production's audio staging.
- Verification: acceptance is by measured per-second RMS against the sheet's targets and bands — never by ear alone and never by gain-riding.
- Failure output: a rejected take is recorded with its measured deviation from the sheet — it is re-taken directed, not level-patched.
