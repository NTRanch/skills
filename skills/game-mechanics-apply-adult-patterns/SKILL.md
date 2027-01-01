---
name: game-mechanics-apply-adult-patterns
description: >-
  Pattern-level mechanics of adult games, distilled from
  extraction censuses (of record: Modification App 0.12.3 —
  286 scripts, 112 game / 174 addons, ten minigame controllers,
  cafe and stream-hijack ambient systems): the
  stat/modification loop, the one-controller-per-minigame
  family pattern over a shared state bus, ambient-system
  design (shops, schedules, interruption events), dialogue +
  state as the first reimplementation slice, and scene-unlock
  graphs. Patterns only — no title's data, text, or assets.
  Use when reimplementing an adult title's logic clean-room,
  designing an original adult game's systems, or censusing an
  extracted title's mechanics for the adaptation record.
  Trigger keywords: adult game mechanics, modification loop,
  stat training, minigame controller, unlock graph, ambient
  system, scene unlock. Do not use for a title's own data, text or assets — this skill states patterns only.
compatibility: Requires an extracted title's census in the estate workspace; reimplementation work rides the torogao/ardor estate trees.
metadata:
  origin_lane: modapp-skills-mcp-20261217
  domain: game-development
  content_label: adult
---

# Adult game mechanics — the pattern layer

Everything here is a pattern: the shape a system takes across
titles, stated so a clean-room build can re-derive a title's
behaviour from its census without copying its code. A title's
own text, data tables, and assets never appear in a pattern.

## The census comes first

- Count the script population two ways (files on disk vs the
  extraction ledger) and split game code from addon/engine
  code before reading anything — on the title of record the
  split was 112 game / 174 addons of 286, and the mechanics
  live almost entirely in the 112.
- Census by system, not by file: controllers, state stores,
  dialogue runners, unlock conditions. A file-level census
  that cannot name the systems has not found the mechanics.

## The patterns

### The stat/modification loop

The genre's spine: a repeatable action raises (or spends) a
named stat; stat thresholds gate scenes, dialogue branches,
and further actions. Reimplementation law: stats are a typed
store with explicit mutation sites — census every write to
every stat before modelling, because the loop's feel lives in
the write rates, not the stat names.

### One controller per minigame, one shared bus

Minigames arrive as a family of sibling controllers (ten on
the title of record, uniformly prefixed in the source) that
share a state bus and a result contract: enter with context,
exit with (success grade, stat deltas, unlock events). When
reimplementing, build the bus and the contract first; the
individual minigames then port one at a time against it, and
a missing one degrades the roster without breaking the loop.

### Ambient systems

Shops, schedules, and interruption events (the cafe shifts
and stream-hijack events of the title of record) are one
pattern: a time/place table drives which system is live, and
events interrupt by priority. Census the table, not the
events — the table is small, the events are many.

### Dialogue + state first

The first reimplementation slice is always state + dialogue:
the dialogue runner over the state store, with branch
conditions evaluated against it. It exercises the stat
writes, the unlock graph, and the save shape — every other
system plugs into what it proves.

### Scene-unlock graphs

Scenes unlock on conjunctions (stat thresholds × flags ×
place/time). Extract the graph as data: nodes, edges, and the
exact predicate per edge. Parity testing then walks the graph
— a scene reachable in the original must be reachable in the
build under the same predicate, and an unreachable one must
stay unreachable.

### Measured mechanism patterns — clean-room programme trio (2026-12-19 fold-back)

All three patterns are mechanism-only, from records whose content
layers were not adapted; numbers are the shipped titles' measured
constants, cited per pattern.

- **Reversal-banked gesture gauge (Magic Coin).** A timed (20 s)
  performed-prop session: on each swing direction reversal the
  banked point grows by swingMax² × 1.5 (×1.15 once a per-activity
  conversation counter reaches 8); the gauge is point × (hp+1) ×
  (mp+1) × (sp+1) × a single global coefficient (1.0, never
  reassigned in source). Level-up at gauge ≥ 1.0. Around it: a
  single-window day (15:00–18:00, per-activity costs 15–35 min,
  forced go-home at the deadline), an attained-level restore priced
  in clock time (10 min), and progression carried by per-activity
  counters + per-event day-stamps with thresholds (8/9/5) gating
  state — counters, not flags.
- **Action-gauge threshold turns (Heroin's Battle Arena).** Each
  side steps an action counter toward per-actor thresholds; the
  side acts at threshold. Moves are one banded taxonomy (heal 1–3,
  strike 10–19, special 20–29, debuff 30–33, buff 40–43, rest
  50–53, down 60–64, other 65–89, final 90 — the gaps are refused,
  which is the planted-error control) on one command record
  (damage, slip damage + kind, rest turns, mp cost, to-self,
  hit-check skip). Dual offence/defence pairs (normal + special)
  ship at bases 250/250/250/250; a secondary gauge flips phase at
  0.7 of its threshold; restrain-break is a ratio-gated challenge.
  Reaction audio is a category-indexed library (attack / damage /
  fear / withstand / drain / hypnosis categories) — index reactions
  by event category, not by scene.
- **Dual-gauge dream session (Hypnosis App 1 + Uncensored).** A
  two-phase campaign (day investigation → night session) under a
  hard calendar deadline with a full-gauge rewind retry. The night
  session runs on two opposed, independently session-ending gauges
  (time budget; a risk gauge that wakes the sleeper at cap), a
  5-level immersion scale (time cost ×(6−level)/5 rounded up, point
  gain ×level), a climax bonus feeding a rewind gauge, and a
  39-rung single price ladder (25 … 60000) funding named ability
  lines. A radial timing minigame ships as an active/result circle
  pair over a 120-unit sweep (shape only; per-cell semantics were
  native-code-only and are not claimed).

## Parity discipline

- Behavioural parity is graph- and rate-level: unlock
  predicates equal, stat write rates equal, minigame result
  contracts equal. Pixel parity is the art pipeline's problem,
  not this layer's.
- Every pattern claim in an adaptation record cites its
  census evidence (counts, controller names as classes, write
  sites). A pattern asserted without a census line is a guess
  and is labelled one.

## Failure classes

- FC-1 mechanics read from file names instead of call sites —
  census what the code does (writes, calls, conditions), not
  what files are called.
- FC-2 modelling stats before censusing their writes — the
  rates are the game; a store without rates is a shell.
- FC-3 porting minigames before the bus contract — each port
  then invents its own contract and the roster never composes.

## Guardrails

- Preconditions: the census exists, counted two ways and reconciled, with game code split from addon/engine code.
- Forbidden: modelling any mechanic or claiming any pattern before the census exists; carrying a title's text, data tables or assets into a pattern statement.
- Stop conditions: the two census counts do not reconcile — nothing is read until they do.
- Owner escalation: admitting a pattern into an adaptation record for a named title is the commissioning lane's Owner-gated act.

## Outputs

- Artefacts and homes: pattern statements (stat/modification loop, minigame-controller family, ambient systems, unlock graphs) in the adaptation record of the commissioning work — patterns only, no title material.
- Verification: every pattern traces to a censused system; the census counts reconcile two ways before the pattern is stated.
- Failure output: a system the census cannot name is reported as a census gap, not pattern-filled from plausibility.
