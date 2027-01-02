# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-neemu

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - neemu
mcp_tools:
  - neemu_analyze_voice
  - neemu_assess_voice_clonability
  - neemu_derive_voice
  - neemu_emit_torori_cue
  - neemu_enrich
  - neemu_export
  - neemu_extract_acts
  - neemu_extract_dialogue
  - neemu_extract_faces
  - neemu_list_records
  - neemu_register_work
  - neemu_screen_work
  - neemu_segment_scene
  - neemu_understand_scene
  - neemu_validate_ingest
  - tool_profile
binaries:
  - neemu
paths_read:
  - $HOME/.GH/NTRanch/neemu (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/NTRanch/neemu/.well-known/agent-card.json (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/NTRanch/neemu/GATE-REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/NTRanch/neemu/README.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/NTRanch/neemu/src/profile.rs (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fleet-grill-evaluation-20261219/L08-torori-neemu-lupin-phaedrus.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.local/opt/neemu/specs/ (machine: primo)
  - $HOME/.local/opt/neemu/specs/agent-card.json (machine: primo)
  - $HOME/.local/opt/neemu/specs/server.json (machine: primo)
paths_written:
  - $XDG_DATA_HOME/neemu (machine: per-machine binding)
  - $HOME/.local/opt/neemu/bin/ (machine: primo)
  - $HOME/.local/opt/neemu/bin/neemu (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/live-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: neemu
      provisioned_by: mcp-server
