---
name: game-title-build-hands-on
description: >-
  Build or author Hands-On, the NTRanch teaching game: add a level
  or host, author a Playroom (P1-P9) or Study (S1-S8) level from a
  real system, work milking-core reaction profiles and the
  expression ladder, run the Owner-play Evaluation-block verdict
  workflow, or twin a MoonDeep slice as a Moonlight Track level
  (M1-M8). Engineering discipline is the sibling daddy-style-discipline-apply.
  Use when adding a Hands-On level/host, tuning a reaction profile,
  or twinning a system into an exercise. Trigger keywords:
  Hands-On level, teaching game level, milking-core, reaction
  profile, Evaluation block, Moonlight Track, P1-P9, S1-S8. Do not use for teaching the Owner himself (that is learning-owner-teach) or for Torogao production work — this skill builds the Hands-On teaching game only.
compatibility: Requires the Hands-On repo of record on primo (~/.GH/NTRanch/Hands-On — SPEC.md, CURRICULUM.md, CAST.md, MASTERY.md and the repo-local skill skills/hands-on/SKILL.md) and the Rust toolchain for its build and demo-smoke gates.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  language: rust
  content_label: adult
---

# Hands-On — teaching-game authoring (central promotion)

> **Provenance:** Promoted centrally 2026-12-02 from the repo-local skill `skills/hands-on/SKILL.md` in `NTRanch/Hands-On` (primo mirror `~/.GH/NTRanch/Hands-On`). The repo file stays the source of truth; this copy adapts frontmatter to central conventions and adds § Level/twin authoring and § Moonlight twinning from `CURRICULUM.md`, `CAST.md`, and `MASTERY.md`. Not `learning-owner-teach` (teaching the Owner) — this builds a teaching game.


# Hands-On — project conventions

## What this project is

A teaching game with a dual purpose: it teaches Rust at the
Daddy Style standard, and it is the evaluation surface where
each girl, mechanic, animation, and sound is prototyped
small and judged by playing before it graduates to Torogao
production. Every convention below serves one of those two
purposes.

## Documents of record

- `SPEC.md` owns behavior — the loop, the gauges, the state
  machines, the laws (§7).
- `CURRICULUM.md` owns the systems — level designs, setup
  routes, build status.
- `CAST.md` owns the girls — one record per level: identity,
  palette, kink/dynamic, sensitivity sketch, Evaluation
  block. Art and wiring follow the records, never the other
  way around.
- `MASTERY.md` owns the arcs above the 17-level core map.
- `.agents/memory/` owns state — current, decisions, handoffs.
  Findings go to the inbox first and are promoted when
  validated.

## Reaction profiles

A character's responsiveness is a profile of numbers, and
changing the numbers changes the person (`SensitivityProfile`
in `milking-core/src/sim.rs`):

| Field | Meaning |
|---|---|
| `gain` | Arousal added per unit of effective stimulation. |
| `threshold` | Arousal level at which climax triggers. |
| `reservoir_capacity` | Maximum stored volume in the reservoir. |
| `reservoir_rate` | Fraction of each stimulation stored instead of passing through. |
| `refractory_ticks` | Post-climax window: gain halved, re-trigger impossible. |

Profiles are data, not code paths. A new host gets a profile
in this vocabulary (presets exist: default, high, low); a
level never branches on *who* the host is.

## The expression ladder and the eye rule

Expression is a ladder — Neutral, Smiling, Flushed, Aroused,
Ecstatic — walked **one step per tick**, never jumped, with
layers cross-fading (SPEC §7.3). (The top state is
`Ecstatic` in `milking-core/src/expression.rs`; "TOROGAO" is
the style name for that state in the front-ends' House Cel
grammar lines and in SPEC §7.3's arousal grammar. Name the
state Ecstatic and the style Torogao; do not use the two
interchangeably in new records.) The arousal grammar
interpolates: blush deepens, catchlights and sparkles
multiply, the gaze turns up, lids grow heavy.

**Eye rule (a law, SPEC §7.2):** all girls have heart-shaped
PUPILS; the iris and the rest of the eye keep her natural eye
color. Heart is pupil shape only — every lane, every
renderer, every state. A face whose pupils lose the heart is
off-model, the same way a loop that does not close is broken.

The estate Character Standards register (2026-12-07) maps
onto this ladder in its drawn-set degradation: expression as
a name table over the drawn face layers (which layers move
per state, cited from the artefact — Rule 10), effects
(blush / hearts / sparkles) as named layers in the same
table, and blink — when the drawn layers gain one — as a
declared subsystem (2–6 s randomised interval, suppression
rules stated), not an incidental loop. Fac_-panel and
lip-sync standards do not apply to this title's stratum and
are not debts here.

## Evaluation blocks and verdicts

Every cast record carries an Evaluation block (template in
references/evaluation-block.md): Animation to judge, Sound to
judge, Mechanic to judge, Verdict. Rules:

- A new record's verdict reads exactly `pending — Owner
  play`. No other verdict exists until the Owner plays the
  piece himself.
- Only what passes his play verdict graduates to Torogao
  production. Silence is not a keep.
- Prototypes must be representative: real animation loops
  and real sounds at prototype grade. A text proxy cannot be
  judged for animation or sound.

## The animation bar

The quality bar is a motion grammar, named in CAST.md
(reference works are cited there by post id): buildup
readable at a glance, spring follow-through on secondary
motion, eye behavior that carries the state, climax
choreography that lands. The medium may vary per level —
2D, 3D, sprites — while the style stays constant. A motion
that reads as a sliding cutout fails the bar no matter how
cheap it was to produce.

## Audio: the silence rule

No audio testing is ever audible unless the Owner expressly
presses play himself. Generation, QC, and verification are
silent — file metrics, loudness, waveform and spectrogram
inspection only. Nothing autoplays in any build, page, or
deliverable. Audio reaches the Owner as files only, and he
presses play. (The current build has no recorded audio at
all; CAST.md's sound records are the spec that future audio
prototypes are built against.)

## Haptics: fakes only

Haptics work runs on simulated backends and readouts under
the router contract: master switch default OFF, ceiling
clamped in the router, generation-stamped frames, a caller
clock watchdog, synchronous total stop. Live hardware is
actuated only on the Owner's explicit go, in his presence —
never from a test, a demo, or a batch run.

## Determinism evidence

Any animation, bake, or loop claim carries: a named seed, a
fixed-step tick, and a twin-run hash that came out
byte-identical. `codeanim-trial/` is the worked example —
204/204 artifacts byte-identical across twin runs, hashes
shipped with the record.

## Levels and hosts

Level ids P1–P9 and S1–S8 are stable and never renumber.
Each level has exactly one host, recorded in CAST.md. The
five founding hosts (Betsy, Sable, Vega, Mireille, Vigil)
hold the Playroom's first five levels; CAST.md has since
recorded twelve further hosts (Petra, Wren, Noor, Ines for
P6–P9; Alba, Ruth, Cleo, Yara, Mina, Sana, Odette, June for
S1–S8) — one distinct host per level across all 17 records.
The code registry in `hands-on/src/level.rs` still wires the
five founding hosts across all 17 levels: wiring the twelve
recorded hosts (with SensitivityProfile values derived from
their CAST sensitivity sketches) is pending the Owner's cast
review, and until it lands the in-game registry disagrees
with CAST.md on 12 of 17 levels (parity census:
teaching-titles-update-20261207/hands-on/parity_run1.txt). Wiring a
new host into `hands-on/src/level.rs` follows the Owner's
cast review — records first, code second.

## Public-artifact hygiene

Public artifacts carry studio attribution (Nice Thoughts
Ranch) only. Other lanes' names, internal tooling brands,
personal names, and machine-local paths never ship — where a
document needs the concept, it says "the SFW lane", "the main
editor config", or a repo-relative path.


## Level / twin authoring (centrally added)

Checklist for turning a real system into a level:
1. **Pick the real system** (fixed-step sim, reaction profile, safety router, format border) and name the real Rust module the learner will read after playing.
2. **Design the exercise** in `CURRICULUM.md` terms: the player performs the system's operation; success pays out as live feedback on the level's host, whose reactions run on the same deterministic tick as the player's inputs.
3. **Record the host first** in `CAST.md` (identity, palette, kink/dynamic, sensitivity sketch, Evaluation block reading exactly `pending — Owner play`). Records first, code second; wiring into `hands-on/src/level.rs` follows the Owner's cast review. Level ids P1–P9 / S1–S8 are stable and never renumber; each level has exactly one host.
4. **Author the reaction profile as data** (`SensitivityProfile`: gain, threshold, reservoir_capacity, reservoir_rate, refractory_ticks) — a level never branches on who the host is.
5. **Gate it**: `cargo build --release`, `./target/release/hands-on --demo` scripted smoke, plus the `daddy-style-discipline-apply` gates. No verdict exists until the Owner plays it.

## Moonlight twinning (centrally added)

MoonDeep slices double as Hands-On **Moonlight Track** levels M1–M8 (map in MoonDeep `docs/roadmap.md` § Moonlight: M1 expedition/Battle-Lust ↔ S2 core, M2 economy ↔ S3, M3 Depth ↔ S5, M4–M6 session/conditioning/craving ↔ S6, M7 wheel/UI ↔ S6 app, M8 Untouched Path ↔ S8). Status (censused 2026-12-07): the Moonlight Track exists ONLY in that MoonDeep roadmap map and in this skill — the Hands-On repo's documents of record (SPEC / CURRICULUM / CAST / MASTERY) carry no Moonlight section and no M-level has been designed in the repo. Treat M1–M8 as a proposed track awaiting its repo-side records, not as built or codified curriculum. Twinning procedure: build the MoonDeep slice under `game-title-build-moondeep` gates first; then author the twin exercise against the same core modules, with its own seed + twin-run determinism evidence; the twin teaches the system, it does not re-implement it. Note the lineage naming in the roadmap (Odette-era text) — the heroine of record is Solenne/Umbra.

## Packaging / launcher notes (centrally added)

Surfaces: Rust TUI (`hands-on/`), touch-first egui front-end (`hands-on-app/`, eframe, cdylib for Android NativeActivity, `fastlane/` in-tree), deterministic core (`milking-core/`), `game.html` Level-1 prototype, mdBook book. The Neovim launcher (`milking.nvim.lua` / dedicated `NVIM_APPNAME` profile) is lane-separated — never install it into a main/SFW config (Bloch rule, stated in CURRICULUM.md).

## Published state (as of the 2026-12-07 census)

Hands-On is PUBLISHED on itch.io (2026-12-05, NTRanch) with
the **v0.1.0** builds (Android APK + Linux). The repo is at
**0.2.0** (HEAD `b870e2c`); no 0.2.0 upload is recorded.
Any release work starts from that skew, and itch-side acts
are the Owner's (signed-in browser), never a lane's.

## Guardrails

- Preconditions: the level's real system is picked and its real Rust module named, and the host's CAST.md record is written before any code.
- Forbidden: wiring a host into hands-on/src/level.rs before the Owner's cast review; a verdict other than 'pending — Owner play' on an unplayed record; per-host code branches where a SensitivityProfile data profile belongs; renumbering a stable level id (P1-P9 / S1-S8).
- Stop conditions: the build or the --demo scripted smoke fails, or the daddy-style gates fail — the level does not advance on intention.
- Owner escalation: cast admission, Evaluation-block verdicts after Owner play, and graduation of a prototype to Torogao production are the Owner's acts.

## Outputs

- Artefacts and homes: the CAST.md record (identity, palette, kink/dynamic, sensitivity sketch, Evaluation block), the CURRICULUM.md level design, the SensitivityProfile data, and the level wiring in hands-on/src/level.rs after cast review.
- Verification: cargo build --release and the ./target/release/hands-on --demo scripted smoke pass, the daddy-style-discipline-apply gates pass, and the Evaluation block reads exactly 'pending — Owner play' until the Owner plays.
- Failure output: a failed gate is recorded against the level's record with its output — the level stays unadmitted, never passed on a text proxy.
