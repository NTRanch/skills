---
name: ai-mcp-mcp-skill-over-mcp-async-diagnose-surface-defects
description: >-
  Diagnose surface defects on torogao foundry characters by cause before any corrective work: read the meshfit report's both-direction statistics and density ratio, then the section helpers (centre dip for bust profiles, radius step for neck profiles) against banked census readings, classify the defect shape, and correct only at the cause. Use when a foundry surface looks wrong, a bust or neck miss is suspected, or a fix is about to be applied unmeasured. Trigger keywords: torogao-meshfit reffit, centre_dip, max_radius_step, diagnose surface defect, census profile, cause before brush.
---

# Diagnose surface defects by cause (torogao-meshfit)

Registered skill **SK-0724** (NSFW mirror, own text). Rule of the skill:
**measure first, classify the shape, name the cause — then, and only
then, correct.** The instruments are `crates/torogao-meshfit`'s
`measure_reference_fit` and its section helpers `centre_dip` and
`max_radius_step`, read against the banked census profiles.

## Reading the report

`ReferenceFitReport` gives both directions' `GapStats` (samples, mean,
RMS, p95, max), the `sample_density_ratio`, and the
`unsigned_distance_caveat` as a schema field. Shapes:

- **Outlier** — max alone moves. One region is wrong; find it, do not
  average it away.
- **Systematic offset** — mean/RMS move in both directions. Placement or
  proportion, not surface detail.
- **Density artefact** — a lopsided `sample_density_ratio` warns the
  thinner surface's gap is understated. Re-sample before concluding.
- **Section miss** — the global statistics look mild while a profile
  reading is out of band. Sections catch what aggregates hide; that is
  what they are for.

## Section diagnosis

- **Bust:** `centre_dip(profile, chest_depth)` reads the dip fraction.
  The banked census reading is 0.004; the instrument reproduces it within
  ±0.006, and a two-lobe profile at the other banked census values reads
  0.5095 ±0.01 (band 0.45–0.67). A build outside its band has a named
  section miss, whatever the global gap says.
- **Neck:** `max_radius_step(radii)` reads the largest relative step.
  Banked census: 0.43 relative (±0.03), 0.0246 m absolute (±0.002 m). A
  smooth taper control reads ≤0.24 — a reading above the control band
  with a step shape is a construction defect at the step, not a global
  proportion problem.

## Procedure

1. **Bound check.** Oversized surfaces (over 262,144 verts / 524,288
   tris) refuse by name; a refused measurement is the correct outcome,
   not an obstacle to route around.
2. **Prove the instrument** on the synthetic perfect fit and the planted
   0.01 m offset in the same session.
3. **Measure the pair**, classify the shape from the full statistics.
4. **Read the sections** for any region under suspicion, against the
   census bands above.
5. **Name the cause in writing** with its readings. No name, no fix.
6. **Correct at the cause**, re-measure the whole surface and the
   sections, and confirm no new shape appeared.

## Refusals of method

- The caveat field travels with every quoted report; a statistic quoted
  without it is a misquote.
- Profile extraction from a GLB is the census parsers' work; this skill
  diagnoses from the profiles and surfaces it is fed.
- No eye verdicts: distances, fractions, and steps only.
