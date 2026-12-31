# Ground truth — mechanism-core port (Succubus Successor, 2026-12-06 → 2026-12-20)

Sources of record: RECORD #250 §6 (hatch
`~/workspace/originals-cleanroom-programme-20261204/succubus-successor-delilahs-juicy-journey/RECORD.md`);
Leg A closure census (hatch
`~/workspace/pixel-art-re-20261220/succubus-successor-delilahs-juicy-journey/CLOSURE.md`);
Leg B port report as handed to the skills lane 2026-12-20.

## The crate of record

- `succubus-successor-core` — Rust, std-only, mechanism-only,
  no git repo (verified zero `.git` in the #250 lane).
- `cargo test` 24/24: 16 validation (per-class thresholds
  32/16/16/16/12/16; 34-entry achievement table; milestones
  20/50/100; HP-600 boundary; 9-skin table; DLC key-form
  verification; R18 filter paths; dialog-book validation;
  exclusive voice channel; save round-trip; FPS 60) / 8
  adversarial (save-before-load refusal, tamper refusals,
  four DLC bad-key refusals, dialog refusals, R18 fail-open,
  planted-error uniform-threshold control).
- Demo: rc=0 (60 extracts, 9 achievements, 2 DLC skins,
  filter applied, voice channel at event 6014); twin-run
  byte-identical, stdout sha256
  `b318d991c8916a53ff7c839fb124ae1271b97dfa39437117be19de3534590918`
  on both runs.
- Archive home: primo
  `/mnt/bulk2/cleanroom-archive-20261214/build/succubus-successor-delilahs-juicy-journey/build/succubus-successor-core/`
  (src/lib.rs, src/main.rs, Cargo.toml, Cargo.lock verified on
  disk by Leg A).

## The value layer (Leg A recovery)

Proof-retained JSON from the Leg A seat (seat disposed after
landing; its path is no longer cited — the values and hashes
below, carried in this file, are the record):
`setting-values.json` sha256 `d85ff1c3…` (741,873 B);
`fsm-tuning.json` sha256 `c4532ce2…` (1,301 tuning FSMs);
`target-values.json` sha256 `e4af5de0…`. Recovery method:
SK-0689. Residual: 12,841 / 17,433 FSM payloads not
value-retained (closure R1) — a port generated from this layer
inherits that bound and must state it.

## The port (Leg B)

- Ported into the torogao tree with the recovered-value layer
  generated from the proof-retained JSON above.
- Provenance gate: the port's demo reproduced the #250 demo
  sha256 `b318d991…` exactly (per the Leg B report).
- **Landing: ~~HELD on an execution-risk flag as of 2026-12-20 —
  branch `pax/succubus-successor-20261220` @ `d2cf0ef8`. No
  landing is claimed by this skill or its references.~~**
  SUPERSEDED 2026-12-20: hold cleared by Pax under the Owner's
  standing authority (2026-12-20 22:27 PT); branch rebased onto
  torogao main `5a42cd67` as `512a7526`, re-gated brokered
  (39/39 tests, demo twin-run sha256 `b318d991…` exact), pushed
  and read back — torogao `origin/main` =
  `512a75260ae5580170500ea6b21333816189d2bc`. LANDED.
