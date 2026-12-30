---
name: game-re-port-mechanism-core
description: >-
  Port a prior lane's clean-room mechanism crate into the owning engine's tree
  and grow its recovered-value layer from proof-retained JSON: move the
  mechanism core (never a transplant of the original game's code) into the
  engine tree that owns the title's class, generate the value layer (setting
  rows, tuning tables) from the proof-retained recovery artefacts, and prove
  the port's provenance by twin-run hash identity — the ported build's demo
  output must reproduce the original lane's demo stdout sha256 exactly, on
  both runs. Use when a title's mechanism-only clean-room build must become a
  build inside torogao / lumen / ardor / meister, when recovered payload
  values must be layered onto an existing mechanism model. Trigger keywords:
  mechanism-core port, port clean-room crate, value layer generation, twin-run
  hash identity, demo sha256 provenance, engine tree port. Do not use to port
  original game code, assets, or text — this skill ports estate clean-room
  code only, into the owning org's own tree.
compatibility: Requires the archived mechanism crate of record with its demo hash, the proof-retained recovery JSON artefacts for the value layer, and the owning engine tree with the hatch Rust toolchain.
metadata:
  origin_lane: pixel-art-re-20261220 (Succubus Successor Legs A+B)
  content_label: nsfw
  generated_from: RECORD #250 §6 (2026-12-06) + CLOSURE.md of record (2026-12-20) + Leg B port report (2026-12-20)
---

# Mechanism-core port — a prior clean-room crate into the owning engine's tree, proven by twin-run identity

Registered skill **SK-0690** (skill-trust registry, 2026-12-20).

> Scope discipline: this skill ports **estate clean-room code**
> (a prior lane's mechanism model, written from measured
> mechanism tables) into the engine tree that owns the title.
> It is never a route for original game code, assets, or text
> into a build — the reference→freeze law and the engine
> separation doctrine (equivalent tooling built in each org's
> own tree; no cross-org shared core) bind every step. SFW and
> NSFW titles port into their own org's tree only.

## Preconditions (all verified, none assumed)

1. **The mechanism crate of record exists and is identified** —
   its seat/archive home, its test state, and its demo hash are
   in the title's record. A crate whose demo hash is not of
   record cannot be provenance-checked; recover the hash by
   running the archived crate's demo before touching it, or the
   port proceeds without its provenance gate and says so.
2. **The recovered-value layer's sources are proof-retained** —
   the recovery JSON artefacts (setting values, tuning tables)
   exist with sha256 cited in the closure census. The value
   layer is generated from those artefacts, never re-derived
   from the game and never hand-typed from a record's prose.
3. **The owning engine tree and branch are named** in the lane
   brief, under the estate's push/landing discipline of the day.

## The port

1. **Copy the mechanism core into the owning tree** as a new
   module in that tree's own idiom (edition, workspace values,
   naming). The archived crate stays untouched in its archive
   home — the port is a copy with provenance, not a move, and
   never a dependency on the archive path.
2. **Run the crate's own test suite in the new home first**,
   before adding anything: the mechanism model's validation +
   adversarial tests must pass in-tree unchanged in behaviour.
   A test that only passes in the old seat is a finding about
   the port, fixed in the port, not in the test.
3. **Generate the value layer.** A generator reads the
   proof-retained recovery JSON and emits the tree's data form
   (tables module / data files) — numbers and measured rows
   only, generic labels, no verbatim game text. The generator
   cites each source artefact's sha256 in its output header,
   and asserts the census totals the closure record carries
   (row counts per table) so a truncated source fails the build
   instead of silently shrinking the game.
4. **Wire the value layer into the mechanism model** where the
   prior build used measured-from-code constants or enum-only
   shapes (threshold tables, setting rows, tuning numbers).
   Every replaced constant names its source artefact.
5. **The provenance gate — twin-run hash identity.** Build the
   release binary (`cargo build --release`; `cargo test` does
   not refresh it — the stale-binary trap of record) and run
   the demo twice. Both runs' stdout sha256 must equal each
   other **and** the original lane's demo sha256 of record.
   Identity is the proof the port is the same mechanism, not a
   re-implementation that drifted. Any mismatch stops the port:
   diff the demo traces, find the divergence, fix the port —
   never update the expected hash to match the new output.
6. **Report landing status exactly.** A port is landed only
   when its branch/commit state says so under the discipline
   of the day. A held branch is reported as held, with branch
   and commit named — this skill claims no landing a record
   does not carry.

## Verification (Succubus Successor, 2026-12-06 → 2026-12-20)

- Prior lane (RECORD #250 §6): mechanism-only crate
  `succubus-successor-core` (Rust, std-only, no git repo),
  `cargo test` 24/24 (16 validation / 8 adversarial, incl. the
  planted-error uniform-threshold control), demo twin-run
  byte-identical, stdout sha256
  `b318d991c8916a53ff7c839fb124ae1271b97dfa39437117be19de3534590918`
  on both runs. The crate survives in the cleanroom archive
  (primo `/mnt/bulk2/cleanroom-archive-20261214/build/succubus-successor-delilahs-juicy-journey/build/succubus-successor-core/`).
- Leg A (2026-12-20) recovered the value layer the #250 build
  lacked: setting values in full + 1,301 FSMs' tuning
  (closure census §4a; the recovery method is SK-0689).
- Leg B ported the crate into the torogao tree with the
  recovered-value layer generated from the proof-retained JSON;
  **the port's demo reproduced the #250 demo sha256 exactly**
  (`b318d991…`, per the Leg B report).
- **Landing status, stated exactly as of 2026-12-20: the
  torogao build's landing is ~~HELD on an execution-risk flag —
  branch `pax/succubus-successor-20261220` @ `d2cf0ef8`. The
  port exists on that branch; no landing is claimed.~~**
  SUPERSEDED 2026-12-20 (later the same night): the hold was
  cleared by Pax under the Owner's standing authority
  (2026-12-20 22:27 PT) and the landing completed — the branch
  commit was rebased onto torogao main `5a42cd67` as
  `512a7526`, re-gated brokered on the rebased bytes (39/39
  tests, fmt/clippy clean, demo twin-run sha256 `b318d991…`
  identical to the #250 record), and pushed: torogao
  `origin/main` and the branch both read back at
  `512a75260ae5580170500ea6b21333816189d2bc`. The port IS
  landed; the closure record carries the full account.

Full figures: `references/ground-truth.md`.

## Failure modes

- **Hash-update capitulation** — regenerating the expected demo
  hash from the port's own output destroys the gate. The hash
  of record is the oracle; the port answers to it.
- **Stale-binary verification** — running the demo from a
  test-only build verifies the previous binary. Release build
  first, then the twin run.
- **Hand-typed value layers** — values copied from a record's
  prose tables bypass the proof-retained artefacts and their
  hashes. Generate from the JSON, cite the hashes, assert the
  totals.
- **Cross-org leakage** — a mechanism crate from an NSFW title
  ports only into the NSFW org's tree (and vice versa); the
  pattern is re-instantiated per org, never shared as a core.
- **Move-instead-of-copy** — the archived crate is evidence of
  record for the prior lane; the port never consumes it.

## Guardrails

- Preconditions: the mechanism crate of record is identified (seat/archive home, test state, demo hash), the value layer's sources exist proof-retained with sha256 cited, and the owning tree and branch are named.
- Forbidden: hand-typing the value layer from a record's prose; moving the archived crate out of its archive home (it is evidence of record); porting across orgs into a shared core; regenerating the expected hash from the port's own output.
- Stop conditions: the ported demo's hash differs from the hash of record — the port stops, the demo traces are diffed, and the divergence is fixed in the port.
- Owner escalation: landing a port whose landing is held on a flag, and any change to the archive of record, are the Owner's acts.

## Outputs

- Artefacts and homes: the ported mechanism in the owning engine tree (a copy with provenance), its generated value layer citing each source artefact's sha256, and the twin demo run against the hash of record.
- Verification: the twin demo reproduces the demo hash of record from a freshly built release binary, and the archived crate reads back untouched.
- Failure output: a hash mismatch or a stale-binary reading is recorded with its trace diff — the port is not described as landed on a failed oracle.
