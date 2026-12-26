---
name: ai-mcp-mcp-skill-over-mcp-async-author-garment-patterns
description: >-
  Author garment patterns as data for torogao characters: panels in absolute millimetres as frozen spec, per-piece bind-or-simulate decisions with seam groups, a welded sew of a front/back pair, and bend-at-joint fit checks on a posed character. Includes the After-Hours garment class, which exists in the torogao garment crate only and in no other tree. Use when a garment must be specified, sewn, and fitted measurably instead of sculpted by eye. Trigger keywords: torogao-garment, GarmentPatternSpec, sew_pair, bend_check, GTM-PATTERN, AfterHours.
---

# Author garment patterns as data (torogao-garment)

Registered skill **SK-0722** (NSFW mirror, own text). The system of
record is `crates/torogao-garment/src/pattern.rs` in torogao's tree. A
garment starts as a frozen specification — `GarmentPatternSpec { name,
class, pieces }` — and every later stage consumes that spec; nothing is
eyeballed into existence downstream.

## The spec

- `PatternPanel` outlines are closed polygons in **absolute
  millimetres**; area, perimeter, width, and height all read in mm.
- Each `GarmentPiece` carries its own `PieceDecision` (`Bind` |
  `Simulate`) and its seam group. Decisions are per piece — a garment
  never inherits a blanket decision.
- The spec freezes: `freeze_sha256` binds the canonical serialisation, so
  the sewn garment can always be traced to the exact document that
  authorised it.
- Degenerate panels refuse with the crate's typed `GTM-PATTERN` error.

## The After-Hours garment class

`GarmentClass::AfterHours` exists in this crate and only in this crate.
It round-trips through the frozen spec like any other class. Nothing of
it is shared with, mirrored into, or named in any SFW tree — the class
boundary is a tree boundary, and this skill is its only procedural home.

## Procedure

1. **Author the spec** — panels in mm, per-piece decisions, seam groups.
   Freeze it and record the hash.
2. **Sew a pair** with `sew_pair(front, back, depth_mm)`: both outlines
   are resampled to 64 points and built as one **welded** mesh (2 rings +
   2 centroids = 130 shared vertices, 768 indices; walls and caps share
   vertices — never loose quads that merely touch).
3. **Fit on a posed character** with `bend_check`: a smoothstep-ramp
   rotation about the joint, reporting max edge stretch, below-joint
   displacement, and above-joint displacement.
4. **Run the falsifier.** The same bend as a hinge (10 mm ramp) must read
   dramatically worse (the gate asserts hinge stretch exceeds gradual
   stretch by more than 0.2). A check that cannot separate a gradual
   joint from a crease is not a check.
5. **Compose multi-pair garments** per seam group: pairs are the unit of
   sewing; each pair goes through steps 2–4 on its own readings.

## Gate shape of record

Two-panel sleeve authored in-test (front `Bind`, back `Simulate`, one
seam group): absolute-mm reads verified by hand (width 90 mm, height
520 mm, area 42,380 mm²); sewn length 0.520 m ±0.01; posed fit at a
260 mm elbow, 45° bend, 400 mm ramp reads below-joint displacement
exactly 0.0 and above-joint displacement >0.05 m.

## Limits, stated plainly

`sew_pair` sews a front/back pair; multi-pair sewing composes pairs but
no single multi-pair sew is built. Cloth simulation itself is not built
— `Simulate` is the recorded per-piece disposition the simulation stage
will consume.
