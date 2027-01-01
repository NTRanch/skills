---
name: game-nsfw-grammar-author-tweened-puppet-loops
description: >-
  Author original animation in the tweened puppet-loop grammar admitted at the
  stage-3 walk (2026-11-23) as family N-3: silent short loops (0.9–8.0 s) of
  rigged 2D puppet pieces — full-body sway, blink/breath rig cycles — all
  tweened, every frame unique, no holds, no measured period (the rig cycles,
  the record shows no autocorrelation period). Use for Live2D-style rig loops
  and the 2D puppet route. Trigger keywords: puppet loop, Live2D loop, rig
  cycle, tweened loop, N-3. Do not use for drawn, held-cel, or sounded loops — silent tweened rig cycles are this grammar; a single held drawing with layered cycles is game-nsfw-grammar-author-held-composition-2d's surface.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Tweened Puppet Loops — the rig cycles, the drawing is held by parts

Stage-3 family **N-3 · Tweened puppet loops**, admitted by the
Owner at the stage-3 admission walk (2026-11-23, ruling 3
revised). Like N-2, this family was admitted **by medium at an
eye pass**: C-13's exemplars are tweened 2D puppet / Live2D-style
loops (full-body sway dance, blink/breath rig pieces), a
construction the measurement envelope alone could not separate
from drawn work. The grammar below is the measured signature of
that construction.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Founding members: the 6 items of cluster C-13 (provenance post
  IDs in the evidence file). Clearance: Owner walk rulings
  (record: `~/workspace/stage3-walk-20261123/WALK.md`); exemplar
  sheets in `~/workspace/stage3-walk-20261123/sheets/`.
- Evidence: stage-3 wave measurements (`features.jsonl`), primo
  `~/.local/share/pax/favs-mass-re-20261123/`; apply record
  `APPLY.md`; assignments in `assignments-v2.jsonl`.
- Clean-room: measured grammar and method only. Consumer mapping:
  the 2D puppet route (Lana demo teaser/fallback route and lumen
  2D emitters); shipped animation is code (D-1397) — rig
  parameter curves from a frozen spec, not baked video.

## 1. The grammar (measured, founding 6)

**All tweened.** Cadence class tweened in 6/6 — continuous
interpolation of rig parameters; no drawing substitution, no
held cels. Unique fraction 1.0 in all 6; exact repeats 0;
still runs 0.

**Short silent loops.** Spans 0.9–8.0 s (median 1.7 s); no
sounded audio; fps 25.0–33.333. 4 of 6 are GIFs, 2 video — the
container varies, the rig construction doesn't.

**No measured period.** 0 of 6 carry an accepted autocorrelation
period, despite visibly cycling at the eye pass. The rig's
cycles are layered (sway + blink + breath at incommensurate
rates), so no single lag dominates the record. **Absence of a
period is part of the signature**, not missing data.

**Camera.** Static in 4/6 estimates; no camera law claimed.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Build the rig first**: the loop is parameter curves on a
   puppet rig (sway, breath, blink, hair secondary), authored
   in the scene spec (D-1397) — never drawn frame-by-frame.
   The rig this skill consumes is a **part-separated puppet**:
   named parts with pivots, draw order, and a parameter/
   deformer map, built under `game-2d-author-weighted-mesh-puppet`'s
   construction grammar. This skill owns cadence only — it is
   not a Cubism/Live2D authoring procedure, and an extraction
   census alone (parameters, parts, counts) does not make a
   rig: moc3 geometry and draw order are fathom gap G3,
   named at intake when they are missing.
2. **Layer incommensurate cycles**: set the component cycles at
   rates that don't share a short common period; the composite
   should read as alive, not metronomic. (This is also why the
   measurement shows no accepted period — preserve that.)
3. **Every frame unique**: curves are continuous; if a curve
   parks, add a smaller-amplitude layer rather than repeating
   frames.
4. **Keep it short and silent** (founding ≤ 8 s); longer puppet
   material is a scene, not this loop family.
5. **Freeze and double-render** (D-1397).

## 3. Discriminators — do / don't

- **Don't** confuse with `game-nsfw-grammar-author-held-composition-2d` (W-7):
  there one drawing is held and only small cycles move, with
  accents capped tiny. Here the whole figure is rigged and
  sways full-body.
- **Don't** confuse with `game-2d-author-weighted-mesh-puppet`: that
  skill owns the medium's *construction* grammar (mesh-per-piece
  builds, part-set faces, baked-blink long idles, reactions over
  a shared body cycle — its reference idle is one strict
  commensurate cycle, the opposite pole from this family's
  layered incommensurate signature). This family measures how a
  finished puppet loop *cadences*; that one says how the puppet
  and its clips are *built*.
- **Don't** confuse with `game-nsfw-grammar-author-pixel-art-micro-loops` (N-2):
  same walk ruling, different medium — pixel fields at 9–17 fps
  vs rigged vector/puppet pieces at 25–33 fps.
- **Don't** require an autocorrelation period in review — the
  family's founding set has none, by construction.
- **Don't** admit by envelope alone; like N-2, membership wants
  the medium check (rigged parts visible at judging size).

## 4. Gates

- Cadence tweened; unique fraction ≥ 0.99; exact repeats = 0;
  still runs = 0.
- Span ≤ 8 s; silent; fps 25–34.
- No accepted period required — and a strong single period is
  evidence of a different construction.
- Deterministic double-render, byte-identical (D-1397).

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room — measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original tweened puppet loop with its rig-cycle specification and cadence measurements, in the commissioning production's record.
- Verification: the family's gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
