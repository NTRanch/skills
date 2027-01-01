---
name: game-nsfw-voice-build-voice-pipeline
description: >-
  Build and admit a cast member's voice end to end: author the direction
  from canon (VOICE-SPECS entry, or a pack-carried brief where no entry
  exists), generate the lock pack (Qwen3-TTS VoiceDesign primary +
  ZONOS3-Mini clone set), assemble the hash-verified ear-pass pack, take
  the Owner's ear admission, and ingest a field-strict voice-record/1
  record into the torori registry under the admission law
  Designed < Anchored < EarAdmitted — with provisional flags carried
  everywhere and any swap treated as a fresh admission (Aria discipline).
  Use when building a voice pack, running an ear pass, admitting or
  swapping a voice, or ingesting voice records into torori. Trigger
  keywords: voice pack, ear pass, voice-record/1, voice ingest,
  EarAdmitted, Anchored, Designed, provisional voice, voice lock,
  torori voice registry. Do not use for SFW product voices or for staging an admitted voice — staging is the vocalization companion skill; this pipeline locks and admits.
compatibility: Requires the estate workspace on hatch — the girl-voices pack home and voice-registry of record, the Qwen3-TTS VoiceDesign and ZONOS3-Mini routes, and the torori registry the voice-record/1 ingest lands in.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: art-and-media
  content_label: adult
---

# Voice Pipeline — pack build → ear pass → voice-record/1 ingest

The estate's voice workflow of record, as run for all 21 registry
identities (voice-registry-20261201). The registry torogao-author's
shippable-build voice gate reads is populated only through this
pipeline: no lane admits a voice, and no admission exists that is not
written into a `voice-record/1` record with its evidence cited.

**Audio Silence Rule governs throughout:** files only, hashes and
metadata only; nothing is played by any lane. Synthesis runs only
against the null/dummy sink posture (file-only synthesis that opens
no playback device may proceed per the 2026-11-29 refinement; record
the sink check in the lane home either way).

## 1. Canon pin before authoring

- The girl's foundry spec of record (primo fleet home) — re-hash
  firsthand; the hash is the pin.
- Her keeper portrait (governing canon for characteristics).
- A sibling pack's manifest as the format pin (the method of record
  is the sibling packs; diff the current pattern against a recent
  sibling before authoring — Sable's lane diffed Solenne's scripts
  against Maren's manifest).
- `girl-voices-20261126/VOICE-SPECS.md` — the direction source where
  an entry exists.

## 2. Direction — authored from canon, marked as authored

- If VOICE-SPECS carries her entry, the direction is that entry.
- If it does not (Sable, Solenne, Wrenna at their build dates), the
  direction is **authored** from canon sources — party personality
  of record, keeper-portrait-evidenced expression defaults, role
  register, and cross-references inside other girls' spec entries
  (Solenne's register is anchored by Umbra's entry: "Solenne's
  register with the vow taken out of it" — Solenne is that register
  with the vow *in* it) — and is marked authored everywhere it
  appears. Authored age colour is labelled authored colour; no
  canon source is claimed to state what it does not state.
- The design brief text is part of the lock: it is hashed into the
  record's spec field (see §6). Where no VOICE-SPECS entry exists,
  the brief lives in the pack and the record cites the pack's
  `audio/qwen/manifest.json` design brief, hashed — the Wrenna
  misplaced-spec pattern, named as misplaced in the record itself.

## 3. Pack build (lock-pack layout)

Pack home: `~/workspace/girl-voices-20261126/locks/<girl>/`, layout
identical to the sibling packs:

- `MANIFEST.md`, `AUDITION-SHEET.md`
- `generate_qwen_lock.py`, `generate_zonos_lock.py` (in the pack,
  sha256 recorded; staged to primo via stdin, never a heredoc —
  the primo heredoc $-mangling trap)
- `audio/qwen/` — 9 WAVs + `manifest.json`
- `audio/zonos/` — 9 WAVs + `emb.npy` + `manifest.json`

**Line set (pack standard):** lines 1–6 authored per girl in the
standard roles (Identity / Presenter / Doctrine / Warm / Wry /
Soft-close); lines 7–9 are the shared audition lines verbatim
(neutral / warm / intense) so the ear compares voices, not writing.
Line 1 is the registry reference position.

**Engines of record (publish-clear only):**

- Primary: `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`, snapshot
  `5ecdb67327fd37bb2e042aab12ff7391903235d3`, bf16, seed 42
  re-seeded before every line, lock sampling passed explicitly.
- Second: `Zyphra/ZONOS3-Mini` (Apache-2.0), native ggml CLI,
  CPU backend; speaker embedding extracted once from the Qwen
  line-1 render, reused for lines 2–9; seed 42.
- No new engine is introduced by a pack lane. (Dia-1.6B /
  Chatterbox status is an Owner walk item, not a lane choice.)

**Determinism, honestly:** TTS sampling is not bit-deterministic
across runs; the manifest sha256 of the rendered files is the
artefact of record, and admission binds to those hashes, not to
the script. QA is silent measurement only: format, durations,
peaks, no clipping, no dead air — every artefact re-hashed against
both manifests after transfer (19/19 byte-identical is the bar).

Status at build time is **Designed candidate** in every pack
document. No admission is claimed anywhere before the ear acts.

## 4. Ear-pass pack assembly

- One file per heroine: a **byte-identical copy** of her registry
  reference (the Qwen line-1 render), hash-verified against the
  registry record before and after copying. Nothing is generated,
  re-rendered, or played in the pack's making.
- Numbering is the listening order: EarAdmitted anchors first (the
  calibration standard), then Anchored, then Designed
  alphabetically. The numbering is a listening order, not a closed
  set — a late pack slots in as the next number (Solenne as #20).
- The INDEX names each file's heroine, admission state, duration,
  and reference sha256, and names absences as absences (a girl with
  no pack is a census result, not an omission to fill silently).

## 5. Owner ear admission

Admission is the Owner's ear and no one else's. The verdict is
recorded verbatim, with date and the reference hash it admits —
the pack's Qwen line-1 sha256. A bulk verdict ("those voices are
accepted", 2026-12-01) admits each presented reference on its
INDEX hash. An admission of a voice record makes no other pipeline
claim (Yui's admission is a voice-record admission only; her §3
hold is unchanged).

## 6. voice-record/1 ingest (torori)

One record per heroine joining: spec (freeze-hashed VOICE-SPECS
section, or the pack brief per §2) → direction (admitted/candidate
+ evidence) → reference (file, sha256, engine + snapshot —
measured) → second engine + embedding → admission state in
torori's vocabulary.

- **Format:** field-strict canonical JSON (sorted keys, compact
  separators; non-canonical bytes refuse). Freeze hash = sha256 of
  the record's canonical bytes, cited in
  `data/voices/records-index.json`.
- **Verb:** `torori ingest-voice-records --records <dir>
  --packs-root <dir> --out <dir>` — writes `identities.ron`,
  `records-index.json`, `registry-snapshot.ron`. When a packs root
  is supplied, every cited artefact is re-hashed; mismatch or
  absence refuses (`voice_record_verify`).
- **Admission law at ingest (the anti-laundering spine):**
  `EarAdmitted` requires evidence in a form the lane cannot mint
  (a decision id, or a citation of an Owner-ear record), an
  admitted direction, and an admitted reference. `Anchored`
  requires an admitted direction + a present candidate reference.
  An admitted direction with a reference at `Designed` refuses as
  inconsistent.
- Before landing, compare the candidate record set blob-for-blob
  against live torori main (serialization: another lane's landing
  may intervene; nothing of theirs is overwritten).
- **Registry of record ≠ primo deployed surface (measured
  2026-12-01, V3/F11):** the registry of record carries **21
  identities, all EarAdmitted** (the admitted record set in
  `~/workspace/voice-registry-20261201/records-admitted/`, which
  ingests cleanly through the verb above). Primo torori
  `data/voices/` holds only **19** records, all at
  `lock_state: designed` in its `records-index.json` (no
  sable.json, no solenne.json; live `torori_status` reports
  `voice_identities: 19`). The "21 registry identities" this
  pipeline has run for is the registry-of-record claim, **not**
  a claim about what the primo data dir currently serves; the
  admitted landing into that data dir is pending and is a
  live-state act outside the skill lanes.

## 7. Provisional-flag discipline

A provisional admission is recorded as provisional **everywhere**:
the record's admission and direction evidence (verbatim quote,
date, and an explicit note that the Owner goes with this voice for
now and reserves revisiting), the registry record's own section,
the pack documents (rule-13 strikes), and the fleet census cell
(`EarAdmitted (PROVISIONAL)`). It is never smoothed into a full
lock. The flag falls only by a fresh Owner act — a confirming lock
or a swap. (Instance of record: Solenne, 2026-12-01, "lets go with
this voice for now I may come back to it", freeze `21fa0e9f…`.)

**Aria discipline:** any swap of an admitted reference = a fresh
Owner admission. There is no lane-level substitution.

## 8. Gates (verifier clause — every gate ships its control)

- Planted CANDIDATE-as-ADMITTED refused: an EarAdmitted claim with
  null evidence refuses (`forged_admission_refuses`) — TRIPPED.
- Planted hash tamper refused by name: one digit flipped in a
  cited reference hash → `voice_record_verify` sha256 mismatch,
  no output written — TRIPPED. Aim the flip at the reference field
  of record, not at a prose citation copy (the Solenne lane's
  first attempt flipped the evidence citation and the ingest
  correctly passed — the citation is prose, not the citation of
  record).
- Twin-run: ingest twice; `identities.ron`, `records-index.json`,
  `registry-snapshot.ron` byte-identical.
- Gate-behaviour proof: bindings against the real snapshot pass
  for EarAdmitted identities and refuse `TG-AUTH-VOICE-UNADMITTED`
  for Anchored/Designed ones.
- Read-back of any landed tree byte-identical before the landing
  is reported.

## 9. Hand-off

- [ ] Pack in the sibling tree/format, status honest in every
      document.
- [ ] Ear-pass file delivered (byte-identical, hash-verified).
- [ ] Record authored + ingested; registry outputs regenerated.
- [ ] Rule-13 strikes: pack status lines, build record, and fleet
      census cell struck/updated in the same act as the admission.
- [ ] HF/LFS backup of the pack to
      `NiceThoughtsRanch/ntranch-game-assets` — a push; named
      follow-on when outside the lane's scope, never silently
      dropped.

## 10. Staging surface (companion — where an admitted voice is used)

This pipeline locks and admits the voice; how that voice is
**staged** in a scene — the S0→S4 stage scale, the `vox.*`
catalogue's stage coverage, the vocal-profile parameter table
and its stage travel, the render protocol for library entries,
and the SFX stage curves + layering law — is the companion
surface landed 2026-12-04 in `game-nsfw-face-specify-nsfw-face-states`,
`references/VOCALIZATION-STAGING.md`, from the sources of
record `~/workspace/torogao-vocalization-20261127/TAXONOMY.md`,
`TAXONOMY-SFX.md`, and `TUNING.md`. A pack lane rendering a
vocalization library follows that file's render protocol
(§5 there), which is this pipeline's lock discipline extended
per entry.

## Sources of record

`~/workspace/voice-registry-20261201/RECORD.md` (format, admission
law, gates, the 19→21 identity landings, Sable + Solenne
admissions) · `~/workspace/voice-ear-pass-20261201/INDEX.md` (pack
assembly + ear-pass result) ·
`~/workspace/fleet-buildout-20261201/SABLE-VOICE-RECORD.md` +
`SOLENNE-VOICE-RECORD.md` (authored-direction pattern, engine pin,
line set) · `~/workspace/girl-voices-20261126/` (VOICE-SPECS.md,
locks/ pack layout).

## Guardrails

- Preconditions: the direction is pinned to canon before authoring (a VOICE-SPECS entry, or a pack-carried brief where no entry exists, marked authored), and the character is an established adult under the determinations of record.
- Forbidden: admitting a voice past the Owner's ear; treating a swap as anything but a fresh admission (Aria discipline); dropping a provisional flag anywhere the record travels; ingesting a record that is not field-strict voice-record/1.
- Stop conditions: the ear-pass pack is not hash-verified, or a record fails the field-strict ingest — admission halts at its current Designed / Anchored state and says so.
- Owner escalation: ear admission itself, any swap admission, and retiring a locked voice of record are the Owner's acts (the Owner's ear admits).

## Outputs

- Artefacts and homes: the lock pack (Qwen3-TTS + ZONOS sets with manifests), the hash-verified ear-pass pack, and the ingested voice-record/1 record with its admission state and provisional flags, in the pack home and registry of record.
- Verification: pack hashes verify, the record ingests field-strict, and the admission state reads back from the registry (Designed < Anchored < EarAdmitted) with flags carried.
- Failure output: a failed gate is recorded at the state it stopped at — the voice is not described as admitted past the gate it passed.
