---
name: game-nsfw-grammar-author-seamless-micro-loops
description: >-
  Author original animation in the seamless micro-loop grammar measured by WS1
  family B2-2: a short locked-camera loop (2.9–10.0 s) built from one continuous
  micro-cycle — a 3-frame local period at every measured frame rate — with every
  frame unique, no holds, and construction-level closure (seam MAE 0.212–1.938
  on the 96 px measure). Silent. Use when a piece must loop invisibly at small
  scale. Trigger keywords: seamless loop, micro-loop, loop closure, 3-frame
  period, B2-2.
---

# Seamless Micro-Loops — one micro-cycle, closed by construction

WS2 skill for WS1 family **B2-2 · Seamless micro-loops**, admitted
by the user at the D2 pass (2026-11-23). The family's claim: the
loop is not a scene with a seam hidden in it — it is a single
repeating micro-cycle, and closure is guaranteed by building the
last state to be the first.

## 0. Pass and provenance

- `origin_task = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (
  project policy).
- Members (provenance post IDs only): 4644314, 4794200, 4915233.
- Evidence: WS1 RE sheets `RE-<id>.md`, the workstation
  `~/app`; family document
  `FAMILY-seamless-micro-loops.md` in the same workdir; D2 pack copy
  at `records/`.
- Clean-room: measured grammar and method only. Original project
  work only.

## 1. The grammar (measured)

**One micro-cycle.** All three members carry a 3-frame local
motion period — 0.120 s at 25 fps (4644314, r = 0.721), 0.050 s at
60 fps (4794200, r = 0.684), 0.099 s at 30 fps (4915233, r = 0.886).
The period is **3 frames**, not a fixed duration: it scales with
the delivery rate. Everything in the loop is phase of that cycle.

**Closure by construction.** Seam MAE (96 px gray, first↔last):
1.938, 0.350, 0.212 — near-exact to exact at the measurement
scale. Spans are short: 2.880 s (72 frames), 10.027 s (601
frames), 7.066 s (212 frames).

**Every frame unique; no holds.** Exact adjacent repeats: 0 in all
three. Measured hold runs: 0. The motion never parks — the cycle
carries it continuously. Unique decoded images equal frame counts
(72, 601, 212).

**Camera locked.** 0.0% nonzero phase-correlation shifts in all
three (the estimate is foreground-contaminated, but there is no
member with measured travel).

**Field and line.** Two of three are single-field compositions:
4644314 is 59.52% `#F8F8F8` with 99.98% of frame edges that bin;
4915233 is 31.91% `#383838` with 99.85% edges. The third (4794200)
runs a dark warm palette (`#281818` 9.49%, `#180808` 7.91%). Line
register is light: dark-run medians 3, 2, 2 px; flat-neighbourhood
share 0.76–0.89; shading hard-edged drawn (4644314, 4794200) or
broad flat fields (4915233).

**Audio.** None in any member.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Define the micro-cycle first**: a 3-frame phase unit at the
   delivery rate. All motion is authored as phase offsets of this
   unit — poses, accents, and secondary motion share the clock.
2. **Close by construction.** The timeline's terminal state is the
   opening state: author the loop as a cycle in the scene spec
   (), never as a span with a fade or a cut at the seam.
3. **No holds, no duplicates.** Every delivered frame differs from
   its neighbour; if a passage wants stillness, express it as
   near-zero phase amplitude, not a repeated frame.
4. **Lock the camera.** No travel, no reframing; the field is
   fixed for the whole loop.
5. **Compose on one field.** A single field colour takes the
   frame edges (family reference: ≥ 99.8% of edge pixels in two
   members); keep the palette small and the line register light
   (dark-run median 2–3 px).
6. **Length**: 3–10 s of cycle phases; longer spans are the same
   cycle sustained, not new material.
7. **Freeze and double-render.**

## 3. Discriminators — do / don't

- **Do** verify closure at the seam numerically (target seam MAE
  ≤ ~2 on the 96 px measure); **don't** hide a seam with a
  crossfade — a fade is visible in the MAE profile and exits the
  grammar.
- **Don't** add holds for emphasis. Held emphasis belongs to
  `game-nsfw-grammar-author-held-cel-animation`; pose emphasis to
  `game-nsfw-grammar-author-drawn-pose-cadence`.
- **Don't** scale the period in seconds across rates: 3 frames at
  60 fps is 0.050 s, at 25 fps 0.120 s. Author in frames.
- **Don't** confuse with `game-nsfw-grammar-author-frame-exact-long-loop` (W-5): that
  family closes a *long narrative span* frame-exactly; this one
  closes a micro-cycle. Different construction, different gate.

## 4. Gates

- Autocorrelation: 3-frame local period present, r ≥ ~0.68.
- Seam MAE ≤ ~2 (96 px gray measure); closest-state return also
  at the seam, not mid-loop.
- Exact adjacent repeats = 0; measured hold runs = 0.
- Camera estimate 0.0% nonzero (or visually verified locked).
- Deterministic double-render, byte-identical ().
