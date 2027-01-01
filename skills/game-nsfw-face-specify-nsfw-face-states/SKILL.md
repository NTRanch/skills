---
name: game-nsfw-face-specify-nsfw-face-states
description: >-
  Specify NSFW faces deterministically: the NTRanch adult-lane
  taxonomy (iki-gao, iki-kake, ahegao, torogao, ahetoro, mesugao,
  hanme, pleading, fucked silly; corpus extensions: trance
  spiral/vacant, corpus peak, defiance, compelled shock, gagging)
  in eight channels (lids, iris, pupils, brows, mouth, surface,
  fluid, gaze) with numeric bands, the Owner's face laws (pupils
  stay visible when rolled, tears mean crying, wink trap, fear
  trap, set differentiation), and proven Illustrious/WAI state
  recipes. Use when generating, re-rolling or reviewing faces for
  Strobe, Torogao, Hands-On or MoonDeep, when a face reads wrong
  (winking, crying, scared, samey), or codifying expression.
  Verification/candidate selection: game-face-measure-face-state.
  Trigger keywords: ahegao, torogao, iki-kake, iki-gao, mesugao,
  face state, expression spec, heart pupils, rolled eyes, crossed
  eyes, NSFW face, expression recipe, trance face, spiral eyes,
  vacant eyes, hypnosis face, gagging face, defiant face, corpus
  expressions. Not for SFW.
compatibility: Requires the NTRanch adult lane (Strobe, Torogao, Hands-On, MoonDeep cast work) and the estate's proven Illustrious/WAI state recipes of record; verification rides the companion game-face-measure-face-state skill.
metadata:
  domain: art-and-media
  content_label: adult
  category: character-art
---

# NSFW Face States — deterministic facial-feature specification

Terminology: platform terms (shape keys in Blender, blend shapes in
Unity, morph targets in glTF) follow the estate register at
`~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655).

Built 2026-10-26 from the Torogao header rounds v5–v10 (the case
law: `~/workspace/logo-explorations-20261026/TOROGAO-V*-REPORT.md`)
and the Owner's eye verdicts on them. The premise: a face state is
not a vibe, it is a point in an eight-channel space. Generate to
the spec, measure against the spec (companion skill
`game-face-measure-face-state`), and a re-roll changes exactly one
channel at a time.

**Scope wall: NTRanch / adult lane only** — Strobe, Torogao,
Hands-On, MoonDeep cast work. Never all-ages or Qompass-side work.

## 1. The eight channels

Every face state is specified on all eight. A state description
that leaves a channel unstated is how accidents happen (the
unstated channel defaults to whatever the model feels like).

1. **Lids** — aperture per eye: visible eye-opening height ÷ eye
   width, per eye (L/R separately, always).
2. **Iris** — position per eye: centroid as fractions of the
   eye box (fx horizontal, fy vertical; **fy low = iris rides
   high**), plus visible iris height.
3. **Pupils** — form (heart / round / diffuse), solidity (solid /
   outline / ghost), size, findability at display size.
4. **Brows** — lowered-knit / raised-centre / raised-inner /
   relaxed / one-raised; brows carry the emotion's *valence*.
5. **Mouth** — closed / parted gasp / wide open / slack hanging /
   tongue-out / smirk, with openness graded.
6. **Surface** — blush/flush intensity and spread, sweat.
7. **Fluid** — tears, drool, saliva. Each fluid is OWNED by
   specific states (§3.3). An unowned fluid is a defect.
8. **Gaze/focus** — focused / losing focus / unfocused; crossing
   (convergence toward the nose) measured as pupil displacement.

## 2. The standing laws (Owner rulings, binding)

1. **The peak roll: higher than half, sliver-visible, pressed
   together.** The intense orgasm face is pupils rolled ALL
   the way up until only the BOTTOM SLIVER of the iris shows —
   a solid crescent riding at the very top of the eye — with
   the two irises converged hard toward the nose, nearly
   meeting at the inner corners (Owner ruling 2026-10-26
   20:18, on the Serval peak frames). In numbers (F-05 band,
   FACE-STATES.md): visible-iris fraction 0.15–0.40 (target
   0.25–0.35), crossing displacement ≥ 80 px per eye. Two
   failure endpoints flank the target: UNDER-rolled (half or
   more of the iris visible at the peak = weak, reads samey)
   and GHOSTED (pupils dissolved to thin outlines floating in
   white — the v6/v7 rejects). Sliver-visible and SOLID is
   the point; the visible crescent must be formed heart mass,
   findable at display size (Law 5). HISTORY: this law
   previously ended the roll at HALF-VISIBLE pupils
   (fy ≈ 0.13–0.30; Owner clarification 2026-10-26 19:32);
   the 20:18 ruling supersedes that calibration for the peak
   state. TIGHTENED AGAIN 2026-10-26 20:50 (Owner, on the
   revised sheet): the peak aim is now visible fraction
   ≈ 0.08–0.18 with COMPLETE SYMMETRIC crossing — both
   pupils at full nasal convergence, not lead-eye-only
   (FACE-STATES.md F-05 carries the dated band). Round 2
   (12 candidates, img2img + lever splits + extremes) met
   neither axis; the law stands as the target, unmet.
   Note: this law governs the PEAK state. The torogao
   end state is the opposite pole — pupils low and fully
   visible (§3).
2. **Tears mean crying — with two owned exceptions.** Streaming
   tears on an edge or peak face read as crying, full stop
   (v8 O1 carried tears and the Owner's verdict was "crying";
   v9 removed them at the recipe and the read cleared).
   Exceptions (Owner ruling 2026-10-26 20:18): **F-10 fucked
   silly**, where streams are pleasure-overflow, and the
   **torogao overflow** case. The exceptions hold only while
   their distinguishing anchors hold: F-10 keeps solid formed
   hearts visible at mid gaze + mouth wide open + heavy blush
   (F-11 crying: light blush, wobbling/pressed mouth, watery
   hearts; F-12 scared: hearts absent, mouth sealed, blush
   absent). Drop the anchors and the face is crying or scared
   again, whatever the target state was. Tears anywhere else
   remain permitted only where crying itself is the intended
   state (§3.3).
3. **The wink trap.** One eye fully closed in a smooth arc + the
   other open + a relaxed brow = a wink, whatever the numbers
   say (v9 O1: measured aperture Δ 0.25, Owner's read: "just
   basically winking"). Unevenness must live in iris height and
   lid *tension* with BOTH eyes visibly open (§4, iki-kake
   uneven).
4. **The fear trap.** Wide watering eyes + inner brows raised +
   small trembling closed mouth reads pleading-scared, not
   aroused (v8 O2, Owner: "reads scared"). Pleasure anchors —
   solid hearts, heavy blush, knit-or-open mouth — are what keep
   a wide-eyed face on the arousal side of the line.
5. **Heart solidity beats roll height.** A higher roll bought
   with thin outline or ghost hearts is a bad trade, every time
   (v7/v8 rounds rejected it repeatedly: 11301, 12302, 12306).
   Select for the largest SOLID heart mass; take the roll the
   solid hearts allow.
6. **Sets must differentiate.** Faces presented as a set or
   progression must differ on at least THREE channels (tension,
   pupil height, fluid, aperture, mouth, brow) and must still
   differ at display size (the 480 px read). Two faces differing
   only in hair colour have failed (v9 O2/O3, Owner: "basically
   the same").
7. **Identity is not a channel.** Hair, iris colour, and face
   identity are the character's, fixed before state work starts.
   For the Hands-On cast: heart-shaped pupils for every girl,
   iris keeps its canonical colour, at every state.

## 3. The states — summary

Full numeric bands per channel: `references/FACE-STATES.md`.
Vocabulary is the canonical one (Danbooru tags verified live
2026-10-26): アヘ顔 ahegao (family), イキ顔 iki-gao, イキかけ
iki-kake (about to go), 寸止め sundome (edging), 半目 hanme,
白目 shirome (bounded by Law 1), 寄り目 yorime (crossing),
とろ顔 torogao, アヘトロ ahetoro, メス顔 mesugao, ハート目
heart pupils. Corpus extensions (2026-11-29, from the
EXPRESSIONS census — `references/EXPRESSIONS-CENSUS.md`):
the trance family (spiral-pupil, vacant), the corpus peak as
actually drawn, defiance, compelled-compliance shock, and
gagging, plus named variants (F-02 laughing, F-04 gritted
defiance, F-08 scheming). The census also records where the
corpus contradicts or cannot test the laws above — read its
law-by-law verdicts before citing corpus practice for any
state.

| State | One-line signature |
|---|---|
| Neutral | baseline identity anchor; all channels mid, gaze focused |
| Hanme | relaxed half-lids, no roll — calm pleasure |
| Iki-kake (even) | strained edge, both eyes even, brows knit, small gasp |
| Iki-kake (uneven) | edge losing symmetry: iris height + lid tension differ, both eyes open |
| Ahegao peak | rolled to a solid sliver + hard crossing, mouth wide, high tension |
| Torogao | melted: pupils low, lids slack, drool owned, tension gone |
| Ahetoro | peak-to-torogao blend: partial roll, partial melt, drool trace |
| Mesugao | smug afterglow: half-lids, smirk, no roll, brows smug |
| Pleading | wide eyes, inner brows up — held arousal-side by Law 4 anchors |
| Fucked silly | crying-bliss: tear streams + hearts present at mid gaze, mouth wide, tongue-out lives here |
| Crying (deliberate) | tear streams OWNED here; never an accident elsewhere |
| Scared (anti-target) | the fear-trap marker set; a defect at arousal states |
| Trance, spiral (F-13) | corpus ext. 2026-11-29: spiral pupils, unfocused, slack small mouth |
| Trance, vacant (F-14) | corpus ext.: blank/glazed compliance; frozen, downcast-blank, waking variants |
| Corpus peak (F-15) | corpus ext.: the squeezed/rolled-unspecified peak as actually drawn; NOT the F-05 target |
| Defiance (F-16) | corpus ext.: wide lids, hostile lowered brows, shout — resistance, not fear |
| Compelled shock (F-17) | corpus ext.: wide + raised-centre brows + small clenched mouth = humiliation-shock |
| Gagging (F-18) | corpus ext.: watering/squeezed eyes, mouth occupied, tongue forced out |

## 4. Generation workflow

1. **Write the state spec first** — target bands on all eight
   channels, from `references/FACE-STATES.md`, adjusted per
   character only where identity demands it.
2. **Pick the recipe** — `references/RECIPES.md` (base stack,
   edge recipe, gone stack, per-state deltas and negatives).
   The edge states and the peak states use *opposite* recipes;
   the house base prompt pushes toward "gone", so edge faces
   run LoRA-free with an anti-gone negative.
3. **Roll a seed series** (6–12 candidates per face), one recipe
   variable changed per round, never two.
4. **Measure every candidate** and select by spec, not by vibe —
   companion skill `game-face-measure-face-state`. Name the
   runner-up and the condition under which it becomes the swap.
5. **Log the keeper** — seed, recipe id, LoRA stack + weights,
   measured channel values, file hash. A face without a log
   entry cannot be reproduced and is not a keeper yet.
6. **Set check** — if the face joins a set, run Law 6
   differentiation + the display-size read before presenting.

## 5. Case law

The Torogao rounds are the worked examples; cite them when a
verdict needs precedent: v5 (uneven orgasm eyes keeper; O2 hearts
as glints at size), v6 (whitewash ghosting irises into outline
hearts), v7 (roll height vs heart solidity trade named), v8
(edge recipe invented; tears-on-edge and pleading-scared reads),
v9 (wink trap; O2/O3 sameness), v10 (the corrected three-axis
differentiation). Reports:
`~/workspace/logo-explorations-20261026/TOROGAO-V*-REPORT.md`.

## 6. Vocalization staging — moved to its own skill

The faces in §§1–3 are staged on PROFILES.md's shared scale —
**S0** composed · **S1** warming · **S2** aroused · **S3** peak ·
**S4** afterglow — and the same stage parameter drives the
scene's voice and SFX. That sound half of the stage scale —
the `vox.*` / `sfx.*` catalogues, the vocal-profile tuning
curves, the render protocol, the SFX stage curves, and the
vox × sfx layering law — is its own skill now:
**`game-nsfw-voice-stage-nsfw-vocalization`** (split by Owner ruling,
2026-12-16; its operational surface is that skill's
`references/VOCALIZATION-STAGING.md`). Stage a scene's face
here and its voice there, on the one shared stage parameter —
a face and a voice at different stages is a defect in either
skill's terms.

## Guardrails

- Preconditions: the character is an established adult in one of the named NTRanch productions, and the request is to generate, re-roll, or review an NSFW face state.
- Forbidden: applying this taxonomy to any SFW or Qompass-side surface; breaking the Owner's face laws (pupils stay visible when rolled, tears mean crying, the wink and fear traps, set differentiation); changing more than one channel per re-roll.
- Stop conditions: the companion measurement disagrees with the specified bands beyond tolerance, or the state cannot be told apart from its neighbours in the set — the spec is re-derived, not shipped on a vibe.
- Owner escalation: new states entering the taxonomy and any canon question are the Owner's acts; this skill specifies within the taxonomy of record.

## Outputs

- Artefacts and homes: the eight-channel face-state specification (lids, iris, pupils, brows, mouth, surface, fluid, gaze) with numeric bands, recorded with the generation or review it governs.
- Verification: measurement against the spec by game-face-measure-face-state, one channel changed per re-roll, per §§3–4.
- Failure output: a state that measures outside its bands is recorded with the offending channel named — it is not passed as the named state.
