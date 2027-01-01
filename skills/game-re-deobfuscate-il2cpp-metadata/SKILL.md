---
name: game-re-deobfuscate-il2cpp-metadata
description: >-
  Recover an obfuscated IL2CPP global-metadata.dat by the estate's
  proven per-section XOR phase-map method: lay the stock IL2CPP
  metadata layout over the blob, derive each section's XOR phase
  against known-structure plaintext, apply it section by section, and
  verify by the only test that counts — the recovered metadata parses
  end-to-end and its counts reconcile. Use when a held title's
  metadata fails the stock magic/layout checks and the assetripper
  rung's record points here. Trigger keywords: obfuscated metadata,
  XOR phase map, global-metadata.dat deobfuscation, IL2CPP metadata
  recovery.
compatibility: Requires a held title's intake copy of global-metadata.dat on primo, the stock IL2CPP metadata layout for the title's Unity/IL2CPP version, and the native rung's count expectations for verification. Authored in the estate's single authoring tree (hatch:~/workspace/custom-skills/) with this side's records kept separate, per the Phase 3 finding.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: nsfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Deobfuscate IL2CPP metadata — the per-section XOR phase-map method

The method of record: the 2026-12-02 de-obfuscation lane, whose result is recorded in `game-re-run-assetripper-rung` — per-section XOR phase map over a stock layout; recovered metadata parses end-to-end. This skill is that method, codified. Sibling skills that call obfuscated metadata a fail-closed blocker describe their own rungs' limits; this skill is the route that answers them.

## Scope fence

- This one proven transform class only: **per-section XOR over a stock layout**. Additive or other transform families are named exits to a fresh lane — never improvised here.
- Stock (unobfuscated) metadata is refused by name and routed to the normal rung.
- Scrambled identifiers in the recovered metadata are out of scope (identifier recovery is a separate, unproven gap — no method is claimed here).
- Originals are never modified: work on the intake copy only.

## Workflow

1. **Confirm the case.** The copy of `global-metadata.dat` fails the stock magic/layout checks, and the title's stock layout (header, section table, heap shapes for its IL2CPP version) is in hand. If the stock checks pass, stop — route to the normal rung.
2. **Lay the stock layout over the blob.** Map each stock section (header, string heap, metadata tables, …) to its offset/length in the blob.
3. **Derive the per-section phase.** For each section, align the XOR keystream against known-structure plaintext: header fields whose values are constrained, string-heap shapes, table row counts that must reconcile. Record the derived phase per section as it is earned — a phase is claimed only where known plaintext pins it.
4. **Apply section by section.** XOR each section with its phase; sections with no derivable phase are left as-is and named in the record as unrecovered — never guessed.
5. **Verify — the only test that counts.** The recovered metadata parses end-to-end under the stock layout, and its counts (tables, rows, heap sizes) reconcile with the native rung's expectations. A parse that stops midway is a failed recovery, recorded as such.
6. **Record.** Recovered file's sha256, the per-section phase table, unrecovered sections by name, and the parse/count reconciliation result.

## Failure modes

- Deriving a "phase" from unconstrained bytes and XORing on hope — every phase is pinned by known-structure plaintext or it is not claimed.
- Reporting a partial parse as recovery.

