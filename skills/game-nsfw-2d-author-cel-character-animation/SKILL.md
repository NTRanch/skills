---
name: game-nsfw-2d-author-cel-character-animation
description: >-
  NSFW sibling of game-2d-author-cel-character-animation: the drawn 2D cel
  character-rig discipline (design spec, cel rule, expression data, angle
  poses, on-twos snap-and-hold, staging) applied to the NSFW corpus
  programme — canon ADULT characters only, identity locked to keeper/intake
  anchors, rendered on torogao under the frozen-spec law. NTRanch tree and
  repos only. The source rig's own sample characters do not cross into
  this lane: they are school-coded originals with no established adult
  status. Use when building or animating a drawn cel character for a
  cleared corpus scene. Trigger keywords: nsfw cel rig, corpus character
  rig, drawn hentai character, canon cel character, torogao cel. Do not use for SFW cel rigs — that is the SFW sibling's lane.
compatibility: Requires the estate workspace (hatch records of record) and torogao rendering under the frozen-spec law; NTRanch tree only.
metadata:
  category: animation-2d
  content_label: nsfw
---

# Drawn cel characters, NSFW — the rig discipline under corpus law

The discipline — design spec, cel rule, expression data, pose algebra,
timing, staging, review loop — is the SFW sibling's
(`game-2d-author-cel-character-animation`, qompassai tree) and is not
restated here. This skill carries what changes when the rig serves the
NSFW corpus programme.

## 0. Lane and provenance

- `content_label = nsfw`. NTRanch tree and repos ONLY (Bloch lane law).
- Adapted alongside the SFW sibling from edenfunf/reelmimic
  `anime-cel` (MIT; intake 2026-12-23, hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 3). The
  source engine is not adopted (estate engines only), and the source's
  sample characters are not adopted either — see §1.

## 1. Who may be rigged (the §3 boundary)

- **Canon adult characters of cleared corpuses, and estate-original
  adult characters** — adult status established by the determination
  of record or an explicitly adult canon record. Unestablished fails
  closed.
- **The source rig's sample characters (Hina, Ren) do not cross.**
  They are school-romance originals with no established adult status;
  under the estate's fail-closed rule they are out of this lane
  entirely — as characters, as design specs, and as proportion
  references. The *discipline* crossed; the cast did not.
- **Excluded titles/characters stay excluded**, whatever the rig
  could draw.
- **Adult proportion registers only.** Rig specs for this lane use
  the adult registers (seinen/adult, ~6.5–7.5 heads, mature anatomy
  per the estate's mature-proportion references). Minor-coded
  registers (SD/chibi, moe-coded proportions) are refused for NSFW
  rigs regardless of established age.

## 2. Canon law for rigs

- **The keeper portrait governs.** A corpus character's rig spec is
  derived from their keeper/intake anchor: face construction, hair
  silhouette and colour, signature elements are read off the anchor
  and recorded in the spec's provenance line (anchor path + hash).
- **Identity locked at intake.** No rig work before the character's
  intake record exists; a rig built on an unlocked identity is
  rework.
- **Expression is whole-body.** The expression system (sibling §4)
  is used whole: every expression state names its body component —
  posture, hands, weight — per estate character canon. Face-only
  states are refused at review.
- **Two canonical models per character** where the canon calls for
  them; rig variants derive from the canon models, never from a
  third improvised design.

## 3. Scene binding

- Rigs built here serve scenes produced under
  `game-nsfw-animation-produce-anime-scenes`: the scene's gate block
  cites the rig spec (by hash) alongside the character sheet.
- A re-approved anchor (an Owner canon act) invalidates rigs derived
  from the old anchor until re-derived and re-gated — visibly, in the
  scene records that cite them.
- Determinism admission (sibling §1) applies per rig and per scene:
  same spec, byte-equal frames, or the change does not land.

## 4. Review additions (over the sibling's loop)

- **Determination check:** the character's §3 citation is in the rig
  record before the first render is judged.
- **Register check:** proportions census against the adult registers;
  a spec drifting minor-coded fails before any scene sees it.
- **Anchor check:** face/hair/signature spot-compared against the
  keeper anchor at full-res stills — the sibling's face checks, run
  against canon, not taste.

## 5. Refusals — named failure modes

- **Source-cast import** — rigging the source's sample characters or
  their specs in this lane (§1).
- **Unestablished or excluded characters** — fails closed.
- **Minor-coded register on an NSFW rig** — refused at spec time.
- **Rig before intake** — no anchor, no rig.
- **External engine** — the sibling's refusal stands: estate
  renderers only.

## Intake addendum 2026-12-24 — Reference-locked colour across poses (for §3, Scene binding)

Technique adapted clean-room from AniDoc (Apache-2.0), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Reference-locked colour across poses.** When a sequence is drawn as sketches first and coloured second, colour is a correspondence problem, not a painting problem. (1) Name, per sketch, which reference region each closed sketch region corresponds to; a region with no named correspondence stays uncoloured and is reported, never guessed. (2) Assign colour only from the character's measured signature palette, keyed by the correspondence, so the same garment carries the same ramp at every pose and scale. (3) Gate the coloured sequence on drift: re-measure signature distance per region per frame; any frame whose distance exceeds the still-frame tolerance fails the sequence, not just that frame. (4) Pose change is never an excuse for palette change — if the drawing cannot hold the correspondence, redraw the sketch; do not re-derive the colours.

## Intake addendum 2026-12-24 — Learned in-betweens, Route C component (for §3, Scene binding)

Technique adapted clean-room from ToonCrafter (Apache-2.0), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Learned in-betweens (Route C component).** A learned interpolator may generate frames between two authored keyframes only under these rules. (1) Both endpoint keyframes are authored and frozen first; the interpolator never authors an endpoint. (2) Where the move matters, supply a sparse authored guide sketch for the middle of the move; an unguided interpolation of a story beat is not admissible. (3) Grade every generated span with the motion legs: mean luminance jump of changed pixels ≤0.20, coherent-motion fraction ≥0.20 on every frame pair, transition purity ≤0.98. A span failing any leg is rejected whole — never pick the good frames out of a failed span. (4) Identity is re-measured on generated frames (signature distance, face-region edge density); drift past the still tolerance rejects the span. (5) Record model, checkpoint hash, seed, and guide sketches in the clip's provenance; an unrecorded span is not performable. Determinism here means the recorded artefact is the artefact — regeneration is a new take, not a re-render.

## Guardrails

- Preconditions: the character's intake record and keeper anchor exist, and the §3 determination citation is in the rig record.
- Forbidden: rigging the source rig's sample characters (Hina, Ren) or any unestablished/excluded character; minor-coded proportion registers on an NSFW rig; face-only expression states; rendering in an external engine.
- Stop conditions: the determination check or register check fails — the spec does not proceed to any scene; a re-approved anchor invalidates derived rigs until re-derived and re-gated.
- Owner escalation: keeper-anchor approval and re-approval, and any canon change, are the Owner's eye acts.

## Outputs

- Artefacts and homes: the rig design spec (with anchor path + hash provenance) and its expression/pose data in the commissioning scene's record, NTRanch homes only.
- Verification: determination check, register census against the adult registers, and the anchor spot-check at full-res stills, per §4.
- Failure output: a failed check is recorded as the named refusal (§5) with the reason — no rig ships on a failed gate.
