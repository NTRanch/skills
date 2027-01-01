---
name: game-nsfw-authoring-author-moondeep-animation
description: >-
  Author MoonDeep interaction and battle animation from the measured
  Kotama grammar: phase-chained battle timing and the pose+idle
  interaction grammar as build inputs, grammar-timed expression
  transitions (settle 32f / peak 16f / settle-after 24f), the emphasis
  pulse on register params, freeze-hash admission into the playback
  library (ADMITTED_CLIPS, CANON_PIN re-derived on admission,
  non-admitted refused by name), OE-1b gates, and the measured
  plate-route ceiling — plate rigs carry timing grammar and
  gesture-scale staging only; the 3D route is the fidelity path. Use
  when authoring MoonDeep clips, staging a contest turn, restaging an
  interaction scene, or admitting a clip to the library. Trigger
  keywords: MoonDeep animation, Kotama grammar, motion-clip freeze,
  ADMITTED_CLIPS, CANON_PIN, emphasis pulse, grammar-timed transition,
  plate ceiling, contest staging. Do not use for general NSFW scene production — that is game-nsfw-animation-produce-anime-scenes' surface.
compatibility: Requires the MoonDeep/Kotama records of record on hatch (kotama-re-20261201 grammar, moondeep-kotama-battle-20261201 build record) and the playback library of record (ADMITTED_CLIPS).
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  category: animation-motion
  domain: art-and-media
  content_label: adult
---

# MoonDeep Animation — Kotama grammar in, freeze-hash admission out

MoonDeep's animation is authored in `torogao-motion-clip/2` from a
**measured grammar of record** — the Kotama census — not from
generic cadence intuition. MoonDeep's battle is the Descent contest
(`contest.rs`: the decision layer is MoonDeep's own; presentation is
what this skill owns), and admitted clips play through the frozen
playback substrate (`playback.rs`, frozen clips at **24 fps**).

## 1. The grammar as build input

### Battle census (BATTLE-GRAMMAR.md — 1,669 unique body clips of
1,704; 4,215 instances; sample rate 30 fps in the source)

Phase-chained attacks: `Born → Idle/Move/Turn → AttackN_Start →
AttackN_Middle → AttackN_End`, plus Blocked and Hit chains.
Measured phase medians @30 fps:

| Phase | Median |
|---|---|
| Anticipation (Start) | **30f** (1.00 s) |
| Strike (Middle) | **18f** (0.60 s) |
| Recovery (End) | **38f** (1.27 s) — the longest phase |
| Enemy hit reaction | **54f**; boss split 40/40/23f |
| Turn | 13–24f — the cheapest action |
| Idle loop | 32–40f, true loops |

Weight comes from duration, not speed. **Contact timing is never
baked into clips** — zero AnimationEvents in all 4,215 source
clips; hit timing lives in the staging layer and hitbox events.
Spectacle split, as budget: ≈10 particle instances per clip
instance on the character side, but 1,669 body clips : 35 effect
clips by unique authored actions — copy the phase grammar *and*
budget the dressing; either alone diverges.

Context discipline: these are battle values. The compressed
card-game staging pass (battle T1) runs its own estate-derived
parameter table (P-ANT 6f, Travel 4f, P-CON 2f, hitstop 3f +2f per
chain tier, Reaction 6f / fixation 9f, P-REC 8f, P-SET 12f floor)
with the fold-in retune at 24 fps (anticipation 24f / recovery 30f /
reaction 43f as staged) — three context-distinct anticipation
numbers (30f census, retuned staging, 6f compressed pass) that are
never interchanged silently. Floors are law: SETTLE 12f,
ANTICIPATION 2f, RECOVERY 4f; hold cap 8f.

### Interaction grammar (INTERACTION-ANIMATION.md — 34 Spine
skeletons, 127 animations)

- **63 expression poses are 0.00 s** — held poses (attachment swaps
  + slot colour), not animations. **64 timed animations** 0.6–5.33 s.
- Idle loops **2.67–3.33 s**; admitted MoonDeep idle loops are
  **72f = 3.0 s at 24 fps**, inside the measured band, and are
  strict single cycles gated on exact closure.
- Nuance channels: slots (colour/blush/visibility — 112 animations)
  and attachments (59); **deform timelines: 0** — faces are swaps,
  not warps.
- Owner direction of record: Kotama quality **minus the flashy
  particle effects** — vivid, nuanced character animation instead.
  The interaction system segregates its spectacle (film + ambient
  particles are a separate layer), so dropping it costs the grammar
  almost nothing structurally. The headroom is timed transitions:
  the source itself mostly poses statically (only CLARE_101's set
  is fully acted).

## 2. Grammar-timed transitions

Instant/flat face swaps are the retired behaviour. Transitions are
timed from the measured grammar (CLARE_101, the source's most-acted
portrait: timed transitions 0.6–1.33 s), per beat at 24 fps:

- **Settle: 32f** (HAPPY-scale, 1.33 s)
- **Peak: 16f** (NERVOUS/SURPRISE-scale, 0.6–0.67 s)
- **Settle-after: 24f** (1.0 s)

Gate G-EMU-T measures performed spans last-exit→first-arrival per
face param — bands settle 28–36f, peak 13–19f, settle-after 20–28f.
The pre-grammar clips (11.8f spans) **fail all three bands**: the
gate separates the restage from its baseline, and that failing
control ships in the same run. (Instrument lesson, L-169: 10–90%
crossing widths mis-measure — plateau blinks and in-ramp overshoot
corrupt them; span measurement is the instrument of record.)

## 3. The emphasis pulse

The grammar's signature beat is a **pulse, not a plateau**: in
CLARE's HAPPY, the blush slot steps alpha 0 → 1 inside a 0.4–0.6 s
window within the transition and back to 0, with a matching sparkle
scale pulse (the animation's t=0 and t=end renders are identical —
the pulse *is* the event). MoonDeep clips carry it on the
register's slot-colour equivalent — `blush_intensity` /
`blush_spread` keys pulsing inside the settle transition and again
at peak arrival — plus eyelid/mouth overshoot on the same windows.
Gate G-EMU-P: performed blush peaks in both windows, quiet at
approach/settle-after/end, held flush bounded; flat-blush clips
(the pre-grammar baseline, 0 everywhere) fail.

## 4. Freeze-hash admission (the only way a clip ships)

- Author in `torogao-motion-clip/2`; freeze with
  `motion-clip-check --freeze <compiler> <band> <file>`
  (torogao-format bin, torogao repo — not a MoonDeep-tree verb;
  prints the frozen document to stdout); the per-clip freeze hash
  is the admission identity. The same bin's other modes are in
  practice too: `motion-clip-check <file>…` validates frozen
  documents, and `motion-clip-check --canonical <file>` prints a
  file's canonical form.
- Admission is an amendment to `playback.rs`: the clip joins
  `ADMITTED_CLIPS` + `CLIP_BYTES`, the admitted-count test is
  updated, and **CANON_PIN is re-derived over the admitted set on
  every admission** (confirmed by the in-tree
  `canon_pin_matches_the_admitted_set` test). Admitted set as of
  record: **12 admitted on MoonDeep main (CANON_PIN
  `1074e6db…`)**; the 12 → 14 emulation admission (pin
  `a0267874…`) exists on the interaction-T1 branch in the primo
  mirror, unmerged, pending the Owner's eye on the emu pack
  (G-I7).
- **Non-admitted clips are refused by name** — in the battle stage,
  only `ADMITTED_CLIPS` are ever referenced and a planted
  non-admitted clip refuses by name (G3/G8); in the interaction
  gates, one mutated byte in frozen clip bytes refuses admission
  (G-I1).
- A freeze can itself refuse: the 128-byte op_log limit refused a
  freeze in the Solenne follow-on lane — a refusal is a result to
  record, not to route around.
- The admitted library is the production set (per girl: idle_breath,
  blink_look, mouth_patterns + her technique clip; scene clips
  admitted per scene). Scene appearances and unadmitted code clips
  are PARTIAL, never a library.
- **Proof/evidence surfaces** (MoonDeep-tree bins; these are what
  the §7 verdict-pack workflow consumes): `dump_states <girl>
  <clip> <frame> [<frame>…]` prints one `FrameState` JSON per
  requested frame — the Descent playback proof surface;
  `stage_dump [--reduced]` prints JSON-lines script tables plus
  performed frames — the battle evidence feed (`--reduced` runs
  the reduced-motion path).

## 5. OE-1b gates

Every staged or performed sequence passes the OE-1b census before
any pack is cut: adjacent-frame full-frame mean-luminance step
≤ 0.08 of full scale (the operationalised estate threshold, stated
in the pack manifest for the Owner's overrule), polarity cycles
counted only on amplitude-gated reversals (≥ 0.04 excursion;
face-series instrument: amplitude floor 8/255, half-cycle ≤ 20f).
A planted strobe control must fail the census in the same run —
battle T1: max step 0.0238 over 193 frames, 0 cycles, strobe
control trips; emulation restage: max step 0.0722 over 288 frames,
0 counted cycles, planted 2-frame strobe trips. Reduced-motion
collapse is gated too: Travel/Recovery → 0f, Anticipation → 2f
floor, Contact/hitstop/Settle unchanged, scripts still validate.
Raw slow swings (blinks, blush, arc travel) are reported, not
counted — and an instrument that counts them is a defective
instrument (L-168), not a failing performance.

## 6. The plate-route ceiling (measured — state it, don't discover it)

Plate rigs (one body plate + articulated arm layers + head/hair,
moved by rotate-about-pivot + translate) demonstrably carry: the
**timing grammar** (battle T1's retimed staged turn was judged
KEEPER; G-EMU-T proves the same for interaction), held poses,
gesture-scale attacks at a fixed framing, expression and pacing.

They cannot carry battle animation at emulation fidelity:

1. **Pose vocabulary.** A strike's value is its silhouette (the
   Middle phase's extended pose); rotating a standing body plate
   cannot synthesize a strike silhouette — or locomotion, turn, or
   hit-reaction shapes. Even a two-figure embrace does not compose
   beyond standing proximity on standing plates.
2. **No Move/Turn/Hit plate material exists** — the body plate is
   a single fixed silhouette; root translation would glide it.
3. **Arm range:** the binder's arm-z curves wrap/discontinue
   beyond roughly ±90–125° — wide swings and overhead strikes sit
   outside the plates' honest range.

Closing the gap on plates would need per-phase pose-plate sets
(body-plate variants for Start/Middle/End/Hit per attack, rendered
from the 3D rigs) plus a body-swap channel in the Performer — a
design act, and even then the ceiling is posed-keyframe battle.
**The 3D route is the fidelity path at programme cost:** the girls'
rigs bind motion-clip/2 with 0.0° pose read-back error (Solenne ×
Sable precedent), so phase-chained battle clips are mechanically
authorable on the real skeletons with real contact geometry — at
the cost of texturing construction-class rigs, per-action clip
authoring at tranche scope, and a staging/hitbox layer the
Performer does not have. Name that cost; do not promise plate
fidelity the plates cannot carry.

## 7. Verdict-pack discipline

- Packs asking for the **Owner's eye show near-final form**
  (textured, lit, recognizable). MoonDeep plate packs are
  **construction-class proof composites** — mechanism evidence,
  captioned by class (rule 9), with no quality claim made for
  them; the battle T1 pack was judged on exactly that footing.
- Expected-vs-seen per beat, with the honest FAIL exemplar beside
  the item: the emulation pack's settle beat is its named partial
  (performed weights proven mechanically, plate glyph deltas too
  small to read at judged size — a plate-vocabulary limit, not a
  timing failure). Reference frames are reference-only,
  construction class; no reference pixel ships in the emulation.
- Clips for the Owner's viewing are phone-playable MP4 (H.264,
  yuv420p, silent AAC track, +faststart); links' expiry stated.
- The Owner's verdict is recorded verbatim with its caveats
  (battle T1: KEEPER — "the staging carries", 2026-12-01, on a
  pack predating the fold-in retune, with Umbra a static plate —
  both caveats in front of him when he ruled).

## Sources of record

`~/workspace/kotama-re-20261201/BATTLE-GRAMMAR.md` +
`INTERACTION-ANIMATION.md` (the grammar of record) ·
`~/workspace/moondeep-kotama-battle-20261201/BUILD-T1-RECORD.md`
(stage parameters, G1–G8 gates, Owner verdict) +
`EMULATION-RESTAGE-RECORD.md` (grammar-timed transitions, the
pulse, admission 12 → 14 + CANON_PIN, the §5 plate-ceiling
feasibility) · MoonDeep design facts: `contest.rs` (battle = the
Descent contest), `playback.rs` (frozen clips, 24 fps,
ADMITTED_CLIPS).

## Guardrails

- Preconditions: the clip's grammar inputs are the measured Kotama grammar of record, and the admission target library and CANON_PIN state are identified.
- Forbidden: promising plate-route fidelity past the measured ceiling; playing or shipping a non-admitted clip; hand-editing the admission library instead of the freeze-hash admission route.
- Stop conditions: the OE-1b gates fail or the freeze hash does not admit — the clip is refused by name and does not enter the library.
- Owner escalation: admitting a clip class that changes the canon pin, and any verdict-pack acceptance, are the Owner's / gate lane's acts.

## Outputs

- Artefacts and homes: the authored clip and its verdict pack in the MoonDeep workspace of record; admitted clips enter ADMITTED_CLIPS by the freeze-hash route only.
- Verification: freeze-hash admission with CANON_PIN re-derived on admission, and the OE-1b gate battery on the clip.
- Failure output: a refused clip is named with its failed gate — never admitted by hand or presented as shipped.
