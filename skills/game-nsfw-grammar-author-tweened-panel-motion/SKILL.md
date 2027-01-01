---
name: game-nsfw-grammar-author-tweened-panel-motion
description: >-
  Author original animation in the tweened panel motion grammar measured by WS1 family
  B1-4: continuously interpolated (tweened) foreground motion in a fixed composition,
  running under an independently timed graphic layer — panel state changes, recurring
  state icons, full-frame exposure/dim layers, blackouts — that carries the beats.
  Warm figure ramps mix soft modeling with dark boundaries. Use when authoring or
  reviewing a piece whose foreground tweens while its graphic layer changes state on
  its own clock. Trigger keywords: tweened panel motion, panel layer, exposure layer,
  graphic beats over motion, shared clock triptych, B1-4. Do not use for drawing-substitution foregrounds — the foreground tweens here while a graphic layer carries the beats; substitution work is the drawn pose cadence family's surface.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Tweened Panel Motion — smooth foreground, graphic layer on its own clock

WS2 skill for WS1 family **B1-4 · Tweened panel motion**, admitted
by the Owner at the D2 pass (2026-11-23). The family's defining
contrast: the foreground *interpolates* — the opposite of B1-1's
drawing substitution — while the beats are carried by a graphic
layer (panel, icon, exposure state) timed independently of the
motion underneath.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 8926342, 8927034, 9099617.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-20261122/`; family document
  `FAMILY-tweened-panel-motion.md` in the same workdir; D2 pack copy
  at `~/workspace/d2-eye-20261123/families/batch1/`.
- Clean-room: measured grammar and method only; no source frames,
  layouts, or audio reproduced. Original estate work only.

## 1. The grammar (measured)

**Foreground tweens continuously.** Unique decoded images run
1742/1807, 563/699, and 398/398 frames — the foreground is in
motion essentially every frame, in fixed compositions (camera 0%
nonzero shifts in all three). Warm figure ramps (`#885858`,
`#B88888`, `#E8B8A8`, `#F8D8C8` registers) mix soft modeling with
dark boundaries (dark-run medians 3, 2, 3 px).

**The graphic layer carries the beats.** Each member gives the
graphic layer a different job:
- 8926342: graphic beats are *held over* the smooth motion (a 95 f /
  1.583 s hold run), a blackout at ~6.0 s separates setup from
  changed state, a recurring state icon persists as an independent
  colour accent, and the piece ends on a terminal cut (#1805,
  incoming luma change 123.659).
- 8927034: a full-frame **exposure layer** — two dim beats (#239 at
  7.967 s, #418 at 13.933 s) and additive vapor — is kept distinct
  from the foreground cycle, which continues underneath; the piece
  closes with a 102-frame black tail after a near-return (#537,
  MAE 6.527).
- 9099617: a **triptych on one shared clock** — three fixed panels
  driven by a single 40 f / 0.667 s cycle (r = 0.842), follow-through
  offset across panels, near-return of the full phrase after five
  cycles (#200, MAE 1.109).

**Period honesty.** Only 9099617 has a stable local period. The two
long members cleared no autocorrelation threshold — their motion is
continuous but not periodic, and the family does not claim a cycle
for them. Measure candidates the same way: no stable period, no
period claim.

**Audio follows the graphic layer, not the motion.** 8926342 is
very quiet (RMS −49.1 dBFS): steady tonal bands (1.4/3.6/5.8 kHz)
for the setup, a near-silent gap matching the blackout, then 28
onsets at ~1.0 s spacing and voiced chirps (f0 median 640 Hz) in
the changed state. 8927034 (RMS −28.3 dBFS) drops its audio out at
~8.1 s in step with the visual dim at 7.97 s; 31 onsets at ~0.60 s
spacing; voice enters at 9.2 s (12 voiced segments, f0 median
364 Hz). 9099617 is silent.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Fix the composition and the foreground loop.** One fixed view
   (or a fixed multi-panel split); foreground motion tweened and
   continuous. The foreground alone should read as an unbroken
   acted loop or phrase.
2. **Design the graphic layer as a separate score.** Panel states,
   a recurring icon/accent, exposure/dim states, blackouts — each
   with its own timing, written into the scene spec as its own
   track (D-1397).
3. **Place the graphic beats against the motion, not on it.** A
   held graphic beat over moving foreground (family reference:
   ~1.6 s), a blackout that separates setup from changed state, a
   dim that lands mid-cycle. The contrast is the grammar.
4. **For multi-panel work, share one clock** and offset only the
   follow-through across panels (9099617's 40 f cycle); do not run
   independent periods per panel.
5. **End deliberately**: terminal cut, black tail after a
   near-return, or phrase near-return — declare the shape in the
   spec.
6. **Audio keys to graphic events**: state changes get the cues;
   an audio dropout may mirror a dim/blackout beat. Keep levels in
   the members' band (−49 to −28 dBFS RMS) unless the piece is
   silent. Files only, never played back.
7. **Freeze the spec; double-render** for byte-identity.

## 3. Discriminators — do / don't

- **Do** tween the foreground; **don't** substitute drawings —
  that is `game-nsfw-grammar-author-drawn-pose-cadence`, the family's explicit
  contrast.
- **Do** keep the graphic layer independently timed; **don't**
  sync panel/icon/exposure changes to the foreground cycle —
  synchrony collapses the two layers into one and exits the
  grammar.
- **Do** keep exposure/dim as a full-frame layer over continuing
  motion; **don't** bake dimming into the foreground art.
- **Don't** claim a local period for a long member without an
  autocorrelation pass at the lane's threshold (r ≥ 0.50) — two of
  three members have none.
- **Don't** move the camera; all members are fixed-frame.

## 4. Gates

- Foreground continuity: unique-frame ratio high (family range
  0.80–1.00); exact adjacent repeats confined to declared graphic
  holds and black tails.
- Layer independence: at least one graphic state change lands
  while the foreground is mid-cycle (verify by timestamps against
  the foreground phase).
- Shared-clock check (multi-panel): one measured period across
  panels, not one per panel.
- Audio sync check (where audio exists): dropout/cue times match
  the graphic beats they mirror within ~0.15 s (member reference:
  8.1 s dropout vs 7.97 s dim).
- Deterministic double-render, byte-identical (D-1397).

## Intake addendum 2026-12-24 — Stagger distribution across panel elements

Technique adapted clean-room from anime.js's stagger primitive (MIT; engine-independent), link intake 2026-12-24; SFW counterpart in `game-motion-apply-design`. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

When a panel beat moves a set of like elements together — repeated motifs, strand groups, letterforms, particle dressing — distribute the motion, never key the set in unison and never hand-key each element. Name the origin (first, last, centre, or a named index) in the beat record: centre-out reads as bloom or impact, end-in as gathering. Distribute one parameter only — delay, or one value such as rotation or scale — evenly from the origin, with the per-step increment derived from the beat's duration budget. Every element keeps the beat's easing curve; per-element curves dissolve the gesture. Gate at half speed: if the origin and direction of travel cannot be named by eye, fix the distribution, not the elements.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room — measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original tweened panel-motion piece with its graphic-layer beat timings and foreground measurements, in the commissioning production's record.
- Verification: the family's gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
