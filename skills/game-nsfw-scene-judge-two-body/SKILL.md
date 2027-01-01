---
name: game-nsfw-scene-judge-two-body
description: >-
  Judge a two-body (two-character) scene the estate way: contact is
  a declared relation between named anchors on two rigs — authored,
  frozen, and evaluated like a clip — never emergent collision
  physics. A bounded corrector solves toward the declared
  relations (root offsets → G-4 IK limbs → G-4 look-at head/neck),
  contact events couple into G-2 state parameters as reaction, and
  the verdict pack is judged by 17 criteria in three classes
  (instrument gates / performance measurements / finished-form eye
  gates) with planted controls in the same run. Use when building,
  checking, or preparing a verdict pack for any scene where two
  rigs touch, lean, grip, or nearly touch. Trigger keywords:
  two-body, contact set, anchors, interpenetration, verdict pack,
  G-9, grip, ear-lean, reaction coupling, TS-1, planted controls. Do not use for a single-character scene or an SFW scene — this is the two-body NSFW judging discipline, and its verdict pack is evidence, never a verdict.
compatibility: Requires the estate workspace on hatch — the G-9 design and verdict-pack spec of record (animation-gap-g9-20261211) with its contact instrument (tools/g9_contact.py, Python with numpy/scipy) and the skill's references/ criteria files.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: animation-gap-g9-20261211
  category: animation-motion
  domain: research-and-evaluation
  content_label: adult
---

# Two-Body Verdict — the declared-anchor contact discipline

Prepared 2026-12-11 (gap G-9, preparation only — design +
verdict-pack spec + fixtures; **no solver exists yet**). Sources
of record: `~/workspace/animation-gap-g9-20261211/design/DESIGN.md`,
`design/VERDICT-PACK-SPEC.md`, and `RECORD.md` (Parts I + II,
sealed `63cd7c6e…`). The sibling lane's probe
(`tools/g9_contact.py`, a lane script — Python, numpy/scipy) is
the feasibility evidence: a working measure/classify instrument
plus a bounded root corrector, validated against the scene
record's own numbers. It is **not** shared-core code; a solver
lane's first act is to re-express its instrument law in the
estate's Rust format machinery with the same controls as its
battery.

References index (load on demand, not by default):
- `references/verdict-criteria.md` — all 17 criteria (A1–A6,
  B1–B5, C1–C6) verbatim in substance, the pack contents
  checklist, and the fixture limits.
- `references/instrument-and-baseline.md` — the governing
  instrument's law, the FK convention, the rejected instruments
  and their controls, and the measured Solenne×Sable baseline
  the solver must close.

Plain-English version: two bodies in a scene do not "collide" —
the scene *declares* where they touch, approach, or stay clear,
in a document that freezes like a clip. Machinery measures every
frame against those declarations, corrects toward them in a
fixed bounded order, and reports whatever it cannot fix. Numbers
gate the instrument; the Owner's eye gates the scene.

## The model

- **Anchors are rig property; roles are scene property.** An
  anchor is a named point on one rig — `joint` (a joint origin),
  `centroid` (mean of named joint origins at pose time, e.g.
  `hand_palm.L`), or `offset` (joint origin + rig-local offset,
  e.g. `ear.L`). Both rigs in a scene carry the identical anchor
  name set (fixtures: 18 anchors per rig over the verified
  54-joint skins of Solenne cured `dd93ae6c…` and Sable cured
  `52d7d337…`). Offset-kind fixture values are PROVISIONAL probe
  values, labelled in the data.
- **The contact set** (`torogao-motion-contact/0`) declares:
  roles (two rigs, their clips, the staging relation), **pairs**
  `{id, a, b, mode, band, span, beats?, events}` with modes
  `hold` (sustained touch), `press` (touch with declared depth),
  `approach` (no touch intended — a distance *trajectory* is the
  relation; the ear-lean's beats 0.166/0.114/0.080 m), and
  `clear` (declared minimum separation); per-pair bands
  (`touch_max_gap`, `authored_depth_max` — wider than the 30 mm
  probe band is unmeasurable and refuses); and **authored zones**
  — joint-zone pairs classified *authored* (the grip: arm-chain ×
  torso) vs everything else, which classifies **unexplained**
  until declared. Zones are how a hand gripping a waist (authored
  insideness, expected) is distinguished from two forearms
  sharing a volume (unexplained, a defect).
- **Why declared, not physics**: neither reference game runs a
  body-contact physics solver. Hypno pins characters at 22 named
  anchor roots and corrects with FinalIK toward goals; Papakatsu
  spawns from presets and corrects with a hand-IK toward baked
  goals. The estate builds the layer the references actually
  have. No physics engine is a design goal, ever, for this layer.

## Evaluation order (per frame, deterministic)

1. **Pose** — G-2 state selection/blending, motion-clip/2
   evaluation of both rigs. FK convention of record: local =
   T_rest × R_rest × R_key (validated: reproduces the scene
   record's contact numbers exactly; the replace convention
   does not).
2. **Measure** — every declared pair's anchor distance, plus
   whole-body interpenetration under the governing instrument
   (see the instrument reference).
3. **Classify** — every inside vertex is exactly one of
   *authored* (declared zone, within band), *unexplained*
   (anything else), or *shell* (hair/garment: counted, never
   classified).
4. **Correct** — the bounded hierarchy below; each step
   re-measured before the next is attempted.
5. **Emit** — an **offset document** (per-frame root offsets +
   IK goal adjustments, staging-consumable, frozen with its own
   hash) and the **contact-event trace**. Frozen clips are
   inputs, never outputs: the corrector writes nothing into a
   clip document.

## The bounded corrector (fixed order, capped, reported)

a. **Root offsets** — root-to-root separation along the measured
   exit direction, depth + 4 mm, single pass. (Form 2 of record:
   inside-mean 824 → 529, max offset 33.9 mm. The iterative
   mean-axis Form 1 is REJECTED of record — offsets grew and the
   recheck worsened.)
b. **G-4 IK limbs** — arm chains solved toward their pairs'
   anchor targets, `hold` pairs first in document order: the
   grip is *kept* by solving the chain to the waist anchor while
   elbow/shoulder absorb the separation the root pass introduced.
c. **G-4 look-at head/neck** — the approach pair's trajectory as
   a lean goal toward the ear anchor along the declared beats.
d. **Stop.** Iterations counted, capped, identical every run.
   Whatever remains unexplained is *reported*, never silently
   absorbed.

Refusals by name (design-level contract): unknown anchor;
anchor-set/rig pin mismatch; clip freeze-hash mismatch; band
wider than the probe band; float frame or span; pair span
exceeding the clip span; two `hold` pairs claiming the same
anchor in overlapping spans without a declared priority.

## Reaction coupling — contact as a performance input

The measure step emits **contact events** per pair (`enter` /
`hold` / `release`, frame-indexed) plus a **pressure proxy** per
hold pair (authored insideness depth within band, normalised).
A contact set's **reaction couplings** bind those signals into
either role's G-2 parameter space: grip pressure → front role's
`tense`/`recoil`/`settle`; earlean `hold` → behind role's
`mouth_shape` gate and front role's `eyelid_aperture`/
`pupil_dilate`/`breath_depth`. This makes the hand-authored
Solenne×Sable arc (tense 380→60, eyelid aperture 960→520, pupil
dilate 0→650, settle 0→500; `mouth_shape` 260 held across the
lean) machinery instead of authorial habit. The contact layer
never writes morphs — its contract ends at named parameters with
named provenance (`contact:grip.L` is a legible author in an
op_log); facestate (G-3) consumes them downstream.

## Verdict discipline (the pack is evidence, never a verdict)

- **17 criteria, three classes** — A1–A6 instrument gates
  (machine-checked, controls in the same run), B1–B5 performance
  measurements against the scene record, C1–C6 finished-form eye
  gates. Full text: `references/verdict-criteria.md`.
- **Planted controls void the run.** TS-4's separated /
  as-authored / planted-into variants run in the same run as the
  scene numbers; any control failure (A4) voids every other A
  number in that run.
- **Five test scenes**: TS-1 tableau replica (300 f), TS-2
  ear-lean beats, TS-3 grip hold under sway looped ×3, TS-4
  planted controls, TS-5 the 977-frame finished-form successor
  span (specified; primo-only inputs).
- **Class captioning**: finished-form criteria are judged on
  FINISHED-class frames only, captioned as such; construction-
  class frames, if included at all, sit in a separate labelled
  section.
- **The Owner's eye is the final gate.** A pack that passes
  every numbered criterion and fails the eye has failed. The
  pack itself carries no verdict language about the scene's
  quality — it presents evidence, marks every criterion
  PASS / FAIL / NOT RUN with its artefact, and ends with a
  residue statement naming every unmet criterion with its
  measured size and the dependency that cures it.

## Honest limits

- **Design + spec + fixtures only.** No solver is built; the
  corrector's steps (b) and (c) wait on G-4 (IK), the coupling
  proof on a rendered face waits on G-3 (17 unbound facestate
  params of record), and C6 waits on G-6 springs (finished
  frames are FK-only without it). Only corrector step (a) has a
  measured probe behind it.
- **The baseline is bad, and that is the point**: the shot-1
  span of record reads 300/300 frames interpenetrating, mean
  824 inside vertices/frame, under the governing instrument.
  A1 (unexplained = 0) is the distance a solver must close; no
  existing artefact meets it.
- Fixture offset anchors are provisional; A3/B1 distances
  inherit that limit until finished-form staging replaces them
  with measured surface points. TS-5's inputs exist only on
  primo.
- This layer is **not** a re-authoring tool: structural residue
  (two arm chains authored into the same volume) is named
  precisely — pair, zone, frames, depth — for a human or a
  re-authoring lane, never "fixed" by inventing poses.

## Guardrails

- Preconditions: the scene's contact set is declared as named anchor relations on both rigs before any judging, and the planted controls for the run are staged in the same run.
- Forbidden: emergent collision physics in place of declared anchor relations; treating the verdict pack as a verdict; judging on stills over a failed instrument gate; waiving a criterion on resemblance.
- Stop conditions: a planted control fails, the contact census is not GREEN, or determinism twins differ — the run is void and the scene does not ship.
- Owner escalation: waiving any residue, admitting a new two-body method, and the finished-form eye verdicts are the Owner's acts.

## Outputs

- Artefacts and homes: the verdict pack (17 criteria in three classes: instrument gates, performance measurements, finished-form eye gates) with its contact census and planted-control results, in the commissioning production's record.
- Verification: contact census GREEN on the artefact itself, determinism twins byte-identical, planted controls caught in the same run, and all 17 criteria read in the pack.
- Failure output: a failed criterion is recorded with its measurement — the pack is filed as evidence and the scene is re-authored or the residue is waived by the Owner only.
