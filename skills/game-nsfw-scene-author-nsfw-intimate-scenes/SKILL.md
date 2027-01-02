---
name: game-nsfw-scene-author-nsfw-intimate-scenes
description: >-
  Author an intimate two-body scene from declared contact to a gated,
  verdict-passed result: contact as authored anchor relations, the
  compile-time contact solve, per-problem two-body method selection,
  sustained-scene composition laws, reaction coupling into performance,
  loop construction, stage-locked face/body/voice/SFX, and the 17-criterion
  verdict discipline; gates are the contact census, determinism twins, and
  judged-size eye gates. Trigger when building, animating, or judging a
  two-character intimate scene, a sex scene, a paired loop, or when the
  request is vague — "animate them together", "make the scene work",
  "their hands don't meet". Do not use for a single-character scene or an SFW scene — this skill is the two-body NSFW discipline, and its gates are the verdict, not a style pass.
compatibility: Requires the estate engines of record on primo — torogao and ardor installs with the paired-scene surface, and the character rigs with their anchor sets declared.
metadata:
  domain: art-and-media
  content_label: adult
  category: animation-motion
---

# NSFW Intimate Scenes — declared contact, solved, verdicted

## 1. Plain-English version

Intimate scenes fail at contact: hands that miss, bodies that
interpenetrate, faces and voices at different stages. The estate's
studied games never solve this with physics — they author contact as
named anchor relations and correct toward baked goals. This skill
routes a paired scene through that discipline: declare the contact,
pick the two-body method per problem, solve at compile time, couple
contact events into performance, and verdict against the 17 criteria.
Done means the frozen artefact itself carries the contact, censused
GREEN, with the eye gates passed at judged size.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| PAIR | the two rigs + their anchor sets | front role / behind role |
| CONTACT SET | declared pairs, modes, bands | hand→waist, `hold`, band 0.10 m |
| STAGE ARC | the S0–S4 travel the scene plays | S1 → S3 → S4 |
| LOOP | loop or one-shot; span + cycle target | 10 s / 300 f, 1.00 s sway cycle |

## 3. Stage table

| Stage | Artefact | When |
|---|---|---|
| Declare contact | the `torogao-motion-contact/0` set | always first |
| Choose method per problem | the Plans 19/20 split (§5) | contact vs phase vs hands vs penetration |
| Author the scene | paired-scene document + clips | drive shared, partner lagged |
| Solve | `paired-scene-solve` output (baked clips) | before the freeze, always |
| Couple reactions | contact events → G-2 parameters | the scene has performance beats |
| Verdict | the 17-criterion pack | before anything ships |

## 4. The gate stack

1. **Contact census** — authored contact in band; unexplained
   interpenetration = 0; holds in contact ≥99% of span (A1–A6).
2. **Determinism** — solve / freeze / eval twins byte-identical
   (D-1397 discipline).
3. **Stage coherence** — face, body, voice, SFX on the same S0–S4
   stage at every beat; a mismatch is a defect by law (§5, I-11).
4. **Eye gates at judged size** (C1–C6) — stills + phone-spec clip;
   a stills PASS never overrides a measurement FAIL.
5. **Controls void the run** — any planted-control (TS-4) failure
   voids every other A number in the run.

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): torogao
`$HOME/.local/opt/torogao/bin/torogao` (server; paired-scene + clip surface),
`paired-scene-solve` (torogao-format bin, branch build — §5 I-3),
ardor `$HOME/.local/opt/ardor/bin/ardor` for maker-side staging.

- **I-1. Contact is a declared relation, never emergent physics.**
  Hypno pins characters at 22 named anchor roots and corrects with
  FinalIK; Papakatsu spawns from presets and corrects with hand-IK
  toward baked goals. Estate form: anchors are rig property (identical
  name set on both rigs), roles are scene property; pair modes
  `hold` / `press` / `approach` / `clear`; authored zones distinguish
  expected insideness (a grip) from unexplained interpenetration.
  Sibling: `game-nsfw-scene-judge-two-body` owns the discipline.
  (animation-gap-g9-20261211 design + RECORD, 2026-12-11.)
- **I-2. The bounded corrector: fixed order, capped, reported.**
  Root offsets first (single pass; the iterative mean-axis form is
  rejected of record), then G-4 IK limbs (`hold` pairs first), then
  look-at for `approach` pairs, then stop. Residue is reported by
  pair/zone/frames/depth, never absorbed. (Two-body-verdict §corrector.)
- **I-3. Compile-time contact solving is the landed cure.** The solve
  sits in torogao-format between authoring and the freeze, reuses
  `ik::solve_two_bone` + the census's own FK convention, solves each
  unwaived contact to band centre with a symmetric pair iteration and
  a 30-frame smoothstep ramp, and bakes corrected rotations into the
  clips — the frozen artefact carries the contact. Proof: P1b
  hand-to-hand 0.354–0.371 m out-of-band on 121/121 frames → baked
  0.0485–0.0510 m, 0/121 out, census GREEN; F1/F2/F4 byte-identical.
  Named refusals (`TG-SCENE-SOLVE-*`); two-body only, no self-contact,
  no Hips translation. (quality-gap3-contact-20261216/RECORD.md,
  2026-12-16 — branch `pax/quality-gap3-contact-20261216`, not yet
  merged: name that when routing a build to it.)
- **I-4. Method is chosen per problem, from identical measurements.**
  Plans 19/20 split: contact lock → solved-registration; phase/reaction
  → hybrid; hands → solved-registration (finger-posing as pre-solve
  craft); penetration → hybrid (blocking-for-clearance + measure/cure);
  loop closure → solved-registration. (animation-grammar-atlas §10,
  night-school plans 19/20.)
- **I-5. Sustained-scene composition laws.** Lag composes (a +8 follow
  lag on a +7 authored reaction lands at +15±1 — placement criteria
  must be composition-aware); drift is judged travel-relative; exempt
  chains ride varied carriers, never static. (Atlas §10.)
- **I-6. Contact events couple into performance.** The measure step
  emits per-pair contact events (enter/hold/release + pressure proxy);
  couplings bind them into either role's G-2 parameters (grip pressure
  → `tense`/`recoil`/`settle`; ear-lean hold → `mouth_shape` gate,
  `eyelid_aperture`, `pupil_dilate`, `breath_depth`). The contact layer
  never writes morphs; provenance is named (`contact:grip.L`).
  (Two-body-verdict §reaction coupling; solenne-sable-scene-20261130.)
- **I-7. The worked paired scene:** drive shared between the pair,
  partner lagged (−0.6 rad), translations shared so waist contact
  rides the drive; hands by authored pose + FK grid search are
  pre-solver craft, superseded in kind by I-3.
  (solenne-sable-scene-20261130 RECORD + FOLLOWON, 2026-11-30/12-01.)
- **I-8. Cadence is measured on the action, with stated instrument
  limits** (autocorrelation reads T/2 — double raw figures before
  citing; cycle counting on luminance only under the L-168 conditions;
  transition duration is last-exit → first-arrival, L-169). Sibling:
  `game-motion-extract-grammar-atlas` owns the measurement pipeline +
  E1–E8 beat battery.
- **I-9. Long-form staging is editorial:** hold economy (HV-1),
  reaction-cut cycle (HV-3), internal cutaway insert (HV-4), graphic
  accents replacing motion on held drawings (HV-8). Sibling:
  `game-motion-extract-grammar-atlas` §14.
- **I-10. Loop construction: range first, sparse keys, curves last**
  (NS10 three-layer loop + its closure/dead-frame/key-jump/settle
  audits). (Atlas §11.)
- **I-11. One stage parameter drives face, body, voice, and SFX
  together.** The S0–S4 scale is shared; one rhythm clock per scene;
  an impact never ships alone (synced vocal reaction same frame);
  occupied-mouth rule; wetness is a curve, one grade per stage; crest
  ducks every bed by 6 dB. Dual authoring: code parameter block + a
  four-sentence human direction. Sibling: `game-nsfw-face-specify-nsfw-face-states`
  references/VOCALIZATION-STAGING.md; voice work routes through
  `game-nsfw-voice-build-voice-pipeline` + torori `$HOME/.local/opt/torori/bin/torori`.
- **I-12. Verdict discipline:** 17 criteria (A instruments, B
  performance, C finished-form eye gates) with planted controls;
  stills-side residuals ≤5.4582 mm are invisible/NOTE-grade, 66 mm is
  the visible FAIL class. (Two-body-verdict references/verdict-criteria.md.)

## 6. Exit conditions

The frozen scene carries its contact (census GREEN on the artefact
itself), determinism twins match, the verdict pack is filed with all
17 criteria read, and unwaived residue is zero or named as waived with
its reason. A scene that only reads well in the editor is not an exit.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H2, 2026-12-16): the G-9 skill carries
no solver (I-3's stage is the cure, unreconciled into one skill);
contact solving is two-body/limb-only with no grip-conformation solve
(C4 stays an eye gate); there is NO measured intimate-act cadence
family and no act-scene corpus — harvested scenes are a tableau and a
greeting, and HV grammar is episode-scale staging from stills reads;
the F3 exceed tier fails on authored scenes and is untested on
extracted material. Name these in any scene plan that leans on them.

## Guardrails

- Preconditions: the pair, contact set, stage arc, and loop shape are set before starting (the §2 parameters), and every character is an established adult under the determinations of record.
- Forbidden: emergent-physics contact in place of declared anchor relations; shipping on stills alone over a measurement failure; interpenetration left unexplained; face, body, voice, and SFX authored at different stages.
- Stop conditions: the contact census is not GREEN, determinism twins differ, or a planted control fails — the run is void and the scene does not ship.
- Owner escalation: waiving any residue, admitting a new two-body method, and the judged-size eye verdicts are the Owner's acts.

## Outputs

- Artefacts and homes: the frozen paired scene with its contact set, solve output, and 17-criterion verdict pack, in the commissioning production's record.
- Verification: contact census GREEN on the artefact itself, determinism twins byte-identical, and all 17 criteria read in the verdict pack.
- Failure output: a failed criterion is recorded with its measurement — the scene is re-authored or the residue is named as waived with its reason, by the Owner only.
