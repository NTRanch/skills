---
name: game-nsfw-grammar-author-frame-exact-long-loop
description: >-
  Author original animation in the frame-exact long-loop construction measured
  by WS1 walk family W-5: a multi-beat 3D scene of 56.7 s whose terminal state
  returns to its opening state at seam MAE 0.003 — frame-exact at measurement
  precision — with six full-size accent beats inside the loop. Codified from a
  single closing exemplar; its same-hand sibling does not close and is the
  control. Use when a long scene must loop invisibly. Trigger keywords:
  frame-exact loop, long loop, seam MAE, loop construction, W-5.
---

# Frame-Exact Long Loop — a narrative span that returns exactly

WS2 skill for WS1 walk family **W-5 · Frame-exact long loop**,
admitted by the user at the D2 pass (2026-11-23). Read the
provenance note before the grammar: **this family has exactly
one closing exemplar.** The construction below is codified from
that exemplar's measurements; the second member, by the same
hand, shares the interpolation and beat grammar but does not
close, and functions as the control that shows the loop is a
discipline, not a by-product.

## 0. Pass and provenance

- `origin_task = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (
  project policy).
- Members (provenance post IDs only): 10028219 (the closing
  exemplar), 12430871 (non-closing sibling/control). Clearance:
  user walk rulings (record:
  `records/`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, the workstation `~/app`; D2 pack
  at `records/`.
- Clean-room: measured grammar and method only. Project scenes
  use project rigs (Torogao) under .
- Walk measurement caveats: synthesized uniform timestamp grid;
  f0 yin heuristic, voice/music not separated; camera estimates
  foreground-contaminated. The seam figure (MAE 0.003 on the
  96 px gray measure) is a *measurement-precision* claim: at that
  scale the endpoint state is indistinguishable from the
  opening state. It is not a claim of pixel-identical files —
  the project gate below uses the same measure so the comparison
  is honest.

## 1. The grammar (measured, exemplar 10028219)

**The closure.** 1702 frames, 56.747 s at 30 fps (1920 × 1080).
Seam MAE **0.003**; the closest later state to the opening frame
is the endpoint itself (#1700). The scene does not fade, cut, or
dip to black at the seam — it *arrives* back.

**Narrative inside the loop.** Six accent beats at incoming luma
47.392–70.673 — full-size repositioning beats, the largest class
in the walk batch — distributed across the span (16.3 s, 28.3 s,
31.7 s, 39.2 s, 42.3 s, 46.2 s). The loop contains a multi-beat
arc; closure is achieved by phrase construction (configurations
that cycle back through the opening configuration), not by
keeping the motion small.

**Internal long cycle.** A 179-frame / 5.968 s recurrence
candidate (r = 0.593) — a sub-phrase rhythm an order of magnitude
longer than the action families' cadences. Exact adjacent
repeats: 0. Hold runs: 1 (2 f).

**Camera.** Estimate 5.0% nonzero, max 40 px — foreground-
contaminated; the sheet's construction is a multi-beat scene,
and no camera law is claimed from this estimate.

**Sound.** AAC 48 kHz, RMS −31.1 dBFS, 69 onsets, f0 median
294 Hz, short voiced phrases. The audio is not measured to loop
with the picture; do not claim an audio loop the sheet doesn't.

**The control (12430871).** Same hand: 688 frames, 22.933 s,
continuous interpolation, 17-frame / 0.567 s candidate
(r = 0.798), accent beats 64.748–84.441 — and seam MAE 124.197.
Everything matches except the closure discipline. That is the
family's real lesson: the loop is authored, or it doesn't
happen.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Author the loop as a cycle from frame 0**: in the scene
   spec (), the terminal state *is* the opening state —
   same configuration, same phase for every secondary cycle.
2. **Block the arc as returning phrases**: accent beats are
   excursions; each phrase's exit configuration is the next
   phrase's entry, and the final phrase's exit is the opening
   configuration. Beat size is unconstrained (corpus: luma
   47–71) — return is a routing property, not an amplitude cap.
3. **Give the span an internal long cycle** (corpus reference
   ~6 s) so sub-phrases breathe at loop scale.
4. **No seam devices**: no fade, dip, or cut at the boundary;
   if the render needs one, the construction has failed.
5. **Verify at the measure**: decode first and last states;
   seam MAE on the 96 px gray raster must land at measurement
   precision (target ≤ 0.01; corpus 0.003), and the endpoint
   must be the closest state to the opening in the whole span.
6. **Audio separately**: score the track as a one-shot field
   unless an audio loop is separately constructed and measured.
7. **Freeze and double-render** — for a loop, render *two
   consecutive iterations* and verify the seam inside the render,
   not just the spec.

## 3. Discriminators — do / don't

- **Don't** confuse with `game-nsfw-grammar-author-seamless-micro-loops` (B2-2):
  there the span is one micro-cycle (3–10 s, 3-frame period);
  here a 56.7 s narrative arc closes. The gate differs too:
  micro-loops gate on period + seam; this gates on seam +
  closest-state-at-endpoint.
- **Don't** shrink the beats to protect the seam — the exemplar
  carries the batch's largest beats and still closes at 0.003.
- **Don't** claim the family from one success in review: a new
  piece joins this grammar only when its own seam measures at
  precision. The sibling is the standing counterexample.
- **Don't** present MAE 0.003 as pixel-identity; it is equality
  at the 96 px measurement scale, and the gate uses that scale
  deliberately.

## 4. Gates

- Seam MAE ≤ 0.01 (96 px gray measure); closest-state search
  returns the endpoint.
- Accent beats enumerated (corpus: 6); no seam devices present.
- Exact adjacent repeats = 0; hold runs ≈ 0.
- Two-iteration render passes the same seam check at the join.
- Deterministic double-render, byte-identical ().

## Amendment — 2026-11-23 (stage-3 walk, ruling 4)

The family's definition is **unchanged**. Cluster C-09 (near-exact
long loops) was dissolved into this family at the walk: 9 of its
10 items join as members, each carrying a **per-item exactness
annotation** (seam MAE on the 96 px gray measure: 0.0 ×5, 0.008,
0.012, 0.017, 0.077 — against the closing exemplar's 0.003).
The tenth item (5796532, seam 1.417, closest return mid-piece)
stays a candidate and is NOT a member. The §4 seam gate
(≤ 0.01) still governs *authored* project work; the annotation
records where each admitted study item actually sits. Record:
`records/`; apply: APPLY.md in
the workstation `~/app`.
