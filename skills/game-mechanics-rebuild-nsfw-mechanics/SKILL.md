---
name: game-mechanics-rebuild-nsfw-mechanics
description: >-
  Take an adult game's mechanics from studied source to a project build:
  maker-engine event-graph extraction, save/state reading, attack-as-data
  and hit-timing law, code state machines, progression ladders and tiered
  corruption applications, pattern-template enrolment, and the 
  rebuild route; gates are round-trip exactness, parity checklists, and
  planted-error controls. Trigger when reverse-engineering how a game
  plays, porting a mechanic into ~/app designing a
  progression or combat system from a studied title, or when the request
  is vague — "how does this game work", "rebuild its systems", "make the
  mechanics ours".
---

# NSFW Game Mechanics — from studied systems to project builds

## 1. Plain-English version

Studied games are mechanics evidence. This skill routes the work of
turning a title's systems — event graphs, saves, combat records, state
machines, progression — into project-owned implementations, carrying the
RE programme's measured lessons: what the source actually does (with the
numbers), and the project route that rebuilds it. Done means the mechanic
exists as project data/code with its parity evidence filed, not that a
summary was written.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| TITLE | the studied game  | Vanguard Elise (RPG Maker MV) |
| SYSTEM | the mechanic in scope | event graphs / saves / combat / progression |
| ORACLE | the source artefact parity is judged against | the shipped build in its seat |
| TARGET | project surface that will own it | torogao shared core / ardor / a title repo |

## 3. Stage table

| Stage | Artefact  | When |
|---|---|---|
| Extract the system | fathom census/extraction record | always first — no design from memory |
| Classify the shape | the lesson match below (§5) | the system fits a harvested pattern |
| Author as data | the project record format (attack/1, ladder, template) | the pattern is data-shaped |
| Rebuild / port | the  run or the title build | a whole title or system is being rebuilt |
| Parity + gates | parity checklist, round-trip proof | before anything is called done |

## 4. The gate stack

1. **Round-trip exactness** where a reader exists (event graphs re-emit
   byte-exact; saves parse whole or refuse by name).
2. **One runtime source per fact** — hit timing lives on the record,
   never in two places (MEC-3 decision).
3. **Parity checklist + obligations ledger** on rebuilds (),
   with planted-error controls; a control failure voids the run.
4. **Eligibility gates study, never shipping** — no original text,
   assets, or scenes ship in any project build.

## 5. The lessons (RE ) + tooling

Tooling  (verified live on the workstation 2026-12-16): torogao
`/opt/torogao/bin/torogao` (105 tools, census ), ardor
`/opt/ardor/bin/ardor` (156; maker surface), neemu
`/opt/neemu/bin/neemu` (15; extraction), bespoke
`/opt/bespoke/bin/bespoke` (census + `skill-verify` validation route
for this task).

- **Event graphs are the mechanics layer.** RPG Maker MV games are
  typed command lists (dialogue, choices, decoded conditionals, loops,
  movement routes, switches/variables); plugin/script commands are the
  unmapped tail, preserved verbatim. Elise: 74,927 commands, 92.50%
  mapped, round-trip exact. Route: fathom
  `extract_rpgmaker_mv_event_graphs` → torogao-scene/1 envelope;
  torogao-side *consumption* is the named exceed step, not built.
  (records/,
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
  IMA-ADPCM refused by name); the tool is general or it does not
  count. Route: fathom `transcode_godot_audio`. (Rung-4 record.)
- **Attack-as-data.** One record binds classification, damage model,
  hit feel, displacement, and clip/state/collider refs (Pure Onyx's
  45-field `DBAttackData`, measured); combos are an explicit tree
  beside it. Route: the `attack/1` record in the shared combat core.
  (records/, MEC-1/MEC-10.)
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
  (records/, 2026-12-11.)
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
  Sibling: `an external guide`.
- **Whole-title rebuilds run the  procedure.** Sibling:
  `game-production-remake-a-game` owns it end to end.
- **Chain-unlock + versioned opaque saves** (Hands-On): unlock derived
  once, used identically by picker/TUI/tests; save payloads validate
  version → length → finite floats → enum tags.
  (records/, 2026-10-27.)

Sibling skills by decision: extraction/census → `an external guide`,
`an external guide`; pattern enrolment → `an external guide`;
harvesting a game's lessons into the collection → `an external guide`;
a title's own build → its title skill (e.g. `game-title-develop-strobe`,
`game-title-build-hands-on`, `game-title-build-moondeep`).

## 6. Exit conditions

The mechanic exists in project form (data record, core code, or template)
with its parity/round-trip evidence filed in the run's record, and the
record names what was NOT ported. A summary of the source's mechanics
without a project artefact is not an exit.

## 7. Failure-mode catalogue pointer

Thin spots  (harvest H1, 2026-12-16): Ren'Py — the largest
maker class (49/129 titles) — is untouched; torogao does not yet
consume emitted event graphs; ZZZ clip measurement stands at 0 pending
its implementation pass; Wwise decode is uncommissioned (oracle
absent); progression evidence is single-title per pattern. Name these
in any plan that leans on them.
