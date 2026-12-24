---
name: game-nsfw-scene-author-formats
description: >-
  Author, convert and validate the scene-matched audio programme's
  three published formats: scene-timeline/1 (who does what, when, how
  hard — character actions/reactions, machine-checkable),
  audio-scene-spec/1 (per-beat voice performance with contour
  targets, SFX cues and music cues bound to timeline events, the
  timeline cited by content hash), and scene-params/1 (every tool's
  tunable surface as versioned, hashable data, cited by specs and
  stamped onto renders). Includes the atlas-draft converter and the
  measurement command (per-second RMS, hole census, crest,
  contour correlation). Use when a scene needs its audio specified
  before any driver renders it, when a timeline or spec must be
  checked (a spec that does not validate does not render), when
  drafting a timeline from an animation-atlas measurement, or when a
  render's provenance (which spec, which parameter sets) is in
  question. Trigger keywords: scene timeline, audio scene spec,
  scene-params, contour targets, validate the spec, harness input.
---

# Audio Scene Formats — the spec layer every scene render stands on

Built 2026-12-17 by the scene-matched audio build programme
(audio-scene build programme, 2026-12-17; record there).
The formats are the interface between scene knowledge and audio
rendering: the harness lane consumes them as its input surface,
and the driver tranches (voice, SFX, music, assembler) render
only what a valid spec says.

## The tools

Workspace: the audio-scene build tools directory
(`scene-core` = format law + validators + measurement;
`scene-cli` = the hand surface). Build:
`cargo build --workspace` (workstation: `PATH="$HOME/.cargo/bin:$PATH"`,
`RUSTC_WRAPPER=`). Binary: `tools/target/debug/scene-cli`.

- `scene timeline validate <file>` — every timeline defect, named.
- `scene timeline init --scene-id X --duration-s N` — skeleton.
- `scene timeline from-atlas <analysis.json> --scene-id X
  --character ID` — draft a timeline from an animation-atlas
  analysis (measure.py shape). Drafts carry measured/inferred
  confidence; **hand-verify before any ground-truth use** — only
  `confidence: hand` timelines enter the harness's frozen set.
- `scene spec validate <spec> --timeline <file>
  [--taxonomy tools/data/taxonomy-ids.json]` — full validation:
  timeline defects, hash citation, bindings, taxonomy membership
  (49 `vox.*` + 35 `sfx.*` ids of record), contour law.
- `scene params hash <set.json>` / `scene params check <spec>
  --dir <dir>` — parameter-set identity and citation checking.
- `scene measure <wav> [--floor 0.004]` — the measurement report as JSON.

## The law

- **A spec that does not validate does not render.** Validators
  collect all defects with stable codes (TL_*, SP_*); fix in one
  pass, never argue with the list.
- **Timelines are cited by content hash.** If the timeline file
  changes by one byte, every spec citing it fails
  SP_TIMELINE_HASH until re-cited. That is the point.
- **Contour floor discipline:** a non-zero per-second target below
  the floor (default 0.004) is a HOLLOW defect; author 0 for a
  rest or >= floor for sound.
- **Behaviour lives in parameter sets, not code.** A tool's tuning
  is a `scene-params/1` document, cited by hash in the spec and
  stamped onto every render (`RenderStamp`: spec hash + per-tool
  set hashes + rendered_by). If a change needs a code edit, it is
  a new tool version, not a tuning.
- **Formats are published and stable.** Any change is a named
  event in the programme record; the harness lane hears about it
  there, never by silent edit.
- Vocabulary is the project's own: stages S0–S4, `vox.*` / `sfx.*`
  taxonomy ids (TAXONOMY.md / TAXONOMY-SFX.md in
  the torogao-vocalization workdir).
  Do not invent parallel names.

## Worked example

The audio-scene build fixtures directory holds a full
pair transcribed from the Prima V1 arc cue sheet of record:
`prima-v1.timeline.json` (11 hand events over 42.176 s) +
`prima-v1.spec.json` (11 beats, real taxonomy ids, a crest
contour, one parameter citation) +
`voice-driver-baseline-1.json` (the cited set). Validate the
pair before authoring your own; mutate one field at a time to
learn the defect codes.

## Intake addendum 2026-12-24 — Driving-channel taxonomy (parity mirror)

Technique adapted clean-room from EasyVtuber's input-channel design (MIT), link intake 2026-12-24; SFW counterpart in `game-authoring-run-mocap-pipeline`. Record: link intake 2026-12-24.

Scene performances driven from capture use the same normalised channel vector the SFW mocap skill defines — head pitch/yaw/roll, eye openness L/R, gaze X/Y, mouth open, mouth form, brow L/R — with the same source fallback ladder (structured-light phone capture → webcam landmarks → audio amplitude → pointer). A scene spec names channels, never a capture device: the source used is recorded in the run record, and the recorded channel stream is the performance — replaying it through any estimator reproduces the scene identically.
