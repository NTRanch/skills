---
name: game-title-build-moondeep
description: >-
  Build a MoonDeep slice, gate it, author conditioning-track data,
  work the Slint/Android shell, or ship a festival/demo build:
  core-first architecture (moondeep-core decides, shells only draw),
  G0-G6 gates with slice test floors, S0-S9 slices, track-data
  authoring, Slint 1.19.1 Android shell, and festival shipping.
  This is the game/slice skill - NOT MoonDeep animation authoring
  (that is game-nsfw-authoring-author-moondeep-animation: Kotama grammar, freeze-hash
  clip admission). Use when building a MoonDeep slice, adding a
  track, working moondeep-slint/APK packaging, or cutting a demo.
  Trigger keywords: MoonDeep slice, build a MoonDeep slice,
  moondeep-core, G0-G6, conditioning track, Slint shell, MoonDeep festival.
compatibility: Requires the MoonDeep repo of record on primo (~/.GH/NTRanch/MoonDeep — docs/roadmap.md, docs/design-conditioning-tracks.md, docs/design-hypnosis.md, docs/slint-android-architecture.md) and the Slint 1.19.1 Android shell toolchain for shell and festival work.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# MoonDeep — slice, gate, shell, and shipping (central promotion)

> **Provenance:** Promoted centrally 2026-12-02 from the repo-local skill `skills/moondeep/SKILL.md` in `NTRanch/MoonDeep` (primo mirror `~/.GH/NTRanch/MoonDeep`), refreshed there 2026-11-27. The repo file stays the source of truth; this central copy adapts its frontmatter to central conventions and adds the centrally-uncovered sections (§ Shell, § Track-data authoring, § Festival/demo shipping) from `docs/slint-android-architecture.md`, `docs/design-conditioning-tracks.md`, and `docs/roadmap.md`. If the two disagree, flag it — do not silently pick one. Heroine of record: **Solenne / Umbra** (the stale README's Odette/Odile + Bevy-only + 'nothing playable' text is superseded; see census C-apps §3).


# MoonDeep — project conventions

> **Refreshed 2026-11-27** (Owner ruling, walk closure):
> this file was refreshed from its founding snapshot to
> current canon — the heroine is **Solenne**, her cursed
> alter ego **Umbra**, and the conditioning tracks are
> five: Dairy, Slave, Brainwashed, Bondage, Breeding.
> Only the stale names and enumerations were updated;
> the founding text survives in git history.

## What this project is

A painterly fantasy adventure RPG: Solenne, a proud knight, and
Umbra, the cursed alter ego who shares her body. Battle-Lust is
the expedition clock; Depth is the campaign-long conditioning
ratchet; the conditioning tracks (Dairy, Slave, Brainwashed,
Bondage, Breeding) are
cravings with economies and endings; the Untouched Path is the
abstinence hard mode. The build doubles as the Moonlight Track
(M1–M8) for Hands-On — building the game is the curriculum.

## Documents of record

- `docs/roadmap.md` owns the build — architecture, slices
  S0–S9, gates G0–G6, the new-tooling map, and the open forks.
- `docs/design-conditioning-tracks.md` owns the tracks —
  sessions, the benefit engine, craving, the five
  conditioning tracks, track interactions, and the Untouched Path.
- `docs/design-hypnosis.md` owns Depth — the tier bargain,
  triggers, imprinting, and the fusion with Battle-Lust.
- `.agents/memory/` owns state — current, decisions, handoffs.
  Findings go to the inbox first and are promoted when
  validated. Design changes are recorded in `decisions.md`.

## The architecture law

- `moondeep-core` is the game: pure Rust, **zero engine
  references**, deterministic, headless-testable. Every rule —
  Battle-Lust, Depth, tracks, craving, the vow — lives here.
- `moondeep-app` is the shell: it renders core state, forwards
  input, presents the rig, and plays audio. **The shell never
  decides a game outcome.** If a number changed, core changed
  it. Dialogue reordering, disobedience substitution, ending
  evaluation — all core decisions the shell only renders.
- No engine types cross the boundary. Core speaks in its own
  types; the shell translates.
- Tracks are data, not code paths: a new track is a record
  (act, install, economy, agency expression, presentation
  stages ≤ 3, agency-flip ending) plus its per-heroine
  hidden-desire line.
- Illegal transitions return typed errors — never panics, never
  silent no-ops.

## Numbers and determinism

- Starting values are the design docs' numbers. Open questions
  in the design basis (band edges, the disobedience curve) are
  **our** tuning constants, named as such in the one `tuning`
  module, each sourced to its doc section — never smuggled in
  as if sourced.
- Fixed-step evaluation; no wall-clock randomness anywhere.
  Every roll draws from the run's seeded RNG stream at a
  defined tick point. Same seed + same inputs = same campaign,
  byte-for-byte in the event log.
- Anything that touches the RNG stream ships with a twin-run
  determinism proof.

## Gate discipline

- Slices land under the roadmap's gates (G0–G6). Test counts are
  **floors set at slice start**; a slice that lands under its
  floor has not landed. The test split is half validation, half
  adversarial.
- Report exactly what ran: tests passed/failed, clippy and fmt
  state, what was skipped. Never claim a gate that did not run.
- Nothing is called "the game" in public-facing text before the
  studio play gate (G6) passes — before that, "the build at
  gate Gn".
- Each slice uses the Bevy tooling the roadmap §3 assigns to
  it; that assignment is the learning curriculum, not a
  suggestion. `bevy_egui` is the debug/inspector lane only and
  never ships in the release surface.

## Style, texture, and audio rules

- Art lane: painterly. Characters are dense-mesh rigs over
  character-pipeline painted art, driven by the studio rig
  runtime; presentation interpolation is shell work, state is
  not.
- Texture ladder: build and test at the highest quality first
  (lossless masters, full resolution), then step down
  incrementally with measurements at each step. The shipping
  floor is set by eye, one tier above the step that stops
  cutting it.
- Audio silence: generation, QC, and verification are silent
  (loudness, waveform, file metrics only); nothing autoplays;
  audible testing happens only when the studio expressly
  presses play.
- Reaction audio follows the torori contracts: layered loops
  plus event one-shots on the fixed-step clock. The
  conditioning trigger snap is the **identical sample every
  time** — the deliberate inversion of the shuffle-bag rule.

## Attribution and hygiene

- Public artifacts carry studio attribution only:
  Nice Thoughts Ranch.
- Keep lists, modules, and file entries in alphabetical order
  unless dependency order requires otherwise.


## Shell — Slint + Android (centrally added)

- One core, two shells: `moondeep-core` (pure Rust, zero engine refs, deterministic, headless-testable) is authoritative; `moondeep-app` (Bevy, desktop) and `moondeep-slint` (Slint, Android-first) only render core snapshots and forward input as core commands. The shell never decides a game outcome — if a number changed, core changed it.
- Slint pin is **1.19.1** (Decision 6 final resolution, 2026-11-26: FEASIBLE-WITH-CHANGES; desktop Slint build is a dev/tuning surface only, Decision 8; package/version continuity under `ai.ntranch.moondeep`, Decision 9; tilt is opportunistic only, drag/pointer parallax is the baseline, Decision 7).
- Packaging precedent is Torogao Mobile's hand-rolled pipeline (`cargo ndk -t arm64-v8a -t x86_64`, `build.rs` compiling `.slint` sources). Note the census finding: the checked-out design branch carried only APK `.idsig` artefacts in `crates/moondeep-slint/` — re-verify the packaging route on the live tree before claiming an APK build.
- Animation inside the shell follows `game-nsfw-authoring-author-moondeep-animation`, not this skill.

## Track-data authoring (centrally added)

- Tracks are **data, not code paths**: a new track is a record — act, install, economy, agency expression, presentation stages ≤3, agency-flip ending — plus its per-heroine hidden-desire line (`docs/design-conditioning-tracks.md` owns the five tracks: Dairy, Slave, Brainwashed, Bondage, Breeding).
- Studio narrative rule (binding): conditioning never installs a foreign desire; each track surfaces a hidden desire or dissolves a block. That per-heroine line is the consent-legibility device, not flavour.
- Depth is the amplifier: conditioning gain × (1 + 0.25 × Depth tier). Tuning constants live in the one `tuning` module, each sourced to its doc section; open design questions are named as ours, never smuggled as sourced.
- Illegal transitions return typed errors — never panics, never silent no-ops.

## Festival / demo shipping (centrally added)

- Demo doctrine applies: a demo is production-esque — real UI/UX, sound, features; a slice of the finished product, never a systems demo.
- Festival phase-1 shape of record: age-gate screen present, silent audio backend (audio silence rule: generation/QC silent, files only, Owner presses play), Windows route proven by cross-compile with **no real-Windows run** claimed unless one happened.
- Nothing is called "the game" in public-facing text before the studio play gate **G6** passes — before that it is "the build at gate Gn".
- Report exactly what ran (tests, clippy, fmt, skipped items); never claim a gate that did not run.

## Guardrails

- Preconditions: the slice and gate set (S0-S9, G0-G6) are named from docs/roadmap.md and the core-first split is stated — moondeep-core decides, shells only draw.
- Forbidden: putting game decisions in a shell; announcing a slice landed below its gate's test floor; authoring MoonDeep animation under this skill (that is the animation skill's Kotama grammar route).
- Stop conditions: a gate's test floor is unmet or a shell carries decision logic — the slice does not ship or announce as landed.
- Owner escalation: canon changes (heroine, track set, gate floors), festival/demo release decisions, and fork resolutions in the roadmap are the Owner's acts.

## Outputs

- Artefacts and homes: the slice's moondeep-core changes with its gate evidence, track-data authoring in the design docs' terms, and festival/demo builds cut from the gated tree.
- Verification: the named G0-G6 gates pass at their test floors on the artefact itself, and core/shell separation is read in the diff — no decision code in the shell crates.
- Failure output: a failed gate is recorded with its measurement in the slice record — the slice is re-built to the floor, not announced past it.
