---
name: game-nsfw-grammar-author-pixel-staging
description: >-
  Author original animation in the pixel staging grammar measured by WS1 family B1-3:
  a fixed pixel composition with a retained grid, dark graphic boundaries and discrete
  value ramps, where long exposure beats and staged state changes (panels, reticles,
  overlays, door states, interface frames) carry the narrative while short local idle
  cycles (5 f, 16 f) run underneath. The interface is part of the composition.
  Use when authoring or reviewing pixel-art scenes staged as a fixed frame with
  independently timed layers. Trigger keywords: pixel staging, pixel art scene, staged
  panels, interface composition, retained pixel grid, B1-3. Do not use for camera-moving or grid-breaking pixel work — one fixed pixel composition staged in layers is this grammar; free pixel micro-motion is game-nsfw-grammar-author-pixel-art-micro-loops' surface.
compatibility: Requires the estate workspace on hatch — the WS1 measured evidence and D2 family pack of record (~/workspace/d2-eye-20261123/) and the walk records of record; authoring runs on estate routes only (torogao/lumen), never an external engine.
metadata:
  origin_lane: ntranch-study
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# Pixel Staging — the fixed pixel frame, staged in layers

WS2 skill for WS1 family **B1-3 · Pixel staging**, admitted by the
Owner at the D2 pass (2026-11-23). The family's claim: nothing moves
the camera and nothing breaks the grid — interest is produced by
*staging*: states change on a slow authored clock inside a fixed
pixel composition, while small idle cycles keep the frame alive.

## 0. Lane and provenance

- `origin_lane = ntranch-study` · `content_label = nsfw-pure`. Local
  custom-skills tree only; never a qompassai repo or caller (Bloch
  lane law).
- Members (provenance post IDs only): 2528513, 8477205, 8665422,
  8665423.
- Evidence: WS1 RE sheets `RE-<id>.md`, primo
  `~/.local/share/pax/favs-re-ws1-20261122/`; family document
  `FAMILY-pixel-staging.md` in the same workdir; D2 pack copy at
  `~/workspace/d2-eye-20261123/families/batch1/`.
- Clean-room: measured grammar and method only; no source frames,
  sprites, or layouts reproduced. Original estate work only.

## 1. The grammar (measured)

**One fixed composition.** All four members hold a single pixel
frame for their whole span (29.8–122.2 s); camera phase-correlation
is 0% nonzero in every member. The composition is built at pixel
scale and the grid is retained — no smoothing, no sub-pixel drift.

**Dark graphic boundaries, discrete ramps.** Shapes are separated
by dark boundary clusters and stepped value ramps, never gradients:
dark-run medians 6 px (2528513), 3 px (8477205), 4 px (8665422,
8665423). Field hue is free — burgundy (`#480818` 35.39%), green
(`#384818` 17.06%), blue-violet (`#383868` 18.81%), dark violet-grey
(`#281828` 17.30%) — the boundary-and-hold grammar persists across
all of them.

**Two clocks: a fast idle and a slow stage clock.** Local idle
cycles are short: 5 f / 0.300 s (8477205, r = 0.831), 16 f / 0.960 s
(8665422, r = 0.472). The staging clock is orders of magnitude
slower: 8665423 steps through three states on a ~140 f / 9.340 s
stage spacing; 2528513 spreads its cue beats across 46.2 s (hand
enters 8.6 s, extended cue hold 11.3 s, graphic cue 29.7 s, trigger
beat 39.0 s, wake stage 42.1 s). Long authored exposures punctuate:
1.500 s holds in 2528513, a 3.000 s terminal exposure in 8477205,
2.000 s end exposures in 8665422 and 8665423.

**The interface is composition.** Three of four members make panels
part of the picture: 8477205 holds a fixed interface frame while the
inner panel changes opacity and state, bookended by a door state;
8665422 runs staged panel phases (background-only → reticle →
reveal inset) over its idle; 8665423 layers borders and sparse
saturated state signals over a static scene. 2528513 is the
exception that proves the staging rule: an ensemble arranged on one
image plane, with reaction beats offset across the lineup on
independent tracks.

**Closure is staged, not looped.** 2528513 near-closes across its
full sequence (seam MAE 0.538, closest state #347 of 348); 8477205
near-returns to its opening door state (#1977, MAE 1.519) before a
terminal cut; 8665422 reprises its opening with residual differences
(MAE 8.105); 8665423 only partially reprises (MAE 18.291). A staged
piece ends by *returning to a state*, not by tiling a cycle.

**Audio.** None. All four members are silent — staging is a visual
grammar.

Per-member numbers: [references/measured-evidence.md](references/measured-evidence.md).

## 2. Authoring procedure

1. **Compose the single frame.** Build the full composition at
   pixel scale: field, boundary clusters, figure placement, and any
   interface frame, all present from frame 0. If it doesn't read as
   a still, it won't stage.
2. **Fix the value system.** Discrete ramps only (stepped shades,
   no gradients); dark boundaries at the family's register
   (median 3–6 px dark runs at the lane's measure).
3. **Set the idle clock.** One short local cycle (family range
   5–16 f) for the element that must stay alive. Everything not on
   the idle clock is held.
4. **Write the stage score.** List the state changes in order with
   their times: panel phases, overlay cues, door/state bookends,
   reveals. Space them on the slow clock (seconds to tens of
   seconds); give readable states long exposures (0.5–3.0 s).
5. **Offset independent tracks.** Where several elements react,
   stagger their beats (2528513 offsets reactions across the
   lineup) instead of firing them together.
6. **End by state return.** Close on a reprise of an earlier state
   (exact, near, or partial — declare which), or on a held terminal
   exposure. Do not force a seamless tile.
7. **Freeze the scene spec** (D-1397) and double-render.

## 3. Discriminators — do / don't

- **Do** keep the pixel grid intact at delivery size; **don't**
  scale with smoothing or let anything drift sub-pixel.
- **Do** let the interface carry staging; **don't** treat panels
  and overlays as decoration added after the scene works.
- **Do** hold states long enough to read (the family's exposures
  run to seconds); **don't** cut staging beats at video rhythm.
- **Don't** move the camera — a pan or zoom exits the family
  entirely (0% nonzero shifts in all members).
- **Don't** confuse with `game-nsfw-grammar-author-drawn-pose-cadence`: there the
  drawings themselves substitute; here the composition is fixed
  and *states* change inside it.

## 4. Gates

- Camera: 0% nonzero phase-correlation shifts.
- Grid: nearest-neighbour integrity at delivery size; no gradient
  ramps in the value system (sample the ramps — steps, not slopes).
- Stage score audit: every state change in the spec fires at its
  scored time; idle cycle period matches its declared 5–16 f class.
- Closure class matches the declared shape (near-close ≲ 1.6 MAE
  at the 96 px gray measure for full reprises; partial reprises
  declared as such).
- Deterministic double-render, byte-identical (D-1397).

---

## Unified atmospheric light — the SiNiSistar 2 bar (added 2026-11-27)

From the Niflheim art bar (Owner, 2026-11-17, D-1676/D-1677),
transposed to this grammar: illustrated portraits over painterly
pixel-art environments read as ONE volume under a single unified
atmospheric light and palette — the portrait, the menu, and the
room share one light, one palette, one air. A portrait lit
differently from its room, or a menu that ignores the scene's
grade, fails this bar even when each element passes alone. UI
form at this bar: bracketed minimal menus, portrait + menu over a
living world view (the staged layers of §1–§3 keep moving beneath
it). Transposition law from the ruling: fantasy adventure, not
horror; strictly SFW presentation. Reference copy and motion
references live in the RE library on primo; the Owner's eye is
the gate.

## Guardrails

- Preconditions: the piece's family membership has been checked against the family's measured evidence of record, and every character in it is an established adult under the estate's character canon.
- Forbidden: reproducing source frames, designs, sets, or audio from any studied member (clean-room — measured grammar and method only); inventing a family law the measured evidence does not carry; authoring in an external engine.
- Stop conditions: a gate measurement falls outside the family's own numbers — the piece is re-authored against the grammar or recorded as not of this family; it is never passed on resemblance.
- Owner escalation: admitting a new family member, merging families, or changing a family's measured bands is the Owner's act at a walk pass.

## Outputs

- Artefacts and homes: the original pixel-staging piece with its stage-clock timings and idle-cycle measurements, in the commissioning production's record.
- Verification: the family's gates, measured against the family's own numbers in references/measured-evidence.md, with the measurements recorded beside the piece.
- Failure output: a gate miss is recorded with its measured numbers — the piece is not called done and does not ship as this family's work.
