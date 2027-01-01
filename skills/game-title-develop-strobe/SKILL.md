---
name: game-title-develop-strobe
description: >-
  Develop Strobe, NTRanch's adult session game: the one-phone
  six-app hub (Status, Session, Store, Protocols, Feed,
  Aftercare), Response x Corruption played to each heroine's
  learnable frequency across Voice/Gaze/Touch/Rhythm tracks,
  six-stage arcs and seasons, the Rust+Bevy workspace
  (strobe-core/-game/-bridge/-tui), the Rust-vs-C# port parity
  proof, and stories/CHARACTERS.md cast-book authoring. Use when
  building, tuning, testing, or authoring content for Strobe the
  game. Distinct from game-title-screen-strobe-assets (screening
  third-party assets) and game-title-strobe-publish (shipping it).
  Trigger keywords: strobe game, strobe-core, phone hub,
  Response Corruption, frequency, heroine arc, strobe stories,
  golden hash, C# parity. Do not use for screening third-party assets (game-title-screen-strobe-assets) or for publication preparation (game-title-strobe-publish) — this skill develops the Strobe game itself.
compatibility: Requires the Strobe repo of record on primo (~/.GH/NTRanch/Strobe — the Rust+Bevy workspace rust/, stories/CHARACTERS.md, TRACKER.md) and the Rust toolchain for the parity and golden-hash gates.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# Strobe — core game development

Strobe (repo `NTRanch/Strobe`): ten heroines (all adults, 24–31),
each with a hidden kink, a six-stage arc (Unaware → flip →
choosing), and two portraits — the woman she performs and the
woman she becomes. Everything runs through one in-fiction phone.
Demo of record: `v0.1.0-demo` (Vivienne's first chapter, GitHub
Releases). `TRACKER.md` is the workstream record; bars move only
on gated evidence.

## Phone hub — six apps, hard cap (D7)

Status (stage, baselines, her learnable **frequency**) · Session
(the encounter) · Store (purchases are new verbs, never stat
sticks) · Protocols (capstones arrive as app upgrades, with her
reaction attached) · Feed (between-session surface; she changes
on every surface) · Aftercare (closes **every** session — a
ritual, not a reward screen). No seventh app.

## Core systems

- **Session = Response × Corruption.** Response is depth now;
  Corruption is how far her desire has grown. Both climb only
  when play matches **her frequency** — the learnable sweet spot
  of her kink. Off-frequency play cools; nothing installs a desire
  she doesn't have.
- **Four Response tracks** — Voice, Gaze, Touch, Rhythm — each
  topping out in a capstone named in her own language; capstones
  are keys (places, verbs, tiers).
- **Stages/seasons:** six stages per heroine; at Craving she
  initiates, at Self-Driven she requests in advance. Each story
  is a **season** on a bounded campaign clock; endings are soft
  landings, never a game-over wall.
- **Safety is machinery:** her comfort limit is a hard stop —
  graceful session end, no progress lost, straight to aftercare.
  Escalation is hers, signalled at her Corruption thresholds.

## Workspace law (rust/)

Dependency direction is one-way, written in `rust/Cargo.toml`:
`strobe-game` and `strobe-bridge` depend on `strobe-core`;
`strobe-core` depends on neither and on **no engine** — no IO,
no clock, no RNG; one action in, one result out, every value a
deterministic function of inputs (`#![forbid(unsafe_code)]`).
Crates: `strobe-core` (pure model: session, progression,
response_track, phone_hub, heroine_profile/state, campaign_clock,
surface_beat, w5_stage, toy_output), `strobe-game` (Bevy 0.20,
pinned `=0.20.0`, builds `--locked`), `strobe-bridge` (Lovense
lane — see `game-title-integrate-lovense-api` / `ai-mcp-mcp-skill-over-mcp-async-operate-ache` safety contract:
master OFF by default, hard ceiling = min(personal, tier,
absolute 20), synchronous stop, 5 s watchdog, no resume),
`strobe-tui` (dev/ops console). The `game/` Unity scaffold
in-tree is **reference only** — D2 (Unity 6000) was superseded
2026-10-25 by Rust + Bevy. Each crate hard-codes `0.1.0` (no
workspace version — a known drift trap; flag it, don't fix it
silently).

## Port parity proof — the discipline

The C# core is the **executable specification**: where Rust and
C# disagree about a number, the C# as-built wins until a ruling
changes it. Verified case-by-case against the C# suite (82 cases;
81 runtime tests in Rust plus `RecordClear_NullStateThrows`
discharged by construction). Gate of record (TRACKER 2026-11-06):
**124 passed / 0 failed, clippy + fmt clean, golden determinism
hash `631d1066…` reproduced from fresh state twice**, demo
packages byte-identical to the gated build. Any core change
re-runs the full suite and must reproduce the golden hash — a
hash change without a C#-side or ruling-side cause is a stop.

## Content authoring

- Stories: `stories/01-vivienne.md` … `10-sadie.md`, one file per
  heroine, in cast order.
- Cast book: `CHARACTERS.md` (text 10/10 of record); the game
  book renders from `book.toml` (mdBook).
- Portraits: Begin/End pairs, keeper workflow — Vivienne's pair
  of record is Begin C1 + End E2. The second portrait is known by
  her eyes; keep the two-selves design, never merge them.
- Cast law: Strobe heroines are different women from the Light
  Show cast — never key Strobe content to Light Show names.
  Manon's vector is bimbofication by her own escalating request;
  feeding/dancer material is superseded wherever it survives.
- Third-party assets enter only via `game-title-screen-strobe-assets`.

## Guardrails

- Preconditions: the heroine, track (Voice/Gaze/Touch/Rhythm) and stage are named from stories/CHARACTERS.md, and the change's parity surface (Rust core vs the C# reference) is stated.
- Forbidden: a seventh phone app (the hub is six, hard cap D7); stat-stick Store items (purchases are new verbs); installing a desire a heroine does not have; skipping Aftercare at a session's close.
- Stop conditions: the Rust-vs-C# parity proof or the golden hash fails, or a comfort limit is hit in play — the session ends gracefully to Aftercare and the change does not land.
- Owner escalation: cast-book canon, stage/season structure changes, and demo release decisions are the Owner's acts; TRACKER.md bars move only on gated evidence.

## Outputs

- Artefacts and homes: strobe-core/-game/-bridge/-tui changes with their parity evidence, heroine story content in stories/, and TRACKER.md bar movements backed by gate output.
- Verification: the port parity proof passes, golden hashes match, and the six-app hub cap and Response x Corruption frequency law are read in the artefact.
- Failure output: a failed parity or hash gate is recorded in TRACKER.md with its diff — the change is re-worked, never landed on a partial proof.
