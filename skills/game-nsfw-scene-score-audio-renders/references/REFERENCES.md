# Documented basis

The primary sources the procedure in `SKILL.md` rests on. The SKILL.md
cites no external source and prints no external URL; its basis is the
estate's own harness artefacts, the named internal formats, and the
rulings recorded in the skill text itself.

## Internal artefacts (home of record)

- Hatch `~/workspace/audio-scene-harness-20261217/` — the harness home
  of record: the tool (`tool/audio_scene_harness.py`, stdlib-only
  Python, deterministic), the frozen test set and its manifest,
  `BARS.md` (the pre-registered bars), `journal.jsonl` (the append-only
  score journal), `strategies.json` (the versioned cure strategies),
  and `RECORD.md`.
- `testset/manifest.json` — the frozen test set's whole-set sha256; the
  set is 3 scenes from §3-CLEARED corpus works (DETERMINATION-002).

## Named formats and methods the scoring rests on

- `event-timeline/1` — the ground-truth event timeline each render is
  scored against.
- `audio-scene-spec/1` — the audio scene spec each render is scored
  against.
- `render-manifest/1` — the render manifest carrying per-cue
  realizations.
- The G-1 method — per-second RMS, the contour measurement the skill's
  contour scoring and the HOLLOW floor (0.004) rest on.
- HRPO group-normalised advantage — the strategy scoring term in
  `strategies.json` (score = (wins+1)/(trials+2) plus HRPO advantage
  vs failure-class peers).

## Rulings recorded in the skill text

- Scope wall: NTRanch / adult lane only; the frozen test set is built
  from §3-CLEARED corpus works and nothing crosses to SFW surfaces.
- Audio silence rule: files and numbers only — the harness never plays
  anything; the Owner's ear is the admission gate.
- Scope ruling (Matt, 2026-12-17 07:22 PT): self-generated synthetic
  training data is in scope for a future weight-level proposer leg,
  but in audio a verifier's target is the SPEC (dynamics, timing,
  event grammar), never resemblance to a real performer's timbre or
  identity; no tranche may set a cloning target.
- Bars in `BARS.md` are pre-registered before any scored run and move
  only by a named Owner/Pax ruling; the loop may never edit the frozen
  test set or move the bars.
