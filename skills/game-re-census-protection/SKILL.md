---
name: game-re-census-protection
description: >-
  Run the pre-extraction protection census on the intake copy of
  any corpus title before engine routing: metadata magic and header
  checks before any metadata claim, container signature verification
  before any bundle load is trusted, a ban on raw string scans over
  compressed data as census evidence, per-section entropy and
  section/directory divergence flags, closing with a protection
  disposition per artefact (clean / protected-named-class /
  unknown-with-reason) that the downstream rungs consume. Use at
  intake, before any extraction rung. Trigger keywords: protection
  census, anti-tamper census, metadata magic check, masked header,
  pre-extraction census.
compatibility: Requires the title's intake copy on primo and the standard census tooling (file/headers, entropy pass). Census only — no rung is run by this skill.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: nsfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Census a title's protection — before extraction, before claims

The discipline of record: the Hypnosis App 2 lesson of 2026-12-12, carried until now only as a blockquote inside a localisation skill. This skill is its proper home: a short census, run on the intake copy, before engine routing — so no lane re-pays the false-census traps.

## Scope fence

- **Census only.** This skill identifies and dispositions; it modifies, patches, and bypasses nothing.
- De-obfuscation routes to `game-re-deobfuscate-il2cpp-metadata`; decryption routes to the existing decrypt rungs. Neither is performed here.
- Every check runs on the intake copy, never the original.

## Workflow

1. **Metadata magic and header checks first.** Before any metadata claim: verify the metadata file's magic and header against the stock layout. A failed check is a disposition input, not an obstacle to argue with.
2. **Container signature verification.** Before any bundle load is trusted: verify the container signature (e.g. UnityFS) at its true offset — a masked header is a named finding, and a load that "worked" against an unverified signature is not evidence.
3. **No raw string scans over compressed data.** Raw UTF-16LE/ASCII scans over compressed regions are banned as census evidence (the standing counterexample: 171,885 false "strings" from compressed data). The legal alternatives: decompress first, then scan — or decline the string census for that artefact and say so.
4. **Entropy + divergence flags.** Per-section entropy, and section-vs-directory divergence flags on PE artefacts, recorded as signals for the disposition.
5. **Disposition per artefact.** One of: `clean` / `protected-named-class` (the class named) / `unknown-with-reason`. The disposition table is what the downstream rungs consume; a census without it is unfinished.

## Failure modes

- A string count from compressed data presented as a census number — the exact trap this skill exists to close.
- Trusting a bundle because it loaded, without the signature check.

