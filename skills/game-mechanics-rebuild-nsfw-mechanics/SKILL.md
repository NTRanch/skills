---
name: game-mechanics-rebuild-nsfw-mechanics
description: >-
  Take an adult game's mechanics from studied source to an estate build:
  maker-engine event-graph extraction, save/state reading, attack-as-data
  and hit-timing law, code state machines, progression ladders and tiered
  corruption applications, pattern-template enrolment, and the D-1563
  rebuild route; gates are round-trip exactness, parity checklists, and
  planted-error controls. Trigger when reverse-engineering how a game
  plays, porting a mechanic into torogao/lumen/ardor, designing a
  progression or combat system from a studied title, or when the request
  is vague — "how does this game work", "rebuild its systems", "make the
  mechanics ours". Do not use for pattern distillation with no build target — that is game-mechanics-apply-adult-patterns' surface.
compatibility: Requires the primo fleet tooling of record (torogao, ardor, neemu under /opt) and the estate workspace.
metadata:
  domain: game-development
  content_label: adult
  category: game-production
---

# NSFW Game Mechanics — from studied systems to estate builds

## 1. Plain-English version

Studied games are mechanics evidence. This skill routes the work of
turning a title's systems — event graphs, saves, combat records, state
machines, progression — into estate-owned implementations, carrying the
RE programme's measured lessons: what the source actually does (with the
numbers), and the estate route that rebuilds it. Done means the mechanic
exists as estate data/code with its parity evidence filed, not that a
summary was written.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| TITLE | the studied game of record | Vanguard Elise (RPG Maker MV) |
| SYSTEM | the mechanic in scope | event graphs / saves / combat / progression |
| ORACLE | the source artefact parity is judged against | the shipped build in its seat |
| TARGET | estate surface that will own it | torogao shared core / ardor / a title repo |

## 3. Stage table

| Stage | Artefact of record | When |
|---|---|---|
| Extract the system | fathom census/extraction record | always first — no design from memory |
| Classify the shape | the lesson match below (§5) | the system fits a harvested pattern |
| Author as data | the estate record format (attack/1, ladder, template) | the pattern is data-shaped |
| Rebuild / port | the D-1563 run or the title build | a whole title or system is being rebuilt |
| Parity + gates | parity checklist, round-trip proof | before anything is called done |

## 4. The gate stack

1. **Round-trip exactness** where a reader exists (event graphs re-emit
   byte-exact; saves parse whole or refuse by name).
2. **One runtime source per fact** — hit timing lives on the record,
   never in two places (MEC-3 decision).
3. **Parity checklist + obligations ledger** on rebuilds (D-1563),
   with planted-error controls; a control failure voids the run.
4. **Eligibility gates study, never shipping** — no original text,
   assets, or scenes ship in any estate build.

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): torogao
`$HOME/.local/opt/torogao/bin/torogao` (105 tools, census of record), ardor
`$HOME/.local/opt/ardor/bin/ardor` (156; maker surface), neemu
`$HOME/.local/opt/neemu/bin/neemu` (15; extraction), bespoke
`$HOME/.local/opt/bespoke/bin/bespoke` (census + `skill-verify` validation route
for this lane).

- **Event graphs are the mechanics layer.** RPG Maker MV games are
  typed command lists (dialogue, choices, decoded conditionals, loops,
  movement routes, switches/variables); plugin/script commands are the
  unmapped tail, preserved verbatim. Elise: 74,927 commands, 92.50%
  mapped, round-trip exact. Route: fathom
  `extract_rpgmaker_mv_event_graphs` → torogao-scene/1 envelope;
  torogao-side *consumption* is the named exceed step, not built.
  (re-engine-capability-20261216/RECORD-rung5-g5-eventgraphs.md,
  2026-12-16.)
- **Saves are typed documents with named refusals.** Godot save
  families each get a reader; encrypted / binary `store_var` refused
  by name, never guessed. Route: fathom `decode_godot_save`.
  (RECORD-rung1-godot-save-reader.md, 2026-12-16.)
- **Scene state is a spec with stated parentage**, diffed mechanically
  (/1→/2 diff was exactly the named deltas, freeze hash unchanged);
  L-4 lowering carries Control rects and AnimationPlayer bindings;
  clip/track bodies are the /3 question. Route: fathom
  `census_godot_project`, torogao loader validates parentage.
  (RECORD-rung4-vanguard-followons.md, 2026-12-16.)
- **Audio wrappers are re-framed, never re-encoded** (1,865/1,865,
  IMA-ADPCM refused by name); the tool is fleet-general or it does not
  count. Route: fathom `transcode_godot_audio`. (Rung-4 record.)
- **Attack-as-data.** One record binds classification, damage model,
  hit feel, displacement, and clip/state/collider refs (Pure Onyx's
  45-field `DBAttackData`, measured); combos are an explicit tree
  beside it. Route: the `attack/1` record in the shared combat core.
  (remake-adaptation-programme-20261203/PATTERNS.md, MEC-1/MEC-10.)
- **Hit timing has exactly one runtime source: the record.** Clip-event
  windows and zero-event staging are both measured disciplines; the
  canonical window is a frame interval derived at authoring time.
  (PATTERNS.md, MEC-2/MEC-3.)
- **Code state machines over Animator graphs; states are templates.**
  One machine, many small named states (engage/leash/nudge/stun/…);
  per-actor bespoke state classes are anti-pattern AP-1. Route:
  shared-core actor machine + state-template library.
  (PATTERNS.md, MEC-6.)
- **Phase-chained clips; closed minigame verb sets.** Attacks are
  Start/Middle/End chains (measured medians are authoring defaults);
  a minigame can be a closed verb set (attempt/act/success/fail).
  Route: motion-clip/2 phase segments + clip-set pattern.
  (PATTERNS.md, MEC-4/MEC-11.)
- **Reaction matrix, stations, perception bands — all data.** Hit
  reactions are a direction × severity matrix; levels bind animation
  through typed stations; NPC awareness is three bands on one global
  clock. (PATTERNS.md, MEC-7/8/9/12.)
- **Progression = pure state machine + one rising grammar.** Strobe's
  ladder: stage is a pure function of the value; completion sets the
  next threshold exactly; failure retries, never dead-ends; six
  mini-games are one pattern grammar at rising intensity. Route:
  `strobe-core::ladder` + fixed-step deterministic chart runner.
  (strobe-corruption-ladder-20261211/RECORD.md, 2026-12-11.)
- **Tiered applications with gates and block reasons.** Papakatsu's
  brainwashing tiers (Weak→Extreme) are gated with enumerated block
  reasons, and each tier restages the scene (per-stage anchors/camera),
  not just the stat. Route: ladder stages ARE the tiers; hub grammar =
  segmented gauge with tier ticks + next-tier readout.
  (Strobe RECORD, mechanics mapping 2026-12-11.)
- **Progression patterns enrol as data.** Multi-axis relationship
  vectors, care-task-as-progression, defeat-gated unlocks,
  faction-points gallery, bounded calendar skeleton — each a boudoir
  `game-pattern-template/1` with provenance, instantiated via ardor.
  Sibling: `ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates`.
- **Whole-title rebuilds run the D-1563 procedure.** Sibling:
  `game-production-remake-a-game` owns it end to end.
- **Chain-unlock + versioned opaque saves** (Hands-On): unlock derived
  once, used identically by picker/TUI/tests; save payloads validate
  version → length → finite floats → enum tags.
  (hands-on-full-20261027/REPORT-MENU.md, 2026-10-27.)

Sibling skills by decision: extraction/census → `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games`,
`game-re-intake`; pattern enrolment → `ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates`;
harvesting a game's lessons into the fleet → `game-production-game-lessons-harvest`;
a title's own build → its title skill (e.g. `game-title-develop-strobe`,
`game-title-build-hands-on`, `game-title-build-moondeep`).

## 6. Exit conditions

The mechanic exists in estate form (data record, core code, or template)
with its parity/round-trip evidence filed in the run's record, and the
record names what was NOT ported. A summary of the source's mechanics
without an estate artefact is not an exit.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H1, 2026-12-16): Ren'Py — the largest
maker class (49/129 titles) — is untouched; torogao does not yet
consume emitted event graphs; ZZZ clip measurement stands at 0 pending
its implementation lane; Wwise decode is uncommissioned (oracle
absent); progression evidence is single-title per pattern. Name these
in any plan that leans on them.

## Guardrails

- Preconditions: the studied source's event graph / state is extracted, and the rebuild target engine (torogao/lumen/ardor) is named.
- Forbidden: claiming parity from a transcript or a partial slice; porting a mechanic whose source behaviour was not round-trip verified; enrolling a pattern template from an unverified rebuild.
- Stop conditions: the round-trip check fails — the rebuild stops at the mismatch, which is recorded, not patched over.
- Owner escalation: parity verdicts that close a title's mechanics leg are the Owner's / gate lane's acts under the RE completeness contract.

## Outputs

- Artefacts and homes: the rebuilt mechanics in the estate engine tree of record, with the parity checklist and round-trip evidence beside them in the commissioning record.
- Verification: round-trip exactness against the studied source and the parity checklist, with planted-error controls registering.
- Failure output: a mismatch is filed as a named parity gap — the mechanic is not called rebuilt over it.
