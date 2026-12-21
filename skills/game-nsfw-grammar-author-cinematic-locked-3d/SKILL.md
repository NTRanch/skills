---
name: game-nsfw-grammar-author-cinematic-locked-3d
description: >-
  Author original animation in the cinematic locked-camera 3D grammar measured
  by WS1 walk family W-2 — the walk batch's most internally consistent family:
  all members 1920×1080 at 60 fps, one set, one locked low frontal framing
  (camera 0.0–0.6% nonzero), one-shot spans of 64–99 s, and beats carried by
  tempo changes inside sustained phrases (accent-beat luma only 1.6–11.7) over
  a phrase cadence of 0.150–0.550 s. Use for long locked-off 3D performance
  scenes. Trigger keywords: locked camera, tempo beats, phrase cadence, 1080p60,
  W-2, Laplace3D bar.
---

# Cinematic Locked 3D — tempo is the beat

WS2 skill for WS1 walk family **W-2 · Cinematic locked-camera
3D**, admitted by the user at the D2 pass (2026-11-23). This is
the family the D2 INDEX calls the most internally consistent in
the batch, and it is the measured shape behind the project's
standing animation bar (demo doctrine: animation quality at or
better than this production class, ). The grammar's claim:
when the camera, rate, raster, and framing never change, the only
expressive variable left is **tempo** — and the family plays it
expertly.

## 0. Pass and provenance

- `origin_task = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (
  project policy).
- Members (provenance post IDs only): 9228588, 9716703,
  10073831, 11554261, 12093101. Clearance: user walk rulings 16,
  24, 18, and the standing artist ruling for the remaining two
  (record: `records/`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, the workstation `~/app`; D2 pack
  at `records/`.
- Clean-room: measured grammar and method only; no source models
  or sets reproduced. Project scenes use project rigs (Torogao)
  under .
- Walk measurement caveats: synthesized uniform timestamp grid
  (second figures derive from it); f0 is a yin heuristic,
  voice/music not separated; camera estimates are phase
  correlation over 180 pairs, foreground-contaminated.

## 1. The grammar (measured)

**Fixed production frame.** All five: 1920 × 1080, 60 fps, one
set, one-shot spans 64.149–98.581 s. Nothing about the container
varies. What varies is only the set, the phrase cadence, and the
tempo playing.

**Camera locked.** Phase-correlation nonzero share: 0.0% in four
members, 0.6% (max 1 px) in the fifth. The sheets describe the
framing the same way in member after member: a low frontal
framing, held for the whole span.

**Phrase cadence 0.150–0.550 s.** Local motion candidates:
9 f / 0.150 s (9716703, r = 0.806), 18 f / 0.300 s (9228588,
r = 0.94; 12093101, r = 0.853), 30 f / 0.500 s (10073831,
r = 0.919), 33 f / 0.550 s (11554261, r = 0.57). The cadence is a
property of the phrase, chosen per piece — the family's one free
timing variable.

**Beats are tempo changes.** Accent beats (largest incoming luma
changes) measure only **1.645–11.678** — an order of magnitude
below W-1's repositioning beats. Nothing teleports; the phrase
speeds up or slows down, and the change series registers a knee,
not a jump. The sheets say it in so many words for three members:
"beats are tempo changes inside the action."

**Rests quantize to 0.300 s.** Three members carry recurring
18-frame near-still runs (9228588: runs at #72, #360, #990,
#1188… plus a 123 f / 2.050 s terminal rest; 10073831 and
11554261: runs of 18 f tiling their closing passages). Even where
the phrase cadence is 0.500 or 0.550 s, the rest unit is the
18-frame 0.300 s block. Rests are phrase punctuation, placed —
in two members they cluster at the end, like a coda.

**Continuous interpolation.** 0 exact adjacent repeats in all
five; every frame unique (3848–5914 frames).

**Sets and light.** One dressed set per piece, background kept
soft: sunlit warm interior (9228588), night festival street with
lantern bokeh (9716703), neon signage that rims the figures and
supplies background rhythm (10073831), two darker interiors
(11554261, 12093101). Skin shading smooth with warm specular
tint. Dark-run medians 1–3 px — a rendered, not drawn, register.

**Sound.** AAC 48 kHz, effectively mono (L/R 0.977–0.993). Dense
for the batch: 124–265 onsets; f0 medians 268–369 Hz; RMS −25.0
to −30.4 dBFS. Voiced spans are dense short phrases (0.11–0.62 s
in the listed heads). An independent music stem is unconfirmed
in every member — score the track as one field, cue form, and do
not claim a stem split the measurement didn't make.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Fix the production frame first**: 1080p, 60 fps, one set,
   one low frontal framing, locked for the whole span. Any urge
   to move the camera is a different family.
2. **Choose the phrase cadence** (0.150–0.550 s) and state it in
   the scene spec; all phrase motion phases to it.
3. **Author beats as tempo maps**, not pose changes: the phrase
   accelerates/decelerates; verify in the change series that
   accent beats stay small (≤ ~12 luma) — a big jump means a
   repositioning beat snuck in.
4. **Place rests in 0.300 s units** (18 f at 60 fps) as phrase
   punctuation; a terminal rest cluster (coda) is the family's
   measured closing shape in two members.
5. **Light the set for rhythm**: one practical/neon/bokeh source
   family carries background interest so the locked frame stays
   alive without camera help.
6. **Sound as one cue field** in neemu form, dense short voiced
   phrases over transient onsets; no stem claims.
7. **Span 60–100 s, one shot. Freeze and double-render**
   ().

## 3. Discriminators — do / don't

- **Don't** move the camera — 0.6% nonzero is the family's
  measured maximum. A reframing exits to W-1 or W-4 grammar.
- **Don't** write a repositioning beat: if the figure changes
  configuration discontinuously, that's W-1. Here the
  configuration persists and the *tempo* speaks.
- **Don't** rest off-quantization: rests are 0.300 s units even
  when the cadence isn't.
- **Don't** confuse with `game-nsfw-grammar-author-frame-exact-long-loop` (W-5):
  these spans are one-shots (seam MAE 12.985–48.508); nothing
  here is built to loop.
- **Do** treat this family as the project's quality bar reference
  (): when another 3D family's render is judged, this is
  the smoothness/framing discipline it is judged against.

## 4. Gates

- Raster/rate/framing constant; camera estimate ≤ 0.6% nonzero,
  max shift ≤ 1 px.
- Phrase cadence measured and in 0.150–0.550 s; r reported.
- Accent-beat luma ≤ ~12 across the beat table.
- Rest runs, where present, are multiples of the 0.300 s unit.
- Exact adjacent repeats = 0.
- Deterministic double-render, byte-identical ().

## Amendment — 2026-11-23 (stage-3 walk, ruling 6)

The 60 s span floor is **dropped as a gate**. The floor was the
admitted members' minimum (64–91 s), not a threshold of the
grammar: this family's identity is the locked camera and the
render discipline, not duration. Span is now a **recorded
annotation** in the assignment record. Under the widened test,
cluster C-02 (20 items, spans 9–90 s) folded in at the walk —
short takes of the same locked-camera grammar. The §4 gates on
framing, phrase cadence, and repeats are unchanged. Record:
`records/`; apply: APPLY.md in
the workstation `~/app`.
