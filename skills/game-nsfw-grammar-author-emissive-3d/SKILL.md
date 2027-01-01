---
name: game-nsfw-grammar-author-emissive-3d
description: >-
  Author original 3D animation in the emissive 3D grammar measured by WS1 family B1-2:
  continuous ~30 fps rendering inside a dark environment that isolates emissive motion,
  silhouettes established by fitted surface shading and occlusion (dark-run median 7 px),
  and glow carried as a separate light/material component rather than painted colour.
  Timing and audio pacing are per-piece (cycle-locked transients or sparse accents).
  Use when authoring or reviewing a dark-scene 3D piece whose moving light is the subject.
  Trigger keywords: emissive 3D, glow, dark environment render, emissive motion, B1-2. Do not use for brightly lit scenes or glow painted as colour — the emissive component in darkness is this grammar; lit-interior ensemble work is game-nsfw-grammar-author-house-style-3d-ensemble's surface.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Emissive 3D — moving light isolated by darkness

WS2 skill for WS1 family **B1-2 · Emissive 3D**, admitted by the Owner
at the D2 pass (2026-11-23). Stated plainly, as Pax flagged at
admission: this is the thinnest batch-1 family — two members united
by a *lighting treatment*, not by a shared timing grammar. What is
codified here is that treatment, plus the two measured pacing regimes
the members demonstrate. Do not invent a family timing law the
evidence does not carry.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 6440352, 9230690.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-20261122/`; family document
  `FAMILY-emissive-3d.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch1/`.
- Clean-room: measured grammar and method only; no source frames,
  models, or audio reproduced. Original estate work only.

## 1. The grammar (measured)

**Continuous render, no substitution.** Both members render every
frame at ~30 fps (595 and 901 decoded frames, 0 exact adjacent
repeats in either). There is no drawing economy here — the opposite
pole from `game-nsfw-grammar-author-drawn-pose-cadence`.

**Darkness is the stage.** The environment is held near-black so the
emissive element reads as the subject: 9230690's dominant bin is
`#080808` at **51.58%** of sampled pixels (frame edges 64.12% the
same bin); 6440352 works in a cool dark register (`#181828` 7.69%,
`#080818` 7.14%) with no bright field anywhere. Keep the field's
brightest non-emissive bin low and the edges dark.

**Silhouette from shading, boundary from occlusion.** Form is
established by fitted surface shading and soft gradient rolloff, not
by drawn contour — yet the dark-run measure is heavy in both
(median **7 px**; 25th/75th 5/9 px and 4/10 px), because occlusion
and lighting boundaries do the contour's work. When reviewing a
candidate: check the gradient rolloff at the silhouette — a hard
painted edge is off-grammar.

**Emission is a component, not a colour.** Glow is carried as an
additional light/material component on top of the shaded surface:
in 6440352 a secondary motion trails a 10-frame drive while emission
varies over it; in 9230690 emission pulses and travels within shots
(samples at #225, #420, #720 change luma by only 0.35–0.69 against
reframe changes of 24–26). The emissive element must visibly *emit*
— brighten its surroundings and roll off — not sit on the surface as
flat bright paint.

**Camera: two admitted shapes.** 6440352 is an almost locked single
view (9.4% nonzero shifts, max 1 px) across 19.853 s. 9230690 cuts
between three setups on a 300-frame / 10.000 s spacing (wide →
closer at #301 → low-wide at #601); its autocorrelation peak
(r = 0.429) tracks the *edit spacing*, not a motion period — do not
mistake one for the other when measuring candidates.

**Audio: two regimes, both quiet.** RMS −34.6 and −34.4 dBFS.
Regime A (6440352): transients locked to the visual cycle — onset
period 0.337 s against a 0.334 s visual cycle; 39 onsets (28
noisy-high, 10 mid-high slap/click, 1 tonal) over a constant
1.4–2.2 kHz ambience bed; one voiced phrase (12.62 + 0.58 s, f0
median 222 Hz) and an energy dropout at ~13.5–14 s. Regime B
(9230690): sparse accents — 18 onsets at ~2.9 s spacing over
broadband ambience, 7 short voiced bursts (f0 median 340 Hz).

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Build the dark stage first.** Environment at near-black with a
   single committed dark hue family; verify the frame edges read
   dark (family reference: edges ≥ ~60% darkest bin in the
   near-black member).
2. **Shade the subject by surface, not contour.** Fitted material
   shading + occlusion establish the silhouette; keep gradient
   rolloff soft at the boundary.
3. **Add emission as its own component.** A light/material layer
   whose intensity can pulse, travel, and trail secondary motion
   independently of the base shading. Test: mute the base shading —
   the emission's motion should still read.
4. **Choose the camera shape**: locked single view, or a small
   number of cuts on a regular spacing (family reference: 3 setups,
   10.000 s apart). No drifting in-between.
5. **Choose the motion regime**: a short local drive (family
   reference: 10 f / 0.334 s, r = 0.805) with trailing secondary
   motion, or slow sway with travelling emission inside longer
   shots. State which; the family has no third option on evidence.
6. **Audio**: pick regime A (cycle-locked transients + ambience bed)
   or regime B (sparse accents + voiced bursts). Keep RMS near
   −35 dBFS; quiet is part of the treatment. Files only, never
   played back (audio silence rule).
7. **Freeze the scene spec** (D-1397) and double-render to verify
   byte-identity before the piece counts as authored.

## 3. Discriminators — do / don't

- **Do** let darkness do the staging; **don't** raise the
  environment to mid-tones — the grammar dies when the field
  competes with the emission.
- **Do** roll emission off into the surface; **don't** paste flat
  bright shapes and call them glow.
- **Do** keep boundaries occlusion-born; **don't** draw contour
  lines on the 3D surface (that is the drawn families' grammar).
- **Don't** import a timing law from the other member: the
  10-frame drive and the 10-second shot spacing are different
  pieces' choices, not a family constant.
- **Don't** read an autocorrelation peak at shot spacing as a
  motion period — 9230690 is the standing counterexample.

## 4. Gates

- Frame census: continuous cadence (exact adjacent repeats ≈ 0).
- Field darkness: dominant bin is the near-black field bin; edges
  predominantly the same.
- Dark-run median ≈ 7 px at the lane's measure, arising from
  shading/occlusion (spot-check rolloff at the silhouette).
- Emission independence: emission state changes measurably while
  base shading is held (compare samples within a shot).
- Audio, if present: RMS ≈ −35 dBFS band; onset spacing either
  matches the visual cycle (regime A) or sits at multi-second
  sparsity (regime B).
- Deterministic double-render, byte-identical (D-1397).
- Dressed interiors are NOT gated under the bars above — they are
  a separate scene class with its own adopted bars (§5, ROOM-1).

## 5. Dressed-interior class — ROOM-1 (adopted 2026-12-02)

**Scope, verbatim: ROOM-1 applies to the furnished-interior class
ONLY; the strict grammar (§§1–4) is unchanged for the bare
light-volume class.** A furnished interior lit by its practicals
violates the isolation terms structurally, not by excess: walls
and furniture fill the frame and its edges, first-bounce surfaces
are legitimately bright far outside any practical's spill disc,
and the far corner is lit *only* by the practicals — so muting
them must move it (the strict corner term's sign inverts; a corner
that did not move would prove a hidden non-practical light).
Derivation evidence: Lane GD2-C, `~/workspace/animation-gap-
buildout-20261202/lane-gd2/RECORD-C.md` §4. Adoption: Owner
ruling 2026-12-02 19:38 PT; programme record addendum in
`~/workspace/animation-gap-buildout-20261202/RECORD.md`.
Executable form: `tools/grammar_check_room1.py` beside
`grammar_check.py` in that lane (measurement definitions are
`grammar_check.py`'s, reused verbatim; only the bars differ).

Bars (measurement definitions as in §4 / PRESTATED):

- **T1-R** modal bin near-black AND near-black fraction ∈
  [25%, 50%].
- **T2-R** edge-band near-black ≥ 20%.
- **T3-R** bright (>128) ≤ 10% of frame; the outside-disc bright
  count is reported, not gated.
- **T4** unchanged — dark-run median ∈ [3, 15] px.
- **T5-R** emission is a component, interior form: (a) annulus
  drop on mute ≥ 2.0; (b) frame mean luma drop on mute ≥ 50%
  (replaces the strict corner term); (c) ring means
  mean(8–40 px) > mean(40–80 px).
- **T6** unchanged — twin renders byte-identical.

First application — the capstone room at the GD2-C readability
grade (light multiplier 8.0, exposure +0.1, world strength 1.5,
bench v3) is the passing grade of record for that room under
ROOM-1: T1-R 37.08% · T2-R 28.73% · T3-R 7.91% (18,868 px outside
discs, reported) · T4 median 5 · T5-R annulus 55.82, mute luma
drop 87.7%, rings 59.36 > 37.82 · T6 byte-identical. The planted
1500 W positive control still trips under ROOM-1 (fails T1-R,
T2-R, T3-R, T4). The same grade FAILs the strict bars (T1/T2/T3/
T5) — both statements are the record; which grammar applies is
decided by scene class, never by which verdict is wanted.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original emissive 3D piece with its lighting/material separation and gate measurements (including the ROOM-1 checker output where that class applies), in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
