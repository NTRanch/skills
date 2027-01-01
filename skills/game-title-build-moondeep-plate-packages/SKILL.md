---
name: game-title-build-moondeep-plate-packages
description: >-
  Build plate-derived level packages for MoonDeep: decompose the actual
  background plate into parallax bands so the zero-parallax composed frame
  matches the plate slice at 0 differing pixels, freeze the package, and gate
  it with the consumer suite, the level_dump gate stream, a planted tamper
  control, a twin freeze, and an OE-1b ambient census — then run the Owner
  admission sequence, where admission is an eye act after viewing and a
  stopped admission leaves main untouched. Use when a MoonDeep level package
  is built from a static plate, when a shell/consumer route's band art is
  judged against the plate, or when admitting/merging a level package.
  Trigger keywords: plate-derived level package, plate decomposition,
  parallax bands from plate, moondeep-candlelit-chamber, level_dump gates,
  plate package admission, G-L1. Do not use for generated-plate or synthesised band art (that is the game-env-build-environments Route E context) — this skill is the plate-derived package workflow only.
compatibility: Requires the MoonDeep repo of record on primo, the plate file pinned by path + sha256 in the package record, a primo worktree on a named branch off the pin, and the record of record on hatch (~/workspace/moondeep-gl1-20261201/PLATE-PACKAGE-RECORD.md).
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# Plate-Level Packages — plate-derived level packages for MoonDeep

MoonDeep lane (origin_lane: ntranch). The package and its level record carry
`origin_lane: moondeep`, `content_label: sfw` in-tree (Bloch, record §Clauses);
this skill's label follows the MoonDeep lane assignment in the audit build-out.

Record of record: `~/workspace/moondeep-gl1-20261201/PLATE-PACKAGE-RECORD.md`
(the chamber package, admitted and merged to MoonDeep main `6ca8872d`,
2026-12-01). The G-L1 exemplar package it superseded is in the same lane's
`BUILD-GL1-RECORD.md`. Route E context lives in game-env-build-environments; this skill
is the plate-derived package workflow, not the generated-plate route.

## The G-L1 lesson (read first)

A shell/consumer route whose bands do **not** read as the same scene as the
static plate **fails the Owner's eye even when every machinery gate passes**.
That is exactly what happened to G-L1: the consumer machinery was not in
question; the package's band art was (Owner verdict 2026-12-01 13:53 PT: "the
static route seems way more detailed and overall better").

Consequences, permanent for this workflow:

- The **plate-derived package is the admitted route**: bands decomposed from
  the plate's own pixels, not authored/synthesised band art.
- The **static plate remains in-tree as the fallback** route
  (`crates/moondeep-slint/ui/assets/bg.jpg`, unchanged by the merge).
- Similarity numbers are supporting evidence only — the Owner's eye carries
  the verdict (record §5).

## 1. Pin and slice

1. Canon-pin MoonDeep `origin/main` and the plate file (path + sha256) in the
   record header; verify the pin live twice (connector API and `git fetch` in
   the primo mirror) at lane start. Work on a named branch off the pin in a
   primo worktree; main is untouched until admission (§6).
2. Derive the visible slice mechanically, do not eyeball it: reproduce the
   shell's static-route cover-fit geometry (the chamber: a (width+48)×
   (height+48) box at (−24,−24); at a 960×540 window the visible source region
   was x [26.67, 1093.33], y [820, 1420]), then verify the slice against the
   verdict pack's static-route frame by scanning offsets over figure-free
   regions for a sharp minimum (chamber: offset 820, MAE 1.2; neighbours
   800/840 scored 19+). The slice at delivery size is the frame the bands
   partition.

## 2. Decomposition — the plate's own pixels

1. Author a depth mask over the delivery frame (far / stage / mid / near),
   split with the estate tool (`env_layers.band_masks`, from
   `~/workspace/environments-route-20261129/tool/env_layers.py`; its
   partition gate runs inside: every pixel assigned exactly once).
2. Complete deterministically (Jacobi diffusion, no RNG) **only** where a
   nearer band is opaque at zero offset — completion exists only underneath
   occluder footprints plus reveal margins sized to the bands' relative
   parallax shifts. Every pixel visible at zero parallax stays plate-original.
3. Keep the band table from the exemplar unless the plate forces a named
   deviation (chamber table unchanged: far scroll 0.25 draw 0; stage 1.0
   draw 1; mid 0.5 draw 2; near 1.5 draw 3 foreground; figure slot after the
   last non-foreground band; sky declared absent). Name plate-forced geometry
   deviations in `provenance.json`, never hide them (chamber: stage region
   follows the plate's floor line ~0.91 of frame height, not the exemplar's
   0.726; canvas/framing describe the plate frame).
4. Count the split mechanically in the freeze: plate-original px vs completed
   px per band, completed share of each band's opaque area. The commission's
   stop condition is completion swamping a band (chamber worst case: far
   12.26% of its own area, invisible at seat geometry — not met for any band).
5. Palette is a **measured census** of the plate (median-cut clusters + the
   light-source family measured on its own pixels; the freeze refuses if a
   cluster centre drifts >12 from its recorded value). Named deviation, in
   provenance: Route E's quantise-before-lock discipline does **not** apply —
   quantising would destroy the painted detail the verdict ruled for; the
   bands carry the plate's pixels unquantised and the shell's single warm
   grade over the composited frame remains the runtime unify move.
6. Package contents: the bands + composite (= the plate slice) + palette.json
   + light.md (the plate's own light) + ambient.json (ambient spec carried
   over, census re-measured on the new still) + provenance.json + lock.json +
   gate-record.md + manifest.json. Re-cite the level record surgically: first
   prove the freeze rule reproduces the landed predecessor freeze from the
   landed record, then change only citations / governing references /
   admission evidence — placements, figures, bloch, title, version
   byte-preserved. The title registry cites only figures; leave it untouched.
   The shell's UI band copies carry the same band files.

## 3. Gates (verifier clause — controls planted, counted mechanically)

All of these ran on the chamber package; a new package is not done with any
of them missing, waived, or hand-tallied:

| Gate | Bar |
|---|---|
| Twin freeze | Freeze script run twice → `diff -r` clean, identical manifest/lock hashes |
| Round trip (freeze) | Composed bands vs plate slice: **0 differing pixels** |
| Round trip (estate tool) | `env_layers.py verify`: differing_pixels 0 / full frame |
| Palette census | TRIPPED — each centre within 12 of its recorded value |
| Consumer suite | `cargo test` in the package worktree at the predecessor baseline count (chamber: 153 passed / 0 failed / 1 ignored), incl. shipped-record load, UI-band-copies == package bands, twin-load determinism |
| level_dump gate stream | All 9 PASS on the new citations: PKG-VERIFY, LR-RESOLVE, LR-REF, LR-SHAPE, LR-FREEZE, LR-CLASS, LR-BAND, LR-BLOCH, LR-TWIN |
| Determinism twin-run | `level_dump` run twice → byte-identical output, same plan digest |
| Tamper control | TRIPPED BY NAME — flip one byte in a **package** band file (`assets/levels/<env>/bands/` — PKG-VERIFY hashes those against the manifest; the UI band copies under `ui/assets/` are a separate consumer-suite gate, "UI-band copies == package bands", and flipping one does not trip `level_dump`); the shipped level must refuse at PKG-VERIFY naming the file and both hashes; restore byte-identically and show the level tests green again and `git status` = exactly the intended change set |
| OE-1b ambient census | Loop generated from the package still under ambient.json's spec: max adjacent-frame mean-luma step and loop seam far under the 0.08 ceiling; amplitude-gated polarity reversals 0 (chamber: 0.001402 / 0.006635 / 0) |

Runtime framing note (measure and name, do not hide): at runtime the shell
cover-fits band images through its +48px parallax box, so the level route
presents a tighter crop than the authored-frame composition while the static
route presents its own crop of the full plate. That reframing difference is
not an art difference; the band table and shell geometry are not changed to
chase it.

## 4. Verdict pack

Construction class, captioned as such — package admission is the Owner's eye.
Authored delivery frames, figures at the record's seat geometry; shell runtime
overlays identical in both routes are omitted from both (the G-L1 pack
convention). Side-by-side + level-route + static-route frames, local copies
kept beside the record.

## 5. Landing (before admission)

Land via the Git Data API (the G-L1 pattern): new branch ref only, parent =
the pin, tree identical to the gated worktree commit. Read back ref, commit,
recursive tree, and every blob sha byte-identical to the gated worktree bytes.
**Main untouched, no force.** Keep the primo worktree as the lane seat for the
merge follow-on; remove its cargo `target/` at lane close.

## 6. Admission sequence discipline (§9 of the record — binding)

Admission is an **eye act AFTER viewing**. The sequence of record:

1. A tap/verdict given **before** the Owner has viewed the frames is **not**
   an admission. The 2026-12-01 first tap (14:39 PT) was retracted by the
   Owner seconds later ("actually stop i didn't check them yet"); the merge
   lane dispatched on it was killed before it acted.
2. A stopped admission leaves **main untouched — verify before re-dispatch**:
   after the stop, MoonDeep main was verified still at the pin
   (`075722af…`) before anything else proceeded. Never assume; re-verify the
   ref.
3. Admission of record = a fresh verdict, after viewing, on a fresh
   presentation (14:40 PT: "they look the exact same" → admit tap).
4. Only then merge: re-verify live main == the pin immediately before the
   merge (clean descendant merge, `force: false`), merge commit with the
   branch tree unchanged, read-back verification of every branch file's blob
   sha on main, and the static plate confirmed still in-tree unchanged as
   fallback.
5. Post-merge smoke on a fresh worktree at the merge commit: consumer suite
   at baseline, level tests, level_dump 9/9 PASS, twin-run byte-identical,
   plan digest and record freeze as cited.

Record the full sequence — including a retracted first tap — in the record
that carried the package. A retraction is part of the verdict's history, not
an embarrassment to omit.

## Clauses

- **Bloch:** NTRanch-side only; nothing crosses to qompassai surfaces.
- **Verifier:** planted tamper control TRIPPED BY NAME; every count
  mechanical (hash, pixel diff, test runner), never a hand tally.
- **Canon pin:** header of the lane record; the freeze scripts are the
  reproducible surfaces; the tree on the branch is the record of truth.
- **Skill-trust:** record the outcome at lane close via
  `~/workspace/bin/skill-trust.py record` (self-reported unless a reviewer
  or independent verifier gated it).

## Guardrails

- Preconditions: MoonDeep origin/main and the plate file are canon-pinned (path + sha256) in the record header and the pin is verified live twice at lane start.
- Forbidden: authored or synthesised band art in place of plate-derived bands; merging or admitting a package before the Owner's eye admission; touching main before admission.
- Stop conditions: the zero-parallax composed frame differs from the plate slice, a planted tamper control is not caught, the twin freeze differs, or the Owner's admission stops — main stays untouched.
- Owner escalation: package admission and merge are the Owner's eye acts after viewing; a stopped admission is final for that package version.

## Outputs

- Artefacts and homes: the frozen plate-derived level package (parallax bands decomposed from the plate), its package record with pin, gate stream, tamper-control and twin-freeze evidence, and the OE-1b ambient census.
- Verification: zero differing pixels on the zero-parallax composed frame against the plate slice, the consumer suite and level_dump gate stream pass, the planted tamper is caught, and the twin freeze is byte-identical.
- Failure output: a failed gate or a stopped admission is recorded in the package record with its evidence — the package is re-derived from the plate or left unadmitted, never merged.
