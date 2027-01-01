---
name: game-nsfw-character-produce-kotama-style
description: >-
  Produce artwork of the estate's own cast in the Kotama-style register —
  a codified stage of the character-art pipeline that re-renders an
  identity-locked character in a measured style grammar (palette, line,
  cel/shading structure, lighting, composition, proportions) without ever
  touching identity. Clean-room: style grammar only, never the source
  artist's characters, assets, or compositions. Driven by a per-character
  job file (prompts-as-data) that a driver executes mechanically or a
  human runs by hand. Trigger when the Owner asks for cast artwork "in the
  Kotama style", a Kotama-register portrait / full-body / expression
  piece, or to enrol / extend the Kotama-style pipeline. Do not use for any other style register, or to copy a source artist's characters.
compatibility: Requires the kotama-style-pipeline records of record on hatch (STYLE-SPEC, cast reference index, pipeline build record) and the estate generation route of record; a per-piece job file is required.
metadata:
  origin_lane: kotama-style-pipeline-20261201
  domain: art-and-media
  content_label: adult
---

# Kotama-Style Register — style grammar over identity lock

NTRanch lane (origin_lane: kotama-style-pipeline-20261201,
content_label: nsfw). Commissioned by the Owner 2026-12-01 20:55 PT:
the Kotama art style becomes a first-class, repeatable stage of the
torogao character pipeline.

Plain-English version: pick one of OUR characters — her approved
keeper portrait decides who she is, and that never changes — then
render her in a different drawing register: the palette discipline,
line weight, cel-shading structure, lighting habits, composition
habits, and proportion system measured from the Kotama-style census.
The style changes how she is drawn, never who she is. Every piece is
driven by one job file, gated against a written SHOULD-be-seen
statement, and recorded in a keeper chain.

## Where this stage sits

This skill is the **"Kotama-style register" stage** of the character
pipeline owned by `game-character-produce-character-art`. It sits beside
that pipeline's existing artwork routes (portraits, face sets,
whole-body expression portraits, chibi sheets, idle strips, and the
`media-manga-produce-pages` route) and consumes the same upstream artefacts:

- **Stage 0/1 outputs are prerequisites, not inputs to redo.** The
  character's canonical governance and her anchor/keeper portrait
  come from `game-character-produce-character-art` Stages 0–1. This stage
  never re-litigates identity; if the keeper is contested or absent,
  stop and route back to Stage 0 (the no-keeper path there governs:
  no keeper admitted → no Kotama-register piece for that character).
- **Mechanics are inherited, not reinvented.** Iteration discipline
  is `media-art-direction-run-loop` (style authority, snapshot chaining,
  one focused change per edit, keeper chain). Measurement and verdict
  discipline is the estate visual-evaluation doctrine (see Gates).
  Media conformance, where a piece ships as audio/video, is
  `media-qa-run-gate`.
- **Downstream is unchanged.** A Kotama-register keeper is an artwork
  artefact in the program staging record; deployment into a game repo
  remains its own authorized step (character-art-production Stage 6).
  A Kotama-register piece is NEVER an identity source: it does not
  feed foundry specs, rigs, or keeper governance. Identity flows
  keeper → register piece, never back.

## Clean-room law (hard)

1. **Grammar only.** What transfers from the census is the measured
   style grammar: palette structure, line, shading/cel structure,
   lighting, composition, proportions. Nothing else.
2. **Never the source's characters or assets.** No source character,
   costume, prop, scene, composition, or image is reproduced,
   traced, img2img'd, or used as a generation reference. Census
   sample images are measurement evidence for the census lane only;
   they are never generation inputs in this stage.
3. **Our identity locks govern.** The subject is always an estate
   character under her keeper portrait. Where the style grammar and
   the keeper conflict (e.g. proportion system vs. the character's
   governed proportions), the conflict is reported in the job record
   and the keeper governs the canon entry — the register bends,
   identity does not (KEEPER-PORTRAIT GOVERNANCE, 2026-12-01).

## Style spec — bound (canon pin)

> **BOUND 2026-12-01** by the pipeline-build lane, at the spec's
> landing. This section is the register's canon pin; every job file
> pins the sha256 below in its `style_spec` block.
>
> - **Spec:** `~/workspace/kotama-style-pipeline-20261201/STYLE-SPEC.md`
> - **Spec sha256:** `caa9f4a45259a2d88ceb45ab51280bb6ac26264002c84a12d332c8d821ddae42`
> - **Spec status:** SPEC OF RECORD — adopted by the pipeline
>   coordinator 2026-12-01 from the census draft, after the Lana
>   trial's portrait class passed every register item against it
>   (trial verdict in the pipeline record). Its measured sections
>   (palette census, prompt-usable palette) rest on
>   `palette-census.json` (sha256
>   `fdf7a10fff92c3bfbdc9d5ac92c05df259c8541c9345991227c391772d963c73`);
>   its §5 prompt grammar block is INFERRED, and its §3.6 proportion
>   range remains INFERRED (thumbnail-observed) pending the
>   assembled-rig measurement follow-on — proportion items are
>   judged leniently until that follow-on lands.
> - ~~**Superseded pin (struck 2026-12-01, coordinator re-pin):**
>   census draft `~/workspace/kotama-style-pipeline-20261201/census/STYLE-SPEC-DRAFT.md`,
>   sha256 `7d6beb6d2199382a123bda709bc1cd33879544efa6e114c8443ddb36e5a1e8f1`,
>   bound at first landing as a DRAFT; superseded in the same act
>   that adopted the spec of record above. The draft file remains
>   on disk as census evidence.~~
> - **Pin law:** a job whose `style_spec.sha256` does not match the
>   pin above is stale and refuses to run (`SPEC-PIN`) until
>   re-pinned. If the spec file changes, its sha256 changes: the
>   bind is re-done in this section, in the same act, with the old
>   pin struck and dated (never silently superseded).
> - **Grammar values live in the spec, not here.** This skill
>   states no palette hexes, cel-step counts, or proportion ratios
>   of its own; the register's values are whatever the pinned spec
>   says, so a spec revision moves the register without rewriting
>   the pipeline.
> - **Cast index (still pending at bind time):**
>   `~/workspace/kotama-style-pipeline-20261201/census/CAST-REFERENCE-INDEX.md`
>   had not landed when this bind was made. Until it lands, keeper
>   pins come from each character's Stage 0/1 record (see Inputs);
>   when it lands, record its path + sha256 here in the same act.

## Inputs (per piece)

1. **Identity lock** — the character's keeper portrait: path +
   sha256, taken from the cast reference index
   (`CAST-REFERENCE-INDEX.md`, path above) once it lands; until
   then, from the character's Stage 0/1 record in
   `game-character-produce-character-art`. The keeper portrait is the
   identity authority; pin measurements are evidence only.
2. **Style spec** — the bound STYLE-SPEC (see slot above), pinned by
   sha256 in the job file.
3. **Shot spec** — what the piece is: class (portrait / full-body /
   expression piece / scene), framing, pose family, outfit (the
   character's own governed wardrobe — style transfer never imports
   source-work costumes), and the written SHOULD-be-seen statement
   (Gates §1). All of it lives in the job file, not in chat.

## The job file — dual usability (estate doctrine)

Every piece runs from ONE per-character job file:
`kotama-job/1` (schema: `references/job-file-schema.md`; blank
template: `references/kotama-job-template.json`). This is the
dual-usability surface required by the estate doctrine (the Owner,
2026-12-01): the same file is —

- **Code surface (surgical):** a driver executes it mechanically —
  validate pins, run the generation route, assemble the verdict
  pack, verify hashes. Every field is data: keeper pin, style-spec
  pin, shot spec, SHOULD statement, gate list, attempt budget.
  Nothing about the run lives only in a prompt or in chat.
- **Hand surface:** a human runs the identical file by hand —
  each field names what to do in plain terms, the route below is
  written as hand steps, and the gates are checklists the human
  ticks against the same SHOULD statement. Neither surface is a
  stub for the other.

A job file carries, at minimum: `format` (`kotama-job/1`), `id`,
`version`, `provenance` (origin lane, record, date), `subject`
(character id + keeper `{path, sha256}`), `style_spec`
(`{path, sha256}`), `shot` (class, framing, pose family, outfit,
canvas), `should` (the SHOULD-be-seen statement, itemised),
`gates` (which gates apply), `budget` (max attempts per round),
and `delivery` (staging dir + verdict-pack name). Field-strict:
unknown fields are authoring errors, named and fixed in the file —
never silently ignored.

## Generation route (art-direction loop, register-bound)

The route is `media-art-direction-run-loop` with a TWO-PART style
authority, recorded before the first generation:

| Authority | Governs | Source |
|---|---|---|
| Keeper portrait (path + snapshot id if any + sha256) | identity: face, hair, signature traits, governed proportions | cast index / Stage 0–1 record |
| Bound style spec (path + sha256) | register: palette, line, cel structure, lighting, composition | census STYLE-SPEC |

Then, per the loop's own discipline:

1. **Fresh generation for a new piece** (no snapshot resumption
   from another character's or another register's work — the
   loop's fresh-round exception applies; the written job file
   carries the design). Prompt construction cites BOTH authorities
   by their descriptor vocabulary: identity descriptors verbatim
   from the character's solved wording where it exists (solved
   wording is an asset — preserve it in the job record), register
   descriptors verbatim from the bound style spec.
2. **Chained focused edits from accepted snapshots only** — one
   focused change per edit, named for the change it makes;
   rejected snapshots stay on disk, cause-named, never resumed.
3. **Keeper chain** — every accepted version gets one line:
   `<file path> | snapshot <id> | SHA-256 <hash> | what changed`.
   The latest keeper is the only resume point.
4. **Budget** — attempts per round are capped by the job file's
   `budget`; a round that exhausts its budget stops and reports
   misses cause-named (Failure taxonomy), it does not silently
   re-roll.

## Gates (visual-evaluation doctrine)

Judge in the doctrine's order; a numeric pass with a failed read
is a FAIL. Every gate result is recorded per item as PASS/FAIL
in the verdict pack — never as a single summary verdict.

1. **Written SHOULD first.** No generation before the job file's
   `should` statement exists: itemised, checkable claims covering
   identity (the traits the keeper governs), register (the spec
   descriptors the piece must exhibit), and shot (framing, pose
   family, limb inventory for full-body).
2. **Human read at judged size.** Stills are judged at the size
   they will be seen (deployment size; crops at 2× for face and
   hands). The coordinator/Owner eye is the final gate; an agent
   PASS is a claim, not a result, and every disclosure (a drifted
   trait, a thin margin, a nit) travels with it.
3. **Identity census.** Per SHOULD identity item: does the piece
   read as the locked character (face, hair, signature traits,
   governed proportions)? Any item FAIL = the piece fails,
   however good the register is — register success never
   compensates identity drift.
4. **Register census.** Per SHOULD register item: palette
   structure, line, cel/shading structure, lighting, composition
   checked against the bound spec's descriptors (measured where
   the spec gives measurable values — sampled colours, cel-step
   counts — as sanity floors under the human read, never instead
   of it).
5. **Limb census (full-body pieces).** Count and check every
   limb, hand, and foot the SHOULD promises: present, correctly
   attached, correctly handed, no extras, no merges. A full-body
   piece without a recorded limb census has not been gated.
6. **Structural audits.** Figure count, framing/crop against the
   shot spec, canvas/format conformance.
7. **Media-QA (when applicable).** Pieces shipping as video or
   with audio pass `media-qa-run-gate` before delivery; stills
   skip it by name (recorded NOT APPLICABLE, not omitted).

Deterministic repair before regeneration (character-art-production
Stage 4) applies unchanged: a measurable, local defect (a colour
grade off the spec's target, residue, a wrong emblem) is fixed in
pixels with a diff audit; regeneration is reserved for structural
defects (wrong pose family, identity re-cast, register-wide miss).

## Delivery — verdict pack + remote storage

Per job, the staging record (in the job's staging dir) carries:
the job file as run, the keeper chain, per-item gate results with
numbers, archived misses cause-named, labelled gaps (refusals are
reported plainly and never prompt-gamed around), and the next
prescribed move.

**Verdict pack layout** (one pack per round):

```
<staging>/<character>-<shot-id>/
  job.json            the job file as run (pins included)
  keeper/             accepted versions, keeper-chain order
  misses/             rejected versions, cause-named filenames
  pack/
    SHOULD.md         the SHOULD-be-seen statement as gated
    verdict.md        per-item PASS/FAIL, gate numbers, disclosures
    contact-sheet.png judged-size contact sheet (+ 2x face/hand crops for full-body)
```

**Remote-storage delivery rule:** in-chat images do not render for
The Owner on Android. Verdict packs and keeper stills are therefore
delivered as files via Muse remote storage
(`/opt/hatch/bin/remote-storage upload-file --path <file>`),
returned as sandbox Markdown links with the link's `expires_at`
noted, one file per line — never as bare in-chat image embeds the
Owner cannot see. (Muse links expire and anyone with the link can
open the file; say so when delivering NSFW packs.)

## Failure taxonomy (style-transfer specific)

Every miss is archived with exactly one primary cause from this
table; the counter is the prescribed next move, not a suggestion.

| Cause | Signature | Counter |
|---|---|---|
| **identity-drift** | A governed trait (face, hair, signature trait, proportions) no longer reads as the keeper's character | Stop the chain; never "fix forward" from a drifted snapshot. Return to the last accepted snapshot (or fresh-generate), restate the solved identity wording verbatim, lower edit scope to one trait per edit. Two drifts in a round = round FAIL, report to coordinator. |
| **register-miss** | Identity holds but palette / line / cel structure / lighting / composition do not match the bound spec's descriptors | Edit against the spec descriptor that missed, named singly (one register axis per edit). If the miss is register-wide (3+ axes), fresh-generate with the spec's descriptor block restated whole — do not stack corrective edits on a globally off-register base. |
| **palette-bleed** | Register palette invades identity-governed colours (hair, eyes, signature outfit colours shift toward the register palette) or leaks across regions the spec keeps separate | Deterministic colour repair first (Stage 4: re-grade the bled region to the governed colour, diff-audited). If bleed recurs on regeneration, strengthen the job file's SHOULD with an explicit per-region colour reservation item and gate it in the register census. |
| **proportion-pull** | The register's proportion system silently re-proportions the character away from her governed proportions | Keeper governs (clean-room law §3): report the conflict in the job record, re-anchor on the keeper, and record the spec axis as *bent for this character* in the verdict — never re-lock identity to fit the register. |
| **composition-import** | The piece drifts toward a source-work composition (clean-room breach) | REJECT outright, archive cause-named, fresh-generate from the job file's own shot spec. A second occurrence in a program halts the program for coordinator review. |
| **layout-lock** | A resumed snapshot's bad layout cannot be renegotiated by edit wording | Regenerate fresh from the anchor (loop rule: a resumed snapshot bundles content + layout). |
| **service-refusal** | The generation service refuses a call | Labeled gap in the record. No rewording around it, no substitution; retry in a later round. |

Program-level counters (attempt budgets, drift halts) live in the
job file and the staging record, so the taxonomy is executable by
the driver and checkable by hand — same file, both surfaces.

## Boudoir enrolment — templates staged, enrolment pending

Owner ruling (2026-12-01): templatable things from NSFW workflows
go to boudoir (NTRanch/boudoir); `ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates` is the
enrolment skill of record. This pipeline's templatable artefacts
are authored and staged in this skill's `references/`, ready for
enrolment under a new **kotama-style family** following the manga
enrolment precedent (structure first, then instance):

| Artefact | Staged file | Boudoir shape |
|---|---|---|
| Style-spec template (the structure a bound STYLE-SPEC document is authored against: descriptor axes + field vocabulary) | `references/style-spec-template.json` (`kotama-style-spec/1`) | structure entry, family `kotama-style` |
| Per-character job-file template (the `kotama-job/1` vocabulary + an admitted-shape instance skeleton) | `references/kotama-job-template.json` (`kotama-job/1`) | instance entry against the structure, family `kotama-style` |

**Enrolment state at this skill's build (2026-12-01): STAGED,
NOT ENROLLED — blocker recorded in the lane record**
(`~/workspace/kotama-style-pipeline-20261201/census/PIPELINE-BUILD-RECORD.md`).
Enrolment runs through boudoir's own `Store::enrol` /
`template_enrol` with planted-control gates and a full-suite-green
landing; a new family additionally needs its registry/readers and
FORMATS.md section landed in boudoir's source. None of that may be
faked by hand-editing `catalogue/catalogue.json` — the catalogue
manifest is produced by enrolment, never edited. When the
enrolment lands, update this section in the same act: family,
format ids, freeze hashes, catalogue count before/after, boudoir
version + main SHA (rule: the record that carries the claim
carries its correction).

New bound style specs and admitted job files thereafter enrol as
`kotama-style-spec/1` / `kotama-job/1` documents against the
enrolled structure — the relational pass checks every field a
document uses against the structure's admitted vocabulary.

## Records

- Per-program staging record: keeper chains, gate numbers,
  rulings, misses, gaps, next move (character-art-production
  Stage 5 discipline).
- Canon pins carried in every record: keeper portrait sha256,
  style-spec sha256, job-file freeze (canonical-JSON sha256 of
  the job file as run).
- Bloch: origin_lane `kotama-style-pipeline-20261201`,
  content_label `nsfw` on every record and enrolment from this
  stage. Nothing from this stage crosses to a qompassai surface.

## Guardrails

- Preconditions: the character is identity-locked (keeper of record) and the style spec pin is current — a stale spec pin stops the piece.
- Forbidden: copying the source artist's characters, assets or compositions (clean-room law: style grammar only); producing a piece with no keeper; hand-editing boudoir's catalogue/catalogue.json to fake an enrolment.
- Stop conditions: the spec pin is stale or no keeper exists — no piece is produced; a gate failure under the visual-evaluation doctrine stops delivery.
- Owner escalation: keeper approval and any style-spec re-pin are the Owner's eye acts.

## Outputs

- Artefacts and homes: the Kotama-register piece plus its verdict pack, delivered per the Delivery section (verdict pack + remote storage), with the job file beside it.
- Verification: the Gates section's visual-evaluation doctrine: identity lock checked against the keeper, register conformance against the bound style spec.
- Failure output: a failed gate is recorded in the failure taxonomy with its class — the piece is not delivered over it.
