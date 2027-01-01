---
name: game-corpus-build-doujin
description: >
  Build and govern the estate's hypnosis/mind-control doujin corpus:
  census a source listing, screen every work fail-closed for adult
  coding, extract facial expressions, dialogue, and plot devices from
  cleared works into per-work corpus files, register genuinely new
  expressions as candidate face codes, and tier every work honestly
  for provenance (analysis corpus vs training-cleared). Reuses the
  legal NSFW scraper's canonical blocklist screen and manifest
  discipline rather than forking them. Use when censusing or
  extracting from doujin listings (doujins.com or a successor
  source), screening a work for the corpus, writing or checking
  corpus files, or deciding what corpus material may feed LoRA /
  fine-tuning work. Trigger keywords: doujin corpus, hypnosis
  doujin, mind control tag, expression inventory, dialogue corpus,
  plot devices, corpus screen, new faces, danbooru, animated
  works, animation atlas. Not for ntr-corpus admission (game-corpus-admit-ntr) or smutbase census work.
compatibility: >-
  Requires the estate corpus trees and the access routes named in §2 (hatch records, primo mirrors, the neemu server of record); usable by any coding agent that follows the recorded routes — never improvised ones.
metadata:
  domain: research-and-evaluation
  content_label: adult
---

# Doujin Corpus — census, screen, extraction

Commissioned by the Owner 2026-10-27 (whole Mind Control tag on
doujins.com; scope amended same morning from page 1 to the full
tag). Working home: `~/workspace/hypnosis-doujin-corpus-20261027/`.
Skill-first per the estate doctrine (2026-10-21): this workflow is
a skill, not an MCP server — see §7 for the graduation trigger.

## 1. Program shape

Four stages, in order, never merged:

1. **Census** — enumerate the source listing completely (every
   page, every work: title, work URL, tags, page count where
   shown). A census is complete only when the listing's last page
   is reached; partial coverage is reported as exact counts, never
   rounded into "done."
2. **Screen** — an adult-coding determination per work (§3).
   Nothing is extracted from a work before its determination.
3. **Extraction** — per cleared work, the four corpus files (§4).
4. **Tiering** — every work carries a provenance tier (§5) that
   governs what its extracted material may be used for.

## 2. Access routes (per source, recorded — never improvised)

- **doujins.com:** the text-fetch layer policy-denies the domain
  (verified 2026-10-27: `browser.open` refused before any HTTP
  response). The **live browser** loads it fine and is the route:
  census and extraction run as browser work, chunked by listing
  pages, results written into the corpus home as they land.
- **Legal NSFW scraper** (`~/workspace/legal-nsfw-scraper-20261025/
  legal_scraper.py`): its fetch adapters cover license-verified
  sources only (Wikimedia Commons, Openverse, Met Museum). It has
  no aggregator adapter and must not grow one casually — see §6.
- **Owner-supplied files:** works the Owner downloads and hands
  over enter at the Screen stage with provenance "Owner-supplied."
- Any route that is blocked: stop and report. No circumvention,
  no mirrors substituted on the agent's own initiative.

## 2A. Animated works — the Danbooru route

Danbooru is a census/screen source for **animated** works under
this skill's existing law, not a new regime (D-555 atlas run:
`~/workspace/danbooru-recreation-20261102/SCREEN.md` + `ATLAS.md`).

- **Metadata route:** fetch the full `/posts/<id>.json` via the
  estate Danbooru connector's credential mechanism, paced at one
  request per >=2 s. The connector helper's trimmed fields are
  insufficient for screening — the full `tag_string` is required.
  Artist names are handled per the connector's discipline
  (metadata / tag-statistics use); the atlas fetched full post
  JSON for screening under the Owner's commission.
- **Screen first, unchanged:** run §3 over the full `tag_string`
  BEFORE any download — estate blocklist (`check_blocklist` /
  `BLOCKLIST_TERMS` from the legal scraper) as layer 1,
  cast-coding judgment as layer 2, fail-closed. Proven yield on
  the D-555 set: 22 posts -> 18 CLEARED / 4 EXCLUDED (Kantai
  Collection destroyer-class cast; a baby-coded VTuber persona;
  two Blue Archive school-franchise posts, one on franchise-level
  coding alone despite no `school_uniform` tag). EXCLUDED posts
  are never downloaded — the exclusion is the deliverable for
  those rows.
- **Cleared flow:** cleared animated works flow to the grammar
  atlas (`game-motion-extract-grammar-atlas`) for measurement; their
  tier is **Tier A analysis only** (measurement, grammar,
  recreation contracts) — atlas downloads are byte-exact-verified
  against post metadata, and no reference frame or asset ever
  ships or trains.
- **Scope honesty:** Danbooru enumeration is sampling under the
  Owner's commission (the account is tag-capped per search),
  never presented as a complete tag census of the platform — the
  nhentai tag-census pattern (browser enumeration) and the
  doujins.com pattern (full listing census) remain the
  complete-census models for their sources.

## 3. The screen (fail closed, in code where possible)

- Reuse the scraper's canonical `BLOCKLIST_TERMS` and
  `check_blocklist` (legal_scraper.py) as the listing/metadata
  screen — the estate's single screen, never a forked copy with
  drifted terms.
- The blocklist is a floor, not the determination. A work is
  CLEARED only when its cast is **unambiguously adult-coded on
  the work's own evidence** (its tags, franchise, and pages as
  needed). EXCLUDE — extract nothing, log the reason — when a
  work is school-coded, age-stated or age-readable as under 18,
  loli/shota-coded, or **ambiguous on any of these**: the Owner's
  standing rule is that ambiguity resolves against mining, and
  his assurance or a listing's presence never substitutes for
  per-work verification.
- **Flashback clarification (Owner ruling, 2026-11-28, on the
  Satomi case — DETERMINATION-005).** A NON-SEXUAL childhood
  flashback depicting a character who is an adult in the
  work's sexual content does not by itself trigger exclusion:
  it depicts the adult character's past, not the school-coding
  of a sexual participant. The exclusion bites exactly as
  before wherever a school-aged character is sexually
  involved, or the work's sexual content is itself
  school-coded — the amendment covers only non-sexual
  flashback depiction of an adult character.
- **Sexual-participant refinement (Owner act, 2026-12-01 —
  DETERMINATION-063, Eroge! sampling pass).** A participant
  is ruled a **sexual participant** on nude, sexualised
  presence inside a sexual sequence — no sexual act,
  partner, or genital visibility in her own frame is
  required. Applied in DET-063: the president's nude,
  distressed appearance at ~14:30 in the middle of episode
  2's beach sexual sequence made her a sexual participant
  by the Owner's ruling ("Rule her a sexual participant in
  ep 2 — ep 2 goes EXCLUDE", 2026-12-01 11:09 PT), and
  episode 2 is EXCLUDE; the verdict is episode-specific and
  imports to no sibling episode. Record:
  `~/workspace/hypnosis-video-corpus-20261128/COMPLETION-LEDGER-20261130.md`
  (DET-063 section).
- **Stated-age clarification (Owner ruling, 2026-11-29, on
  the 5315 case — DETERMINATION-008 entry 2, D10).** Where
  the work's own evidence establishes every sexually
  involved participant as 18 or over — a stated age, or
  unambiguous adult coding of the same strength — school
  coding (school setting, uniform, student status, academy
  framing) does NOT by itself trigger exclusion: the
  exclusion trigger is minority, not school aesthetics.
  The school-coding trigger applies exactly as before
  wherever a participant's minority is stated or readable,
  or a participant's adult status is not established on
  the work's own evidence; ambiguity about age still
  resolves against mining.
- **Manufacture-age clarification (Owner ruling,
  2026-12-07, on the SQUAD-XXX case — re-studies lane
  D4).** A synthetic construct's stated time-since-
  creation (e.g. "15 months") is a manufacture datum,
  not a character's age, and does NOT by itself engage
  the minority exclusion: the construct is screened on
  its depiction and the work's own descriptive evidence,
  by the same standard as any other participant. (Pax's
  recommendation to fail closed on the datum was
  overruled.) The trigger remains minority as depicted
  or established — a construct depicted or described as
  a minor is excluded exactly as before.
- Listing-level labels (EXCLUDE / CANDIDATE / AMBIGUOUS) are
  preliminary. The determination of record is made when the work
  is opened at extraction time; a CANDIDATE that reads ambiguous
  on its pages is excluded then.
- Rejections are never silent: every exclusion lands in the
  census record with its reason (the scraper's rejects.jsonl
  discipline).
- **System-1 triage at determination (Owner, 2026-10-27).** The
  large AMBIGUOUS swath at listing level is an information
  problem, not a judgment problem: listing cards carry title +
  series only, and no model reading the same two fields can
  manufacture the missing evidence — so listing labels stay
  as-is. Where a fast System-1 model (a small local model via
  rose) does help is the determination pass: (a) pre-read each
  work page's tag metadata and propose a label + the driving
  tags + a confidence; (b) rank the AMBIGUOUS queue by
  candidate likelihood so determinations land where they pay
  first; (c) cluster series installments and duplicates so a
  determined chapter accelerates (never settles) its siblings.
  Hard limits: the deterministic blocklist check overrides any
  model proposal; ~~school-coded tag presence hard-stops to
  EXCLUDE regardless of confidence~~ — **struck 2026-12-01
  (rule 13): superseded by the Stated-age clarification above
  (Owner ruling, 2026-11-29, DETERMINATION-008 entry 2, D10),
  under which school coding does NOT by itself trigger
  exclusion where the work's own evidence establishes every
  sexually involved participant as 18 or over; the trigger
  remains wherever minority is stated or readable, or adult
  status is not established**; model output is advisory
  (`model-estimate` basis), never the determination of record;
  low-confidence or conflicting cases escalate to System-2
  review.

## 4. Extraction files (per cleared work, under `corpus/<slug>/`)

- **EXPRESSIONS.md** — the facial-expression inventory, written
  in the estate's eight-channel face language (see the
  game-nsfw-face-specify-nsfw-face-states skill's reference at
  `~/workspace/custom-skills/game-nsfw-face-specify-nsfw-face-states/references/FACE-STATES.md`
  — an absolute path: this skill has no `references/` dir of
  its own, and the earlier relative form was broken as
  written, corrected 2026-12-01 per A-TRUST §2.5). **Record
  brow direction (inner vs outer raise/lower) wherever it is
  visible** — consumer feedback from the 2026-11-29 EXPRESSIONS
  census (its Law 4 verdict): the F-09/F-12 brow bands are
  untestable against the corpus until inventories record brow
  direction, and the video corpus's newest filings already
  carry the practice. Map a state
  to an existing F-code only when it genuinely fits. **Genuinely
  new expressions are registered as NEW candidate entries**
  (Owner, 2026-10-27: "if there are new faces let's add those —
  I don't want to limit options"): full channel description, the
  scene beats it carries, a proposed code. Never force-fit, never
  dropped for not matching canon. Canon ratification into the
  face-states skill is the Owner's later call.
- **DIALOGUE.md** — transcribed dialogue with brief scene context
  per block (speaker, beat). Transcribe only what was actually
  read; illegible spans are marked `[unclear]`, never guessed.
  Follow the quote discipline in §5: the corpus records
  expression/pattern-level material; it is an analysis corpus,
  and bulk verbatim reproduction of a work's full text is not
  its product.
- **PLOT-DEVICES.md** — the hypnosis machinery at behaviour
  level: induction method, trigger installation and use,
  wakener/reset handling (present or absent — absence is a
  finding), escalation structure, scene inventory. Every
  mechanism named here is classified by catalogue ID per §4A.
- **STYLE.md** — the work's writing as a model for the estate's
  own doujin/manga authoring (Owner, 2026-11-28): (a) **dialogue
  craft** — per-character register and diction, speech-pattern
  signatures, how voice shifts between states (e.g. baseline vs
  hypnotised speech), recurring phrasings and command forms,
  text density per page; (b) **writing style** — narration
  voice and its placement, how exposition is delivered
  (in-world rule text, captions, dialogue), pacing of text
  against art; (c) **thought/text format** — the bubble and box
  taxonomy (speech / thought / narration / internal monologue
  and how each is visually distinguished), speaker-attribution
  conventions (tails, colour-coding, overlay text), SFX
  treatment (translated or left in Japanese), and on-screen
  text (phone screens, status boxes). Extraction reports carry
  a dedicated style section so STYLE.md is filed from evidence,
  not inferred; for works filed before this clause, STYLE.md
  is backfilled from the filed report — no site re-read.
- **SOURCE.md** — provenance: source URL, retrieval date,
  artist/circle, determination + its evidence, tier (§5).
- **AUDIO.md — the audio stratum (video corpus only; added
  2026-12-01 per A-RUNG D6).** The video programme's
  extraction set is six files, not five: AUDIO.md carries
  the §(6) audio stratum (programme decision 2026-11-29;
  17 of the first 39 video works carry it, the remainder a
  named audio-pending sub-queue). Doujin works keep the
  five-file set above. Programme record:
  `~/workspace/hypnosis-video-corpus-20261128/COMPLETION-LEDGER-20261130.md`
  §1 + AUDIO-STUDY.md / AUDIO-STRATUM-SPEC.md in that home.

## 4A. Mechanism classification — the catalogue is the vocabulary

The mechanism catalogue of record is
`~/workspace/hypnosis-doujin-corpus-20261027/MECHANISM-CATALOGUE.md`
(minted 2026-11-29, Owner ruling). It is THE classification
vocabulary for mechanism findings in both corpora governed by
this programme (doujin here; video under
`~/workspace/hypnosis-video-corpus-20261128/`):

- Every mechanism finding — in a determination record and in
  an extraction's mechanism notes / PLOT-DEVICES.md — first
  carries its finding class (DEPICTED / ASSERTED-ONLY /
  ABSENT / NOT-HYPNOSIS, as defined in the catalogue) and then
  names the mechanism by catalogue ID (`mech-<slug>`).
- A mechanism that fits no entry is recorded as a
  **NEW-CANDIDATE** with a proposed entry in the catalogue's
  shape (id, name, definition, axes, provenance) — never
  force-fit into the nearest existing ID, and never dropped
  for lacking one. NEW-CANDIDATEs mint into the catalogue only
  on a later consolidation pass.
- The catalogue's scope is mechanisms. Acts, gear, costumes,
  and scene sets are production items and stay in
  `corpus-production-20261028/CATALOGUE.json` and the rebuilt
  queues; do not re-mint them as mechanisms.

**Video determination method (pointer, added 2026-12-01 per
A-RUNG D6).** For the video corpus governed here (§4A), the
determination method of record is **full page metadata read
in full, plus sampled viewing of the work itself** —
listing-level triage is **not** a determination, and cover
evidence never overrides sampled evidence. The doujin
method above (pages + Danbooru tag strings) does not
transfer to video works. Ledger of record for the video
programme (R-1 screening complete 222/222, DET-034…063;
R-2 extraction in queue order):
`~/workspace/hypnosis-video-corpus-20261128/COMPLETION-LEDGER-20261130.md`
§§1–2.

## 5. Provenance tiers (what extracted material may be used for)

- **Tier A — analysis corpus (default for aggregator scans).**
  Commercial doujin are all-rights-reserved by default and
  aggregator scans carry no license evidence. Material in this
  tier supports measurement, taxonomy, expression/plot analysis,
  and original authoring informed by it. It is **not**
  training-cleared.
- **Tier T — training-cleared.** A work enters only with
  per-work rights evidence under the estate rights ladder
  (published terms permitting training, a free license verified
  at the original source, or public domain), captured with date
  and evidence in SOURCE.md. Tier is per work, never per source
  and never bulk.
- The tier travels with the material. A LoRA/fine-tuning run
  names the tier of every corpus input; Tier A inputs in a
  training run are a protocol breach to flag, not a detail.

## 6. The scraper relationship (what "leverage" means here)

Reusable, and used: the canonical blocklist screen (§3), the
deny-by-default posture, the manifest/rejects record discipline,
and the per-item gate shape (`validate_candidate` → tier).
Not reusable: the fetch adapters (license-verified APIs only),
and its license allowlist as a *fetch* gate for aggregators —
run against doujins.com it would reject every work for training
purposes, which is precisely the Tier A/T distinction in §5.
That verdict is recorded in the corpus, not routed around.

## 7. MCP graduation (trigger fired 2026-10-27)

The Owner commissioned the extraction server the same morning:
**neemu** (name ruled by the Owner 2026-10-27; drafting name was
conte) — spec at `~/workspace/conte-mcp-20261027/SPEC.md`. The graduation case is
the one named here in advance: extraction is the consequential
act, torogao-author and torori both consume its records, and the
screen/tier gates are enforced server-side as a decide()-class
gate. This skill remains the workflow authority (census, screen
evidence, file layout, tiers); neemu is the enforcement and
extraction surface. Where the two disagree on a gate, the
stricter reading holds until the Owner rules.

**Acquisition transport (added 2026-11-01):** downloads of CLEARED
works run through Seahawk's acquisition lane — the
`seahawk_acquire` verb (plan → quarantine → hash census →
manifest → verify → neemu ingest), supervised browser-harness
transport; see `~/workspace/seahawk-acquisition-20261029/PILOT-PLAN.md`.
This skill stays the authority for census, screening, and tiers;
the lane is transport and provenance only.

## 8. Fold-back closeout (standing gate — Owner ruling 2026-12-19)

A doujin RE programme does not close — and the next RE work
does not start — until its yield is folded back into the
fleet: skills/tools made or adapted from what the programme
proved, current skills updated, overlapping skills folded
into one another, open capability gaps landed or filed as
scoped commission briefs, and a cross-estate evaluation
(does the yield change any other system's skills or tools?)
— all recorded in a consolidation manifest in the
programme's home. The gate applies to every directed RE
programme (games, doujins, video corpora, image-board study
corpora), not only game titles. First instance: the
Maji_Iki programme (manifest: hatch
`~/workspace/maji-iki-build-20261219/CONSOLIDATION.md`).

The doujin programme's own retroactive fold-back of record is hatch `~/workspace/retroactive-foldback-20261219/sections/lane-g-non-game-re.md` §3; its open remainders (127-work extraction queue, descriptor-crate landing, manga-tooling stages 2/4/6) are scoped in that pass's Brief G4.

## Appendix A — the neemu server surface (added 2026-12-02)

_This appendix is a reference, not a second authority: the
workflow law above (§§1–7) governs; this maps it onto the
server that enforces it. There is deliberately no separate
neemu skill — one would split the authority this skill
holds (census ruling, 2026-12-02)._

**Server of record:** neemu, repo `NTRanch/neemu`, Registry
name `io.github.NTRanch/neemu`, **0.1.1 (development
register)** — the version string lives in `Cargo.toml` and
`server.json` (restamped from 1.0.1 on 2026-12-01 under
two-register versioning; the README's install snippet still
says `--version 1.0.0`, a stale line). Protocol: rmcp 3.8.0,
modern era only (`2026-07-28`); legacy contact is refused
with typed `-32022`. Transport: stdio. Registry root
resolution, in order: `--home <dir>`, else `$NEEMU_HOME`,
else `$XDG_DATA_HOME/neemu`, else `~/.local/share/neemu`.
Neemu extracts, characterizes, understands, and translates;
it does not animate, model, synthesize, or fetch from the
web — it receives local media plus a registry entry. Audio
silence by construction (no audio-output crate in the
dependency set). Normative spec: `SPEC.md` in the repo.

**Call order** (the workflow steps of §§1–5, as server
calls — never out of order, never skipping the gates):

1. `neemu_register_work` — §1/§5 intake: register the work
   (media hashed; idempotent by content hash). A Tier T
   claim requires rights evidence **in the call**.
2. `neemu_validate_ingest` — validate-first pre-flight;
   mints the **PreflightRecord** every extraction tool
   requires as `preflight_id`.
3. `neemu_screen_work` — §3: record the screen determination
   (evidence-based, fail-closed; a blocklist hit, any risk
   flag, or no positive adult evidence excludes, reason
   recorded). `neemu_enrich` may record advisory candidate
   data at any point — it is never a determination and
   never clears or overrides an EXCLUDE.
4. Extraction (§4, cleared works only; every call takes
   `work_id` + `preflight_id`): `neemu_segment_scene`
   (deterministic scenes; read-only), `neemu_extract_faces`
   (→ EXPRESSIONS.md material; 8 channels, F-code or
   new-candidate), `neemu_extract_dialogue` (→ DIALOGUE.md;
   `[unclear]` = illegible, never guessed),
   `neemu_extract_acts` (per scene; unknown ACT codes enter
   as candidates, none dropped), `neemu_analyze_voice`
   (file-metric voice segments; transcripts are caller-side
   pinned ASR), `neemu_understand_scene` (beats + machinery
   + dynamics; every claim's evidence refs must resolve to
   this work's records).
5. Voice lane: `neemu_assess_voice_clonability` (two-axis
   verdict — rights via a complete structured
   ConsentArtifact, plus technical sufficiency),
   `neemu_derive_voice` (a NEW estate VoiceIdentity from a
   CLONABLE assessment only; output watermarked),
   `neemu_emit_torori_cue` (torori cue bundle;
   `target_voice` required and must resolve to an estate
   VoiceIdentity; out-of-range values refused, never
   clamped).
6. Reads and export: `neemu_list_records` (bounded,
   paginated; gate records stay listable on excluded works
   — the refusal trail — while extraction kinds on a
   non-cleared work refuse), `neemu_export` (§5 tier-checked:
   analysis bundles accept either tier; training bundles
   refuse Tier A material).

**Translation-gap discipline (Maji_Iki S5, 2026-12-19).**
Where neemu's translation mandate is exercised over a text
set, the gap is re-derived per file from the artefact
itself — source-language non-empty, target-language empty,
counted firsthand — never taken from a plan or summary
figure (the S5 plan said 4,742; the CSVs carried 4,744, and
the artefact's count governed). The register of record is
the set's own existing source→target pairs, extracted
before translating. A cell empty in **every** language is
not a translation gap: filling it is authoring, it lands
only under an Owner ruling, and it is recorded as AUTHORED
— never counted in the translated total (S5: 4,744
TRANSLATED + 9 Owner-ruled AUTHORED KabeMes lines, accounted
separately). Structurally empty cells are never filled as
translations.

**Refusal codes** (gate refusals are tool results with
`isError` and a typed `error.kind`, never protocol errors;
malformed arguments are `-32602`):

| Kind | Meaning, in this skill's terms |
| --- | --- |
| `refusal_not_screened` | Missing, mismatched, or failed PreflightRecord for an extraction call — the §3 gate has not been passed through the server. Mint one via `neemu_validate_ingest`; do not work around it. |
| `screen_refusal` | Extraction attempted on a work whose determination is not `cleared` (§3). The exclusion is the deliverable for that work. |
| `tier_refusal` | §5 tier gate: Tier T claimed without registration evidence, or Tier A material requested in a training-shaped export. |
| `rights_artifact_missing` | Voice clonability's rights axis: no complete ConsentArtifact. A boolean attestation is not an artifact. (Detail kind under `clonability_refusal`.) |
| `refusal_gate_tier` | Voice derivation asked for a class above the assessment's rights-evidence class. (Detail kind under `clonability_refusal`, which also covers unassessed / NOT-CLONABLE voices, identity adaptation plans, target identity equal to the source speaker, and dead / non-commercial engine licences.) |
| `evidence_refusal` | A scene-understanding claim whose evidence refs are missing or do not resolve to records of the same work. |
| `conditioning_refusal` | A conditioning value outside torori's frozen schema at cue-emit (detail kind `missing_target_voice` names an unresolvable required `target_voice`). Refused, never clamped. |
| `media_unreadable` | A media file cannot be read or its header facts cannot be established. |
| `bound_exceeded` | A declared bound (pages, segments, records, cues, text bytes) was exceeded. |

Where this appendix and the server disagree on a gate, the
stricter reading holds until the Owner rules (§7, unchanged).

## Census integrity (standing)

Filenames are data: enumeration is NUL-delimited only; a filename
never passes through an unquoted shell expansion; where a count is
a gate figure, it is reportable only after two mechanically
independent enumerations agree (the fleet-census-reconcile driver
or equivalent), and a surprising count is treated as a harness
defect until reconciliation proves otherwise.

## Guardrails

- **Preconditions:** the work's screening determination is made from the work itself, on recorded evidence, before any extraction step runs.
- **Forbidden:** clearing underlying IP on a porter's licence string, extracting while a determination is unmade or ambiguous, or improvising an access route §2 does not record.
- **Stop conditions:** the screen fails or stays ambiguous — extraction stops, the exclusion or hold is logged with its reason, and nothing is silently dropped to make a batch look clean.
- **Owner-escalation:** raising a work's provenance tier beyond Tier A without per-work rights evidence, and any change to the screening law itself, is the Owner's act.

## Outputs

Per-work records and extraction files under the corpus tree (`corpus/<slug>/`), each carrying its screening determination, tier, and provenance evidence. Verification: partial coverage reported as exact counts, and a batch is complete only when every live entry in its page range has a verified record or a logged reason. Failure output: the logged exclusion or hold with its reason — nothing silently dropped.
