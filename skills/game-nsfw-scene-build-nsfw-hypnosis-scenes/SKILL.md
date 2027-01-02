---
name: game-nsfw-scene-build-nsfw-hypnosis-scenes
description: >-
  Build a hypnosis scene, session, or title mechanic from the estate's
  RE lessons on the §3-CLEARED titles: compositional suggestion grammar,
  flat drama state, function-specific app induction, trigger/wakener
  primitives, trance displayed through eye/face state, the stable
  session block architecture, SSB-AM layered audio under Addition D,
  and mesmer's consent architecture as a mechanism; gates are the §3
  determination, null-calibrated verification, and the consent spine.
  Trigger when authoring a hypnosis scene or session, porting a
  hypnosis app's mechanics, designing trance/suggestion systems, or
  when the request is vague — "make a hypnosis scene", "how does the
  app put her under", "add a trigger". Do not use for a non-hypnosis scene, an SFW scene, or any study of an UNDETERMINED or EXCLUDED title — §3 status governs what may be studied and it fails closed.
compatibility: Requires the estate installs of record on primo — torogao, mesmer with its consent architecture, and the session tooling the form calls for; the mesmer data home is the primo XDG home of record.
metadata:
  domain: game-development
  content_label: adult
  category: animation-motion
---

# NSFW Hypnosis Scenes — suggestion as system, trance as display

## 1. Plain-English version

The studied hypnosis games implement suggestion as *systems*: a
compositional choice grammar writing flat state, app functions with
their own rule sets, triggers as data, and trance shown on the face —
never narrated. This skill routes hypnosis work through those measured
lessons and the estate's session architecture (torogao-session/2,
mesmer canon, hypno-technique), under two hard spines: §3 status
governs what may be studied, and the consent architecture (wakener,
aftercare, revocation) is part of the mechanism, not a disclaimer.
Done means the scene/session exists as estate data with its state
model, triggers, and emergence authored — and its verification run.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| TITLE / SOURCE | the studied title, §3 status checked first | Hypnosis App 2 (CLEARED) |
| FORM | scene / session audio / app mechanic / title loop | app mechanic |
| SUBJECT STATE MODEL | flat flags vs gauge — per the source's evidence | flat small-int (Hypnosis2) |
| CONSENT PROFILE | the mesmer profile the work ships under | ceiling, grants, expiry |

## 3. Stage table

| Stage | Artefact | When |
|---|---|---|
| §3 + evidence check | the determination of record for the source | always first, fail closed |
| Model the system | state model + suggestion grammar notes | porting a title's mechanic |
| Author the session/scene | torogao-session/2 blocks / drama spec / mesmer canon | building new work |
| Audio layer | layered stems under Addition D | the work has a track |
| Verify | decode-verify + null calibration (audio); census (scene) | before done is claimed |

## 4. The gate stack

1. **§3 determination** — CLEARED titles only for extraction-grain
   work (Modification App, Hypnosis App 1/2, Loop Train of record);
   UNDETERMINED/EXCLUDED material is not studied. Hypnosis App 1
   carries the estate carve-out: no Pax-lane extraction despite its
   CLEARED ruling.
2. **Consent spine** — every session closes with emergence +
   aftercare; every installed trigger registers its removal procedure
   at installation; mesmer's `decide()` envelope is fail-closed
   (`MESMER-DISCLOSURE-FAILED`, no widening in session, total
   revocation). Route: mesmer `~/.local/opt/mesmer/bin/mesmer` (socket
   `$XDG_RUNTIME_DIR/mesmer.sock`, data `MESMER_DATA_DIR` /
   `MESMER_STATE_DIR`, homes at primo `~/.local/share/mesmer`).
3. **Null-calibrated verification** — a hidden audio layer must beat
   the bed-only null through the identical decode pipeline (T11);
   corroboration outranks signal.
4. **Copyright spine** — corpus texts are study material only: never
   reproduced, shipped, or fed to generation; affirmation sets are
   estate-original, versioned, with provenance.

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): torogao
`~/.local/opt/torogao/bin/torogao` (session/clip surface, `subliminal.rs`
converters in torogao-cli), mesmer `~/.local/opt/mesmer/bin/mesmer` (15
tools, socket-activated), neemu `~/.local/opt/neemu/bin/neemu` (extraction of
screened works), bespoke `~/.local/opt/bespoke/bin/bespoke` (census +
`skill-verify` for this lane).

- **Suggestion grammar is compositional: [verb] × [target] ×
  [domain].** Hypnosis2's app choices combine Control / Force-to-obey
  / Make-horny / Change-morals / Block-perception / memory-wipe
  against named targets; the effect lives in what later conditionals
  read back, not in the option line. Route: drama authors effects as
  choice + state-write, never text payload. (hypnosis2-re-20261201/
  RECORD.md §3.4, 2026-12-01.)
- **Drama state is a flat small-int store, and absence is the
  finding.** No stacking, decay, or thresholds exist in Hypnosis2's
  drama layer (296 commands / 33 scripts): alteration state is
  enum-valued. Do not invent gauges for a remake spec; the estate
  remake deliberately diverges to named flags, frozen as estate
  design. (hypnosis2-re-20261201/FATHOM-RECORD.md §§4–4.3.)
- **Scene scripting is a fixed-shape command list + separate text**
  (command records + 5-language line files + keyed timeline/audio/
  texture pairs); choice menus are their own files. Frozen as
  `hypnosis2-drama-format/1` — unresolved keys refuse by name.
  Command semantics from corpus alone are INFERRED, never RECOVERED
  (the IL2CPP dispatch side is metadata-transformed; the Ghidra
  promotion path is named, landed as dated addenda).
  (RECORD.md §3.2 + FREEZE-T4, 2026-12-01.)
- **Coition staging is data-driven record streams, paired per rig**
  (MemoryPack record streams naming scene, voice file, LipSync asset,
  line text; clips exist once per participating rig; voice↔lipsync
  pairing is data). Route: torogao clip-library playback keyed by
  (character, scene, action). (RECORD.md §3.3.)
- **Animation form:** 60 fps muscle clips, loop for action cycles /
  one-shot for climax transitions, per-mode AvatarMasks, Animancer
  playback (not Animator), clip-based expression + 1:1 uLipSync
  pairing; cloth is simulation. The estate spring/secondary layer is
  authored on top — extracted curves lack it. (RECORD.md §§3.5–3.7.)
- **Leveled path graph as progression** (Modification App): Mind
  Control is one leveled path among body paths, each with a dedicated
  minigame and specials; subject face driven to a dedicated HYPNO
  state. Route: the `torogao-modapp` phone-hub skeleton (story DAG,
  gated menus, day clock, TP economy) over placeholder data — build
  proof BLOCKED on L-4 lowering + L-2 audio decode, named not hidden.
  (extraction-programme-20261209/determinations/B2.29, 2026-12-11;
  build-proof-20261216/modification-app/RESULT.md.)
- **App induction is function-specific, never generic** — named
  subsystems with their own rule sets (show screen ≥3 s; CLEAR ≥3 s
  to undo; daily-use gate + reset are part of the mechanic). Full
  treatment in `game-mechanics-design-kink-systems` §5 (catalogue
  `mech-app-mediated-induction`).
- **Day/night split induction** (Hypnosis App 1): waking investigation
  feeds dream-state commands — the two-phase loop is the portable
  structure; extraction-grain mechanics do not exist for this title
  (carve-out). (determinations/B2.26, 2026-12-11.)
- **Triggers and the wakener are separate primitives** — word,
  resonance, in-place repurposing, and the wakener's three states;
  full treatment in `game-mechanics-design-kink-systems` §5.
- **Trance is displayed, not narrated.** Eye-dialect grammar from
  3,375 screened posts: state is carried by one eye token + the
  premise pair, never state-nouns (`@_@` 18.1%, heart pupils 15.8%,
  empty eyes 8.5%); in video, control can ride solely on a face-state
  arc + diegetic gauge (HV-3 reaction-cut, HV-4 X-ray insert, HV-5
  face arc, HV-6 push-in). Animation holds the eye state and adds
  micro-motion (tremble/sway); pendulum/coin are the evidenced loops.
  Siblings: `game-nsfw-face-specify-nsfw-face-states` (eye/face codes),
  `game-motion-extract-grammar-atlas` §14, `game-corpus-build-doujin` (screen
  + extraction workflow).
- **Session architecture is a stable block sequence:** setup →
  induction → deepener (counted descent; fractionation and permissive
  countdowns are the evidenced variants) → suggestion body → trigger
  installation → emergence; depth checked by self-report, never
  assumed. Sibling: `game-nsfw-voice-author-hypno-technique` §3 T6 owns the craft
  layer (pacing/leading, nominalization, tone-as-meta-message,
  fixation = tracked motion → fatigue, not spirals).
- **SSB-AM subliminal encoding, parameterised** (band-limit
  300–3,000 Hz, carrier 14–20 kHz clamped, sideband isolation, limiter
  0.8) + layered-track construction (narration / hidden layer / drone
  / bed as separable stems; editions are layer-subset mixes) under
  Addition D (seeded deterministic render, 48 kHz, −16 LUFS,
  subliminal depth specified as `levelDb < 0` only, refusals named).
  Landed in torogao (`subliminal-encode/1`, `subliminal-decode-verify/1`
  — decode is a gate, never shipped). Sibling: `game-nsfw-voice-author-hypno-technique`
  T1–T11. (hypno-technique SKILL.md, landed 2026-11-02.)
- **Audio stratum measurement:** mechanism beats are first-class SFX
  entries — the M1–M8 silent, file-only battery on a 10 s grid,
  synthetic positive control first. Sibling: torori
  `~/.local/opt/torori/bin/torori` for the sound surface.
  (hypnosis-video-corpus-20261128/AUDIO-STRATUM-SPEC.md, 2026-11-29.)

## 6. Exit conditions

The work exists as estate data (session blocks, drama spec, canon, or
scene) with its state model and triggers authored, emergence/aftercare
in place, and its verification run filed. A hypnosis scene described
in prose with no state model is not an exit; a session without a
wakener is a defect, not a style.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H3, 2026-12-16): Loop Train has NO
mechanism record (CLEARED, extraction not started, no holding) — no
lesson may be invented for it; Hypnosis App 2's sub-drama numeric
model is unmeasured (FREEZE-T4 U1–U12 are named unknowns); the
2026-12-12 Hypnosis App 2 extraction record ends before its result
section; binaural parameters are one worked example deep; visual
accompaniment parameters (flash-text schedules, overlay timings) are
absent in evidence — torogao's visual primitives there are designed,
not extracted.

## Guardrails

- Preconditions: the source title's §3 determination is CLEARED and cited, the form and subject state model are set, and the mesmer consent profile the work ships under is named.
- Forbidden: studying UNDETERMINED or EXCLUDED material; a session without emergence and aftercare; installing a trigger without registering its removal procedure; widening a mesmer envelope inside a session; narrating trance instead of displaying it through eye and face state.
- Stop conditions: the §3 determination is not CLEARED, the consent spine cannot be carried whole, or null-calibrated verification does not beat its null — the work stops.
- Owner escalation: new §3 determinations, consent-profile changes, and any carve-out from the consent spine are the Owner's acts.

## Outputs

- Artefacts and homes: the scene or session as estate data (state model, suggestion grammar, triggers with removal procedures, session blocks, audio layers) with its verification run, in the commissioning production's record.
- Verification: the §3 citation, the consent-spine checklist (emergence, aftercare, trigger removal), and the null-calibrated verification all read back on the artefact.
- Failure output: a failed gate is recorded with its name — no scene or session ships on a partial spine.
