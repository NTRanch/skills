---
name: game-nsfw-grammar-author-held-cel-animation
description: >-
  Author original animation in the held-cel grammar measured by WS1 family B2-4:
  at scene scale (17.8–48.0 s) the hold is the default state and motion is the
  interruption — 127–243 measured hold runs per piece at the ≤0.20/255 stillness
  threshold, exact-repeat shares up to ~11%, long holds of 36–65 frames at act
  boundaries. Mostly silent; the one sounded member's onsets are not cycle-locked.
  Use when authoring economical long-form drawn animation. Trigger keywords:
  held cel, hold economy, hold runs, limited animation, B2-4. Do not use for continuous-motion scenes — motion as the interruption is this grammar; the never-park surface is game-nsfw-grammar-author-full-cadence-scenes'.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Held-Cel Animation — motion is the interruption

WS2 skill for WS1 family **B2-4 · Held-cel long-form**, admitted
by the Owner at the D2 pass (2026-11-23). The family's claim: the
grammar is an economy. A pose is drawn once and held; the
audience's eye is carried by *when* motion happens, not by how
much of it there is.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 2568009, 5765968, 7465583.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-batch2-20261123/`; family document
  `FAMILY-held-cel.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch2/`.
- Clean-room: measured grammar and method only. Original estate
  work only.

## 1. The grammar (measured)

**Hold runs dominate.** Runs where every adjacent mean luma
change stays ≤ 0.20/255 (96 × 64 measure): **127** (2568009, 532
frames), **231** (5765968, 1061 frames), **243** (7465583, 841
frames). Exact adjacent repeats (framemd5): 58, 21, 1. Unique
images: 474 of 532, 1040 of 1061, 840 of 841 — the third member
proves the point: its holds are *near*-still (sub-threshold drift)
rather than literal repeats, so the run count, not the repeat
count, is the family's real measure.

**Hold lengths are structural.** Longest runs: 36 frames
(2568009), 65 frames ×2 (5765968), and in 7465583 a dense field of
short runs (longest 3 frames) under a 6-frame local period
(r = 0.727) — micro-holds phase-locked to a slow cycle instead of
long parks. Both shapes are in-family: *parked* holds and
*phased* micro-holds.

**Spans.** 17.733 s, 47.955 s, 28.033 s. Closure is not the
point: 2568009 and 7465583 are non-closing (seam MAE 34.650,
10.071); 5765968 happens to close (0.591) across its 1061 frames
without being built as a micro-loop — do not read closure here as
a loop claim.

**Camera.** Locked in two (0.0% nonzero); 7465583 estimates 21.3%
nonzero at max 1 px — near-locked, foreground-contaminated.

**Sound.** Two members silent. 7465583 carries AAC 48 kHz: RMS
−25.0 dBFS, 68 onsets (39 mid transient, 29 mid-high transient, 0
voiced), median interval 0.320 s against the 0.200 s visual cycle
— **not cycle-locked**. In this family, sound comments on the
holds; it does not drive them.

**Image.** Palettes are field-led: `#B8B8B8` 24.65% (2568009,
neutral), `#080808` 26.05% with 99.99% single-bin edges
(5765968), `#F8F8F8` 16.51% (7465583). Dark-run medians 3, 4, 2 px.
Shading: hard-edged drawn (2568009), smooth gradient (5765968),
broad flat fields (7465583) — the family is defined by timing,
not by a shading register.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Budget the motion.** Decide the hold-run target first
   (family density: roughly 4–9 runs per second of span at the
   stillness threshold — 127–243 runs over 18–48 s). Every motion
   event spends from that budget.
2. **Draw poses to be held.** Each keypose must survive a 36–65
   frame park at act boundaries; compose holds as finished
   frames, not as in-between leftovers.
3. **Choose the hold shape per passage**: parked holds (long
   runs, exact or near repeats) or phased micro-holds (short runs
   riding a slow local cycle, family reference 6 frames).
4. **Place the principal beat sparsely** — the corpus's largest
   incoming changes are single events (luma 20.959, 6.685,
   33.188); the beat reads *because* the field is still.
5. **Camera locked** (or ≤ 1 px drift); reframing spends motion
   budget like any other event.
6. **Sound, if any, is commentary**: discrete onsets in neemu cue
   form, deliberately not locked to the visual cycle; silence is
   the family default (two of three).
7. **Freeze the spec and double-render.**

## 3. Discriminators — do / don't

- **Do** measure holds by the run count at the ≤ 0.20/255
  threshold; **don't** equate "held" with "exact repeat" —
  7465583 holds 243 runs with a single exact repeat.
- **Don't** fill holds with drift, breathing loops, or idle
  cycles to make the piece feel "alive"; that is
  `game-nsfw-grammar-author-seamless-micro-loops` thinking and it spends the economy
  this family exists to save.
- **Don't** confuse with `game-nsfw-grammar-author-drawn-pose-cadence` (B1-1): there,
  anchors land every 0.5–1.9 s in short pieces and substitution is
  dense; here, stillness is the default state at scene scale and
  motion events are rare by design.
- **Don't** lock SFX to the cycle in this family; the one sounded
  member is measured *not* locked.

## 4. Gates

- Hold-run count and longest run reported per piece, in family
  range for its span; exact-repeat share reported separately.
- Principal beat is a single identifiable event; no unplanned
  second peak of comparable size.
- Camera locked or drift ≤ 1 px.
- If sounded: cue sheet in neemu form; cycle-lock check reported
  (expected: not locked).
- Deterministic double-render, byte-identical (D-1397).

## Episode-scale extension (added 2026-11-29)

This family's measured envelope is scene-scale (17.8–48.0 s;
long holds of 36–65 frames). The hentai video corpus
harvest (37 filed works; census + mapping:
`~/workspace/hypnosis-video-corpus-20261128/STYLE-HARVEST-
20261129.md`) runs the same hold economy at episode scale —
holds of 30–60+ s and a terminal/credits hold of ~5 min —
and is codified as an extension of this family in
`game-motion-extract-grammar-atlas` §14, entry HV-1. The
family's measured claims above are unchanged; the corpus
records are visual reads from paused stills, not hold-run
measurements, and do not re-rate this family's evidence.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room: measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a §4 gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original held-cel piece with its hold-run census against the family's thresholds, in the commissioning production's record.
- Verification: the §4 gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
