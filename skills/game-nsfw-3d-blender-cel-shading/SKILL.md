---
name: game-nsfw-3d-blender-cel-shading
description: >-
  Cel / anime art direction for adult characters in Blender, NTRanch side:
  the estate toon stack (Eevee Shader-to-RGB + constant-ColorRamp, banded
  specular and rim, inverted-hull outlines, single-key rig) applied under
  the estate character canon — mature proportion language for established
  adult characters, identity lock at intake, the keeper portrait governs
  canon — with the value-census gate that proves hard tonal breaks. Use
  when lookdev-ing an adult anime-style character for torogao-facing work,
  when an adult character's cel render melts into gradients or drifts off
  canon proportions, or when porting a character from the SFW cel pipeline
  into an adult production. Trigger keywords: NSFW cel shading, adult
  anime character blender, mature proportions, toon shader torogao,
  character canon cel, Shader to RGB adult character. Do not use for SFW characters — that is the SFW sibling's lane.
compatibility: Requires primo /opt/Blender/bin/blender 5.3.0 (Eevee) for the oracle route and the torogao cel route of record (torogao-render3d cel mode via ardor's cel stack).
metadata:
  category: scene-3d
  content_label: nsfw
---

# Blender Cel Shading — Adult Characters (NSFW sibling)

The same quantisation discipline as the SFW cel skill — flat value
bands, hard terminators, graphic outlines, one key light — applied to
adult characters under the estate's character canon. Adult characters
put more skin and more body proportion on screen than any other cel
subject, which makes the band discipline *more* load-bearing, not less:
a gradient melt that a costume would hide reads immediately on skin,
and a proportion drift that a chibi register would forgive reads as a
different person. This skill is the mechanism plus the canon rules that
keep an adult character herself across every render.

## 0. Lane, boundary, and provenance

- `content_label = nsfw`. **NTRanch tree and repos only** (Bloch lane
  law) — never the qompassai tree, never an SFW caller. The SFW sibling
  `game-3d-blender-cel-shading` carries the general-audience framing;
  the shading mechanism is shared, content never crosses between the
  siblings.
- **§3 boundary (fail closed):** this skill applies only to characters
  who are unambiguously established adults. "Mature" in the estate
  canon means an early-20s adult. A character whose adult status is
  unestablished, ambiguous by design, or minor-coded in the source
  material is out of scope for this skill entirely — no proportion
  adjustment argued at the margin re-opens that. Determinations live
  in the corpus records, not in this skill; when in doubt, the
  character does not enter this pipeline.
- Derived from the tenet skeleton of arjun988/blender-skills
  `anime-style` v1.0.0 (MIT, © blender-skills contributors) — intake
  2026-12-23, hatch `~/workspace/anime-style-intake-20261223/RECORD.md`.
  Every procedure, parameter, gate, and eval here is estate-authored;
  no source text is reproduced. The adult application, the canon
  rules, and the mature proportion language are estate work with no
  counterpart in the source.

## 0.1 Route of record (fold-in, 2026-12-24)

- **Native route of record: torogao's cel mode** (torogao-render3d
  0.7.0 — `cel.glsl` + `CelSpec` + `render3d-cel-still`), authored
  through **ardor's scene-building cel stack** (ardor 0.5.0 —
  `cel-stage` scaffold, `validate()` cel findings,
  `runtime_export()`, the `scene_cel_census` tool). The cel law in
  this skill (thresholds, ratios, gain discipline, hard
  terminators, §9 gate) is implemented there as frozen spec data.
  The end-to-end loop — ardor-authored scene → torogao cel render
  → census — is proven in hatch
  `~/workspace/cel-capability-torogao-ardor-20261223/RECORD.md`
  (fold-in chapter).
- The Blender procedure in this skill is retained as the
  **oracle/reference route**: study, comparison, and the fallback
  where the native route cannot yet express a scene. Blender is
  never the production home (native-tooling doctrine).
- **Gate note (open, named):** ardor's `scene_cel_census`
  predicts band colours as linear base×ratio bytes. Torogao's
  renderer delivers frames through its filmic display transform,
  so against torogao frames the ardor census reports
  `cel_census_band_missing` while its distinct-value and top-8
  legs pass. Until the ardor expectation-space cure lands
  (recorded in the fold-in record), the §9 verdict of record for
  a torogao cel frame is torogao's own census — expectations
  through the renderer's display mirror. Do not read the ardor
  band-missing finding on a torogao frame as a render defect.

## 1. Character canon (binds before any shading)

1. **Identity lock at intake.** A character enters the pipeline with a
   keeper portrait of record. That portrait governs canon: face
   proportions, eye construction, hair masses, and body register are
   read from it, and any render that drifts from it is a defect in the
   render, not a reinterpretation of the character.
2. **The keeper is gated by the Owner's eye.** No agent verdict —
   numeric or otherwise — substitutes. Cel work makes this sharper:
   the §8 census proves the *shading* is cel; it says nothing about
   whether the character is *her*. Both gates exist; neither covers
   the other.
3. **Two canonical models per character** (estate canon): the
   proportions in §5 are the register both models are built to, so a
   character stays herself across outfits, scenes, and productions.
4. **Proportion changes are canon changes.** Moving a character
   between registers (e.g. seinen 6.5 → a softer 6.0) is a canon
   decision recorded against the character, never a per-render taste
   call.

## 2. The five tenets (same law as the SFW sibling)

1. **Flat tonal regions** — 2–4 value steps per material.
2. **Hard shadow terminators** — specular is a drawn shape or absent.
3. **Line / silhouette clarity** — inverted hull by default (§4).
4. **Proportion language** — the mature register of §5, locked by §1.
5. **Palette discipline** — derived shadow colours, one accent (§6).

## 3. The cel material (Eevee, primary route)

Engine: **Eevee** (API enum `BLENDER_EEVEE` in 5.3) — Shader to RGB is Eevee-only
(the Cycles route is Toon BSDF, Smooth 0.0, re-proven per material;
see the SFW sibling's setup reference for the full node-by-node build,
which this skill adopts unchanged).

Chain per material:

```
Principled BSDF (flat base, Roughness 1.0, Specular IOR Level 0, SSS 0)
  → Shader to RGB → Math (MULTIPLY by rig gain G) → ColorRamp (CONSTANT)
  → Emission (1.0) → Output
```

The gain is not optional garnish: Shader to RGB returns a compressed
range (measured maximum 0.231 under the reference rig), so the ramp
input is normalised by **G = 0.85 / measured sub-light maximum**
(**G = 3.7** on the reference rig — Sun 2.5, world 0.1; calibration
procedure in the SFW sibling's setup reference). Ramp stops below are
in that normalised space (positions are terminator thresholds):

| Steps | Stops | Use |
|-------|-------|-----|
| 2 | 0.00 shadow · 0.18 lit | Graphic registers, distance |
| 3 | 0.00 deep (×0.36) · 0.12 shadow (×0.58) · 0.30 lit | **Default, skin included** |
| 4 | 0.00 deep · 0.12 shadow · 0.22 mid (×0.78) · 0.38 lit | Face close-ups |

Band colours derive from base by value ratio, hue held or rotated
≤ 10° toward blue/violet in the shadow bands only.

**Skin is the discipline's hardest material, and the rules tighten:**

- Skin takes the 3-step ramp by default, 4-step on the face. Skin is
  the largest continuous surface on an adult character; a 2-step skin
  ramp reads as a poster, not a person, at production framing.
- **Subsurface Weight = 0, always.** SSS is the single most common
  melt on adult characters — it bleeds the key across the terminator
  exactly where the eye checks first. Warmth in the shadow side comes
  from the derived shadow colour (a 5–10° rotation may go toward
  violet, never toward a warm SSS tint), not from scattering.
- Blush, tan lines, and similar drawn skin graphics are **separate
  flat materials or decal shapes with their own hard edges**, never a
  gradient texture blended into the skin ramp.
- Specular on skin: none, or one banded shape (second Principled,
  Roughness 0.35 → Shader to RGB → rig gain → CONSTANT ramp,
  threshold starting at 0.50 normalised) on the nose/cheek plane
  only, per the SFW setup reference §2.

## 4. Outlines

Inverted hull, as the SFW sibling: outline material slot with
Backface Culling ON **and Backface Culling for shadows ON** (without
the shadow flag the flipped shell shadows the whole body into its
deepest band — the setup reference §4 carries the proof); Solidify —
Thickness 0.4–1.0 % of character height (start 0.006 × height),
Offset −1.0, Flip Normals ON, Material Offset to the outline slot. On adult characters the hull does double
duty: it is also the separation mechanism where skin meets skin or
skin meets a same-value costume — check contact regions (arms against
torso, crossed legs) in the proof render and let crease-supported
colour breaks (§7) carry what the hull cannot outline from the camera
side. Freestyle remains the stills alternative; Line Art the
interior-line route, per production decision.

## 5. Mature proportion language

Adult registers only. Total height in head units (chin-to-crown = 1);
segment marks cumulative from the crown. Full facial table in
`references/mature-proportions.md`.

| Register | Heads | Character |
|----------|-------|-----------|
| Mature adult (estate default) | 6.5–7.5 | Early-20s adult canon; anatomy near-real, stylisation in face and hair |
| Adult seinen | 6.5–7.0 | Restrained eye push; the register for dramatic productions |
| Adult stylised | 6.0–6.5 | Softer; still unambiguously adult in every proportion cue |

Rules:

- **Every proportion cue must agree on adult.** Head-to-body ratio,
  shoulder/hip development, leg length, and facial maturity are read
  together by a viewer; one juvenile cue (oversized head, shortened
  limbs, childlike face geometry) contradicts the register and fails
  the character at the canon gate regardless of the stated age.
- Eye push is the *smallest* of any register in the estate: eye height
  1/6–1/7 of face height at mature default, 1/5–1/6 at adult stylised.
  The moe eye grammar does not exist in this skill.
- Hair as masses (3–6 volumes), per the shared modelling notes;
  adult hairstyles read by silhouette first.
- The pubic bone sits at the height midpoint, as in every register —
  the fastest single check that legs and torso are in proportion.

## 6. Palette discipline

- ≤ 5 hues per character; skin, hair, main costume, secondary, accent.
- Shadow colours derived by the §3 ratios — on skin this is what
  keeps a character's skin *the same colour* in shadow instead of a
  different person's.
- Accent hue ≤ 10 % of visible surface. On adult characters the accent
  is usually a costume or accessory colour; skin is never the accent.
- Backgrounds sit one value step from the nearest skin band, or the
  hull separates — skin against a same-value background is the
  classic adult-cel framing failure.

## 7. Modelling notes the shading depends on

- Creases where colour breaks must hold: on adult characters the
  form breaks (shoulder, elbow, waist, knee, bust line) are carried
  by geometry creases and drawn shadow shapes designed with the
  keeper portrait open — the ramp follows the light; the *designed*
  shadow shapes follow the form, and both must agree.
- Simplify secondary forms; remove micro-detail that aliases inside
  flat bands. Skin detail is drawn graphics (§3), not geometry noise.
- Hair masses before hair detail; a hairstyle that does not read as
  one silhouette from the front is not finished.

## 8. Verification — two gates, neither substitutes

1. **Value-census gate (shading).** Render under the single-key rig;
   census distinct RGB values over the subject: PASS = ≤ 40 distinct
   values, top 8 covering ≥ 95 % of subject pixels, ≥ 2 band colours
   per material present. Hundreds of low-share values = a gradient
   source is live (non-CONSTANT ramp, SSS, GI wash, AgX shoulder) —
   kill the source, re-census. Instrument: the intake proof driver
   (see `references/touch-map.md`).
2. **Canon gate (identity).** The render is compared against the
   keeper portrait — proportions, face construction, hair masses,
   register. The Owner's eye is the verdict of record. A render can
   pass the census and fail canon; it then does not ship, and the
   failure is recorded as a canon defect, not a shading defect.

## 9. Dual usability

- **By hand:** every parameter is a named Blender UI field; §3–§5 are
  the hand contract (the SFW sibling's setup reference carries the
  node-by-node build both siblings share).
- **Through code:** `bpy` headless on primo `/opt/Blender/bin/blender`
  (5.3.0); driver discipline per `dev-python-blender-apply-tiger-style`;
  character pipeline context per `game-nsfw-3d-author-scenes` and the
  torogao-facing authoring routes in `references/touch-map.md`.

## 10. Refusals — named failure modes

- **Any minor-coded or age-ambiguous character** — §0; fail closed,
  no exceptions argued at the margin.
- **Over-subsurface on skin** — §3; the terminator melt. SSS = 0.
- **PBR noise as the primary look** — texture detail under a ramp
  reads as dirt inside flat bands.
- **Gradient ramps** — interpolation is CONSTANT or it is not cel.
- **Proportion drift from the keeper** — a render that changes the
  character's register or face construction is a canon defect (§1),
  however clean its bands are.
- **Moe grammar on an adult character** — eye size, head ratio, and
  limb shortening from the moe register contradict the adult register
  on sight (§5).
- **Shader-to-RGB in Cycles** — Eevee-only node; Cycles takes Toon
  BSDF and a fresh census.

## Guardrails

- Preconditions: the character is an unambiguously established adult (§0) and her keeper portrait of record is open before any shading.
- Forbidden: any minor-coded or age-ambiguous character; Subsurface Weight above 0 on skin; non-CONSTANT ramp interpolation; proportion drift from the keeper; the moe eye/proportion grammar on an adult character.
- Stop conditions: the value census finds a live gradient source (hundreds of low-share values) — kill the source and re-census; a canon-gate failure stops the render from shipping regardless of the census.
- Owner escalation: the canon gate is the Owner's eye verdict; proportion-register changes are canon decisions recorded against the character, never per-render taste calls.

## Outputs

- Artefacts and homes: the cel lookdev renders in the production workspace of record, with the value-census result and the canon-gate outcome recorded beside them.
- Verification: the §8 two gates: value census (≤40 distinct values, top 8 ≥95% of subject pixels, ≥2 band colours per material) and the canon comparison against the keeper portrait.
- Failure output: a census failure names the gradient source; a canon failure is recorded as a canon defect, not a shading defect — neither ships.
