---
name: game-nsfw-image-generate-nsfw-content
description: >-
  Generate NSFW visual content on estate-local routes only — no paid API:
  wai originates stills (txt2img), iris unifies face/eyes, the primo Qwen
  edit route changes an existing canvas, TRELLIS/Blender builds 3D,
  Inochi2D authors Live2D, pixel routes make sprites. Six style families —
  2D, Live2D, 2.5D, 3D, doujin, hentai — each bound to character canon
  (keeper portrait governs, identity locked at Step 0), the NSFW
  kink-system catalogue as content vocabulary, and boudoir templates.
  Output is candidate-stage, Owner eye-gated, never self-passed. Trigger
  when generating adult art, glamour, boudoir, pin-up, doujin or hentai
  imagery, building a consistent-character series, or when the request is
  vague — "generate her", "make NSFW art of this character", "keep her
  consistent across styles". Do not use for SFW content — this skill is NSFW-lane only; all-ages imagery routes to the SFW generation skills.
compatibility: Requires the estate-local routes of record (wai txt2img, iris, the primo-local Qwen edit route, TRELLIS/Blender and Inochi2D where the family calls for them) and the character's canon record; no paid or hosted generation API exists in this skill.
metadata:
  domain: art-and-media
  content_label: adult
  category: character-art
---

# NSFW Content Generation — estate routes, canon-bound, candidate-only

Clean-room estate skill. Its capability structure was studied from a
third-party skill that routed every request through one paid hosted API
(each::sense); **no part of that route survives here.** Every capability
is re-expressed on a free or estate-local route of record, and the
capabilities that have no honest local equivalent are named as gaps
(§7), never silently routed back to a paid service.

## 1. Plain-English version

Name the character, the style family, and the content first; only then
generate. The character's keeper portrait and canon spec govern who she
is — generation never invents identity. wai originates the still, iris
makes the face and eyes agree with canon, and any later change to an
existing canvas goes through the edit route, not a re-roll. What comes
out is a *candidate*: captioned by class, staged for the Owner's eye,
and promoted only by his verdict. A series stays consistent because each
frame derives from the same canon record and the same recorded
parameters — not because a hosted session remembered her.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| CHARACTER | canon identity: keeper portrait + canon spec of record | the character's locked spec |
| FAMILY | one of the six style families (§6) | `doujin`, `live2d`, `3d` |
| CONTENT | the scene's content, named in kink-catalogue terms | a `mech-<slug>` ID + stage |
| ROUTE | the route of record for the artefact class (§4) | wai txt2img / Qwen edit |
| OUTPUT | staging home + verdict-pack shape | per-title staging dir |

## 3. Hard rules

1. **§3 fails closed.** Every depicted participant is an established
   adult under the estate's determinations of record. Minor-coded
   presentation governs regardless of any stated age; a character whose
   adult status is not established is out of scope for this skill, and
   doubt means stop, not soften.
2. **Identity lock is Step 0.** No generation before the character's
   canon is named. The keeper portrait governs each trait; a candidate
   the Owner cannot recognise as the character is a failure, not a
   variant.
3. **Candidate-stage only.** Generated output is never finished work.
   It is staged, captioned (fixture / construction / finished), and
   waits for the Owner's eye. This skill never self-passes a frame.
4. **No paid generation API.** No Each Labs, no hosted per-call image
   service, no spend. If a route is down, the work waits or reroutes to
   another estate route — it does not buy its way out.
5. **Lane law.** Everything produced under this skill stays in the NSFW
   lane: staging, records, and any template enrolment (boudoir) carry
   NSFW labels and never cross to SFW surfaces.
6. **English production.** All shipped text, captions, and UI strings
   are English (D-472); studied foreign-language material is reference
   only.

## 4. Route substitution — every source capability, re-homed

The studied skill depended on a single hosted chat endpoint whose
server chose a model, optionally asked clarifying questions, streamed
progress events, and returned image URLs. The estate decomposition:

| Source capability | Estate route of record | Notes |
|---|---|---|
| txt2img generation (the endpoint's core) | **wai** — originates all image work, txt2img only | estate generator policy; finished candidates upload per the generator record, labelled candidate |
| Quality tiers (`max` / `eco` modes) | wai at full settings = final candidates; reduced-step / reduced-size wai passes = draft passes | the tier is a local parameter choice, not a price tier |
| Reference-guided generation (`image_urls` for style/pose) | the reference enters as a **canon or pose reference of record** in staging; wai generation is briefed against it; pose truth for animated work comes from the frozen spec, never from a reference image's pixels | references are studied, never shipped |
| Character consistency (`session_id`) | **canon machinery** (§5): keeper portrait + canon spec + recorded seed/parameters per frame + iris unification | consistency is a record, not a server session |
| Face/eye coherence across a series | **iris** — unifies face/eyes only | iris never originates a canvas |
| Edit an existing canvas (the hosted agent's implicit ability) | **primo-local Qwen edit route** | internal / non-commercial only (Qwen Research License); commercial output stays on Apache-2.0 routes |
| Streaming progress events (SSE) | lane records + staged candidate files with hashes | no estate consumer needs a hosted event stream; progress is read from the record |
| Clarifying-question round trip | the lane asks the Owner directly, one decision at a time, before generating | clarification is a conversation, not an API event |
| 3D content (absent from the source; required by the commission) | **TRELLIS generation + the Blender authoring loop**, VRM/rig routes per the character pipeline | GPU work follows the estate render-routing discipline (pinned device, named exception) |
| Live2D content (absent from the source) | **Inochi2D authoring** (`game-authoring-author-cubism-inochi2d`); Cubism studied read-only | parts drawn complete under overlaps, parameter extremes gated |
| Sprite / pixel content (absent from the source) | **pixel routes** (`game-2d-author-pixelcore`, `game-2d-author-pixelfx`) | frames composed from primitives, seeded determinism |

## 5. Consistency protocol (the `session_id` replacement)

A consistent-character series is produced by record, in this order:

1. **Canon first.** Keeper portrait + canon spec (proportions, palette,
   hair, signature features, signature kink per §6) are the identity of
   record. Exactly the estate's two canonical models per character
   (chibi + one mature) bound what "the same character" may mean.
2. **Derive, don't re-roll.** The first frame of a series is generated
   from canon; later frames brief against canon *and* the accepted
   earlier frames, with seed and parameters recorded per frame in the
   staging record.
3. **Unify.** iris passes face/eyes on every frame of the series;
   measurable defects are repaired deterministically (pixel math,
   targeted edit-route passes) in preference to regenerating.
4. **Drift is a defect.** A frame that drifts from canon is rejected in
   the record with its reason; the series' keeper chain (path + hash
   per accepted frame) is the consistency proof.

## 6. The six style families

One character, six renderings. Each family names its medium, its route,
and the anchors that keep it the *same* character and the *same* content
language as the other five. Content in every family is specified in the
kink catalogue's vocabulary (`game-mechanics-design-kink-systems`): a scene names
its mechanism IDs, its stage travel, and its consent-architecture
binding before any prompt is written — the prompt expresses the system,
it does not invent one. Scene composition for paired work defers to
`game-nsfw-scene-author-nsfw-intimate-scenes`; dialogue and captions to
`game-design-write-nsfw-dialogue`; reusable garments, sets, and scene structures
enrol into **boudoir** (`ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates`).

| Family | Medium | Route | Consistency anchors |
|---|---|---|---|
| **2D** | painted / illustrated stills: artistic nude, glamour, boudoir, pin-up, fantasy, cinematic, fine-art, editorial treatments | wai txt2img → iris | canon palette + line weight of record; lighting described as composition (source direction, hardness, colour temperature), not as borrowed photographer names |
| **Live2D** | layered 2D puppet (Inochi2D INP), parts rig | 2D family art cut for rigging → `game-authoring-author-cubism-inochi2d` | every part drawn complete under its overlaps; the puppet's rest face is the keeper face; parameter extremes swept before packaging |
| **2.5D** | 2D art with depth: depth-mapped layers, parallax, rendered-3D-to-2D emission | depth-mapped layer route (`media-scene-build-layers`) or 3D family render flattened to the 2D family's finish | depth derives from the registered still or the 3D scene — never invented per layer; 2D finish anchors apply to the flattened result |
| **3D** | modelled character, posed and rendered | TRELLIS + Blender authoring loop; canon proportions govern (heads-count and measurements of record) | the sculpt is re-proportioned to canon, never accepted at generator proportions; QA frames are construction-class until the Owner passes them |
| **doujin** | sequential manga pages: panel composition, screentone, speech balloons | 2D family art under doujin composition discipline; lettering English | panel rhythm and tone palette fixed per title in its staging record; character anchors identical to the 2D family — a page never re-designs her |
| **hentai** | explicit animated/still content in the games' own vocabulary | 2D/3D family art + the intimate-scenes pipeline for paired work; stage-locked face/body/voice per S0–S4 | content specified by kink-catalogue mechanism IDs; face states per `game-nsfw-face-specify-nsfw-face-states`; expression is whole-body and stage-coherent at every beat |

**Prompt assembly (all families).** A generation brief is assembled in
five named slots — subject (from canon, not re-invented), setting,
lighting, family treatment, finish — and the assembled brief is written
into the staging record beside the seed and parameters, so any frame
can be re-derived. Ad-hoc prompt text that exists only in a chat
message is a defect.

## 7. Named gaps — no honest local equivalent today

- **Hosted one-call video generation.** The source family of skills
  included video endpoints; this skill's source did not, and the estate
  has no local text-to-video route of record for NSFW content.
  Animation is authored (frozen spec → compiled curves, D-1397) or
  built in the 3D/Live2D families — never diffusion-generated. Named,
  not filled.
- **True inpainting as an addressable operation.** The Qwen edit route
  changes an existing canvas as a whole-canvas edit; a masked,
  region-exact inpaint of record does not exist in the estate yet.
  Region defects are handled by deterministic pixel repair or by
  regenerating the frame — and the gap is stated on any work that
  wanted the mask.
- **Opaque model shopping.** The hosted agent silently chose among
  proprietary models per prompt. The estate does not reproduce that:
  the route table (§4) *is* the model choice, made by name, in the
  open.

## 8. Workflow and gates

| Stage | Artefact | Gate |
|---|---|---|
| Canon check | CHARACTER + canon spec named | Step 0 identity lock — no canon, no generation |
| Content spec | mechanism IDs + stage + family | §3 fail-closed; kink-catalogue citation |
| Brief | five-slot brief + seed/parameters in the staging record | brief is written down before the route runs |
| Generate | candidate frames in staging | route of record only (§4) |
| Unify + repair | iris pass; deterministic repairs | face/eyes agree with keeper |
| Verdict pack | frames captioned by class, at judged size | Owner's eye — the only pass that counts |

## 9. Related skills

`game-mechanics-design-kink-systems` (content vocabulary) ·
`game-nsfw-scene-author-nsfw-intimate-scenes` (paired scenes) · `game-design-write-nsfw-dialogue`
(lines and captions) · `game-nsfw-face-specify-nsfw-face-states` (expression states) ·
`ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates` (template home) ·
`game-character-produce-character-art` (canon governance discipline) ·
`game-authoring-author-cubism-inochi2d` (Live2D family) ·
`game-3d-drive-blender-authoring-loop` (3D family) ·
`game-2d-author-pixelcore` (sprite family)

## Guardrails

- Preconditions: the character's canon is named and locked at Step 0 (keeper portrait + canon spec) and every depicted participant is an established adult under the determinations of record.
- Forbidden: any paid or hosted per-call generation service; generation before the identity lock; self-passing a candidate; minor-coded presentation regardless of stated age; shipping output to an SFW surface.
- Stop conditions: adult status unestablished, canon unnamed, or the route of record down with no estate reroute — the work waits or stops, it never buys its way out.
- Owner escalation: the candidate verdict is the Owner's eye only; canon or keeper changes are the Owner's acts.

## Outputs

- Artefacts and homes: candidate frames (captioned by class — fixture / construction / finished) in the per-title staging home, with the five-slot brief, seed, and parameters written in the staging record; a series carries its keeper chain (path + hash per accepted frame).
- Verification: iris face/eye unification against the keeper, drift rejected in the record with its reason, and the Owner's eye verdict on the verdict pack at judged size.
- Failure output: a rejected or drifted frame is recorded with its reason and never promoted; a named gap (§7) is stated on any work that wanted the missing capability.
