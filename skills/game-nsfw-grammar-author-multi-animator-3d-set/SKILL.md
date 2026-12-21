---
name: game-nsfw-grammar-author-multi-animator-3d-set
description: >-
  Author original animation as a multi-animator character set, the construction
  measured by WS1 walk family W-3: one figure carried across four independent
  3D productions by different hands. The shared grammar is deliberately thin —
  continuous interpolation and a constant figure/render register — and this
  skill says so plainly: what transfers across a set is a construction menu
  (long close-framing pair, void-set short, closing 4:3 short), not a cadence.
  Use when commissioning or reviewing a set of pieces on one figure from
  multiple animators. Trigger keywords: character set, multi-animator, set
  discipline, W-3.
---

# Multi-Animator 3D Set — a set discipline, not a cadence

WS2 skill for WS1 walk family **W-3 · Multi-animator 3D set**,
admitted by the user at the D2 pass (2026-11-23) with the assistant's
caveat recorded at admission: **this is a character set, not a
shared grammar.** This skill is written to that caveat. It does
not invent a family timing law the measurements don't support;
what it codifies is the discipline of producing a coherent *set*
— and the three construction types the corpus's pieces actually
use.

## 0. Pass and provenance

- `origin_task = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (
  project policy).
- Members (provenance post IDs only): 11811164, 11711694,
  12471724, 11998440 — one figure across three production hands.
  Clearance: a single user character ruling, 2026-11-23
  (record: `records/`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, the workstation `~/app`; D2 pack
  at `records/`.
- Clean-room: measured grammar and method only; the figure is a
  provenance fact, never an authoring asset. Project sets use
  project characters (identity lock, ).
- Walk measurement caveats: synthesized uniform timestamp grid;
  f0 yin heuristic, voice/music not separated; camera estimates
  foreground-contaminated.

## 1. What is actually shared (measured)

- **Continuous interpolation.** 0 exact adjacent repeats in three
  members, 6 in the fourth; hold runs 0–1 per piece.
- **No pose cycle.** Three of four members cleared no local
  period (recurrence at the search floor). The exception,
  11998440, carries a 54-frame / 0.902 s candidate at r = 0.571 —
  the weakest in the walk batch.
- **The figure and render register are constant**: real-time 3D,
  pale skin rendering, soft even light with minimal shadow
  modelling in the long pair.

## 2. What is NOT shared — said plainly

Rates split 30/30/60/60 fps. Spans split 62.5 / 62.5 / 18.9 /
21.9 s. Camera behaviour splits 42.8% / 2.2% / 47.8% / 9.4%
nonzero. Sets split dressed interior / void / 4:3 interior. There
is **no shared cadence, no shared camera law, no shared span**.
Any skill claiming one would be padding; the honest transferable
content is the construction menu below and the set discipline in
§3.

## 3. The construction menu (measured per type)

**Type A — the long close-framing pair** (11811164, 11711694;
~62.5 s at 30 fps, same session grammar): a two-body scene
covered mostly in close framings; beats are **framing changes**
between body-region close-ups, with one wide establishing shot;
accent beats 55.4–62.7 at the reframes. Use when a set needs a
long anchor piece.

**Type B — the void-set short** (12471724; 18.9 s at 60 fps): one
sustained configuration, **no set at all** — pure dark
background; glossy speculars and rim light carry the whole
image; accent beats 13.6–29.9. Use for a minimal, figure-only
piece.

**Type C — the closing 4:3 short** (11998440; 21.9 s at ~60 fps,
1440 × 1080): one sustained setup that **closes near-seamlessly**
(seam MAE 0.898, endpoint = closest state) over its full span —
the set's loop piece. Use when the set needs a loopable entry.

**Set discipline (the actual skill content):**

1. Hold the figure and the render register constant across the
   set — that constancy *is* the set's identity; it is verified
   by eye ( thumbnail recognizability), not by timing
   metrics.
2. Assign each piece a construction type from the menu; do not
   blend types inside a piece.
3. Do not impose a house cadence across animators: the corpus
   proves a set coheres without one. Impose instead the shared
   constraints — interpolation only, no drawn holds, one set (or
   void) per piece.
4. Audio per piece in neemu cue form (corpus: AAC 48 kHz, 43–70
   onsets, f0 medians 203–279 Hz, short voiced phrases).

## 4. Discriminators — do / don't

- **Don't** cite W-3 as evidence for any timing claim; its
  members disagree on timing by design.
- **Don't** confuse with `game-nsfw-grammar-author-house-style-3d-ensemble` (W-4):
  there, many hands share a *production look and scene
  architecture* across different figures; here, one figure is
  shared across productions. The invariant differs (figure vs
  house), and so does the gate (identity lock vs architecture).
- **Don't** force the Type C closure onto Type A/B pieces;
  closure is a per-type property.

## 5. Gates

- Per piece: construction type declared; interpolation-only
  verified (exact repeats ≤ ~6, hold runs ≤ 1).
- Type C only: seam MAE ≤ ~1.
- Across the set: figure identity verified by eye against the
  locked reference (); render register constant.
- Deterministic double-render per piece, byte-identical
  ().
