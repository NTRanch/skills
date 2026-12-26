---
name: ai-mcp-mcp-skill-over-mcp-async-fit-character-reference
description: >-
  Fit a foundry character to a reference mesh with torogao's meshfit reference-fit instrument: forward and reverse unsigned gap statistics (mean, RMS, p95, max), the unsigned-distance caveat carried in the report type, and section helpers (centre dip, radius step) read against banked census profiles. Use before claiming a foundry build matches its reference, when a bust or neck miss must be reproduced at census values, or when an oversized surface must be refused rather than measured badly. Trigger keywords: torogao-meshfit reffit, measure_reference_fit, ReferenceFitReport, centre_dip, max_radius_step, foundry fit.
---

# Fit a foundry character to its reference (torogao-meshfit)

Registered skill **SK-0721** (NSFW mirror, own text). The instrument of
record is `crates/torogao-meshfit/src/reffit.rs` in torogao's tree:
`measure_reference_fit(fit, reference)` returns a `ReferenceFitReport`.
This text is written for torogao surfaces; it shares no wording with the
SFW twin skill, by design.

## What the report carries

- `forward` and `reverse` `GapStats` — samples, mean, RMS, p95, max, from
  exact point-to-triangle unsigned distances;
- `sample_density_ratio` between the two surfaces;
- `unsigned_distance_caveat` — a field of the result type. Unsigned
  distance measures how far surfaces sit from each other; it does not
  prove the surfaces correspond, and the report says so itself.

Section helpers in the same module: `centre_dip(profile, chest_depth)`
reads a bust profile's dip as a fraction of depth, and
`max_radius_step(radii)` reads the largest relative step in a radius
profile (the neck-miss shape).

## Procedure

1. **Bound check first.** Surfaces above 262,144 vertices or 524,288
   triangles are refused by name (`RefFitRefused`). Decimate deliberately
   or split the measurement; never let a silent truncation stand in for
   a refusal.
2. **Prove the instrument on synthetics.** A cube against itself reads
   max 0 in both directions; a planted 0.01 m offset reads max 0.01
   (±0.002). If these do not read, stop.
3. **Measure the pair.** Both directions, full statistics, density ratio
   recorded beside them. A lopsided ratio warns that one surface is
   sampled far more thinly than the other.
4. **Read the sections.** Where a census profile exists for the region in
   question, run the section helpers against it: the instrument of
   record reproduces the banked bust reading (dip fraction within ±0.006
   of the census 0.004) and the banked neck step (within ±0.03 of 0.43,
   absolute step within ±0.002 m of 0.0246 m). A build that misses those
   readings is reported as missing them — the numbers are the verdict.
5. **Name the miss shape.** Outlier (max moves alone), systematic offset
   (mean/RMS move), or section miss (dip/step out of band). The cure
   differs per shape; do not blend them into one score.
6. **Record** input identities, both directions, the caveat, and the
   section readings with their census tolerances.

## Failure modes

- Quoting the report without its caveat field: the caveat is schema, not
  garnish.
- Extracting profiles from a GLB inside this workflow: profile extraction
  lives with the census parsers; this instrument measures the surfaces
  and profiles it is fed.
- Eye verdicts: none are made here. Distances and section fractions only.
