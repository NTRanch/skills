---
name: game-nsfw-image-generate-anime-avatars
description: >-
  NSFW sibling of media-image-generate-anime-avatars: anime-style avatars,
  portraits, and character sheets for ADULT characters of the NSFW corpus
  programme — canon game characters and estate-original adult characters —
  generated on estate-local routes only (wai txt2img origination, iris
  face/eyes, primo-local Qwen edit), under canon identity lock: the keeper
  portrait governs, identity is locked at intake, and a character is
  generated only where adult status is established. NTRanch tree and repos
  only. Use for adult-character avatar/portrait/sheet work in the corpus
  programme; the SFW procedure (routes, style families, gates) is the
  sibling skill's, this one carries the canon and §3 law that differs.
  Trigger keywords: nsfw avatar, adult character portrait, canon character
  sheet, corpus character avatar. Do not use for SFW avatars — the SFW sibling (media-image-generate-anime-avatars) carries those; this skill is the NSFW-lane canon and §3 layer only.
compatibility: Requires the estate workspace on hatch and the estate-local generation routes of record (wai txt2img origination, iris face/eyes, primo-local Qwen edit) via the SFW sibling skill's procedure; NTRanch tree only.
metadata:
  category: image-generation
  content_label: nsfw
---

# Anime avatars, NSFW — canon characters, adults only, local routes

This is the NSFW application of the estate's anime-avatar procedure. The
mechanics — routes of record, anchor-first identity lock, style families,
sheet workflow, gates — are the SFW sibling's
(`media-image-generate-anime-avatars`, qompassai tree) and are not
restated here. This skill carries what changes under the NSFW lane law:
whose faces may be generated, and under what canon discipline.

## 0. Lane and provenance

- `content_label = nsfw`. NTRanch tree and repos ONLY (Bloch lane law);
  never cross-posted to qompassai surfaces.
- Adapted alongside the SFW sibling from the capability scope of
  eachlabs/skills `anime-avatar-generation` (MIT per the source repo's
  package.json; intake 2026-12-23, hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 1). The
  source's paid hosted API route was removed under the Owner's
  2026-12-23 free/local substitution rule; the working routes are the
  estate-local stack named in the sibling skill. No hosted route exists
  in this skill.

## 1. The §3 boundary (in force for every generation)

- **Adults only.** A character is generated under this skill only where
  adult status is established by the determination of record for their
  title or, for estate-original characters, by their canon record
  (explicitly adult at creation). Unestablished adult status fails
  closed: no generation, no exceptions argued at the prompt.
- **Excluded material stays excluded.** Titles and characters excluded
  by a §3 determination are out of this skill entirely, whatever the
  ask.
- **School coding is not a shortcut either way.** A school-coded setting
  does not by itself exclude a character whose adult status is
  established; it never *establishes* anything either. The determination
  of record governs, not the costume.

## 2. Canon identity law

- **The keeper portrait governs canon.** Where a canon character has a
  keeper portrait, that portrait is the identity anchor of record; the
  anchor-first lock of the sibling skill binds to it, not to a fresh
  generation.
- **Identity locked at intake.** A corpus character enters generation
  work through their intake record (keeper anchor, hashes, canon
  facts). Generation outside an intake record is refused.
- **Two canonical models per character** where the estate's character
  canon calls for them; the avatar/sheet set derives from the canon
  models, never invents a third face.
- **Expression is whole-body.** Avatar crops are the exception by
  framing; any sheet view or portrait that carries an expression
  carries its body component with it (estate character canon).

## 3. What this skill adds over the sibling

- **Corpus character sheets** for scene work: the sheet workflow of the
  sibling, bound to the canon anchor, feeding the NSFW scene-animation
  programme (see `game-nsfw-animation-produce-anime-scenes`).
- **Mature proportion language** for adult avatars: the adult registers
  of the cel proportion tables (seinen/adult registers), never the
  minor-coded registers. A request that pushes an adult character's
  avatar toward a minor-coded register is refused and the refusal is
  recorded.
- **Photo-restyle is out of scope here.** The sibling's photo-to-anime
  route applies to real people's own/consented photos in the SFW lane;
  real-person restyle is never an NSFW-lane operation.

## 4. Gates (in addition to the sibling's)

- **Determination gate:** the character's §3 determination of record is
  cited in the generation record before the first image. No citation,
  no generation.
- **Canon gate:** the anchor used is the keeper/intake anchor (hash
  match), not a lookalike regeneration.
- **Lane gate:** outputs land in NTRanch homes only; an output found on
  a qompassai surface is a lane-law incident, reported, not quietly
  moved.

## 5. Refusals — named failure modes

- **Unestablished adult status** — fails closed (§1).
- **Excluded title/character material** — refused outright.
- **Off-canon face** — generation that departs from the keeper anchor
  without an Owner re-approval of the anchor itself.
- **Minor-coded register for an adult character's NSFW avatar** — §3.
- **Any hosted generation route** — the sibling's refusal stands here
  unchanged.

## Guardrails

- Preconditions: the character's §3 determination of record is cited and the keeper/intake anchor is hash-identified before any generation.
- Forbidden: generating a character whose adult status is unestablished or who is excluded by a §3 determination; replacing the keeper anchor with a lookalike regeneration; minor-coded registers for an adult character's NSFW avatar; any hosted or paid generation route; real-person photo restyle.
- Stop conditions: the determination or canon gate cannot be satisfied — no generation runs, and the refusal is recorded.
- Owner escalation: anchor re-approval, new §3 determinations, and the judged-size eye verdict are the Owner's acts.

## Outputs

- Artefacts and homes: the avatar/portrait/character-sheet set for the established adult character, derived from the keeper anchor, in the commissioning production's NTRanch staging home, with the generation record (determination citation, anchor hash, route, seed/parameters).
- Verification: the determination gate and canon gate of §4 — determination cited, anchor hash-matched — plus the Owner's eye at judged size.
- Failure output: a refusal or gate miss is recorded with its named reason (the §5 failure modes) — no image ships on a failed gate.
