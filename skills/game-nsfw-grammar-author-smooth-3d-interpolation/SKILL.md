---
name: game-nsfw-grammar-author-smooth-3d-interpolation
description: >-
  Author original animation in the smooth 3D interpolation grammar measured by
  WS1 walk family W-1: real-time 3D scenes at 30 fps with continuous
  interpolation and no drawn holds — phrases separated by repositioning beats
  (accent beats are large state changes, luma 40–74), secondary motion running
  on an independent offset cycle, coverage alternating wide/close on one set.
  Spans 8–121 s; one member is a single-pose full-span loop. Use for long smooth
  3D scenes. Trigger keywords: smooth 3D, continuous interpolation, repositioning
  beats, offset secondary cycle, W-1. Do not use for held-cel or stepped-cadence 3D, or for locked single-framing pieces — continuous interpolation with repositioning beats is this grammar.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Smooth 3D Interpolation — phrases, repositioning beats, offset cycles

WS2 skill for WS1 walk family **W-1 · Smooth 3D interpolation**,
admitted by the Owner at the D2 pass (2026-11-23). The family's
claim: everything moves all the time. Structure comes from phrase
segmentation — sustained configurations joined by repositioning
beats — never from holds, cuts, or a pose grid.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 5193229, 4637817, 9116062,
  11705779, 11206203. Clearance: Owner walk rulings 1, 12, 5, 9,
  26 (record: `~/workspace/danbooru-walk-20261123/WALK.md`).
- Evidence: WS1 walk RE sheets `RE-<id>.md` + `walk-evidence/`
  JSON, primo `~/.local/share/pax/favs-re-ws1-20261122/`; D2 pack
  at `~/workspace/d2-eye-20261123/families/walk/`.
- Clean-room: measured grammar and method only; no source models,
  sets, or figures reproduced. Estate scenes use estate rigs
  (Torogao) under D-1397.
- **Walk measurement caveats (apply to every walk skill):** the
  probe's frame timestamps were incomplete, so the walk lane
  synthesized a uniform timestamp grid — all second figures
  derive from that grid. f0 is a yin heuristic with voice and
  music not separated. Camera estimates are phase correlation
  over 180 adjacent pairs and are foreground-contaminated.

## 1. The grammar (measured)

**Continuous interpolation, zero holds.** Exact adjacent repeats:
0 in all five. Hold runs: 0–2 in four members. The exception is
measured, not glossed: 4637817 carries 54 short runs including
one 72-frame (2.400 s) near-still opening passage — a held
*framing* while the scene settles, not a drawn hold; its closest
return (#196, MAE 1.08) sits at that passage's end.

**Local cycle, when present: 9 frames.** The two long scenes
carry a 9-frame / 0.300 s candidate at 30 fps (5193229 r = 0.907;
4637817 r = 0.951). The other three cleared no threshold — the
recurrence minimum sits at the search floor, the sheets' stated
signature of interpolation without a discrete pose cycle. Do not
impose a cycle the motion doesn't have.

**Beats are repositioning, and they are large.** Accent beats
(incoming luma change) run 39.8–73.7 — the figure actually goes
somewhere. Phrases between beats are sustained configurations;
5193229's sheet states the construction directly: phrases
separated by short repositioning beats rather than cuts. Long
scenes carry 5–6 accent beats across 102.7–120.8 s.

**Secondary motion runs on its own offset.** In three members a
secondary element cycles on an independent offset against the
figure phrase — it is not keyed to the phrase beats. This
two-clock construction is the family's texture signature.

**Coverage without cuts.** 4637817 alternates wide establishing
and close framings on one set; 11705779 drifts between close and
medium framings. Camera estimates: 0.0% nonzero (9116062) to
41.7% nonzero / max 18 px (5193229) — read as drift and reframe,
not travel.

**The loop member.** 9116062 is a single sustained configuration
whose whole 8.085 s span is the loop: seam MAE 1.5, the endpoint
itself the closest state, one small accent beat (2.855), camera
0.0%. Same grammar, minimal phrase count.

**Image.** Real-time 3D: smooth-shaded skin with soft speculars,
wet sheen in the low-key member; dressed interior sets kept
soft behind the figures; one set family uses emissive translucent
accent elements against a dark violet set (11705779, 11206203 —
a matched pair, same construction at 20.2 s and 24.7 s).

**Sound.** AAC 48 kHz throughout. Onsets sparse to moderate:
3, 16, 19, 59, 113. f0 medians 201–482 Hz (heuristic). Voiced
spans are short phrases (0.11–0.79 s) — except 5193229, where the
detector returns one span covering the whole track
(0.13 + 120.30 s): a detector artifact on a continuous track,
**not** a phrase; do not cite it as one. Track RMS −12.4 to
−37.1 dBFS.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Block phrases, not poses**: a small set of sustained
   configurations per set; join them with short repositioning
   beats. No cuts inside a set.
2. **Interpolate everything**: keys on the phrase shapes; zero
   held frames. If a passage must settle, settle the *framing*
   (the 4637817 pattern), not the figure.
3. **Set the phrase clock** where the motion has one: family
   reference 9 frames at 30 fps. Where it doesn't, leave the
   motion aperiodic — forcing a cycle reads as a loop error.
4. **Run secondary motion on an independent offset cycle**,
   deliberately out of phase with the phrase beats.
5. **Cover by drift/reframe**: wide ↔ close on the same set;
   keep the set dressed and soft behind the figures.
6. **Beats land large**: a repositioning beat should register as
   a state change (family luma range 40–74), not a nudge.
7. **Sound**: sparse cue field in neemu form + short voiced
   phrases; verify any whole-track "span" as the detector
   artifact it is before scoring to it.
8. **Freeze the scene spec and double-render** (D-1397).

## 3. Discriminators — do / don't

- **Don't** hold a pose to punctuate — punctuation here is the
  repositioning beat. Holds route to `game-nsfw-grammar-author-held-cel-animation`
  (drawn) or read as errors in 3D.
- **Don't** cut between configurations on one set; crossfade by
  body motion through the reposition (5938530's pattern card —
  `game-motion-use-pattern-cards` — is the locked-framing limit case).
- **Don't** confuse with `game-nsfw-grammar-author-cinematic-locked-3d` (W-2): there
  the camera is locked, the rate is 60 fps, and beats are *tempo*
  changes with small luma deltas (1.6–11.7). Here beats move the
  figure (40–74) and coverage drifts.
- **Don't** key secondary motion to the phrase clock; the offset
  is the point.

## 4. Gates

- Exact adjacent repeats = 0; hold runs ≈ 0 (a single settling
  passage ≤ ~2.4 s is the measured exception, declared in spec).
- Accent beats enumerated; each ≥ ~40 luma or declared a
  coverage beat.
- Secondary-motion cycle offset from phrase beats (state both
  periods in the spec).
- Seam: one-shot declared, or loop closure ≤ ~1.5 MAE for the
  single-configuration form.
- Deterministic double-render, byte-identical (D-1397).

## Amendment — 2026-11-23 (stage-3 walk, ruling 5)

The exact-period condition is **dropped as a gate**. The
family's admitted members split exactly in half — two carry a
9 f / 0.300 s period, two carry none — so the period was never
the family's invariant; the interpolation is. Period (lag
frames, lag seconds, r) is now a **recorded annotation** in the
assignment record. Under the widened test, clusters
C-01/C-04/C-10/C-18 (53 items) folded in at the walk; their
period medians (0.267 / 0.333 / 0.501 s, and C-18 aperiodic)
bracket the members' 0.300 s. Record: `~/workspace/stage3-walk-20261123/WALK.md`;
apply: APPLY.md in primo `~/.local/share/pax/favs-mass-re-20261123/`.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room — measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original smooth-3D scene with its phrase/repositioning-beat and offset-cycle measurements, in the commissioning production's record.
- Verification: the family's gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
