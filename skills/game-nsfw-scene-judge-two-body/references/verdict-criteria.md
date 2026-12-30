# The 17 verdict criteria + pack checklist

Source: `~/workspace/animation-gap-g9-20261211/design/
VERDICT-PACK-SPEC.md`. The pack presents evidence; it carries no
verdict language about the scene's quality. Instrument criteria
are machine-checked with planted controls stated beside each
number; finished-form criteria are judged on finished-class
frames only, captioned as such, with mechanisms named; the
Owner's eye is the final gate — a pack that passes every
numbered criterion and fails the eye has failed.

## Test scenes

| ID | Scene | Status |
|---|---|---|
| TS-1 | Tableau replica, shot-1 span (300 f @ 30 fps, Solenne front × Sable behind) | buildable now |
| TS-2 | Ear-lean beats (TS-1 sub-span f60–260) | buildable now |
| TS-3 | Grip hold under sway, TS-1 looped ×3 (900 f) | buildable now |
| TS-4 | Planted controls: separated / as-authored / planted-into staging variants | buildable now |
| TS-5 | Follow-on successor span (977 f, finished-form) | specified; primo-only inputs |

## A. Instrument gates (machine-checked; controls in the same run)

- **A1 — No unexplained interpenetration.** Unexplained-class
  inside vertices = 0 on every frame of TS-1 (and TS-5 when
  run). Baseline of record: 300/300 frames interpenetrating,
  mean 824 inside/frame — this criterion is the distance the
  solver must close.
- **A2 — Authored contact stays in band.** Insideness inside
  declared authored zones never exceeds the pair's
  `authored_depth_max` (≤ 30 mm probe band) on any frame, and
  the grip zones' authored insideness is *present* (a solve that
  separates the hands off the waist fails this criterion, not
  passes it).
- **A3 — Declared holds are in contact.** For each `hold` pair,
  anchor-to-surface gap ≤ `touch_max_gap` (5 mm) on ≥ 99% of
  span frames, and never > 15 mm on any frame.
- **A4 — Planted controls behave (TS-4).** Separated variant
  reads clear (0 inside, positive gap); planted-into variant
  reads interpenetrating with > 1,000 body verts inside;
  as-authored variant reproduces the TS-1 baseline readings of
  record. **Any control failure voids every other A number in
  the run.**
- **A5 — Determinism.** Check report and offset document are
  byte-identical across a twin run (hash equality stated in the
  pack); frozen input clips' hashes unchanged by the solve.
- **A6 — Loop integrity (TS-3).** Contact classification and
  pair distances at f0 = f300 = f900; no per-loop drift in grip
  gap (max deviation across wraps ≤ 2 mm).

## B. Performance measurements (measured against the record)

- **B1 — Ear-lean beats reproduce (TS-2).** Head-to-ear distance
  at f0 / f95 / f245 within ±10 mm of the record's
  0.166 / 0.114 / 0.080 m, monotonically non-increasing across
  the three beats.
- **B2 — Cadence.** Sway cycle reads 1.00 s ± 1 frame by the
  calibrated autocorrelation instrument (planted T = 1.25 s
  controls in the same run).
- **B3 — Pose read-back.** Clip → rig read-back error 0.0° on
  Head/Spine/Hips at frames {0, 95, 150, 245} × both roles.
- **B4 — Reaction arc present (TS-5).** The evaluated parameter
  trace shows the front role's arc of record (tense 380→60,
  eyelid aperture 960→520, settle 0→500, loop-closed) and the
  behind role's `mouth_shape` held at 260 across the lean
  beats — whether hand-authored or coupling-driven; the pack
  states which.
- **B5 — Contact events fire in order (TS-1).** The event trace
  shows grip.L/grip.R `enter` at or before the first lean beat,
  `hold` sustained across both beats, no `release` inside the
  span; event frames identical across the A5 twin run.

## C. Finished-form eye gates (Owner's eye; finished class only)

- **C1 — Judged-size stills.** Stills at the named beats (f0,
  f95, f150, f245 + the TS-5 climax beat) rendered from the
  finished-form meshes of record (Solenne finished `7d79f723…`,
  Sable finished `a81f3c42…`), captioned FINISHED class, at
  judged size — no construction-class frame substitutes.
- **C2 — Phone-spec clip.** The full span as H.264 High /
  yuv420p / AAC-LC / +faststart MP4 (silent track per the audio
  silence rule), playable on the Owner's phone.
- **C3 — No visible interpenetration.** At every declared
  contact zone in the C1 stills, the bodies read as touching,
  not intersecting.
- **C4 — The grip reads as a grip.** Fingers visibly curl onto
  and conform to the waist surface on both sides; hands do not
  hover, flatten, or clip.
- **C5 — The faces read the arc.** At medium shot, the front
  role's discipline→trance change and the behind role's intent
  focus are legible across the beat stills without captions.
- **C6 — Secondary life present or honestly absent.** Hair/cloth
  secondary motion (G-6) is visible in the C2 clip, OR the pack
  names its absence and the Owner accepts FK-only finished
  frames for this gate. An unnamed absence fails the pack's
  honesty, not the scene.

## Pack contents (the deliverable checklist)

1. The spec, with every criterion marked PASS / FAIL / NOT RUN
   and the evidence artefact for each — no criterion left blank.
2. The check reports (pre- and post-solve) and the offset
   document, with freeze hashes (A5).
3. The TS-4 control readings from the same run as the TS-1
   numbers (A4).
4. The contact-event trace (B5) and the parameter trace (B4).
5. The C1 stills + C2 clip (TS-5), class-captioned;
   construction-class stills, if included at all, in a separate
   labelled section.
6. A residue statement: every criterion not met, named with its
   measured size and the dependency that cures it (G-4 for
   limb/head residue, G-3 for unbound facestate params, G-6 for
   C6) — the pack fails honestly or not at all.

## Fixture limits, stated once

The anchor fixtures' `offset`-kind values (ear, waist, neck)
are provisional probe values over joint origins, not measured
surface points; A3/B1 distances inherit that limit until
finished-form staging replaces them with measured points. The
TS-1 span's frozen clips live on primo; hatch-local source
documents are the checkable span until the refresh runs.
Neither limit is waived by silence: a solver lane's pack
restates both if they still stand when it runs.

## Fixtures of record (built, validated)

`fixtures/` in the G-9 workdir: `anchors-solenne.json` /
`anchors-sable.json` (18 anchors per rig, generated from the
GLBs of record by `build_anchors.py`; anchor regeneration is
canonical-JSON deterministic), `contact-set-ts1.json` (grip.L/R
hold pairs, earlean approach pair with beats, authored-zone
declarations, three reaction couplings), `test-scenes.json`
(TS-1…TS-5 with status and criterion coverage).
`validate_fixtures.py` — 36 checks, ALL PASS (anchor joints
exist in both GLB skins; anchor name sets identical across
rigs; contact-set pairs resolve; beats inside span; every one
of the 17 criteria exercised by ≥ 1 scene).
