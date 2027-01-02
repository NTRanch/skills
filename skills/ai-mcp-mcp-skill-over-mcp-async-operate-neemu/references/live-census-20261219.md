# Neemu — live census of record, 2026-12-19 (GQ-15 first skill)

Every load-bearing fact in SKILL.md traces to one of these
artefacts, read firsthand in the authoring act (primo via
read-only primo-ssh; hatch records as named). Nothing here
comes from the pre-grill census alone.

## Artefacts read

1. **primo `~/.local/opt/neemu/specs/agent-card.json`** (read
   2026-12-19) — name Neemu, version 0.2.0, description
   "NTRanch's media-extraction MCP server (stdio
   transport, rmcp, MCP modern era 2026-07-28): screened
   works in, faces, dialogue, acts, and torori voice cues
   out"; supported interface url `~/.local/opt/neemu/bin/neemu`;
   no A2A endpoint. Its surface skill entry lists 13
   tools; with `neemu_export` + `neemu_list_records`
   (records-and-export entry) the card names all 15.
2. **primo `~/.local/opt/neemu/specs/server.json`** — name
   `io.github.NTRanch/neemu`, version 0.2.0, cargo
   package `neemu`, stdio transport.
3. **primo `~/.local/opt/neemu/bin/`** — `neemu` installed, with
   `.bak-20261211-pre-feature-landing`,
   `.bak-20261211-pre-overnight-refresh`,
   `.bak-20261215-xdg` predecessors.
4. **primo mirror `~/.GH/NTRanch/neemu/README.md`** —
   purpose and boundary (extracts/characterises, never
   animates/models/synthesises, never fetches), protocol
   (rmcp, era 2026-07-28, `-32022` legacy refusal), the
   three non-negotiable gates verbatim in substance, root
   resolution order, the 6-step session flow, the full
   15-tool reference with required arguments, the error-
   kind table, Apache-2.0, and "159 tests at 0.2.0".
5. **primo mirror `~/.GH/NTRanch/neemu/src/profile.rs`**
   — the pack table verbatim: CORE_TOOLS =
   list_records/export; acts = enrich/extract_acts/
   understand_scene; image = segment_scene/extract_faces/
   extract_dialogue; intake = register_work/
   validate_ingest/screen_work; voice = analyze_voice/
   assess_voice_clonability/derive_voice/emit_torori_cue;
   VALID_SELECTORS "core, full, acts, image, intake,
   voice"; resolution precedence `--profile` →
   NEEMU_TOOL_PROFILE → neemu.toml `tool_profile` →
   core; fail-closed parse errors.
6. **primo mirror `~/.GH/NTRanch/neemu/GATE-REPORT.md`**
   — two-stage gate: 128/128 (11-tool post-waiver) and
   138/138 (S3 15-tool), clippy/fmt clean, torori
   round-trip ALL PASS with content-hash equality
   `624d9593…e218`, EFLO 6,139 cl100k_base at S3 vs the
   D-147 waived cap 4,600, accepted by D-215; §3's
   promised "1.0.0 re-gate" (the version residual).
7. **Lane record** hatch
   `~/workspace/fleet-grill-evaluation-20261219/L08-torori-neemu-lupin-phaedrus.md`
   — the ADD-CANDIDATE evidence (no registry skill;
   ≥10 other skills reference neemu), the mirror-card
   proof-seat invocation defect, and the 0.2.0-vs-1.0
   EVALUATE item.

## Not done in this census

- No live MCP tools/list handshake and no tool call was
  made against the installed server.
- The crates.io record for `neemu` was not read; the
  0.2.0-vs-1.0.0 lineage question stays open, as SKILL.md
  residual #1 states.
- No primo file was written; no service was started.
