---
name: game-nsfw-character-build-fleet-parametric
description: >-
  Build a fleet character's rig parametrically: foundry spec of record
  → the D-654 parametric builder (build_character.py) → panel
  completion (36 → 57 Fac_ targets by panel algebra) → springs payload
  derived by key and probed in the estate harness → A10.2 census +
  A10.1 bend battery gates → pin artefacts (blend + GLB). Keeper
  portraits govern specs; pins are evidence. Use when building a rig
  for a cast member who has a spec but no 3D artefact, running a fleet
  rig batch, completing a face panel, or deriving a springs payload.
  Trigger keywords: parametric build, fleet rig, build_character.py,
  D-654 builder, panel completion, foundry spec build, pin admission,
  springs derive and probe. Do not use for finish work on an existing pin — that is game-nsfw-character-run-finish-tranche's surface.
compatibility: Requires the D-654 builder of record (build_character.py, torogao-models-20261104 build tree, hash-pinned copy) and the estate rig harness on primo (torogao-rig SoftbodySim probe).
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: art-and-media
  content_label: adult
---

# Fleet Parametric Builds — spec → builder → panel → springs → gates → pin

This is the estate's standing rig-production route (14 fleet bodies
in two batches plus Alma, 2026-12-01, all gate-passed). It replaces
the fit-a-skeleton-onto-a-likeness-mesh chain wherever the subject
has a foundry spec: **a parametric build carries its rig by
construction** — the builder authors skeleton, weights, and the
morph panel from the spec in one pass, so there is no transfer step
and the fit-lane gates become the verification surface.

Read the rig-lessons ledger before building
(`~/workspace/rig-lessons-20261127/LESSONS.md`); append before
closing. Official Blender 5.3.0 build throughout.

## 0. Governance and intake

- **Keeper-portrait governance of specs:** the keeper portrait is
  the governing canon source for characteristics built into specs
  of record. Pin measurements remain artefact evidence; where
  portrait and pin conflict, the conflict is reported and the
  portrait governs the canon entry. Cross-keeper rulings bind
  per trait (Alma's hair is governed by the D-064 keeper, not the
  cow-maid keeper).
- **L-159 (spec ≠ artefact): a spec of record is not a mesh
  artefact — census the artefact class the lane consumes before
  dispatch.** The batch-1 lane was dispatched assuming each girl's
  "pin" named a fittable artefact; firsthand census proved the
  second cast held specs, keepers, and spec-JSON pins — and no
  mesh at all. A census that proves specs exist says nothing about
  meshes. Name the producing step for any absent class — here,
  that step is this build.
- Verify every input by sha256 in-lane before building: her
  foundry spec of record (fleet home, against the minting record),
  her canonical pin, the shared build inputs, the defaults table
  v1.1.0. A hash mismatch stops the girl, not the batch.

## 1. Parametric build (D-654 builder)

- Builder of record: `build_character.py` (torogao estate-records
  `torogao-models-20261104/build/`; hash-pin the copy you run —
  batch 1 ran `b50faeb2…`, batch 2 a lane copy `70d2e685…`; record
  which). It built every principal's pin and every fleet body.
- **Invocation (the entry point of record).** The builder is
  a Blender `--python` script, not a CLI — run it under the
  official Blender 5.3.0 build in the form:
  `blender --python build_character.py -- <workdir> <spec.json>`
  where the arguments after `--` are read as
  `argv[0]` = workdir, `argv[1]` = the spec JSON path inside
  it; spec fields `z_scale` / `radial_scale` default to 1.0
  when absent. The per-girl pipeline driver is
  **`run_girl.sh <girl> <BodyObjName>`**, which runs the
  stages in order: build → expect → census → battery →
  controls → springs → probe. **The builder has no versioned
  repo home yet** — it lives only as hash-pinned lane copies
  (batch 1 `b50faeb2…`, batch 2 `70d2e685…`, §1 bullet above);
  giving it a repo home is Owner item T7 in the D2 audit
  (`~/workspace/skill-card-audit-20261201/buildout/D2.md`
  §4) — do not invent a home for it, and hash-pin the copy
  you run.
- Run it on her keeper-admitted foundry spec. It authors the
  skeleton, skin weights, and the morph panel from the spec in one
  pass. There is **no Data Transfer step in this chain**, so the
  L-157 failure modes (transfer writes only into pre-created
  groups; nearest-surface transfer fails silently across rest-pose
  divergence) cannot occur — run the L-157 *verification tells*
  instead as census checks (§4).
- Gate the build with the builder's own gate + build_record census
  before anything downstream consumes it.

## 2. Panel completion (36 → 57 targets)

The builder authors **36 `Fac_` targets** per girl; the base panel
of record carries **56 `Fac_` keys**. Completion adds the 21
base-only keys by **panel algebra** (panel-completion-cure record):

- Two derivation methods were investigated and **rejected on
  measurement** — world-space surface transfer (reconstruction RMS
  ≈ the keys' own travel) and region-normalized field-shape
  transfer. Do not revive them without new evidence.
- Each missing key is constructed from **her own stored deltas** by
  the measured construction table (viseme ladders at their measured
  gains — Aa2 0.62·Aa, Ee2 0.75·Ee, Ii2/Oo2/Uu2 0.80×; Wink2 =
  1.22 × her Wink per side; Gaze = uniform slide of her MidUp vert
  set at ±4.675 mm; pupil maps exact planar maps; composites refit
  by least squares on the artefact, rule 4). No vertex data crosses
  between girls or from the base.
- Verify the girl-side algebra preconditions before trusting any
  key (MidUp uniform slide, std 0.000; HalfClose = 0.5 × Close
  exactly — the generic definition per the 2026-12-01 ruling;
  Prima's 0.45 × Close + correction is her per-character tuning).
- Gates: basis + every pre-existing key byte-equal (identity);
  every new target matches its named construction recomputed from
  the pin (formula/rule-10 probe, worst diff ~6e-8 m); planted
  controls TRIPPED — swapped key data fails the formula gate, a
  +1 mm basis perturbation fails the identity gate.
- Landing shape depends on the artefact's nativity: blend-native
  girls are cured in their pin blends; GLB-native girls receive
  the cured GLB by direct binary append (Blender re-export splits
  seam verts and breaks pin indexing — measured). Panelbar on the
  completed artefact: **56/56 keys** is the gate (Alma's produced
  artefact passes 56/56; key travel is measured, e.g. `Exp_Torogao`
  10.65–20.85 mm across girls).
- Note the count distinction: 57 `Fac_` **targets** on the body
  mesh = 56 panel keys + Basis-adjacent accounting per the cure
  record's tables; cite the artefact's own census, not a formula.

## 3. Springs payload — derive by key, then probe

Estate rule (MATRIX rule 5): a softbody payload is **derived by key
from the defaults table (never copied values) AND probed in the
estate harness**; a spec-side binding without payload + probe is
PARTIAL.

- Derivation bound by key to defaults-table v1.1.0 per her spec's
  `physics.spring_profile_ref`; formula-vs-table-row cross-check
  PASS. Where a spec carries stale convenience digits, the key
  governs and the drift is recorded in her derivation record
  (Sloane/Lux stale pair).
- Probe in the estate harness (torogao-rig SoftbodySim): all
  regions in the declared band, equilibria stable. Planted
  controls **C1** (parser refusal `TRG-EXT-001`) and **C2**
  (drag-0, out of band as designed) TRIPPED per girl.
- **Unbound stays unbound, named:** while her cup is NO-EVIDENCE,
  bust springs bind no `at_cup_*` profile and hair springs stay
  unbound where her spec says so — the payload carries the
  parser-neutral base blocks, labelled, and the resolver is named
  (the cure-A measurement on her now-admitted build;
  game-nsfw-character-bind-cup-grade). Byte-identical payloads across girls
  with the same region set are an expected consequence of
  table-by-key derivation; the per-girl binding lives in her
  derivation record, chained to her spec hash.
- EXT_SECT embedding of payloads belongs to the downstream bake
  lane, not this one.

## 4. Gates — A10.2 census + A10.1 battery

- **A10.2 export census:** blend-side expectation vs GLB (skins,
  joints, per-mesh morphs, weight coverage). Required reads:
  **0 zero-weight verts, 0 over-4 verts** on every mesh; hand/finger
  mass present on all hand groups (the L-157 tell).
  - **L-160 caveat:** the glTF exporter hides unskinned vertices
    behind a `neutral_bone` (skin grows by one joint, weights read
    clean) — **a GLB zero-weight count alone never carries the
    census.** The verdict rides on the pair of signals: blend-side
    zero count + GLB joint-count equality with the blend.
  - Planted controls TRIPPED per girl: 50 zeroed body verts
    detected exactly (50/50); a planted bone rename detected by
    name (census fails as designed).
- **A10.1 bend battery:** rotation-from-rest convention of record;
  5 poses (elbow, knee, hip, shoulder, spine) + weight leak —
  PASS required. (For panel-completion-only tranches the
  differential form against the byte-identical pin is the named
  substitution; a fresh build takes the battery directly.)
- **Determinism:** a twin-run in a clean directory reproduces the
  GLB byte-identical (Sadie control).

## 5. Pin admission

The panel-completed blend + GLB hashes are her pin artefacts of
record; the raw build blend/GLB are retained beside them as the
build artefact. Old pins are untouched and remain superseded
evidence-of-record (cleanup exclusion applies). Rule-13 strike in
the same act: estate pin listings are re-pointed at the new hashes
with the landing record cited.

## 6. Ledger lessons that bind this route

- **L-159 (spec ≠ artefact)** — §0 above.
- **L-159 (rig by construction; numbering collision of record —
  two entries carry L-159)** — a parametric build carries its rig
  by construction; the fit-lane gates become the verification
  surface; a missing scale dial is derivable only where the
  estate's own convention or the shared frame supplies the
  measurement (§8).
- **L-160 (neutral_bone)** — §4 above.
- **L-161 (pb_underbust is a pure underbust lever)** — probing the
  chassis at pb_underbust 0.3/0.5/0.7 moved ring 18 by 9.314 cm per
  slider unit, linear, with ring 24 unmoved: bust and underbust
  solve independently from a spec's own ring circumferences. A
  girl with spec ring circumferences but no cup grade can have
  both rings solved from her own evidence — and no grade is bound
  by the solve.
- **L-162 (beyond-range heights)** — the pb_height_scale range is
  0.94–1.075 (1.557–1.780 m). Beyond it: **bake at the ceiling,
  run composition verify on the bake first** (it checks the bake's
  own height factor; post-scaling first would void the identity),
  then apply a uniform post-scale P as a separate recorded step —
  mesh vertex data incl. every shape key ×P, object locations ×P,
  armature object scale h → h·P — and verify by read-backs.

## 7. The Alma pattern — when the only independent model is inadmissible

Alma had no rig and exactly one independent 3D model: an unskinned
statue. The statue route was **REFUSED** (Hop-2 registration refused
on proportion; the statue body route retired) — a donor that cannot
be admitted is measurement evidence only, never a registration
target, and her skinned `alma-base.glb` is the template itself
(circular as a fit donor).

The pattern: **build parametrically from her spec** (the assembly
carries the canonical armature by construction — Alma's artefact:
162 bones, 339 morph targets), with `alma-base.glb` used as
measurement evidence only. Her authored set = hash-asserted
template defaults + exactly the overrides her evidence commands
(bust solved by inverting her spec's own bust-ring circumference
through the L2 sweep; underbust probe-solved per L-161; height per
L-162) — everything else stands DEFAULTED and is flagged DEFAULTED,
because no instrument maps her spec's section stations to the
chassis's landmark stations and solving from mismatched stations
would be estimation, not measurement.

**Carry the named remainders honestly** (Alma's, of record):
band proportions are the template's at her height/girths (the pb_
set has no band axes; `alma-base.glb` remains the proportion-true
measurement artefact); the face is the template's face (donor
transfer halted on its machinery precondition); the hair is the
template's geometry (her honey-blonde governance binds the finish
programme's hair tranche); her cup stays **NO-EVIDENCE** — the ring
solves are body authoring, not a grade binding. A produced body
with named remainders outranks a refused donor forced into service.

## 8. Vivienne's scale derivation

Her pin and spec deliberately lack `radial_scale`/`z_scale`. The
admitted spec is **not edited**; the derivation lives in the lane
record:

- **z_scale = 1.0000** by the estate convention z_scale = spec
  height / 1.68 — validated against the recorded population (it
  reproduces all eight other second-cast z_scales to 4 dp);
  her height is 1.68 → 1.68/1.68 = 1.0000.
- **radial_scale = 1.0000** — every radial row of her spec is
  identical to the shared parametric base frame; the measured
  ratio of her pin geometry to the base is exactly 1.0000 on every
  radial measure, corroborated by her D-654 pilot build reading
  her spec at face value.
- Honest limit: radial_scale is an authoring dial; for the other
  eight girls it is not recoverable from geometry either (same
  shared frame). An unrecorded non-1.0 dial is unrecoverable, not
  estimable; a future character-authoring act supersedes 1.0000
  here (rule 13).

## Hand-off checklist

- [ ] Rigged blend + GLB per girl in the lane tree of record;
      build artefacts retained.
- [ ] Census + battery + panel-gate evidence per girl.
- [ ] Part/assembly record per girl: named body, face-panel,
      hair, garment, and prop parts; the joint or seam owning
      each part; palette/material anchors; per-part census
      beside the assembled-whole census.
- [ ] Springs payload + derivation record per girl, ready for the
      bake lane's EXT_SECT embedding.
- [ ] Named remainders per girl (unbound springs, scale
      derivations, DEFAULTED fields) — in the record, not implied.
- [ ] Ledger lessons appended; skill-trust recorded.

## Sources of record

`~/workspace/fleet-buildout-20261201/MATRIX.md` (fleet census,
completion definition, rule 5) · `RIGS-BATCH1-RECORD.md` +
`RIGS-BATCH2-RECORD.md` (the chain per girl, gate results,
Vivienne's derivation) · `PRINCIPALS-RECORD.md` (the Alma pattern
§2, springs §3, L-160–L-162 evidence) ·
`~/workspace/panel-completion-cure-20261201/RECORD.md` (panel
algebra, construction table, landing shapes) · rig-lessons ledger
L-159–L-162.

## Intake addendum 2026-12-24 — Cage topology audit as a §4 pre-battery leg

Technique adapted clean-room from BYORig (MIT; generation stage excluded by doctrine), link intake 2026-12-24; SFW counterpart in `game-3d-rigify-blender`. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Before the A10.1 bend battery spends a run, the parametric cage passes a topology audit: diamond hinge construction at every hinge joint (three outer rings, one inner), at least four uniform axial rings on every twist segment, concentric buffer rings at the shoulder/armpit, zero non-manifold edges or degenerate faces, and a landmark check that each named joint's rings sit at the joint's measured position. A cage failing the audit is rebuilt — weights are never painted around a topology defect, and the battery is not run to discover what the audit already names.

## Intake addendum 2026-12-24 — Skin audit as a §4 pre-battery leg

Technique adapted clean-room from SkinTokens / TokenRig (MIT code; learned proposers are model intakes, gated before first load), link intake 2026-12-24; SFW counterpart in `game-3d-rigify-blender`. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Any rig entering §4 — hand-built or proposed by a learned auto-rigger — is first graded on five named skin measures: bone containment, joint coverage, skin sparsity at the archetype cap, deformation smoothness (no single-vertex weight spikes), and cross-part bleeding (no weight shared between disconnected parts). A learned proposal failing any measure is rejected whole, never hand-repaired into admissibility; a hand-built rig failing one is cured at the weights, with the failing measure named in the record. The audit is an earlier, cheaper gate — A10.1/A10.2 still decide admission.

## Guardrails

- Preconditions: a foundry spec of record exists for the cast member and her keeper portrait governs the spec; the builder copy is hash-pinned before it runs.
- Forbidden: treating the spec as a mesh (the builder builds from the spec, the spec is not the artefact); deriving springs by any route but derive-by-key then probe; admitting a pin whose A10 gates have not run.
- Stop conditions: the A10.2 census or A10.1 bend battery fails, or the springs probe disagrees with the derived payload — the pin is not admitted.
- Owner escalation: pin admission acceptance and any spec/canon change are the Owner's / gate lane's acts; the keeper portrait governs, judged by the Owner's eye.

## Outputs

- Artefacts and homes: the pin artefacts (blend + GLB) in the fleet build tree of record, with the spec, panel and springs evidence beside them.
- Verification: A10.2 census + A10.1 bend battery, the springs probe in the estate harness, and the hand-off checklist completed.
- Failure output: a failed gate is recorded with its census/battery output — the artefact is not called a pin over a failed gate.
