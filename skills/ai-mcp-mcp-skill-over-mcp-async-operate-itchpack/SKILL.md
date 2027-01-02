---
name: ai-mcp-mcp-skill-over-mcp-async-operate-itchpack
description: >-
  Operate itchpack, the project's itch.io packaging tool (CLI first +
  MCP face): validate a pack spec (itchpack-pack/1), run the 
  §4 policy gate over declared classes, stage a deterministic
  exact-set pack with hash manifests, verify it against its manifest,
  and prepare page-payload.json — then STOP. The upload is never
  itchpack's: the staged, verified pack hands off to the user-act
  butler push documented in the custom.ntranch connector doc. Use
  when planning, packaging, or verifying an itch pack, when a policy
  gate refusal needs reading, or when preparing a release up to —
  never past — the push. Trigger keywords: itchpack, itchpack_plan,
  itchpack_package, itchpack_verify_pack, pack spec, itchpack-pack/1,
   policy gate, pack-manifest.json, page-payload.json,
  receipt.json, exact-set staging, butler handoff.
---

# itchpack — package to the seam, never past it

Sources : the workstation mirror `~/.GH/NTRanch/itchpack` (README
and `crates/itchpack-mcp/server.json`, read 2026-12-20 — census in
`records/`); the upload route  is
the authoring machine `~/custom-connectors/custom.ntranch/CONNECTOR.md`.
Design :  (`itchpack-pack/1` spec, §4 policy gate);
build 2026-12-04 under the need-evidence sweep's Flip 4.

## The producer chain and the seam

The itch producer chain is: **pack spec → itchpack (plan → package
→ verify-pack) → staged, verified pack + prepared
`page-payload.json` → user-act `butler push` → itch page/channel
state.**

This skill covers the chain **up to the seam only**. It stops
exactly where itchpack stops: a staged, verified pack plus a
prepared `page-payload.json`. The push itself is an user act
under  session discipline, documented in the
`custom.ntranch` connector doc — hand off there and stop. Do not
re-derive the push per release; the seam is documented once, here.

## What itchpack never does

Packaging only. No butler invocation, no network, no uploads, no
dashboard acts. The design's `publish` / `teardown` commands are
user-act surfaces () and are deliberately absent from this
build. `page-payload.json` is the dashboard payload **prepared for
the human act — never applied** by itchpack or by this skill.

## The three tools (MCP face mirrors the CLI one-for-one)

Installed on the workstation at `~/.local/opt/itchpack/bin/itchpack-mcp`. The MCP
face (`itchpack-mcp`, rmcp, modern era only, behind an era guard)
mirrors the three CLI commands one-for-one; refusals are `isError`
results carrying the CLI's exact stderr text.

| MCP tool | CLI | Inputs (server.json) | Posture |
|---|---|---|---|
| `itchpack_plan` | `itchpack plan --spec <spec.json>` | `spec_json` (required), `base_dir` (optional; relative artefact paths resolve against it, default the server's working directory) | read-only (`readOnlyHint: true`) |
| `itchpack_package` | `itchpack package --spec <spec.json> --out <dir>` | `spec_json` + `out_dir` (both required), `base_dir` (optional) | writes; `out_dir` **must not already exist** |
| `itchpack_verify_pack` | `itchpack verify-pack --pack <dir>` | `pack_dir` (required) | read-only (`readOnlyHint: true`) |

## Workflow

1. **Plan first.** Run `itchpack_plan` on the pack spec
   (`itchpack-pack/1`, the design's §5 field contract). Plan is
   read-only: structural validation, the §4 policy gate over the
   declared classes, and hashing — it reports what *would* be
   staged. Do not package a spec that has not planned clean.
2. **Read a refusal by name.** A gate refusal is the gate working,
   not an obstacle to route around. Refusals arrive as `isError`
   results carrying the CLI's exact stderr text — quote that text,
   name the refused class, and stop that branch.
3. **Package.** Run `itchpack_package` into a fresh `out_dir`
   (it must not already exist). Staging is deterministic and
   exact-set: per-channel directories, `_page-assets/` for gated
   page derivatives, plus `pack-manifest.json` (per-file sha256 +
   size + pack digest), `page-payload.json`, and `receipt.json`.
4. **Verify the artefact on disk.** Run
   `itchpack_verify_pack` against the staged directory: it
   re-proves the pack against its manifest, exact set in **both
   directions** (nothing missing, nothing extra). A pack that has
   not passed verify-pack is not a handoff candidate.
5. **Hand off at the seam.** Deliver: the staged pack path, the
   verify-pack result, the pack digest from
   `pack-manifest.json`, and the prepared `page-payload.json`.
   Then name the next act exactly: the user runs `butler login`
   (session-only, ) and `butler push <dir>
   ntranch/<project>:<channel>` from the workstation, per the
   `custom.ntranch` connector doc, and deletes `butler_creds` at
   session end. This skill never runs butler, never logs in, and
   never applies the page payload.

## The  §4 policy gate

- The gate runs over the spec's **declared classes** at plan and
  package time, inside `itchpack-core`'s `decide()`: the §4.2
  table, overrides, the  lift, and the §4.4 page sub-gate.
- **Attestation override (narrow).** A named packager's
  `presentation_attestation`, bound to the item's artefact hashes
  at resolution, lifts **only** the
  `minor_nudity_presentation_unjudged` refusal — nothing else —
  and is recorded in the manifest and the receipt. An attestation
  that does not bind to the artefact hashes, or that is offered
  against any other refusal, does not lift anything.
- Never edit a spec's declared classes, strip a class, or invent
  an attestation to get a pack through the gate. Surface the
  refusal and let the user rule.

## Determinism and manifests

Staging is deterministic exact-set: the same spec and artefacts
stage the same pack, and `pack-manifest.json` carries per-file
sha256 + size plus the pack digest. `gates/` in the mirror holds
the independent check  — `run_gates.sh`,
`expected_manifest.py` (a hand-computed expected manifest,
independent of the engine), and `probe_mcp.py`. When a manifest
question arises, re-derive from the staged files on disk, never
from an in-memory result.

## Org  — RULED

**NTRanch is itchpack's org **. The
mirror  is the workstation `~/itchpack` (moved from
`~/app` under the ruling; HEAD `6a7f97c`
verified unchanged, tree clean). The draft registry record
`crates/itchpack-mcp/server.json` names the server
`io.github.NTRanch/itchpack` (repository
`github.com/NTRanch/itchpack`) — consistent with the ruling,
it stands as-is; no registry submission has been made. The
collection census re-files the system under NTRanch with the
mirror.

## Not this skill

- Downloading free uploads from public itch.io project pages is
  the `custom.itch-io` connector (anonymous trawl) — not
  itchpack.
- Studio profile/page edits and all butler work are
  `custom.ntranch` territory, user-gated as that doc states.
- Building a publish surface into itchpack is excluded by ruling
  ( / ), not a capability gap to fill.
