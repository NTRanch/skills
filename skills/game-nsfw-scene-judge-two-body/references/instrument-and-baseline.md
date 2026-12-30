# Instrument law + the measured baseline

Source: `~/workspace/animation-gap-g9-20261211/RECORD.md`
Part I (sealed within `63cd7c6e…`). Probe of record:
`tools/g9_contact.py` sha256 `5e382dfc…` (standalone Python,
numpy/scipy; a lane script, not shared-core code). Subcommands:
validate / controls / parity / check / solve.

## FK convention (the law everything stands on)

Two conventions were tried against the shot-1 record's numbers
(f{0, 95, 150, 245}):

- (a) clip rotation replaces local rotation — **REJECTED** (arms
  invert; contact reads 0.85–0.90 m vs the record's
  0.115–0.182 m).
- (b) local = T_rest × R_rest × R_key (pose rotation in the
  bone's rest-oriented local frame) — **reproduces the record
  exactly**: contact L 0.1159/0.1358/0.1153/0.1353 (record band
  0.115–0.136), R 0.1681/0.1751/0.1803/0.1820 (record
  0.168–0.182), ear 0.1658/0.1140/0.0988/0.0798 (record
  0.166/0.114/—/0.080).

Convention (b) is the machinery's law.

## The governing instrument

LBS-skinned BODY-shell (mesh 0) geometry only; insideness by
radial-outward sign (direction from the nearest other vertex's
dominant joint — winding-independent); depth = nearest-vertex
distance (a lower bound, trusted within the **30 mm probe
band**, saturating at the band edge). Hair/garment shells are
counted separately per frame and never classified.

## Rejected instruments (each rejected by its own control)

1. **Skeleton-capsule proxy** (p95 radial envelopes) — REJECTED:
   rest control read 0.447 m of false Hips–Hips penetration at
   the authored staging distance (pelvis envelopes are wide
   laterally, shallow in depth; a radial envelope cannot
   represent that).
2. **Signed distance with winding-derived vertex normals** —
   REJECTED: these GLBs carry the split-orientation lineage
   (torso/head wound inward, stored normals inward), so normal
   signs invert on the torso.
3. **Ray-parity insideness** — DEMOTED to non-governing
   cross-check: on these open multi-shell meshes parity agrees
   only partially with the signed instrument (f0: 40/400 and
   16/400 sampled vertices; f95: 184/400, 12/400; f150:
   153/400, 21/400; f245: 213/400, 24/400) — shell openings
   break parity; it does not govern classification.

An einsum transposition bug in the first fast skinning path was
caught by a rest-vs-posed displacement census (verts moving
1.5 m at f0) and fixed before any number was banked.

## Controls (governing instrument, rest-pose staging)

- rest (authored staging offset): **clear** — gap 0.0625 m,
  0 inside.
- planted +0.20 m shift of Sable into Solenne:
  **interpenetrating** — 1,497 body verts inside, worst
  unexplained depth 0.0299 (band edge).
- planted −0.30 m shift away: **clear** — gap 0.3403 m,
  0 inside.

## The baseline (pre-solve, shot-1 span, 300 frames)

Frames checked 300 · clear 0 · contact-plausible 0 ·
**interpenetrating 300**. Body-shell inside vertices: mean
824/frame, max 1,922. Shell (hair/garment) inside: max
740/frame. Surface gap: median 1.6 mm, min 0.3 mm. Worst
authored zone: Sable arm chain × Solenne torso (RightForeArm ×
Spine1 worst on 96 frames) — the grip, as authored. Worst
unexplained zones: Sable LeftHand × Solenne LeftForeArm (74
frames), LeftForeArm × LeftForeArm (32), Spine2 × Spine2 (28),
Sable fingers × Solenne LeftHand (34 across two joints),
LeftHand × LeftHand (19); head/head + head/neck zones dominate
the ear-lean measure frames. Authored hand/finger-at-waist
insideness is present at every measure frame (87–164 verts) and
is classified authored, as the records of record describe.

Authored-zone rule of record: torso zone includes `Spine1`
(an aux spine joint omitted from the first list — its inclusion
moved Spine1 × arm-chain pairs into the authored class, where
they belong); arm-chain × arm-chain and head/torso-press pairs
remain unexplained by design.

## Bounded solve, two forms measured

- **Form 1 (mean exit axis, iterative ×3): NEGATIVE.** Offsets
  grew 0.032 → 0.063 → 0.093 m max; recheck worse (inside mean
  824 → 1,296; shell max 740 → 2,371). Rejected by its own
  recheck; evidence kept.
- **Form 2 (root-to-root horizontal separation, depth + 4 mm,
  single pass): PARTIAL.** Max offset 0.0339 m; recheck: inside
  mean 824 → **529** (−36%), max 1,922 → 1,193, shell max 740 →
  412; classification unchanged (300 interpenetrating). Residue
  concentrates in arm-chain × arm-chain zones at the waist,
  which root separation cannot cure without breaking the
  authored grip, plus reduced head/torso counts. **Residue named
  precisely:** a limb/head-level contact solve needs the G-4
  deterministic IK module or contact re-authoring; no root-only
  solve closes this scene's check.
