---
name: game-nsfw-scene-score-audio-renders
description: >-
  The gate spine for scene-matched audio: score voice/SFX/music
  renders of frozen test scenes against ground-truth event
  timelines and audio scene specs (audio-scene-spec/1), with
  pre-registered bars and named failure classes (MISBOUND /
  FLAT / DRIFT / HOLLOW), an append-only score journal with
  mechanical layer diagnosis, a keep-or-reject improve loop
  over versioned parameter/spec sets, and versioned cure
  strategies refined by a promotion/demotion rule with HRPO
  group-normalised advantage. Use when gating any audio
  pipeline tranche (voice driver, SFX/music matchers,
  assembler), building a verdict pack for the Owner's ear, or
  running the self-proof. Trigger keywords: audio harness,
  scene scoring, failure classes, verdict pack, improve loop,
  MISBOUND, FLAT, DRIFT, HOLLOW. Do not use for SFW or Qompass-side audio — the harness and its frozen test set are NTRanch / adult lane only.
compatibility: Requires the audio scene harness of record on hatch (~/workspace/audio-scene-harness-20261217/, its tool and frozen testset) and the audio-scene-spec/1 specs the renders are scored against.
metadata:
  domain: research-and-evaluation
  content_label: adult
  category: audio-voice
---

# Audio Scene Harness — the gate spine for scene-matched audio

**Scope wall: NTRanch / adult lane only.** The frozen test set
is built from §3-CLEARED corpus works; nothing here crosses to
SFW surfaces.

Home of record: hatch `~/workspace/audio-scene-harness-20261217/`
(tool, frozen test set + manifest, BARS.md, journal.jsonl,
strategies.json, RECORD.md). Tool: `tool/audio_scene_harness.py`
(stdlib-only Python, deterministic). **Audio silence rule:
files and numbers only — the harness never plays anything.
The Owner's ear is the admission gate; these numbers precede
it and do not replace it.**

## What it scores

A pipeline render (voice/sfx/music stems + mix +
`render-manifest/1` with per-cue realizations) of a frozen
scene is scored against the scene's `event-timeline/1` ground
truth and `audio-scene-spec/1`:

- **Timing**: measured burst onset vs spec target onset, ms
  (claim window ±0.75 s; sensitive second pass at 0.008 for
  quiet voice cues).
- **Contour**: per-second RMS (the G-1 method) vs the spec's
  target contour — Pearson r + dynamic ratio. Sub-second sfx
  accents score on peak frame RMS; sub-second voice cues score
  on timing/binding only.
- **Alignment / conformance**: fraction of cues matched within
  ±250 ms; mix contour vs root-sum-square of stem targets.

## Failure classes (reported separately, never averaged away)

| Class | Meaning | Owning layer |
|---|---|---|
| MISBOUND | cue bound to the wrong event (realization ≠ spec event_ref; measurement rule as secondary) | binding data |
| FLAT | contour correlation/dynamic range under bar | spec contour |
| DRIFT | systematic onset shift | driver timing |
| HOLLOW | level holes under the G-1 floor (0.004) at target spans | mix levels |

Bars live in `BARS.md`, pre-registered before any scored run;
they move only by a named Owner/Pax ruling. **The loop may
never edit the frozen test set or move the bars.**

## The loop (H5–H7)

- **Journal** (`journal.jsonl`, append-only): every score,
  proposal, and run — scene, pipeline version, params/spec
  hashes, per-stem scores, failure classes, structural group
  (failure class × adjustment type).
- **Improve loop**: propose a parameter/spec-set change from
  the diagnosed layer's strategy rotation → render → score →
  keep only if the composite improves with no failure-class
  regression. Versioned data only; no silent in-place mutation;
  no corpus training (the loop tunes parameters, specs, and
  selections — it does not learn weights).
- **Strategies** (`strategies.json`, versioned): score =
  (wins+1)/(trials+2) plus HRPO group-normalised advantage
  vs failure-class peers. DEMOTE: trials ≥ 3, score ≤ 0.30,
  advantage ≤ 0. PROMOTE: trials ≥ 4, score ≥ 0.65,
  advantage ≥ 0. Frontier selection: budget goes to
  sometimes-passing scenes before never-pass / always-pass.

## Commands

```
python3 tool/audio_scene_harness.py verify-set
python3 tool/audio_scene_harness.py render-stub --scene <id> --params <json> --out <dir>
python3 tool/audio_scene_harness.py score --scene <id> --render <dir>
python3 tool/audio_scene_harness.py pack --scene <id> --render <dir> --out <dir>
python3 tool/audio_scene_harness.py improve --scene <id> --params <json> --strategies strategies.json --budget N
python3 tool/audio_scene_harness.py frontier
python3 tool/audio_scene_harness.py selfproof
```

`selfproof` is the standing control: the faithful stub render
must PASS all scenes, each seeded failure class must be
caught, and the improve demo must cure a seeded DRIFT+FLAT
while demoting a seeded bad strategy. A harness that has
never caught anything proves nothing.

## Boundaries

- Frozen test set: 3 scenes from CLEARED works
  (DETERMINATION-002), whole-set sha256 in
  `testset/manifest.json`. Changing it is a named act.
- Scope ruling (Matt, 2026-12-17 07:22 PT): self-generated
  synthetic training data is in scope for a future
  weight-level proposer leg — but in audio a verifier's
  target is the SPEC (dynamics, timing, event grammar),
  never resemblance to a real performer's timbre or
  identity. No tranche may set a cloning target.
- Recursion ceiling, honestly: the loop refines strategy
  ordering within hand-fixed strategy/parameter spaces,
  scorers, bars, and the diagnosis map. It does not invent
  adjustments, classes, or scorers.

## Guardrails

- Preconditions: the test scene is frozen, its ground-truth event timeline and spec are the versions of record, and the bars for the run were pre-registered before any render was scored.
- Forbidden: moving a bar after seeing a render; averaging a named failure class (MISBOUND / FLAT / DRIFT / HOLLOW) away into a mean; promoting a parameter set on a single keep reading; editing the append-only score journal.
- Stop conditions: a render's layer diagnosis cannot be made mechanically, or the journal and the render disagree — the loop halts and the disagreement is recorded, not smoothed.
- Owner escalation: changing a pre-registered bar, retiring a failure class, and the Owner's-ear verdict-pack admissions are the Owner's acts.

## Outputs

- Artefacts and homes: the score journal entries (append-only) with per-render failure classes and layer diagnoses, and the verdict pack for the Owner's ear where commissioned, in the harness home of record.
- Verification: scores reproduce from the frozen timeline and spec, failure classes are reported separately, and the improve loop's keep-or-reject decisions cite the journal.
- Failure output: a rejected render is journalled with its failure class and diagnosis — it is not rescored under a moved bar.
