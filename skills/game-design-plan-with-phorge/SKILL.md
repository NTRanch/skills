---
name: game-design-plan-with-phorge
description: >-
  Plan a new game with phorge: walk a title through the eleven
  phorge axes (language stack, engine, animation type, genre, scope,
  reuse, load, dual-target cost, determinism class, time-to-playable,
  slate synergy) with evidence-or-assumed stamped per axis, name the
  Torogao layer or record a TOROGAO-MODEL-GAP, score a slate, and
  apply the T0-T9 studio template to produce a repo PHORGE-PLAN.
  Use when planning a new game, phorge-planning a title, scoring a
  slate, or writing a PHORGE-PLAN.md. Trigger keywords: phorge,
  plan a new game with phorge, phorge-path, TOROGAO-MODEL-GAP,
  studio template, T0-T9, slate scoring. Do not use for an already-chosen rebuild's production work — that is the remake skill's surface, downstream of the plan.
compatibility: Requires the NTRanch/phorge source of record (primo mirror, docs/ tree) and the estate workspace.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# Phorge Pipeline — axes 1–11 and the T0–T9 studio template

Source of record: `NTRanch/phorge` (primo mirror) — `README.md`, `docs/PIPELINE.md`, `docs/DECISION-TREES.md`, `docs/SLATE-SCORING.md` (worked slate, 14 titles), `docs/STUDIO-TEMPLATE.md` (D-1261; status: Draft 0.2, prose stamp only — the template is DRAFT for the Owner's gate, nothing built from it is self-authorised). A project is the path it took through the trees, not a pile of preferences.

## T0 — Walk the eleven axes

| # | Axis | Decides |
|---|---|---|
| 1 | Language stack | A *stack*, not a language: primary (Rust default; GDScript = fast-iteration primary) + Lua mix-in / shader / tooling + language-agnostic RON data layer with refusing loaders. Study titles are spec-only, rewritten in Rust, never linked. |
| 2 | Engine | Torogao is the build engine of record; routes: Torogao layer, Godot 4 (fast-iteration 2D), Bevy / custom Rust host. Unity/Unreal/Ren'Py/RPG Maker/GameMaker are study targets, never build targets. |
| 3 | Animation type | 2D stills/CG, frame sprites/pixel art, 2D puppet rig (Inochi2D in production; Live2D studied/read only), 3D skeletal + morph, cel loops, composites/parallax, kinetic UI. Video is reference only, never shipped. |
| 4 | Genre | Core verb → production kit: read/choose → node/story, duel-with-deck → card, grid → grid, manage-over-time → tick sim, beat → rhythm; run-and-gun → locked-timestep craft exception, not a kit. |
| 5 | Scope class | How big the finished thing is. |
| 6 | Asset-pipeline reuse | What the estate already owns that this title consumes. |
| 7 | Content-production load | Where the hours and the verdicts sit. |
| 8 | Dual-target cost | Linux + Android is law, so platform is a cost, not a free choice. |
| 9 | Determinism / testability class | Stamped on every project: is a full playthrough replay-hashable? No → locked-timestep craft exception. |
| 10 | Time-to-playable | Distance to a slice a person can judge. |
| 11 | Slate synergy | What building this builds for the others. |

**Selection method / stamping rules:** every axis value carries its **evidence or the word *assumed*** — an unstamped assumed cell is a defect (the current slate carries twelve assumed cells, counted in the template). Gates-before-scores: licence/provenance risk is a fail-closed gate applied *before* scoring, never a gradient. Lane (SFW/NSFW) is a content label on every record, not an axis. Rejected as axes (do not re-add): monetisation, novelty/prestige, storefront-first, engine-native fit (already decided by Axes 1–2). **Every emitted combination names its Torogao layer or records a named, tracked, blocking TOROGAO-MODEL-GAP** — nothing is silently unbuildable; a gap on Axis 2 stops the walk.

Output: a `phorge-path` record — the eleven values, each evidence-stamped.

## T0–T9 — Studio template (apply to produce a PHORGE-PLAN)

| Stage | Name | Output of record | Gate |
|---|---|---|---|
| T0 | Path | phorge-path record | Every axis filled; gates-before-scores; Torogao layer named or gap recorded |
| T1 | Request | Request record (what is to be made, what "done" means) | An uncheckable request stops for clarification |
| T2 | Study | Motion records, system specs, lesson records (`origin_lane` + `content_label` + `evidence` from birth) | Cross-checked or labelled measured-once; nothing copied; video enters here as measurements only |
| T3 | Canon and safety | ardor project state | Canon check + safety audit pass; safety surfaces are never progression-gated |
| T4 | Propose | Proposals with provenance receipts (never shipped) — the stage where quality is earned | Identity lock (canon gate) on every character image |
| T5 | Freeze | Rig, curves, channel tracks, atlases, palettes, cue tables, parameter files | Hash-stable twice; schema fail-closed; contract validators accept |
| T6 | Assemble | Project tree + pack (genre kit + UI/UX kit instantiated; shell template target `game_templates/torogao`) | Builds on the pinned toolchain; pack validates |
| T7 | Evaluate | Replay hashes, rendered frames, motion records *of the output* | Axis-9 determinism class met; bar gate |
| T8 | Verdict | Verdict pack (expected-vs-seen) | Prepared for the Owner's eye/ear, never self-passed |
| T9 | Release-ready | Signed-off artefact list + Owner-gated remainder | Every artefact verified at artefact level; nothing published without the Owner |

Write the plan in the established per-repo shape (`docs/PHORGE-PLAN.md`, as the five remake repos carry) and record target profiles per D-1263 at T6. Where this skill's consumer is an already-chosen rebuild, hand off to `game-production-remake-a-game` — phorge is the front door, remake is downstream.

## Guardrails

- Preconditions: a title or slate to plan, and the phorge docs of record read live — not from memory.
- Forbidden: building anything from the DRAFT studio template on self-authorisation; stamping an axis as evidence-based without the evidence named; claiming a Torogao layer that the tree does not carry instead of recording a TOROGAO-MODEL-GAP.
- Stop conditions: an axis cannot be evidenced or honestly assumed — the plan records it as an open gap rather than scoring through it.
- Owner escalation: adopting a plan, and any build commissioned from the DRAFT template, are the Owner's gate.

## Outputs

- Artefacts and homes: the PHORGE-PLAN in the established per-repo shape (docs/PHORGE-PLAN.md in the target repo), with per-axis evidence-or-assumed stamps, slate scores where a slate was scored, and target profiles per D-1263.
- Verification: the plan walks all eleven axes and the T0–T9 template; every TOROGAO-MODEL-GAP is named, none papered over.
- Failure output: an unplannable axis is reported as a named gap in the plan, not silently dropped.
