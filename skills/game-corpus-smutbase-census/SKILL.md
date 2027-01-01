---
name: game-corpus-smutbase-census
description: >
  Census and dereference one SmutBase collection in two phases:
  a registry that is only a title/position index, then a
  per-project dereference that produces the verified record
  (files with sizes, licence string, downloads) keyed by a UUID
  copied character-for-character from the live listing href.
  Screening and tiering are computed locally afterwards, never
  taken from the source. Use when censusing or dereferencing
  the SmutBase "NSFW Blender" collection, correcting a registry
  UUID, or preparing a dereferenced record for local screening.
  Trigger keywords: smutbase, smutba.se, NSFW Blender
  collection, collection census, project dereference. Not for doujin-corpus screening or extraction, which game-corpus-build-doujin governs.
compatibility: >-
  Requires the smutbase census records (hatch ~/workspace/smutbase-census-20261102/) and, for acquired files, the custom.blender intake route on primo; usable by any coding agent that can run the two-phase census.
metadata:
  domain: research-and-evaluation
  content_label: adult
---

# SmutBase Census — census, dereference

NTRanch / adult lane. This is study-tier material. Working
home: `~/workspace/smutbase-census-20261102/`. Skill-first
per the estate doctrine (2026-10-21) — see §10.

This skill is the census/dereference discipline for this one
source. Screening and tier law lives in game-corpus-build-doujin;
this skill hands it verified records and does not restate its
gates. Methods and procedures only, in our words; no site
content is reproduced here.

## 1. When to use, when not

- Use for: the collection "NSFW Blender" by NawBr0 on
  smutba.se; building or repairing its registry; Phase 2
  dereference of its projects; logging UUID corrections.
- Not for: Strobe drop-box screening of files already in
  hand — that is game-title-screen-strobe-assets. Not for doujin
  listings — that is game-corpus-build-doujin. Not for downloads
  or acquisition: census and Phase 2 are read-only (§5).

## 2. Program shape — two phases, never merged

1. **Phase 1 — registry.** A title/position index of the live
   collection listing, keyed by `(page, pos)`: title, UUID as
   asserted by the listing href, uploader, views, published,
   updated, and `status` where the listing exposes one.
   The collection totals 419 entries over pages 1–17: 372
   live projects and 47 placeholders (awaiting moderation or
   hidden, taken down, or deleted — status string recorded,
   no project to dereference).
2. **Phase 2 — dereference.** One full record per live
   project (§4), produced by opening the project itself.
   Phase 2 is the only phase that produces evidence a screen
   may rely on; the registry alone settles nothing.

Batches follow page ranges under one protocol — batch 1
from page 1, then pages 6–11, then pages 12–17. This section
is the protocol, not a status log: run status, counts, and
corrections live in the census home, dated there. (At
writing, 2026-11-02 night: batch 1 had pages 1–2 complete —
50 verified records — with pages 3–5 in flight.)

**State of record — batch 3 deviation (added 2026-12-01 per
A-RUNG D7; origin_lane: ntranch · content_label: nsfw).**
Phase 2 batch 3 (pages 12–17, 124 linked entries) ran on
2026-11-03 by a **plain-HTTP cookie-jar CLI route** — a
deviation from §5's live-browser-only law, taken on the
commissioning instruction — and stopped at the probe: the
Anubis pass-challenge failed server-side (HTTP 500,
challenge store key not found), **0 of 124 entries
dereferenced**. The deviation and its failure are of record
here, not silent: §5's live-browser law stands unchanged,
and any future non-browser route needs its own commissioning
instruction naming it as a deviation. Run note:
`~/workspace/smutbase-census-20261102/phase2-batch3-runnote.md`.

## 3. The UUID law — the failure this skill exists to prevent

History, stated so it is never repeated:

- A first Phase 1 harvest **fabricated UUIDs** —
  sequential-pattern suffixes that looked plausible — and
  was rejected wholesale. None of it landed.
- A second harvest's UUIDs shared the first 8 hex characters
  with the live ones but diverged after: systematic suffix
  corruption. Eight corrections were found and patched in
  the first 50 dereferences alone.

Rules, no exceptions:

- A harvested UUID is an **unverified claim**, never a fact.
- Every UUID is copied character-for-character from the live
  `/project/<uuid>/` href for that title on that page. No
  UUID is reconstructed, completed, or pattern-filled.
- Phase 2 treats the **live listing hrefs as the only source
  of truth**. On any conflict the registry is wrong by
  definition; it is demoted to a title/position index.
- Every mismatch is logged as a correction pair: the old
  asserted value stays in-file before replacement, and the
  entry is tagged `uuid_corrected`.
- The collection is live and activity-sorted, so it drifts
  mid-census. Key records by UUID, never by `(page, pos)`
  alone; `(page, pos)` is snapshot metadata and will drift.

## 4. Phase 2 record shape

Per project, exactly these fields:

- `uuid` (verified per §3), `title`, `uploader`, `category`,
  `tags`, `desc`.
- `files[]`: each file's `name` and stated `size`.
- `licence`: the licence string as the project states it,
  recorded verbatim as evidence — never as a clearance (§7).
- `downloads`: the sidebar total where the project page
  shows one; `null` when that total is not visible. **Never**
  substitute a per-file figure, a sum, or an estimate.
- `notes`: anomalies only (a rendering ambiguity in a name,
  a project hosted off smutba.se and dereferenced at its
  actual host, and the like). Host per record is therefore
  not assumed uniform across the collection.

## 5. Access discipline

- smutba.se bot-walls non-browser agents (Anubis). All work
  runs in the **live browser**, in a **single working tab**
  only — new tabs get bot-checked.
- Read-only throughout census and Phase 2. **No downloads**
  in either stage.
- Age attestation, where the site asks, runs under the
  Owner's standing D-240 authorization.
- Any route that is blocked: stop and report. No
  circumvention, no mirrors substituted on its own initiative.

## 6. Fetch law — byte-exact or it did not arrive

General law, proven on the danbooru atlas and binding on
any later acquisition fetch connected with this census:

- `urllib` through the egress proxy silently truncates.
  It truncated the danbooru atlas 18/18 before a size check
  caught it; a completed transfer is not evidence of a
  complete file.
- Every fetch is verified **byte-exact** against the size
  the source states (for a dereferenced project, the
  `files[]` size in its Phase 2 record).
- On any mismatch: re-fetch with `curl`, with resume, and
  verify again. An unverified file is not an acquired file.

## 7. After dereference — screening and tiering are local

- Screening and tiering are computed locally, per work,
  never per source, under game-corpus-build-doujin law.
- The porter's claimed licence **never clears underlying
  IP**: a generous licence string on a project built on a
  third party's character or assets clears nothing beneath
  it. The string is recorded (§4); the determination is
  ours.
- Records therefore default to **Tier A — analysis only**.
  Any higher tier needs per-work rights evidence under the
  doujin-corpus ladder, with date and evidence.

## 8. The .blend intake census (acquired files only)

For a file actually acquired after local clearance, the
intake measurement is the Blender desk template at
`~/workspace/blender-desk-20261102/batch-01/intake-template/`,
driven through the custom.blender helper:

```text
python3 ~/workspace/custom-connectors/custom.blender/bin/blender_tools.py blend-census <primo-path>
```

- Canonical argv is the one in that connector's
  CONNECTOR.md; the underlying Blender run is `-Y` always
  (script auto-execution off).
- Census comes **before any other contact** with the file:
  no opening, rendering, or conversion precedes it.

## 9. Record discipline

- Partial coverage is reported as exact counts, never
  rounded into "done." Corrections, placeholders, and host
  anomalies stay in the records with their tags and notes;
  nothing is silently dropped to make a batch look clean.
- A batch is complete only when every live entry in its
  page range has a verified Phase 2 record or a logged
  reason it cannot have one.

## 10. MCP graduation

No server. Skill-first, server-on-evidence: a census and
dereference workflow needs no state, daemon, or multi-client
reach. Graduation is reconsidered only on demonstrated
enforcement need — a decide()-class gate that must hold
against callers, not merely a workflow that is run often.
Until then this skill is the authority for the source.

## Guardrails

- **Preconditions:** the page range and phase are named before the census runs, and Phase 1 (registry) and Phase 2 (dereference) are never merged.
- **Forbidden:** treating a listing as an acquired file, clearing a work by its claimed licence string, or contacting an acquired file before its .blend intake census.
- **Stop conditions:** a fetch is not byte-exact or a UUID cannot be reconciled — the entry is recorded with its anomaly and the batch is not reported complete over it.
- **Owner-escalation:** raising a record's tier beyond Tier A — analysis only — without per-work rights evidence under the doujin-corpus ladder is the Owner's act.

## Outputs

Phase 1 registry entries and Phase 2 dereference records in the census records home, one per live entry in the page range, with UUIDs reconciled. Verification: byte-exactness of every fetch and the batch-completeness rule in §9. Failure output: the anomaly record (correction, placeholder, or host anomaly, tagged and noted) — partial coverage is reported as exact counts, never as done.
