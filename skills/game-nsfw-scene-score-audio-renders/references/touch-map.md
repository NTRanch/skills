# Touch map — game-nsfw-scene-score-audio-renders

The gate spine for scene-matched audio: scores voice/SFX/music renders of frozen test scenes against ground-truth event timelines (event-timeline/1) and audio scene specs (audio-scene-spec/1), with pre-registered bars, named failure classes (MISBOUND / FLAT / DRIFT / HOLLOW), an append-only score journal, a keep-or-reject improve loop, and verdict packs for the Owner's ear. Audio silence rule: files and numbers only, the harness never plays anything.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - python3 — hatch $HOME/workspace/audio-scene-harness-20261217/tool/audio_scene_harness.py (stdlib-only, deterministic) — invoked as verify-set / render-stub / score / pack / improve / frontier / selfproof
paths_read:
  - $HOME/workspace/audio-scene-harness-20261217/ — BARS.md (pre-registered bars), testset/manifest.json (frozen test set, whole-set sha256; 3 scenes from §3-CLEARED corpus works), strategies.json, journal.jsonl, RECORD.md (machine: hatch)
  - a pipeline render under scoring: stems + mix + render-manifest/1 with per-cue realizations, supplied per run (machine: hatch)
paths_written:
  - $HOME/workspace/audio-scene-harness-20261217/journal.jsonl — append-only score/proposal/run entries (machine: hatch)
  - score reports and verdict packs written to the --out directory named on the score/pack/improve command line (machine: hatch)
processes_services:
  - none — no unit, daemon, process or port is started
sibling_skills:
  - none named in the bundle as a registry sibling — the harness gates audio pipeline tranches (voice driver, SFX/music matchers, assembler) without naming their skills
external_services:
  - none — no external service, credential or network access; python3 stdlib only

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/REFERENCES.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
