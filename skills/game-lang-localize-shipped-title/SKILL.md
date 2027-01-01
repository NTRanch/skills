---
name: game-lang-localize-shipped-title
description: >
  Localize a shipped game (Japanese → English is the proven case)
  end to end: carrier census of where the text lives, volume and
  font verdicts, route choice between runtime (A), static (B) and
  hybrid (C), glossary lock before drafting, draft translation via
  local engines with a human review gate, XUnity pack assembly,
  texture override instead of asset reinjection, and census-driven
  QA. Drives ardor's group-21 loc_* tools and MCP Tasks jobs. Use
  when a fathom extraction-close cue lands as a loc_intake_cue work
  item, when a title is named for translation, or when assessing
  what "fully English" would cost for a build. Trigger keywords:
  game localization, translate this game, full English, carrier
  census, loc_census, loc_pack_xunity, XUnity pack, glossary lock,
  route A B C localization. Do not use for text baked into images alone — that is game-lang-translate-image-text's surface.
compatibility: Requires primo (ardor group-21 loc_* tools and MCP Tasks jobs, local translation engines) and the title workspace of record.
metadata:
  origin_lane: ntranch
  domain: game-development
  content_label: adult
---

# Game Localization — assessment, route, execution, QA

The playbook for turning a shipped foreign-language build into a
playable English one without surgery on the game's asset files.
Tool surface: ardor group 21 (`loc_*`), designed in
`~/workspace/localization-tooling-20261211/RECORD.md` (§1.2 tools,
§1.3 human gates, §1.4 local-engine fence, §2 MCP Tasks, §2.4
fathom cue intake). Worked evidence of record: the Papakatsu
Pandemics (RJ01691692) assessment,
`~/workspace/papakatsu-english-20261211/REPORT.md` — every number
below marked "proven" comes from that pass. Image-carried text is
its own skill: **game-lang-translate-image-text**.

## 0. Triggers and the workspace

Two entry points, one workspace:

- **A fathom cue lands.** When a fathom extraction closes
  (placement + manifest line), the cue lane registers it via
  `loc_intake_cue` (payload: `programme`, `line`, `slug`,
  `placed_path`, `census`, `engine`, `s3_status`). The cue creates
  a **census-pending work item** — keyed by (`programme`, `line`),
  idempotent on replay — and nothing else. It NEVER auto-starts a
  census, a translation job, or a pack. Pick the item up
  deliberately; the cue is a queue entry, not a trigger.
- **A title is named.** Open the workspace yourself with
  `loc_open` over the build root; it fingerprints the engine
  (Unity Mono / Unity IL2CPP / other) from build evidence.

Either way: `loc_open` first. All later state — census, inventory,
glossary, translation store, image ledger, artifact ledger, job
store — hangs off the workspace id.

## 1. Assessment — census, volumes, font verdict, prior work

Do not quote a cost, a route, or a timeline before this section
runs. The assessment is read-only against a copy of the build;
the holding itself is never modified.

### 1.1 Carrier census

Run `loc_census` over the build root: pure filesystem census —
`Managed/*.dll`, `*_Data/*.assets` (+ `.resS`), loose text,
texture-bearing files, engine/version evidence. It classifies and
counts; it does not parse Unity serialization. Then produce the
string inventory with the extraction **scripts** (script-class,
not tools — Unity typetree work is Python-ecosystem):

- **Serialized assets:** UnityPy typetree census against the
  shipped DLLs for the typetree generator, cross-checked with a
  raw-byte string scan of every MonoBehaviour. The raw scan is
  not optional: objects whose typetrees fail to parse are covered
  by it, and the two populations must agree (proven: raw scan
  820 occ. / 14,717 chars vs typetree census on the same file —
  same population, no hidden second corpus).
- **Code literals:** ILSpy-class decompile census of the game
  assemblies. Classify every literal before counting it:
  inspector attributes (`[Header]`, `[Tooltip]`, …) are
  editor-only and **excluded from scope** (proven: 2,278 of 3,202
  literals, 59,674 chars — the single biggest scope trap);
  debug/log literals are an optional completionist class, counted
  separately, never folded into the player-facing total.
- **Scene labels:** TMP `m_text` fields per scene file.
- **Image text:** census the textures, then visually sample every
  text-suspect UI class before concluding anything — proven: of
  2,005 textures, exactly one artwork (the title logo, 2
  placements) carried baked lettering; all other lettering was
  TMP-rendered on text-free frames. Hand image carriers to
  game-lang-translate-image-text.
- **Loose text:** Readme/manual files, config JSON. Check for a
  built-in language option while there (settings files with no
  language key = no localization system; proven on Papakatsu).

Import the workbook with `loc_inventory_import` (carrier + scope
tags on every entry) and read the reconciling totals back with
`loc_inventory`. The import totals must match the script counts;
a mismatch is a census defect, not a rounding difference.

> **IL2CPP anti-tamper census discipline (Hypnosis App 2, 2026-12-12):**
> metadata-magic check first; never UTF-16LE raw-scan binaries (compressed
> data decodes into coincidental CJK — a 171,885-"string" false census);
> UnityFS signature check before trusting a bundle load (a masked header
> loads 0 objects silently).

### 1.2 Volumes

Report per carrier: unique strings, source chars, occurrences —
player-facing scope only, with the optional classes (debug/log,
manual) as separate lines. Proven shape for a small UI-heavy SLG:
≈1,340 unique / ≈28,100 JP chars / ≈2,200 occurrences, dialogue
≈38% of chars, UI/data/code ≈62%. Effort math, assumptions stated
in the report: professional JP→EN at 2,000–3,000 chars/day;
estate route (local-model draft + human review) is hours of GPU
drafting plus a review pass measured in days, not weeks, at this
volume. Scale the statement to the measured volume, never to the
genre.

### 1.3 Font verdict — by cmap check, not by eye

For every embedded font the build renders text with:

1. Is the TMP font asset dynamic-population
   (`m_AtlasPopulationMode = 1`, empty baked character table)?
   Dynamic assets rasterize glyphs at runtime from the source
   font — Latin support then depends only on the source font.
2. cmap-check each source font with fonttools: count printable
   ASCII coverage. Proven: all five Papakatsu fonts carried
   95/95 printable ASCII (one 94/95, missing `@`) → verdict: **no
   font swap or addition required** for English in routes B/C.
3. State the residual risks with the verdict: English runs
   ~1.5–2× wider (layout QA, §4), and a runtime route that forces
   a font override must be pointed at the game's own dynamic SDF
   and **verified in-game, not assumed**.

A font verdict without the cmap numbers is not a verdict.

### 1.4 Existing-translation check

Before recommending any route: search the build (no English
display text, no partial translation files, no language setting),
the storefront listing (official language field), and the web for
a fan patch (RJ/product number, romaji title, original title).
Record "none found" with the date and the queries — a fan XUnity
project appearing later does not obsolete a reviewed translation
file, but an existing official edition obsoletes the whole job.

Step-0 rule (Exploited Innocence, 2026-12-12): every per-title
translation brief carries the §1.4 existing-translation check as
step 0, before any MT leg is commissioned. A title may be
natively in the target language (this one: 55,785 data strings,
0 source-language prose, RPG Maker MV). Where the untouched-tree
counter honestly reads 0, the positive control is proven BY
PLANT instead: seed exactly one source-language string into a
scratch copy (never a game tree) and require the counter to flag
exactly that string. A vacuous MT leg is not run to satisfy a
brief's shape.

### 1.4a Per-field shipped-English completeness (IL2CPP titles — Loop Train, 2026-12-12)

A title that "ships English" can still hide gaps in asymmetric
carriers. Census completeness per field, not per file: for every
text carrier, count source rows whose target-language field is
missing, empty, or still contains source-language glyphs. Loop
Train's shipped table was complete at file level (660/660 loc
keys, 1,556/1,556 scenario rows) while one carrier — the `Voice`
TextAsset — had 53/589 rows with no `text_en` key at all, plus 2
shipped `text_en` values retaining JP fragments. The harvest
counter must read non-zero on the untouched tree for the classes
it claims to close; a 0-before/0-after pair proves nothing.

Serving note: if the foundation's llama-server binary is absent
at run time, the same gated GGUF of record may be served through
a private `ollama serve` with a Modelfile built from that GGUF,
batch protocol unchanged — name the substitution in the record
(Loop Train P2t record, 2026-12-12).

### 1.4b Dialogue corpora are their own population

**A complete UI table does not imply complete dialogue.**
Where a title carries text in two populations — a keyed
localization table and per-node dialogue fields — census
fill per population, per graph/file, never in aggregate.
Hypnosis Master: the Localization table is EN-complete at
1,368/1,368 × 5 languages, while the dialogue-node corpus
(6,654 GameStateNode instances, ~140 Chat graphs) had never
had its EN fill measured at design time; the build therefore
opened its text stage (S5) with a fill-rate census and
budgeted translation from the measured number. S5 outcome
of record: EN fill 671/671 source-present cells (469
translated, manifest set-equal verified; 87 review
replacements), and the Localization table itself (1,371
rows) had to be rebuilt from raw bundle bytes because the
extraction seat's `.txt` TextAsset export was byte-corrupt
— see `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` block (e). The completion
gate is a cell-level manifest diff: no source-present cell
ships empty, and no structurally-empty cell (empty in every
language) is filled as translation — that is authoring,
under §3.0's rule.

### English-original check — census before any MT pass

A title entering the translation queue is not assumed
foreign. Run the full prose census over every text
carrier first: if the corpus is already in the target
language, the lane's work is verification census +
translation of the residual strings only, and the record
says so plainly — never a bulk MT pass over already-
English text. (Modification App, 2026-12-12: 5,269 unique
strings, exactly one residual Japanese music-credit line;
supporter proper names are attribution, a named exception
class, not prose.) For compiled GDScript (.gdc) carriers,
scan with strict UTF-8 decoding only: loose decode-ignore
scans produce thousands of false CJK hits from token data;
strict decoding is the discriminator.

## 2. Route choice — A / B / C

Cost all three against the §1 numbers; recommend one; the Owner
rules. The Papakatsu recommendation was C, for the reasons in
each route's shape — re-derive them per title, don't inherit the
answer.

### Route A — runtime only (BepInEx + XUnity AutoTranslator)

Drop BepInEx + XUnity.AutoTranslator + ResourceRedirector into a
copy of the game folder, configure TMP font handling (per §1.3),
pick a backend, play and let the cache build. Covers everything
that flows through a text setter at runtime. Misses: image text
entirely; runtime-composed strings that match no cached template;
furigana/ruby markup and TMP rich-text tags are handled
imperfectly; term consistency is per-occurrence MT. Cost ≈0.5 day.
**This is "playable in English", not "fully English"** — and it is
the right *trial*: its setup is literally route C's delivery steps
with live MT switched on, and it proves the font configuration.

### Route B — full static localization

Extract the workbook, lock the glossary, translate, then reinject
per carrier: serialized values rewritten in the `.assets` files,
`ldstr` operands rewritten in the assemblies with a Cecil/dnlib-
class IL editor (never in-place byte patching — the #US heap has
no length constraint when rewritten properly), logo redrawn.
Reinjection risk is the route's price: **assets are the real
risk** — a 582 MB `.assets` + 1.7 GB `.resS` rewrite must preserve
path IDs and external references or the game breaks mid-
playthrough; mitigate with round-trip diffing (re-read the written
file string-for-string) plus a scripted smoke playthrough. Code
is low/moderate risk; logo is low technical risk, real art cost.
Highest total effort, highest finality, and the only route whose
asset rewrite can brick the build. Choose B only when a
redistributable patched build is the actual requirement.

### Route C — hybrid (the default recommendation)

Reviewed static translation, delivered at runtime:

1. Extract the full inventory exactly as in B step 1, carrier
   tags on, templates stored in their `{0}` form as extracted.
2. Lock the glossary (§3.1) **before** drafting.
3. Translate (local draft + human review, §3.2).
4. Ship as a pre-populated XUnity translation file via
   `loc_pack_xunity` (§3.3), live MT **disabled or local-only**
   so unmatched strings surface visibly instead of being silently
   machine-translated.
5. Font handling pointed at the game's own dynamic SDF; verify
   in-game.
6. Image carriers handled statically by **override, never
   reinjection**: ResourceRedirector texture override for the
   logo class — no `.assets` rewrite.
7. QA playthrough + workbook fix loop (§4).

Covers every player-facing string at reviewed quality with zero
surgery on the asset files; the patch is a drop-in folder,
trivially reversible, and portable across game updates (the
workbook diffs by string, not by byte). Known failure mode is
enumerable: a string composed in a form absent from the workbook
stays in the source language until a QA pass adds it — visible,
countable, fixable in the translation file. Voice stays in the
source language under every route; say so in the report.

## 3. Execution

### 3.0 Gap derivation — re-derive firsthand; empty-everywhere is authoring

- **JA-present/EN-empty gaps are re-derived firsthand per
  file before translating, never taken from a plan.**
  Proven on Maji_Iki (S5, 2026-12-19): the plan said
  4,742 gap cells; firsthand re-derivation from the CSVs
  gave **4,744** (Sadv 1,771, LocalText 4) — the plan
  number was wrong, and the re-derived count was the
  gate denominator.
- **Cells empty in EVERY language including JA are not
  translation gaps.** Filling them is **AUTHORING**,
  which requires an Owner ruling. Proven on Maji_Iki:
  the KabeMes file's 9 slots had 0 filled cells in any
  language; Matt ruled AUTHOR on 2026-12-19, and the 9
  lines were authored in the game's register, EN cells
  only, listed verbatim in the S5 record under AUTHORED.
  Without that ruling, leave them empty and name them.

## Runtime-MT is a draft, never the deliverable (Papakatsu, 2026-12-11)
> A runtime auto-translator cache (XUnity AutoTranslator class) is a playable draft, not a localization. The deliverable is a reviewed workbook: strings extracted from every enumerable carrier, stored in `{0}` template form (the runtime keys on the composed template), glossary locked before translation, fixes landed in the translation file — never in game asset files. The residual failure mode is enumerable by construction: any string the game composes in a form absent from the workbook stays untranslated until a QA pass adds it; a census-driven QA pass must enumerate those strings explicitly. Evidence: Papakatsu Pandemics — assessment recommended this route (Route C, ≈1,340 strings / ≈28,100 chars) in `papakatsu-english-20261211/REPORT.md`; only the runtime route was built (`papakatsu-runtime-translator-20261211/RECORD.md`, limits named there: literal MT quality, free-endpoint dependence, one unhooked TMP path).

### 3.1 Glossary lock — before any drafting (GATE)

Terminology control matters more than volume: the same terms
recur across data, code templates, and dialogue, and per-
occurrence translation will diverge. Extract the recurring term
set from the inventory (names, places, jobs, skills, system
terms — the Papakatsu set: 布教， 貞操， 流行度， 洗脳アプリ class),
set each rendering with `loc_glossary_set` (source term → target
rendering + note), and treat the locked glossary as a gate:
**no translation job starts against an unlocked glossary.**
After drafting, `loc_glossary_check` scans inventory +
translations for violations; a violation is a defect to fix in
the workbook, not a style note.

### 3.2 Translation — draft is draft (GATE)

- Draft with `loc_translate_job` over the untranslated entries.
  It is a Tasks-augmented job (handle created before work runs;
  `tasks/get` / `tasks/cancel` on the wire, `loc_job_status` /
  `loc_job_result` in-band for clients that didn't negotiate
  Tasks). The engine is an operator-configured **local command**
  only — the engines config refuses http(s) endpoints at load;
  an unconfigured engine refuses by name
  (`loc_engine_unconfigured`). No silent fallback, ever.
- Job output lands as **DRAFT**. Nothing automated promotes it.
- **Review gate (human, recorded, never automated):** entries
  become REVIEWED only via `loc_translation_set` (review mark) or
  `loc_translations_import` (reviewed workbook). A job needing
  review can be parked in the Tasks `input_required` hold — the
  wire-visible form of this gate.
- Translate in context batches (whole scene / whole texture's
  worth), glossary in hand — never line-by-line in isolation
  where it can be avoided; register, names and honorifics drift
  otherwise.

### 3.3 Pack assembly

`loc_pack_xunity` assembles the XUnity pack from the translation
store: the AutoTranslator translation file (exact source → target
lines, templates in `{0}` form), a BepInEx config with live MT
disabled/local-only, and a pack manifest (entry counts by status,
inventory hash, the image-override slot). Discipline:

- It packs **REVIEWED by default**; packing drafts needs the
  explicit flag and the manifest says so.
- It **refuses on incomplete player-facing coverage** unless
  `allow_partial` is set — and then the manifest states the gap.
  A pack that silently ships 80% is the failure this tool exists
  to prevent.
- Register every emitted artifact with `loc_artifact_register`
  (path + sha256 + kind): pack, override textures, workbooks.

### 3.4 Completionist options (named, opt-in, never silent)

- **Debug/log strings:** the excluded class from §1.1 (proven:
  +117 strings / ≈6,200 chars). Translating them is a stated
  add-on, priced separately.
- **Readme/manual:** translate the shipped manual as a loose
  text file (proven: ≈7,000 chars) — cheap, high player value,
  still an explicit line item.
- **Logo/display lettering:** an artist act. The tooling ledgers
  the override artifact; it does not generate the redraw. A clean
  typeset substitute is the fallback, named as such.

### 3.5 Unreal Zen carrier discipline (Ikisaw, 2026-12-12)

For a packaged UE5 IoStore title, census by framing, not by
asset class alone: FString-framed strings (int32 −(n+1)
prefix, UTF-16LE, NUL) occur at ANY byte alignment — an
alignment-assuming scan misses most of them. LevelSequence
dialogue uses a second carrier: marker `29 01 34` +
unprefixed UTF-16LE text terminated by
`00 00 1F <32-hex GUID> 00 1F`. A density-run corpus is a
finding aid only; rebuild the patch basis framing-first and
reconcile every census entry to it.

Restrict the patch population by PACKAGE CLASS. Framing hits
inside binary-payload packages (engine, texture, material,
mesh/animation, sound) are coincidental byte patterns;
splicing one corrupts the package (proven on Ikisaw: a 2-char
CJK misread in DefaultPostProcessMaterial produced a runtime
"Bad import index 10/7" assert). Text-bearing classes
(DataTable, Widget, LevelSequence, Map, Blueprint, Enum,
DataAsset) are the safe carriers.

Patch = splice inside Zen exports + export-map fixup
(SerialSize per export, SerialOffset shifts for later
exports); name map untouched; self-verify by re-parsing.
Container rebuild = all-stored blocks, chunks in original
uncompressed-offset order at 64K alignment, BLAKE3-20 metas
recomputed, directory index and hash-lookup table copied
verbatim. Ikisaw gate: 9,673/9,673 chunks byte-identical to
intended payloads; residual scan 0 unaccounted prose strings
with a planted-string control PASS.

Traps of record: the installed UnrealPak (UE 5.8) writes pak
version 12, which UE5.3–5.5-era runtimes reject at mount —
ini-level patch-paks need a version-matched writer. Cooked
UE textures have no estate decode route (texture-carried
text is UNREACHABLE-WITH-REASON until one lands), and font
bulk payloads may not carve into parseable sfnt — a font
verdict that cannot be discharged by cmap is recorded
UNVERIFIED, never passed by eye.

## 4. Verification

1. **Coverage:** `loc_coverage` — every inventory entry accounted
   (translated / draft / reviewed / missing, by carrier and
   scope); format-template integrity (`{0}` placeholders and TMP
   rich-text tags must match between source and target — a
   mismatch is a defect, not a warning); overflow flags (target
   length ratio over the stated threshold flags the entry for
   layout QA — overflow is the residual risk the font verdict
   leaves behind).
2. **QA playthrough checklist, built from the census:** one item
   per screen class the census found (proven list shape: title,
   monitor/ADV, detail, app screens, facility, popularity,
   applicants, events, save/load dialogs, graduation, contest) —
   the checklist is derived from §1's carriers, never from memory
   of "the usual screens".
3. **Workbook fix loop:** every QA finding fixes the workbook /
   translation file, never the game files; re-pack, re-check
   coverage, re-run the failed checklist items. Fixes landing in
   game files are route-B acts and need route-B's risk discipline.
4. **Report:** route taken, final coverage numbers by carrier,
   the gap statement if `allow_partial` was used, artifacts with
   hashes, and the open items (unmatched composed strings found
   in QA are added to the workbook or listed as known-missing —
   never left as tribal knowledge).

## Sources

- `~/workspace/papakatsu-english-20261211/REPORT.md` — worked
  assessment: carrier census method, volumes, font verdict
  method, routes A/B/C costed, route C work list, reinjection
  risks.
- `~/workspace/localization-tooling-20261211/RECORD.md` — the
  group-21 tool surface, human gates, engine fence, Tasks wiring,
  fathom cue intake (§1.2–§1.4, §2, §2.4).
- `~/workspace/research_notes/image-text-translation-research-20261212-0024/report.md`
  — image-text pipeline and runtime-overlay research; the image
  half lives in game-lang-translate-image-text.
- `tooling/waves-pipeline/TOOLING.md` (this skill's annex) — the
  waves pipeline of record for per-title translation legs:
  title_driver, per-engine runners, the cured `mt_phase`
  orchestrators, and the TM/termbase seed, folded from the
  translation-waves seat 2026-12-19 per the seat audit
  (`~/workspace/translation-waves-audit-20261219/AUDIT.md`).

## Guardrails

- Preconditions: a fathom extraction-close cue or a named title, and the carrier census run before any route is chosen.
- Forbidden: drafting before the glossary lock; shipping runtime-MT output as the deliverable; reinjecting assets where the texture-override route applies.
- Stop conditions: the font verdict fails (no cmap coverage for the target script) — the route stops and the verdict is reported, not routed around.
- Owner escalation: the human review gate and the final 'fully English' verdict are the Owner's / named reviewer's acts.

## Outputs

- Artefacts and homes: the XUnity pack assembled from reviewed lines only, the locked glossary, and the census + QA reports, all in the title workspace of record.
- Verification: census-driven QA over the packed build: every carrier class reconciled, reviewed-lines-only in the pack.
- Failure output: an unreviewed or untranslatable carrier is listed as a named residue — the title is not called fully English over it.
