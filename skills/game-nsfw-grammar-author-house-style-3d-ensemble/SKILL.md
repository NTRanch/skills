---
name: game-nsfw-grammar-author-house-style-3d-ensemble
description: >-
  Author original animation in the house-style 3D ensemble grammar measured by
  WS1 walk family W-4: seven independent productions sharing one model-family
  look and one scene architecture — long one-shot multi-beat ensemble scenes
  (50–128 s) in dressed interiors, with beats carried by reframes, coverage
  alternation, or full-frame lighting-state changes instead of cuts. Cadence
  varies by hand (local candidates 0.150–0.500 s, two members none) — the house
  style is look plus architecture, not a timing law, and this skill says so.
  Trigger keywords: house style, ensemble scene, lighting beats, reframe beats,
  W-4.
---

# House-Style 3D Ensemble — look and architecture, many hands

WS2 skill for WS1 walk family **W-4 · House-style 3D ensemble**,
admitted by the user at the D2 pass (2026-11-23). Seven
productions by different hands cohere — not because they share a
cadence (they measurably don't) but because they share a
model-family look and a scene architecture. This skill codifies
both, and states the cadence limit plainly.

## 0. Pass and provenance

- `origin_task = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (
  project policy).
- Members (provenance post IDs only): 11659413, 10109114,
  11284579, 12049087, 12319047, 12394113, 11690148. Clearance:
  user walk rulings 8, 25, 27, and per-item clearances for the
  remaining four (record:
  `records/`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, the workstation `~/app`; D2 pack
  at `records/`.
- Clean-room: the shared source-model family is a provenance
  fact, never an authoring asset; project work uses project rigs
  and one project model family per production line (the transfer
  of the *discipline*, not the models).
- Walk measurement caveats: synthesized uniform timestamp grid;
  f0 yin heuristic, voice/music not separated; camera estimates
  foreground-contaminated.

## 1. The grammar (measured)

**Scene architecture (the shared law).** Long one-shot multi-beat
scenes — spans 50.048–127.552 s in six members — staged as
ensembles (two-subject and multi-subject) in dressed interiors:
a bar counter, a video-store interior, a retail store. Coverage
alternates configurations *within* the set; the set never
changes mid-scene.

**Beats without cuts.** Beat changes are carried by:

- **Lighting-state changes** — 11659413: full-frame coloured
  washes (green/blue/magenta) act as the beat markers instead of
  cuts, over choreographed pose phrases at the counter.
- **Reframes and in-scene devices** — 10109114 opens on a
  title-card beat displayed on an in-scene screen, then alternates
  coverage under strong backlight shafts; 11284579 alternates
  two standing configurations, beats marked by reframes.
- **Accent beats** in the change series run large where the beat
  is a reframe (31.617–86.195 across members).

**Interpolation throughout.** Exact adjacent repeats 0 in five
members; exceptions measured: 10109114 has 55 repeats inside 51
runs (longest 81 f / 2.701 s — a held title/framing passage) and
12394113 has 86 repeats with a 60 f / 2.500 s run. Holds exist
here as *devices* (a title card, a closing park), not as a
cadence.

**Cadence — the limit, stated plainly.** Local candidates in
five members: 9 f / 0.150 s (r = 0.912), 9 f / 0.300 s (0.845),
12 f / 0.400 s (0.929), 15 f / 0.500 s (0.916), 28 f / 0.467 s
(0.91); two members cleared none. There is no house cadence.
Each production sets its own phrase clock inside the shared
architecture.

**The two range-provers.** 11690148: a 20.020 s **vertical**
(1080 × 1920) multi-subject short at 60 fps that closes
near-seamlessly (seam MAE 0.469) and is **silent** — the house
architecture at loop scale, with no audio at all. 12394113: the
batch's longest item (122.544 s) at a cinematic **24 fps** with
an **MP3** track where every other sounded member uses AAC.

**Image.** One model-family look: smooth-shaded figures, sets
lit as stages — saturated coloured gels (11659413), chiaroscuro
with spotlight beams and screen glow (10109114, `#080808`
42.52%), bright high-key retail (11284579, `#C8A8A8` 19.27%).
Dark-run medians 1–8 px, varying by production.

**Sound.** AAC 48 kHz (except the MP3 outlier; except silence).
Onsets 110–313 — the densest fields in the walk batch. Voiced
spans usually short phrases; one member switches to
dialogue-length spans in its second half (12319047: spans of
2.45–4.22 s from 32 s in, f0 median 70 Hz — read as a low
register track, heuristic caveat applies).

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Fix the house look for the production line**: one model
   family, one shading/lighting register per set type. The look
   is the invariant; hands may vary.
2. **Build the architecture**: one dressed interior, ensemble
   staging, one shot, 50–130 s. Block beats as a sequence of
   configurations of the same set.
3. **Mark beats without cutting**: choose the production's beat
   device — lighting-state changes, reframes/coverage
   alternation, or an in-scene display beat — and use it
   consistently.
4. **Set the production's own phrase cadence** (corpus range
   0.150–0.500 s) in its spec; do not borrow another production's.
5. **Holds only as devices**: a title/framing park is allowed
   and measured (≤ ~2.7 s in corpus); parked cadence is not.
6. **Sound**: dense cue field in neemu form; dialogue-length
   spans are a declared second-half device, not a default.
7. **Freeze and double-render** ().

## 3. Discriminators — do / don't

- **Don't** claim or impose a house cadence — the corpus refutes
  it (0.150–0.500 s plus two aperiodic members).
- **Don't** cut between sets; a set change ends the piece's
  claim to this grammar. Coverage moves, sets don't.
- **Don't** confuse with `game-nsfw-grammar-author-multi-animator-3d-set` (W-3):
  W-3's invariant is one *figure* across productions; W-4's is
  one *look + architecture* across figures and hands.
- **Don't** confuse with `game-nsfw-grammar-author-dialogue-ensemble-scenes` (W-6):
  W-6 ensembles are dialogue-led (reaction timing, text cards,
  loop closure); W-4 ensembles are scene-led (beats by light and
  coverage), and only its vertical short closes.

## 4. Gates

- One set per piece; beat device declared and used consistently;
  no inter-set cuts.
- Span in family range or the short/vertical exception declared.
- Accent beats enumerated; reframe/lighting beats identified in
  the change series.
- Holds, if any, are declared devices with durations.
- Audio format/state declared (AAC cue field / MP3 / silent).
- Deterministic double-render, byte-identical ().
