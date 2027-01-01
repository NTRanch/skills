---
name: game-corpus-admit-ntr
description: >-
  Admit an item to the ntr corpus, or version its catalogue:
  Tier-P / Tier-I / Tier-X admission under _standards/ADMISSION.md,
  manifest + SHA-256 verification, Danbooru-vocabulary tags/ratings
  and structured captions, Hugging Face push preflight, struck-material
  quarantine, and catalogue versioning (current: catalogue v8, 601
  rows in _catalog/, derived-from-recorded-evidence only, prior
  version never written). Use when admitting, screening, cataloguing,
  or pushing NTRanch/ntr-corpus material. Not the doujin corpus
  (game-corpus-build-doujin) or video study corpus. Trigger keywords:
  ntr corpus, admit an item to the ntr corpus, Tier-P, catalogue v8,
  catq, corpus admission.
compatibility: >-
  Requires the NTRanch/ntr-corpus tree (primo mirror ~/.GH/NTRanch/ntr-corpus) and, for the push preflight, the Hugging Face route of record; usable by any coding agent that can read the standards under _standards/.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: business-ops
  content_label: adult
---

# NTR Corpus — admission and catalogue versioning

Repo of record: `NTRanch/ntr-corpus` (primo mirror `~/.GH/NTRanch/ntr-corpus`) — the multi-media corpus build tree (source of truth; HF mirrors the lanes). Lanes: `images/ animation/ video/ live2d/ 3d/ game-assets/ manga/`. Law: `_standards/ADMISSION.md` (IDEA-0079 criteria), `_standards/CORPUS-FACTORY.md`, `CORPUS-SPECS-C/H`, `EXPRESSIONS.md`, `KEEPERS.md`, `manifest-template.json`. Design of record is external: `ntranch-hf-20261022/CORPUS-DESIGN.md` (IDEA-0081). This skill references, not restates, `game-corpus-build-doujin` screening law where the two corpora share it — they are different corpora.

## Admission — Tier-P / Tier-I / Tier-X

An item enters a lane only when **ALL** hold (fail-closed):
1. **Tier P**: studio-original, or third-party with redistribution granted by the rights holder (not a scraper-written licence).
2. Manifest complete (`manifest-template.json`), SHA-256 recorded **and matching the file on disk**.
3. Fictional adults only; no real person depicted; consent legible in the work where the scene implies a dynamic.
4. Tags from the Danbooru vocabulary (pixai-tagger set); rating from the Danbooru rating taxonomy.
5. Structured caption present (state-of-dress inventory, visible body parts, camera, mood palette).

**Tier I** (internal-only) is indexed under `_internal-index/` and **never copied into a lane**. **Tier X** is rejected on sight. Struck material goes to dated `_struck-*` quarantine dirs — never silent deletion.

## Hugging Face push preflight (in addition to admission)
6. Name sweep: no personal names anywhere (studio attribution only). 7. Licence basis present for every item in the batch. 8. Target repo NFAA-tagged and gated (G1 agreement; G3 manual approval for training-ready bundles). 9. Post-push **logged-out verification**: NFAA interstitial shows; gated files not directly fetchable. 10. Batch reported with repo URL + verification results.

## Catalogue versioning

- The repo is unversioned; **the catalogue is versioned**: current is `_catalog/catalog-v8.jsonl`, **601 rows** (v7 preserved unchanged; changelogs `CATALOG-V7/V8-CHANGELOG.md`).
- **Never write the prior version.** A new version is a new file (`catalog-v<N+1>.jsonl`; next artefact would be v9 — not cut by this skill) built from the prior file read-only, through the `catq` tool in script mode against a working copy.
- **New fields are derived from recorded evidence only** — the row itself, its generation record, its spec/batch/decision records. Where no recorded evidence exists, the field stays absent: unknown is a value; nothing is guessed. (v8 precedent: exactly four fields added — `heroine`, `family`, `rating`, `pool` — with a per-row derivation table, derivation rules written *before* application, dry-run counts matching expected counts before any apply, and an independent validation pass: row count and id multiset identical, every prior field value unchanged.)
- Recorded words govern over inference wherever both exist (v8: recorded rating words over marker inference).
- Every version ships a changelog naming: base file + hash, output hash, fields added/changed, derivation rules, dry-run/apply counts, validation results, and judgment calls each with its evidence.
- **Census integrity:** filenames are data — enumeration of the corpus tree is NUL-delimited only, a filename never passes through an unquoted shell expansion, and where a count is a gate figure (a catalogue row count above all) it is reportable only after two mechanically independent enumerations agree (the fleet-census-reconcile driver or equivalent). A surprising count is a harness defect until reconciliation proves otherwise.

## Guardrails

- **Preconditions:** the item's manifest and SHA-256 are in hand, and the tier evidence is recorded before any admission step runs.
- **Forbidden:** admitting on a scraper-written licence, copying Tier I material into a lane, silently deleting struck material, or writing the prior catalogue version.
- **Stop conditions:** the manifest hash does not match the file on disk, or the tier evidence is missing — the item does not enter a lane and the gap is logged, not worked around.
- **Owner-escalation:** changing the admission tiers or the catalogue field-derivation rules is the Owner's act; a new catalogue version is cut only under the versioning rules above.

## Outputs

Admission records and catalogue artefacts inside the ntr-corpus tree: manifest + SHA-256 per admitted item, Danbooru-vocabulary tags and ratings, structured captions, and new catalogue versions as new files (`catalog-v<N+1>.jsonl`) with their changelogs. Verification: manifest hashes re-checked against the files on disk, and the logged-out Hugging Face check after any push. Failure output: the rejection or quarantine record (dated `_struck-*`), naming the failed condition — never a silent skip.
