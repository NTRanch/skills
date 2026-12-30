---
name: game-re-credit-held-sfx-ledger-handle
description: >-
  Handle a credit-held sound-effects set in a game holding: when a title's
  CREDITS.txt (or equivalent) is an attribution ledger for third-party sounds
  (e.g. freesound.org sounds enumerated by author and sound ID), the audio set
  is credit-held — enumerate it headers-only (file counts by directory,
  ffprobe codec / duration metadata), record the ledger itself as a census
  artefact, and ingest ZERO audio payloads into any seat copy, build, dataset
  or fleet home. Ingestion is a separate Owner ruling, never a lane decision;
  the mechanism is recorded from call sites, not from the audio. Use whenever
  a holding's credits name third-party sound authors, or an RE lane is tempted
  to copy an audio tree "for completeness". Trigger keywords: credit-held,
  freesound, CREDITS.txt, attribution ledger, SFX held, 0 ingested. Do not use
  where a holding's credits name no third-party sound authors — the hold turns
  on third-party attribution; an all-in-house set follows the ordinary audio
  census route.
compatibility: Requires ffprobe for the headers-only enumeration and read access to the holding in place; no audio payload is copied to any seat, build, dataset, or fleet home under this skill.
metadata:
  origin_lane: pixelart-mental-revenge-20261220
  content_label: nsfw
---

# Credit-held SFX ledger handling

Proven on Mental Revenge (2026-12-20): `www/CREDITS.txt` is a
freesound.org attribution ledger (Dredile, szegvari, ZHRØ,
ImATaco, DaveJf, Muyo5438, Alivvie, Prime45, levelclearer,
Drumartist, BaDoink ×13, …). The set — 315 OGG (bgm 45 / bgs 10 /
me 18 / se 218 / voice 24) — was enumerated headers-only and HELD:
0 ingested, across both the 2026-12-06 cleanroom record and the
2026-12-20 full-RE lane.

## Rules

1. **Detect**: read CREDITS.txt / credits / licence files before
   touching `audio/`. Third-party author attribution for sounds
   = credit-held, regardless of the game's own licence posture.
2. **Enumerate, don't copy**: counts by subdirectory, ffprobe
   metadata (codec, sample rate, channels, duration) in place.
   No payload bytes enter the seat copy, the build, or any
   dataset. Seat copies exclude `audio/` explicitly and the
   exclusion count reconciles against the file census.
3. **Mechanism from call sites**: voice/SFX channel behaviour is
   recovered from plugin commands in event data (e.g. SimpleVoice
   SV_PLAY_LOOP_VOICE ×154 / SV_STOP_VOICE ×57) — names and
   parameters, never the clips.
4. **Record the hold in every census** that touches the title:
   set size, ledger path, "HELD — 0 ingested", and the unblocking
   act (a separate named Owner ruling).
5. **Never** let a completeness claim silently absorb the set:
   the closure census carries the hold as its own line, not as
   an extraction failure and not as extracted.

## Guardrails

- Preconditions: the holding's CREDITS.txt (or equivalent licence files) have been read before audio/ is touched, and the census it feeds is named.
- Forbidden: ingesting any audio payload from a credit-held set; letting a completeness claim silently absorb the set; recovering the mechanism from the clips instead of from call sites.
- Stop conditions: attribution is ambiguous — the set is treated as credit-held until the ledger reading resolves; enumeration stays headers-only.
- Owner escalation: ingestion of a credit-held set is a separate named Owner ruling, never a lane decision.

## Outputs

- Artefacts and homes: the census artefact: the ledger itself, file counts by directory, and ffprobe codec/duration metadata, with the hold recorded in every census that touches the title (set size, ledger path, HELD — 0 ingested).
- Verification: the exclusion count in any seat copy reconciles against the file census, and the mechanism record cites call-site counts, not clips.
- Failure output: a census that cannot reconcile its exclusion count carries the hold as an open line — the set is never recorded as extracted.
