# Tools and gates of record

- Crate: `crates/torogao-meshfit` (torogao), module `src/reffit.rs`;
  typed refusal `RefFitRefused` in `error.rs`.
- Entry point: `measure_reference_fit(fit, reference)` ->
  `ReferenceFitReport { forward, reverse, sample_density_ratio,
  unsigned_distance_caveat }`; `GapStats { samples, mean_m, rms_m, p95_m,
  max_m }` per direction.
- Section helpers: `centre_dip(profile, chest_depth)`,
  `max_radius_step(radii)`.
- Bounds: 262,144 vertices / 524,288 triangles per surface, refused by name.
- Landing gate: full crate lib suite 194 passed / 0 failed; the 8 reffit
  tests include the synthetic perfect fit, the planted-offset reading,
  and the banked census-profile reproductions (bust dip, two-lobe band,
  neck step, smooth-taper control).
