---
name: game-nsfw-voice-stage-nsfw-vocalization
description: >-
  Stage an adult-lane character's voice and scene SFX on the shared S0–S4
  scale (composed, warming, aroused, peak, afterglow) that also drives her
  face and rig: the vox.* sound catalogue (49 entries: breath, gasp, moan,
  orgasm, afterglow, edge, affect, verbal) and the sfx.* bank (35 entries)
  under stage coverage, the vocal-profile tuning curves (pitch centre,
  register, breathiness, tempo law, intensity curve, crest type) applied as
  delivery deltas, the locked render protocol, and the six vox × sfx layering
  rules. Use when staging vocalization for a Strobe, Torogao, Hands-On, or
  MoonDeep scene, authoring vox cues or SFX stage curves, or building a
  character's vocalization library. Trigger keywords: vocalization, vox, moan
  staging, stage-graded vocal, SFX stage curves, vocal profile, intensity
  curve. Do not use for voice admission (that is the voice-pipeline skill),
  for face specification (the face-states skill), or for SFW scenes — this
  skill stages adult-lane vocalization on the S0–S4 scale.
compatibility: Requires the estate workspace on hatch — references/VOCALIZATION-STAGING.md in this skill (the full operational surface) and its sources of record, the torogao-vocalization taxonomy and tuning files and the kama-programme profiles.
metadata:
  domain: art-and-media
  content_label: adult
  category: audio-voice
---

# NSFW Vocalization — S0–S4 staging of voice and SFX

The sound half of the stage scale. Split out of
`game-nsfw-face-specify-nsfw-face-states` §6 by Owner ruling (2026-12-16) — the
material moved, it was not rewritten; the faces stayed there,
the staging of voice and SFX lives here.

**Scope wall: NTRanch / adult lane only** — Strobe, Torogao,
Hands-On, MoonDeep cast work. Never all-ages or Qompass-side
work.

## 1. One stage parameter drives the scene

The companion skill's faces (`game-nsfw-face-specify-nsfw-face-states` §§1–3)
are staged on PROFILES.md's shared scale — **S0** composed ·
**S1** warming · **S2** aroused · **S3** peak · **S4**
afterglow — and the same stage parameter drives the scene's
voice and SFX. A scene whose face is at one stage and whose
voice is at another is a defect.

## 2. The operational surface

The full surface lives in `references/VOCALIZATION-STAGING.md`:
stage definitions with their rig beats; the stage→sound
coverage map over the `vox.*` catalogue (49 entries: breath,
gasp, moan, orgasm, afterglow, edge, affect, verbal) and the
`sfx.*` bank (35 entries); the vocal-profile parameter table
(`reference`, `pitch_centre`, `register`, `breathiness`,
`tempo_law`, `intensity_curve`, `crest_type`, `signature`,
`off_register`, `verbal_register`, `sampling`) with stage
travel applied through delivery deltas, never engine knobs;
the render protocol (locked brief + per-entry delta + phonetic
text, seed 42 re-seeded per entry, manifest-or-it-doesn't-exist,
measurement-only QC, Owner's ear admits); the SFX stage curves
for the parameterized layers (friction tempo/wetness, impact
force grades, heartbeat rate grade, toy-motor steps, fluid
layers); the six vox × sfx layering rules (one clock, the
impact pair, occupied-mouth, gain staging, fluid one-shots,
crest-selected pairing); and the dual authoring surface (the
code parameter block + the four-sentence human direction).

Sources of record:
`~/workspace/torogao-vocalization-20261127/TAXONOMY.md`,
`TAXONOMY-SFX.md`, and `TUNING.md`; the stage scale is
`~/workspace/kama-programme-20261126/PROFILES.md`. Per-girl
profile values and examples stay in those NTRanch-side records
(Bloch: mechanism lands here, content does not). Voice *lock
and admission* remain game-nsfw-voice-build-voice-pipeline's surface; this
skill governs how an admitted (or candidate) voice is
*staged* in a scene.

## Guardrails

- Preconditions: the character's vocal profile is read from the sources of record, the scene's stage arc (S0–S4) is set, and the voice in play is the character's locked, admitted voice.
- Forbidden: staging a vocalization the profile's stage coverage does not carry; breaking the six vox × sfx layering rules to force an effect; re-tuning the profile per-scene instead of in its home; using an unadmitted or swapped voice without its fresh admission.
- Stop conditions: a cue's stage sits outside the catalogue's coverage for that entry, or the layering cannot be satisfied — the cue is re-authored at a covered stage, not forced.
- Owner escalation: vocal-profile changes, new catalogue entries, and judged ear verdicts on a staged scene are the Owner's acts.

## Outputs

- Artefacts and homes: the staged vocalization for the scene: vox cues and SFX stage curves on the shared S0–S4 parameter, with the profile deltas applied, in the commissioning production's scene record.
- Verification: every cue checks against the vox/sfx catalogues' stage coverage and the six layering rules, and the stage parameter agrees with the face and rig state it shares the scale with.
- Failure output: an uncoverable or rule-breaking cue is recorded with its stage and rule — the scene is re-staged, not passed on resemblance.
