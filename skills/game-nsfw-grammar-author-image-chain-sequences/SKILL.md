---
name: game-nsfw-grammar-author-image-chain-sequences
description: >-
  Author original animation in the image-chain grammar measured by WS1 family B2-1:
  no raster cadence at all — a discrete ordered set of images whose beats are
  image-to-image cuts, with timing carried entirely by a per-image exposure table
  (holds are whole images). Chains run 8–148 images; some close exactly on their
  opening image, some deliberately do not. Silent. Use when authoring or reviewing
  ugoira/GIF image-chain pieces where the exposure table is the timing.
  Trigger keywords: image chain, ugoira, per-image exposure, image-to-image cuts,
  exposure table, B2-1. Do not use for raster-cadence animation — there is no frame cadence in this grammar; frame-timed loops belong to the cadence families, and timing here lives only in the per-image exposure table.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Image-Chain Sequences — the exposure table is the timing

WS2 skill for WS1 family **B2-1 · Image-chain sequences**, admitted
by the Owner at the D2 pass (2026-11-23). The family's claim: there
is no frame cadence to find. The work is a bank of discrete images
played in order; every timing decision lives in how long each image
is exposed.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 1884200, 1991961, 6744272,
  7123705.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-batch2-20261123/`; family document
  `FAMILY-image-chain.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch2/`.
- Clean-room: measured grammar and method only; no source images
  reproduced. Original estate work only.

## 1. The grammar (measured)

**Discrete images, cut to cut.** Members are two ZIP ugoira
archives and two GIFs. Unique images run 8 (1991961), 34 of 60
(1884200), 93 of 358 decoded frames (7123705), 121 of 148
(6744272). Nothing interpolates; a "hold" is an image exposed
longer, not a repeated frame range.

**The exposure table is authored, per image.** 7123705's delays
spread across 60–160 ms for working images with six long exposures
of 1.000–3.800 s at structural points (opening 2.000 s, longest
held pose 3.800 s, closing image 1.000 s). 1991961 is the minimal
case: 8 images at a flat 100 ms. The two ZIP members ship **no
delay table at all** — their timing survives only as image indices,
and any seconds figure for them is an estimate. An estate chain
must ship its table; a chain without one is unfinished.

**Closure is a per-chain decision.** 7123705 closes exactly (seam
MAE 0.000); 6744272 closes on its opening state (seam MAE 2.438,
closest internal state #65 at MAE 0.147); 1884200 and 1991961 do
not close (MAE 19.301, 8.051). Both shapes are in-family; declare
which you are building.

**Local cycle, when present, is counted in images.** 1884200
carries an 11-image local candidate (r = 0.832) — a sub-chain that
recurs. The other members cleared no period threshold; do not
impose one.

**Framing.** Two members frame the subject in a single field colour
(edges 81.38% and 81.61% one bin: `#989898`, `#A8A8A8`). Reframing
between images exists but is small where it is image motion:
1884200 shifts ≤ 2 px (61.0% nonzero). One member's phase-
correlation estimate runs high (7123705: 84.7% nonzero, max 19 px)
— the sheet itself flags foreground contamination of the estimate;
treat per-image registration as a thing to verify visually, not a
number to copy.

**Image grammar.** Hard-edged drawn shading with strong local
contrast in all four; flat-neighbourhood share 0.72–0.80. Dark-run
medians: 4, 3, 1, 3 px — 6744272's 1 px is the finest line register
in the batch.

**Audio.** None, in any member. The chain format here is silent.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Author the image bank first.** Discrete images in a fixed
   order; each must be a deliberate pose/state, because the cut is
   the beat. Count the bank (family range 8–148 images).
2. **Write the exposure table.** One exposure per image, in the
   scene spec (D-1397): working images in the tens-to-hundreds of
   ms; structural images (opening, principal beat, closing) at
   1.0–3.8 s. The table is a deliverable, not an afterthought.
3. **Declare closure.** Exact return to the opening image,
   near return, or open chain. If it closes, the last image's
   exposure is part of the loop's rhythm.
4. **Optionally mark a sub-chain cycle** in image indices (family
   reference: 11 images) for a recurring passage; verify by
   autocorrelation over image indices, not seconds.
5. **Register the frames.** Keep the frame locked or reframe by
   ≤ ~2 px between images; check registration visually across the
   principal beat.
6. **Field and line.** One field colour framing the subject where
   the composition wants it; hard-edged shading; line register
   1–4 px median dark runs.
7. **Freeze the spec (images + table) and double-render.**

## 3. Discriminators — do / don't

- **Do** time with exposures; **don't** pad a chain with duplicate
  frames to fake a frame cadence — duplicates collapse the unique
  count and exit the grammar.
- **Do** ship the exposure table; **don't** leave timing to a
  player default (the ZIP members' missing tables are the family's
  documented weakness, not a model).
- **Don't** tween between images. If the piece needs interpolated
  motion it belongs to `game-nsfw-grammar-author-tweened-panel-motion` or the
  full-cadence family.
- **Don't** confuse with `game-nsfw-grammar-author-drawn-pose-cadence`: there a
  drawing bank is resequenced against a frame grid with anchor
  exposures inside a raster file; here the images *are* the file
  and the table is the only clock.

## 4. Gates

- Unique-image count and exposure table present in the spec; every
  image's exposure stated, none implicit.
- Seam MAE matches the declared closure class (exact ≈ 0.000;
  near ≲ 2.5; open chains exempt, declared).
- Registration spot-check at the principal beat: shift ≤ ~2 px
  unless a reframe is scored.
- No interpolated frames: decoded frames map 1:1 onto bank images
  plus their exposures.
- Deterministic double-render, byte-identical (D-1397).

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original image chain (ordered image set) with its per-image exposure table and closure statement, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
