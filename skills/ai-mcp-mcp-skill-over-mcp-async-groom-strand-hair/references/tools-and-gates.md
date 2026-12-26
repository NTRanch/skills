# Tools and gates of record

- Crate: `crates/torogao-author` (torogao), module `src/groom.rs`.
- Types: `GroomSpec { character, locks }`, `GroomLock` (guides with root /
  direction / length_m, `CurlParams { radius_m, turns, phase_rad }`,
  per-lock `tint_rgb`); `freeze_sha256()` identity.
- Functions: `derive_groom` (pure mesh-to-groom derivation),
  `render_groom` (canonical byte render, 8 segments per strand).
- Bounds: 4,096 locks / 256 guides per lock; non-finite guides,
  out-of-range tints, undersized scalp bands refuse by name.
- Landing gate: crate lib suite 81 passed / 0 failed; twin renders
  byte-identical; envelope readings inside the Class A bands.
