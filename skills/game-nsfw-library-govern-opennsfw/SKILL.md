---
name: game-nsfw-library-govern-opennsfw
description: >
  Govern the OpenNSFW audio library (SFX pack + voice pack) for the
  NTRanch/adult lane: the pack terms operationalized (attribution,
  no-repackaging, no AI likeness replication, per-file CC checks on
  Freesound-sourced files), the staged primo voice-pack tree and how
  to pull a clip from it into a project manifest, the ingest
  procedure and catalog schema for new packs, and the trigger +
  seed spec for graduating the library into an NTRanch MCP. Use
  when pulling OpenNSFW primitives for comped audio assembly or
  reaction-engine assets, ingesting an OpenNSFW pack, checking
  whether an adult SFX/voice clip may ship, or when the MCP build
  is commissioned. Trigger keywords: OpenNSFW, OpenNSFWSP, NSFW
  sound pack, voice pack, adult SFX library, audio primitives,
  per-file CC check, NTRanch audio. Do not use for SFW or Qompass-side audio work — this library is NTRanch lane only, and it is never registered in the ai.qompass registry or routed to Azoth.
compatibility: Requires primo with the staged OpenNSFW library trees of record under the primo XDG data home — both packs with their INDEX.tsv, terms PDFs, and attribution files present.
metadata:
  domain: governance
  content_label: adult
---

# OpenNSFW Library — NTRanch audio primitives

Adopted by the Owner 2026-10-26, from the adult-audio tooling
dossier (`~/workspace/adult-audio-research-20261026/TOOLING.md`
§1.3). Skill-first staging: this skill is the operating artifact.
The MCP is deliberately deferred — §6 is its seed spec, followed
when the graduation trigger fires.

## 1. What the library is, and the scope wall

The library is the OpenNSFW community project's two packs — an
**SFX pack** and a **voice pack** — produced by contributing sound
engineers and voice performers specifically so the material stays
usable in commercial works. It is the estate's zero-cost,
commercially clear source of adult audio primitives: breaths,
efforts, wet/foley sounds, vocal fragments — the raw material for
comped assembly and baked reaction audio, not finished scenes.

**Scope wall: NTRanch / adult lane only.** The library never
touches all-ages or Qompass-side work. Two reasons, both load-bearing:

- **Lane separation.** Adult-lane assets live in the NTRanch estate
  (repos, staging, registry) and nowhere else. This library is
  never registered in the ai.qompass registry, never routed to
  Azoth, and public artifacts carry studio attribution (Nice
  Thoughts Ranch) only.
- **License provenance discipline.** The packs are clear *because*
  their terms are tracked per pack and, for Freesound-sourced
  files, per file (§2). That discipline only survives if every
  pull flows through this skill's manifest procedure instead of
  ad-hoc copying.

Consumers, in order: (1) the voice-performance spike's route C
comped assembly; (2) the Torogao / Hands-On reaction engine's
baked assets; (3) future NTRanch titles.

## 2. The terms, operationalized

Governing texts are the packs' own terms PDFs — the voice terms
are staged inside the primo tree (§3); both terms PDFs are cited
with mirror URLs in TOOLING.md §1.3. Summary of the terms as read:

- Free for commercial AND noncommercial use, no royalties,
  worldwide, perpetual (voice pack read in full 2026-10-19).
- Editing / remixing / processing the clips is allowed; usable on
  any legally permitted medium, games included.
- **Attribution is a license condition**, not a courtesy.

### 2.1 Attribution string shape

Every project that uses a clip carries, in its shipped credits
and in its audio manifest, per file used:

- Voice pack: `OpenNSFW Voice Pack (@OpenNSFWSP)` plus the
  performer credit **as named in the folder/file metadata** for
  each clip used (performers are folder-named in the tree, which
  makes this mechanical).
- SFX pack: `@OpenNSFWSP` plus the contributing engineer credit
  where the pack names one.

The attribution travels with the file: a pull that doesn't land
its attribution line in the project's manifest (§3.3) is an
incomplete pull and does not ship.

### 2.2 No repackaging

Fetch is **for project use only**. Never redistribute the pack
itself — standalone, bundled, or as part of a mega-package — and
never mirror the staged trees to a public host. Embedding clips
in a finished game is the licensed use; the library itself is
not a product. This rule is also why the future MCP (§6) has no
bulk-export tool, ever.

### 2.3 No AI likeness replication

The voice pack carries an explicit flag — a file named
`NOT TO BE USED WITH VOICE GENERATION-AI-MACHINE LEARNING` sits
in the tree — and its terms bar using the audio to replicate a
performer's likeness via AI. Operationally: voice primitives are
**comping material** (selection, splicing, pitch/time/gain
shaping of the recordings themselves). They are never training
data, never a reference voice for synthesis aimed at the
performer, and never voice-cloning input directed at the
performer. Any use that would make a performer appear to say or
perform something they did not record is out, regardless of
tool.

**Owner amendment (D-975, 2026-11-04):** voice conversion with
an estate character as the TARGET voice — Prima is the ruled
case — is permitted using voice primitives as conversion input.
The terms bar replicating the performer's likeness and content
misconstruable as her performance; conversion toward an estate
character produces that character and is neither. The test for
any target: the target is an estate character, the output is
that character's voice, and nothing in the output presents as
or could be confused with the source performer's own
performance. Performer-directed cloning, training-data use, and
performer-presenting outputs remain barred without exception.

### 2.4 Per-file CC check (Freesound-sourced files)

The pack terms govern the pack; they do **not** launder the
individual Creative Commons licences on the Freesound
distribution, which vary by upload. For any file sourced via
Freesound:

1. At ingest, capture into the file's catalog row (§5): the
   per-file CC licence, the author, and the source URL.
2. A file without a captured per-file licence is **UNDETERMINED**
   and cannot ship — it may be staged and catalogued, but no
   project pull may take it. Fail closed; unclear terms are never
   rounded up to clear.
3. NC (noncommercial) or ND (no-derivatives) per-file terms fail
   the library's use (commercial games; editing is core use) —
   mark the row NOT CLEARED and exclude it from pulls.

## 3. The staged primo library trees — verified state

Verified firsthand 2026-10-26 (this skill's writing); re-measured
2026-12-01 (validation lane V3, re-confirmed by fix lane F11).

- ~~**Path (primo):**
  `~/.local/share/strobe-trials/strobe-trials/screened/opennsfw-va/`
  — 7,584 mp3 clips, 7,683 files total, 5.9 GiB~~ — **struck
  2026-12-01 (V3/F11): that path no longer exists on primo.**
  The library now sits in the §5 staging shape under
  `~/.local/share/ntranch/audio-library/nsfw/`, with **both**
  packs present:
  - **Voice pack:** `opennsfw-va-wav/` — 7,691 files, 11 GiB,
    `INDEX.tsv` + `ATTRIBUTION.txt` + `TERMS-voice-pack.pdf`
    present (WAV staging of the voice pack).
  - **SFX pack:** `opennsfw-sfx/` — 32,295 files, 15 GiB,
    `INDEX.tsv`, `TERMS-sfx-pack.pdf`, and `catalog_stats.json`
    present (see the §5 correction: the SFX pack **is** staged).
- **INDEX.tsv (both packs):** ~~predates the §5 catalog
  schema: no sha256, duration, or per-file licence columns~~ —
  **corrected 2026-12-04:** both packs' INDEX.tsv files carry
  the full 12-column §5 schema (the 2026-11-04 re-ingest
  backfilled them): all 39,630 rows sha256-populated, licence
  uniformly pack-level (CC BY 4.0 per each pack's terms PDF),
  zero UNDETERMINED rows; performer/contributor credit and
  the §2.1 attribution line are per-row columns. **The torori
  library lane is populated from these indexes** — see §6.
- Treat the staged trees as sole staged copies. Do not delete
  or restructure them casually.

### 3.1 Pulling a clip into a project

1. Find candidates in `INDEX.tsv` (path names carry performer,
   category, and intensity — e.g. `Female/<Performer>/Breathing/
   panting/1-low intensity/…`).
2. **Copy** the file into the project's audio staging area. Never
   move it out of the tree, and never hardlink out — the project
   must own a copy it can process without touching the library.
3. Add a manifest entry in the project recording: library path,
   project path, pack credit + performer credit (§2.1), and the
   pack licence. The shipped credits are generated from these
   entries.
4. **Silence rule:** auditioning is files-only, silent QC
   (waveform / loudness / metrics). Nothing is played aloud on
   any machine unless the Owner expressly presses play.

## 4. Consumers' pull order

Route C (comped assembly) pulls first, against the reaction
profile's phases and grades — fragments are comping material
under §2.3. The reaction engine pulls second, baking selected
primitives into shipped assets through the same manifest
procedure. A second consumer actively pulling is also one of the
§6 graduation signals.

## 5. Ingest procedure — SFX pack and future packs

1. **Acquire from the project's own hub** (https://opennsfw.carrd.co/).
   The hub is JS-rendered; the assumed routes, per the dossier,
   are the hub's outbound download links and the Freesound
   distribution. Capture the *actual* link list at ingest time
   into the pack's staging notes — never ingest from an assumed
   or remembered URL.
2. **Per-file licence capture before cataloguing.** For hub/direct
   files, the pack terms PDF (staged with the pack) governs. For
   Freesound-sourced files, run §2.4 per file.
3. **Catalogue:** one `INDEX.tsv` row per file, columns:
   `file · pack · category · tags · duration_sec · intensity ·
   license · license_source_url · author_credit ·
   attribution_line · source_url · sha256`.
   A row that cannot be completed is marked UNDETERMINED (§2.4).
4. **Stage** under primo
   `~/.local/share/ntranch/audio-library/<pack>/` (XDG rule),
   with the pack's terms PDF and an `ATTRIBUTION.txt` in the
   pack root, mirroring the voice tree's shape.
5. **Nothing enters a project except through a manifest entry**
   (§3.1 steps 2–3). UNDETERMINED and NOT CLEARED rows are
   excluded from pulls.

~~The SFX pack is not yet ingested; its ingest is the first job
run under this section.~~ — **struck 2026-12-01 (V3, re-confirmed
F11):** the SFX pack **is staged** in the §5 staging shape at
`~/.local/share/ntranch/audio-library/nsfw/opennsfw-sfx/`
(32,295 files, 15 GiB, `INDEX.tsv` + `TERMS-sfx-pack.pdf` +
`catalog_stats.json` present), alongside the voice pack at
`opennsfw-va-wav/` (7,691 files, 11 GiB). Staging is the measured
state; it is not a claim that the torori MCP library INDEX rows
are populated (live `torori_status` in V3 reported
`library_rows 0` in the repo data dir). **Superseded
2026-12-04:** the rows are populated — see §6, Library ingest.

## 6. Graduation trigger → the NTRanch MCP — LANDED

**Name (Owner-ruled 2026-10-26): `torori`** — とろり, thick / melty /
slow-dripping; crate name verified unregistered on crates.io at
ruling time (checked 2026-10-26; a registry 404 is not a reservation,
so the build publishes early in its first session to hold the name).

**Status (updated 2026-11-01): the trigger fired and the MCP is
built and landed** — NTRanch/torori, landed 2026-10-28 (D-205) at
`9dc3540`; `main` stands at `bda4028`. Registry record
`io.github.ntranch/torori` (server.json written; registry publish
pending re-auth). torori owns all estate audio (D-144/D-145): this
library's catalogue lane, deterministic DSP SFX, the Route C comp
lane, and the Qwen3-TTS voice lane. The seed sketch below is
superseded by the landed surface; the discipline in it (licence
gate, attribution with every fetch, no bulk export) carried into
the build.

**Voice registry (updated 2026-12-01 — supersedes the
registry-pending framing above for voices):** torori is now the
home of the estate voice registry, in the **`voice-record/1`**
format — field-strict canonical JSON (sorted keys, compact
separators; non-canonical bytes refuse), one record per identity
joining spec → direction → reference → second engine + embedding
→ admission state, with a freeze hash (sha256 of the record's
canonical bytes). Ingest verb: **`torori ingest-voice-records`**.
Admission states are ordered **Designed < Anchored <
EarAdmitted**; the admission law at ingest refuses laundering —
`EarAdmitted` requires evidence in a form the lane cannot mint
(a decision id or an Owner-ear citation), an admitted direction,
and an admitted reference, and every cited artefact is re-hashed
when a packs root is supplied. Registry state **of record**:
**21 identities, all EarAdmitted as of 2026-12-01** (the admitted
record set in `~/workspace/voice-registry-20261201/records-admitted/`,
which ingests cleanly — V3, 2026-12-01). **That is not the primo
deployed surface:** primo torori `data/voices/` holds **19**
records at `designed` (no sable.json, no solenne.json;
`torori_status` reports `voice_identities: 19`) — the admitted
landing into the primo data dir is pending (F11, 2026-12-01;
landing is a live-state act, not done by the skill lanes).
The 21 of record include
the provisional-flag discipline — Solenne is **EarAdmitted
PROVISIONAL** (Owner, 2026-12-01: "lets go with this voice for
now I may come back to it"; the flag falls only by a fresh Owner
act — a confirming lock or a swap) and Sable, admitted
2026-12-01 ("that works for sable"). Record of record:
`~/workspace/voice-registry-20261201/RECORD.md` (Sable/Solenne
detail: `~/workspace/fleet-buildout-20261201/SABLE-VOICE-RECORD.md`,
`SOLENNE-VOICE-RECORD.md`).

- **Home and registry:** an NTRanch MCP, local, in the NTRanch
  estate only. Never in the ai.qompass registry.
- **Data contract:** the §5 catalog schema.
- **Landed tool surface (19 `torori_*` tools):** catalogue —
  `torori_catalogue_search`, `torori_catalogue_get`,
  `torori_catalogue_stats`, `torori_catalogue_transition`;
  library — `torori_library_search`, `torori_library_fetch`,
  `torori_library_ingest`, `torori_library_manifest`; bundles —
  `torori_bundle_ingest`, `torori_bundle_list`,
  `torori_bundle_validate`; pairs — `torori_pair_list`,
  `torori_pair_validate`; comp/SFX — `torori_comp_assemble`,
  `torori_sfx_render`; voice — `torori_voice_generate`,
  `torori_voice_list`, `torori_voice_qc`; status —
  `torori_status`. **No bulk-export or pack-download tool,
  ever** (§2.2) — that rule held.
- **Build discipline, as built:** the estate MCP style and
  contract-testing skills governed the build; the gate logic
  (licence state machine: CLEARED / UNDETERMINED / NOT CLEARED)
  is a pure decide()-class function with adversarial tests, in
  the Lovense MCP's pattern.
- **Library ingest (2026-12-04):** the lane's catalogue rows
  are populated — **39,630 rows** (Voice Pack 7,681 + SFX Pack
  31,949, all CLEARED), ingested from the packs' INDEX.tsv
  files via `library::ingest_index_tsv` behind the maintenance
  verb `torori ingest-library-index --tree <pack-dir>` (torori
  commit `b178fd4`; re-ingest replaces a pack's rows, licence
  state classified per row, never rounded up). `torori_status`
  read-back reports `library_rows: 39630` on the new build and
  on the deployed 2026-12-01 binary alike (shared state root,
  no redeploy needed), and search/fetch/manifest controls pass
  with the INDEX attribution lines intact — pulls now run
  through the lane as this section intended. Evidence: torori
  `UTILIZATION.md`, "Library ingest — 2026-12-04".

## 7. Hard rules recap

- NTRanch/adult lane only; never the ai.qompass registry; never
  Azoth. Studio attribution in public artifacts.
- Attribution is a license condition — it ships with every pull.
- No repackaging or redistribution of the packs, in any form.
- Voice clips are comping material — never AI training data,
  never performer-directed cloning/conversion; conversion
  toward an estate character (Prima, D-975) is permitted per
  the §2.3 amendment and its test.
- Uncaptured per-file licence = UNDETERMINED = cannot ship.
- Audio is handled silently; the Owner's ear, on files he plays
  himself, is the only audition gate.

## Guardrails

- Preconditions: the pack and file are identified in the staged tree's INDEX.tsv, and the file's licence state is CLEARED before any pull.
- Forbidden: repackaging or redistributing the packs in any form; AI training, performer-directed cloning, or likeness replication from voice clips; pulling an UNDETERMINED or NOT CLEARED file; moving or hardlinking a file out of the library tree.
- Stop conditions: a file's per-file licence is uncaptured or NC/ND — the pull stops for that file and the row stays excluded.
- Owner escalation: graduating the library into the torori MCP surface beyond the landed build, or any change to the pack terms as operationalized, is the Owner's act; audition verdicts are the Owner's ear only.

## Outputs

- Artefacts and homes: the pulled clip as a project-owned copy in the project's audio staging area, with its manifest entry (library path, project path, pack and performer credit, licence) and the attribution line that ships in the credits.
- Verification: the manifest entry is complete per file used and the INDEX row's licence state is CLEARED — an incomplete pull does not ship.
- Failure output: an excluded or incomplete pull is recorded with its licence state and reason — the clip is not used.
