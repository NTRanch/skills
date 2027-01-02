---
name: ai-mcp-mcp-skill-over-mcp-async-operate-neemu
description: >-
  Neemu — NTRanch's media-extraction MCP server: screened works in, faces,
  dialogue, acts, scene understanding and torori voice cues out. 15 tools at
  version 0.2.0, scoped per launch by 6 profiles (core default; acts, image,
  intake, voice packs composable; full for everything), behind three
  non-negotiable gates: the fail-closed §3 screen, the tier gate, and the
  voice-likeness rule. Use when neemu is named, when a lane must register,
  screen, extract from, or export a work, or when a consumer skill reaches
  for neemu's profiles, roots, or gates. Trigger keywords: neemu,
  neemu_register_work, neemu_screen_work, neemu_validate_ingest,
  neemu_extract_faces, neemu_emit_torori_cue, io.github.NTRanch/neemu. Do
  not use for general media playback, or as a route to any other server's
  tools.
metadata:
  origin_lane: ntranch
  domain: reverse-engineering
  content_label: adult
allowed-tools: Read Bash
compatibility: >-
  Requires primo with the neemu install of record under ~/.local/opt/neemu (neemu 0.2.1 of record), launched under an explicitly named profile (core default serves 2 tools; --profile full serves 15).
---

# Neemu — media extraction, gated

## What neemu is (live evidence, 2026-12-19)

- Purpose (primo `~/.local/opt/neemu/specs/agent-card.json` +
  mirror README, read 2026-12-19): "NTRanch's
  media-extraction MCP server: screened works in, faces,
  dialogue, acts, and torori voice cues out, for the
  clean-room rebuild programme." Neemu extracts,
  characterises, understands and translates. It does NOT
  animate, model, or synthesise, and it never fetches
  from the web: it receives local media plus a registry
  entry, nothing else. Torori is the synthesis consumer
  at the seam (`neemu_emit_torori_cue` →
  `torori_bundle_ingest`).
- Version: **0.2.0** on every deployed surface (agent
  card, `server.json`, Cargo.toml). Registry identity:
  **`io.github.NTRanch/neemu`**. A "1.0" programme name
  exists in the repo's GATE-REPORT.md §3 and the hatch
  programme directory; whether a 1.0.0 cut exists is
  UNRECONCILED — never quote a neemu version without
  naming its surface (see Known residuals).
- Protocol: MCP modern era only (2026-07-28), rmcp,
  newline-delimited JSON-RPC over stdio. Legacy contact
  is refused at the front door with typed `-32022`.
- Gate evidence (repo GATE-REPORT.md): the 0.2.0 surface
  was gated in two stages — 128/128 tests on the 11-tool
  post-waiver gate and the S3 final gate on the completed
  15-tool tree (138/138), clippy/fmt clean, plus a real
  torori round-trip (validate → ingest → replay,
  content-hash equality). The README's verification
  section cites 159 tests at 0.2.0.

## Launch profiles — the trap this skill exists to teach

A profile scopes the catalog a launched process serves:
a tool outside the launched profile is **unknown to the
process** (tools/list and tools/call consult the same
profile), not merely unlisted.

| Profile | Tools served |
|---|---|
| `core` (default) | `neemu_list_records`, `neemu_export` |
| `+ acts` | + `neemu_enrich`, `neemu_extract_acts`, `neemu_understand_scene` |
| `+ image` | + `neemu_segment_scene`, `neemu_extract_faces`, `neemu_extract_dialogue` |
| `+ intake` | + `neemu_register_work`, `neemu_validate_ingest`, `neemu_screen_work` |
| `+ voice` | + `neemu_analyze_voice`, `neemu_assess_voice_clonability`, `neemu_derive_voice`, `neemu_emit_torori_cue` |
| `full` | all 15 tools |

- Specs compose: `voice,intake` = core + those packs.
  `full` must be the only segment. Unknown packs, empty
  segments and duplicates are typed startup errors —
  fail closed, never a silent fallback to full.
- Resolution precedence: `--profile` argument →
  `NEEMU_TOOL_PROFILE` env → `tool_profile` in the
  registry root's `neemu.toml` → default `core`.
- Consequence: a lane that launches default neemu and
  calls `neemu_extract_faces` gets an unknown-tool
  refusal from a healthy server. Establish the profile
  before diagnosing a missing tool.

## Install, launch, roots (primo)

- Install of record: primo `~/.local/opt/neemu/bin/neemu`
  (predecessors `.bak-20261211-*`, `.bak-20261215-xdg`
  beside it). Specs pair: primo
  `~/.local/opt/neemu/specs/{server.json,agent-card.json}`.
- Invocation (agent card): command `~/.local/opt/neemu/bin/neemu`,
  stdio. Launch flags: `[--home <dir>] [--profile <spec>]`.
- Registry root resolution, in order: `--home <dir>` →
  `$NEEMU_HOME` → `$XDG_DATA_HOME/neemu` →
  `~/.local/share/neemu`. The server opens (creating if
  needed) the registry at that root before reading a
  single frame and fails fast if it cannot.
- The mirror card trap: primo
  `~/.GH/NTRanch/neemu/.well-known/agent-card.json`
  (2026-12-17) names an ephemeral proof-seat path as its
  top-level invocation. Wire clients from the /opt specs
  pair, never from the mirror card.

## The three gates (enforced in server code)

1. **Screen gate (decide()-class, fail closed).** Every
   work exists in the registry with a determination
   before any extraction tool touches it. Ingest is a
   separate validate-first step (`neemu_validate_ingest`
   mints the PreflightRecord); every extraction tool
   takes that record's ID as a required input — missing
   or failed pre-flight returns typed
   `refusal_not_screened`. The determination is per-work
   and evidence-based: school-coded, age-stated or
   age-readable as under 18, loli/shota-coded, or
   ambiguous on any of these → EXCLUDED, reason recorded,
   nothing extracted. Enrichment never clears a work and
   never overrides an EXCLUDE.
2. **Tier gate.** Every record carries its work's
   provenance tier (Tier A analysis / Tier T
   training-cleared). Tier T claims require rights
   evidence at registration; export refuses Tier A
   material into a training-shaped bundle
   (`tier_refusal`).
3. **Voice likeness rule — determination first,
   derivation only.** Clonability is per-voice, two
   axes: **rights** (a structured ConsentArtifact — a
   boolean attestation is not an artifact; absent or
   incomplete is typed `rights_artifact_missing`) and
   **technical sufficiency** (spec constants on every
   record: min speech 20.0 s, max clipped fraction 0.01,
   min SNR 15.0 dB; an unmeasured record fails the
   axis). Derivation itself refuses an identity
   adaptation plan, a target identity equal to the
   source speaker, an over-class request
   (`refusal_gate_tier`), and a dead/non-commercial
   engine licence. Derived identities carry the
   derivation watermark.

## Session order

1. `neemu_register_work` (intake) — register a work;
   media hashed, idempotent by content hash.
2. `neemu_validate_ingest` (intake) — validate-first
   pre-flight; mints the PreflightRecord.
3. `neemu_screen_work` (intake) — record the screen
   determination from evidence.
4. Extraction (image/acts): `neemu_segment_scene`,
   `neemu_extract_faces`, `neemu_extract_dialogue`,
   `neemu_extract_acts`, `neemu_understand_scene`;
   advisory context via `neemu_enrich` (acts).
5. Voice lane (voice): `neemu_analyze_voice`,
   `neemu_assess_voice_clonability`,
   `neemu_derive_voice`, `neemu_emit_torori_cue`.
   Cue values outside torori's frozen schema are
   refused, never clamped (`conditioning_refusal`);
   `target_voice` is required and must resolve to an
   estate VoiceIdentity.
6. Reads/export (core, every profile):
   `neemu_list_records`, `neemu_export`.

Dialogue discipline: `[unclear]` marks illegible lines —
never guessed. Scene-understanding claims must carry
evidence refs resolving to the same work's records
(`evidence_refusal` otherwise) and are labelled
advisory. Audio silence is by construction: no
audio-output crate exists in the dependency set; voice
work is measured from file bytes only.

## Error kinds (typed, in tool results — never protocol errors)

`screen_refusal`, `refusal_not_screened`, `tier_refusal`,
`media_unreadable`, `bound_exceeded`, `evidence_refusal`,
`clonability_refusal` (detail kinds incl.
`rights_artifact_missing`, `refusal_gate_tier`),
`conditioning_refusal` (detail `missing_target_voice`).
Malformed arguments are JSON-RPC `-32602`; legacy-era
contact is `-32022`.

## Known residuals — do not paper over

1. **Version lineage unreconciled**: 0.2.0 on all
   deployed surfaces vs the "1.0.0 re-gate" promised in
   GATE-REPORT.md §3 and the `neemu-1.0-20261028`
   programme name. One crates.io/registry read settles
   it; until then quote the version with its surface.
2. **Mirror agent card** names a dead proof-seat path
   as its top-level invocation (see Install). The /opt
   card is correct.
3. **EFLO**: the 15-tool tools/list payload is 6,139
   cl100k_base tokens — over the D-147 waived cap of
   4,600, accepted as standing by Owner ruling D-215
   (2026-10-28) per GATE-REPORT.md §2.3. Profiles are
   the surface-diet mechanism that keeps launched
   payloads small.
4. **No live MCP tools/list probe in this authoring**:
   the surface rests on the /opt specs pair, the mirror
   README/SPEC/GATE-REPORT and `src/profile.rs`. A
   contract-testing probe is the route to upgrade this
   basis.

## Bloch

Content label: NSFW (NTRanch lane). Neemu's records,
screens and voice material stay in the NTRanch lane;
nothing in this skill carries screened-work content to
a qompassai surface. The mechanism facts (profiles,
gates, error kinds) are what this skill teaches.

## Guardrails

- **Preconditions:** the launch profile is named before the session starts — the profile trap section of this skill is the reason it exists; the three gates enforced in server code bind every run.
- **Forbidden:** treating a wrong-profile launch as a capability finding (relaunch under the right profile instead); papering over a known residual named in this skill; modifying media originals — extraction outputs are new artefacts.
- **Stop conditions:** a server gate refuses, or the session was launched under the wrong profile — stop and relaunch correctly rather than working around the surface.
- **Owner escalation:** a new residual or a gate behaviour that contradicts this skill is reported for the Owner's record, not silently absorbed.

## Outputs

- **Artefacts:** the extracted media artefacts and the session's tool results.
- **Homes:** the neemu roots of record on primo for the profile in use; originals stay in their holding, untouched.
- **Formats:** media in their native formats; tool results in the server's structured shapes.
- **Verification:** the run's outputs are checked against the source census (counts and identities) before the extraction is reported.
- **Failure output:** the server's typed error kind, verbatim — errors are typed tool results, never protocol errors and never a silent empty result.
