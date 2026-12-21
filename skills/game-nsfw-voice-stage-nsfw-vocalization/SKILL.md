---
name: game-nsfw-voice-stage-nsfw-vocalization
description: >-
  Stage an adult-pass character's voice and scene SFX on the shared
  S0–S4 scale (composed, warming, aroused, peak, afterglow) that also
  drives her face and rig: the vox.* sound catalogue (49 entries:
  breath, gasp, moan, orgasm, afterglow, edge, affect, verbal) and
  the sfx.* bank (35 entries) under stage coverage, the vocal-profile
  tuning curves (pitch centre, register, breathiness, tempo law,
  intensity curve, crest type) applied as delivery deltas, the
  locked render protocol, and the six vox × sfx layering rules. Use
  when staging vocalization for a Strobe, Torogao, Hands-On, or
  MoonDeep scene, authoring vox cues or SFX stage curves, or
  building a character's vocalization library. Voice lock and
  admission live in game-nsfw-voice-build-voice-pipeline; faces in
  game-nsfw-face-specify-nsfw-face-states. Trigger keywords: vocalization, vox, moan
  staging, stage-graded vocal, SFX stage curves, vocal profile,
  intensity curve.
---

# NSFW Vocalization — S0–S4 staging of voice and SFX

The sound half of the stage scale. Split out of
`game-nsfw-face-specify-nsfw-face-states` §6 by user ruling (2026-12-16) — the
material moved, it was not rewritten; the faces stayed there,
the staging of voice and SFX lives here.

**Scope wall: NTRanch / adult pass only** — Strobe, Torogao,
Hands-On, MoonDeep cast work. Never all-ages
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
measurement-only QC, user's ear admits); the SFX stage curves
for the parameterized layers (friction tempo/wetness, impact
force grades, heartbeat rate grade, toy-motor steps, fluid
layers); the six vox × sfx layering rules (one clock, the
impact pair, occupied-mouth, gain staging, fluid one-shots,
crest-selected pairing); and the dual authoring surface (the
code parameter block + the four-sentence human direction).

Sources :
`records/`,
`TAXONOMY-SFX.md`, and `TUNING.md`; the stage scale is
`records/`. Per-girl
profile values and examples stay in those NTRanch-side records
(: mechanism lands here, content does not). Voice *lock
and admission* remain game-nsfw-voice-build-voice-pipeline's surface; this
skill governs how an admitted (or candidate) voice is
*staged* in a scene.
