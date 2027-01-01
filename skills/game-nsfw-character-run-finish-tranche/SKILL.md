---
name: game-nsfw-character-run-finish-tranche
description: >-
  Run a per-girl finish tranche on the Prima pilot template: author an
  append-only lightmap UV (TEXCOORD_2 — the pin's TEXCOORD_1 is a live
  toon data channel and is never overwritten), bake AO in Cycles behind
  a planted control and cross-check it against the estate estimator,
  audit the hair per girl against her own keeper (the D-H1 pattern),
  prove toon integration by pixel-diff, and preserve the rig by
  accessor byte-identity — with frame-class captioning (rule 9)
  throughout. Use when finishing a character artefact, running a finish
  tranche for a cast member, authoring a lightmap UV set, or baking AO
  for a pin GLB. Trigger keywords: finish tranche, TEXCOORD_2,
  lightmap UV, AO bake, occlusionTexture, D-H1 hair audit, toon
  integration, finished-class. Do not use to build a rig from a spec — that is game-nsfw-character-build-fleet-parametric's surface.
compatibility: Requires primo Blender (the Cycles AO route) and the finish-programme records of record on hatch; the per-girl keeper portrait is required for the hair audit.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: art-and-media
  content_label: adult
---

# Finish Tranches — the Prima pilot template, per girl

A finish tranche takes one girl's admitted pin from construction
grade to finished grade. Construction grade on the pilot was
measured to be a **surface deficit**, not a geometry or rig deficit:
bare `baseColorFactor` skin/cloth, no baked occlusion anywhere.
The pilot (Prima, 2026-12-01) proved finished grade is achievable
in this estate; hair construction is the one surface that did not
reach it, for a measured geometric reason (§4).

**Canon pin first:** her admitted pin GLB + blend + bundle manifest
hashes, and her keeper portrait. The keeper portrait governs
characteristics. Official Blender build for any IK-carrying work.
Rule 4: constants marked Prima-shaped below are re-derived per girl,
never templated. Rules 9/10/13 in force throughout.

## (a) Lightmap UV — append-only TEXCOORD_2

- **The pin's TEXCOORD_1 is a toon data UV, unusable for AO and
  never overwritten.** On Prima's pin it is quadrant-partitioned
  (Body / Face / Garment / Hair bands) and is the toon path's live
  data channel; measured as a lightmap set it fails outright
  (multi-claim 0.9124). Overwriting it would break the toon
  integration gate (§5). The B3-era finding "estate GLBs carry no
  TEXCOORD_1" was measured on an older artefact and does not
  transfer to pins — re-measure on the serving artefact.
- Author the lightmap set **append-only as TEXCOORD_2**, following
  the estate tool's island rule: islands = vertex-connected
  components; flattening = projection onto the covariance
  eigen-plane (the other two eigen-planes as deterministic
  fallbacks; an island refusing all three is a named refusal);
  shelf packing at uniform density; FacePlate islands at a density
  weight (Prima: 2× — a Prima-shaped constant, re-derive).
- The estate tool `render3d-lightmap-uv` authors TEXCOORD_1 and
  refuses (fail-closed, correctly) both a pre-existing set and a
  hair island it cannot flatten. Hair handling: the target set is
  the skin/face/garment primitives (Prima: 31); hair is excluded
  from the authored set, and the tool's missing hair-exclusion mode
  is a named follow-on for its owning lane, not a reason to force it.
- **Bar (multi-claim, texel-exact census at 1024² —
  `render3d-finish census --in <glb> --texcoord 2 --grid 1024`):
  ≤ 0.01 per surface group.** Prima achieved: Body **0.0055**, Face **0.0000**,
  Garment **0.0042**. Coverage bar ≥ 0.08 per group: Prima Body
  0.193, Garment 0.305 pass; **Face 0.0499 vs 0.08 is a named
  shortfall, not waived** — 52,372 texels serve the FacePlate; the
  shortfall is share of a shared atlas, not consumability, and
  raising it means shrinking body/garment. Record a shortfall the
  same way: measured, named, unwaived.
- Controls: a copy with the authored set stripped must fail the
  gate by name; a copy with one primitive's UV collapsed to a point
  must show that primitive's coverage ≈ 0. Twin authoring run must
  be byte-identical (Prima: `dadd6fb0…` both runs).
- Two authoring designs were measured and rejected on Prima
  (per-part two-plane: multi-claim 0.119; four-chart per-vertex:
  0.160, seam-stretch dominated) — the island rule is what passes,
  which corroborates the estate tool's design. Do not substitute a
  cheaper unwrap without measuring it against the bar.

## (b) AO bake — Cycles, control first, cross-checked

- **Validate the bake route with a planted control before baking
  the girl.** Cycles, official Blender 5.3.0, world AO distance
  0.35. The control's first run FAILED (grounded footprint 0.9373)
  with confirmed cause: **a box exactly coincident with the ground
  plane puts bake ray origins inside the box — leave a 2 mm gap**;
  with the gap the control passes (grounded 0.0108, floating 1.0000,
  open 1.0000). Investigate-and-reproduce: no bake is trusted until
  its control passes in the same session.
- **Cross-check Cycles against the estate estimator**
  (`render3d-ao-bake`) on a shared part/UV set before the full bake:
  Prima's torso check read median |Δ| 0.0000, Pearson 0.9373, mean
  |Δ| 0.0248 — agreement on par with the B3 gate's own standard.
- Bake on TEXCOORD_2; bind as `occlusionTexture {texCoord: 2,
  strength: 1.0}` by append-only GLB surgery (`render3d-finish bind
  --in <glb> --ao <bake.png> --out <finished.glb> --materials
  <names> --texcoord 2` — it flood-fills from its own census mask,
  emits the surgery record, and refuses a material already carrying
  an occlusionTexture rather than rebinding). Flood-fill uncovered
  texels to white from the census mask so uncharted surface is
  never darkened. Never bind a bake made into the pin's overlapping
  TEXCOORD_1 space — it is last-writer-wins across shared texels
  and is not consumable (Prima's `prima_ao_uv1.png` is kept as
  evidence of the finding only).
- **Contact-structure gate:** over covered texels, mean occlusion
  in (0.45, 0.97) **and** ≥ 2% of texels below 0.60. A flat-white
  AO (mean 1.0 / 0%) must FAIL this check; the unbaked pin must
  FAIL the no-bare-factor check by name.
  - ~~Prima: mean 0.9615, 3.90% < 0.60 — pass~~ — **STRUCK
    2026-12-01 (rule 13):** those two floats are irreproducible
    from the lane's own artefacts by any route tried (uv1/uv2
    masks × uv1/uv2 bakes, flips, rotation, transpose, inversion,
    and re-running the surgery script's own arithmetic). Evidence:
    build-out #1 lane F3,
    `~/workspace/skill-card-audit-20261201/buildout/F3.md`.
  - **Artefact-true statistics (F3, measured on the finished
    GLB's embedded AO image; census mask bit-identical):** mean
    occlusion **0.3688**, **67.30%** of covered texels < 0.60
    (report fields: `ao_mean_covered` 0.3687582617004772,
    `ao_frac_below_0.60_covered` 0.6729911316971713). On these
    statistics the gate's **mean arm FAILS** (0.3688 ∉
    (0.45, 0.97)) while its contact-presence arm passes by a wide
    margin; the promoted `render3d-finish bind` therefore
    **exits 2 with `contact_structure.pass: false`** on Prima's
    own inputs. **This gate is NOT passed for Prima — do not
    present it as passed.** PRIMA-RECORD §(b)'s own correction
    (and `evidence/surgery-report.json`'s) remains **owed by the
    finish programme** (F3 remainder R1); this skill records the
    strike, it does not rewrite that record.
- **Tooling finding 1 — CURED (2026-12-01, F2 lane): the
  identical `--uv-set` grids were a stale-build artefact, not a
  tool defect.** The Prima lane's probes ran a pre-`--uv-set`
  binary (`f48f6e57`) that silently ignored the flag; at the
  census ref the sets genuinely differ (lightmap GLB: set 0
  63,864 covered / 63,864 multi-claimed vs set 1 5,276 / 0 at
  256²), and the lane-era numbers reproduce byte-exact only at
  the lane-era ref. Full evidence:
  `~/workspace/skill-card-audit-20261201/buildout/F2.md`;
  PRIMA-RECORD's finding 1 carries the rule-13 correction.
  Standing caution that survives: a bake manifest without a
  `uv_set` field is from a pre-`--uv-set` build and its set
  claims are void — check the manifest before trusting a bake.
- **Tooling finding 2 — Blender Eevee does not shade glTF
  `occlusionTexture`.** The importer preserves it in a "glTF
  Material Output" group but nothing consumes it in Eevee (a solid
  0.4-grey occlusion control render differs from the pin render on
  0.000 of pixels). Therefore verdict-pack AFTER frames apply the
  bound AO as a **base-colour multiply in a render-only scene** —
  the glTF spec's occlusion semantics — **and are captioned as
  such**. The GLB of record carries the spec binding; engines that
  implement occlusionTexture consume it directly.

## (c) Hair audit — per girl, against her own keeper (D-H1 pattern)

Hair is **re-measured per girl, never templated**: the defect lives
in each hair build, not in the shared pipeline (Lux closed the same
day with D2 volume / D3 fringe as admitted partials).

- Reproduce the audit geometrically, not by eye alone: count front
  lock/fringe vertices inside the eye band in front of the eye
  plane, and the mouth band. **D-H1 (Prima):** from dead front the
  fringe occludes the face, visible only through a centre slit —
  **412 vertices in the eye band** (mouth band: 0), reproduced in
  two independent renderers. Her keeper is centre-parted with the
  face fully open; the portrait governs, so hairv3-as-exported
  does not match her governing design.
- Root-to-tip gradient: sample atlas luminance along hair-mesh UV
  length; bar ≥ 0.05 delta. Prima: 0.0113 — variation exists across
  chunks, not along strands: FAIL, named.
- A hair defect of this class is **not cured inside the finish
  tranche**: re-posing front locks is a geometry change that
  reopens rig preservation (§6) and belongs to a hair-build tranche
  judged against the keeper at judged size. The finish tranche
  records PARTIAL with the measured gap and the named cure path
  (rebuild/re-pose the front lock set to the keeper's design,
  re-measure eye-band occlusion to ~0, re-run gates (a)–(e) for
  the hair group only).

## (d) Toon integration check

- Render toon-on vs toon-off matched frames through
  torogao-render3d's toon model (`render3d-toon-still`, fixture
  built from the finished GLB + bundle). Framing must be verified
  identical, not assumed (Prima: silhouette IoU 1.000).
- **Bar: ≥ 5% of pixels differ by > 0.05 luminance.** Prima:
  17.29% — PASS. Control: a toon-off frame diffed against itself
  must read 0.
- The toon model consumes the pin's TEXCOORD_1/COLOR channels —
  which is why §(a) leaves them byte-untouched.

## (e) Rig preservation — accessor byte-identity

- The finished GLB's geometry, skins, joints, morph targets and
  weights are **byte-identical to the pin's, accessor for
  accessor**; the only permitted deltas are appended
  image/texture data and material fields. Finish is a surface act;
  it may not move the rig. Prima: all **3,579** pin accessors
  byte-identical; the finished file only appends (31 TEXCOORD_2
  accessors, one image, one texture, `occlusionTexture` entries).
- Verifier: `render3d-finish verify --pin <pin.glb> --finished
  <finished.glb>` — per-accessor SHA-256 diff census. Control: one flipped
  byte in a WEIGHTS_0 accessor must be caught by accessor name —
  TRIPPED on Prima (`mesh19:Prima_Body_Torso:WEIGHTS_0`).
- Where this proof holds, the A10.1/A10.2 batteries are **not**
  re-executed and that substitution is recorded as named, standing
  on the pin's admission results plus this proof — never silent.

## Verdict pack (rule 9, throughout)

- AFTER frames are **finished-class only**, rendered from the
  final artefact: face at judged size (face ≥ 512 px tall), full
  body, hair detail crop. BEFORE frames are the pin at matched
  framing, captioned **construction-class**. A FAIL exemplar is
  included where one honestly exists (the BEFORE set is the
  exemplar for any surface that was flat). AFTER frames wired per
  tooling finding 2 are captioned as render-only AO multiply.
- The hair gate's judged-size comparison is an **Owner-eye
  verdict** (rule 10): the lane reports PASS only on the Owner's
  admission; otherwise PARTIAL with the measured gap stated.
- Per-surface verdicts are PASS / PARTIAL / BLOCKED with
  measurements; anything that cannot honestly reach a gate is a
  named remainder with the measured gap — never silently graded
  down. Delivery links' expiry is stated in the pack.

## Cast-derivation template

Transfers unchanged to every girl: the island-rule TEXCOORD_2
authoring, the validated Cycles bake settings + its planted
control, the flood-fill surgery, the census + diff gates, framing
set F (face front, face 3/4, full front, hair crop), the pack
standard. Per-girl inputs: her pin GLB, her keeper portrait, her
material list. Per-girl work that does NOT transfer: the D-H1 hair
audit (§c), the face density weight, the target-part set.

## Sources of record

`~/workspace/finish-programme-20261201/PROGRAMME.md` (gate set,
pilot order, the TEXCOORD_2 amendment) +
`PRIMA-RECORD.md` (all measurements cited above, tooling findings,
cast template) · `~/workspace/lightmap-uv-20261201/RECORD.md`
(the estate tool's island rule, parameters of record, bake
hand-off surface).

## Guardrails

- Preconditions: the girl's pin artefact and her own keeper exist, and the tranche legs (a)–(e) are run on the Prima pilot template's terms.
- Forbidden: overwriting TEXCOORD_1 (the pin's live toon data channel — lightmap UV is append-only TEXCOORD_2); presenting the contact-structure gate as passed for Prima (it exits 2 on Prima's own inputs; the correction remains owed by the finish programme); claiming a gate the planted control did not register.
- Stop conditions: a planted control fails or rig accessor byte-identity breaks — the tranche stops at that leg and the strike is recorded, not rewritten.
- Owner escalation: verdict-pack acceptance under rule 9 and any owed-correction ruling (the Prima contact-gate remainder) are the Owner's / finish programme's acts.

## Outputs

- Artefacts and homes: the finished per-girl artefact (lightmap UV, AO bake, hair audit, toon check, rig preservation evidence) and its verdict pack in the finish workspace of record.
- Verification: planted-control AO cross-check against the estate estimator, toon integration by pixel-diff, rig preservation by accessor byte-identity, and the D-H1 hair audit against her own keeper.
- Failure output: a failed leg is recorded as a strike with its control output — the tranche is not called finished over it.
