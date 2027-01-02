# Touch map — game-mechanics-rebuild-nsfw-mechanics

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - fathom
mcp_tools:
  - census_godot_project
  - decode_godot_save
  - extract_rpgmaker_mv_event_graphs
  - transcode_godot_audio
binaries:
  - ardor
  - bespoke
  - neemu
  - torogao
paths_read:
  - $HOME/.local/opt/ardor/bin/ardor (machine: primo)
  - $HOME/.local/opt/bespoke/bin/bespoke (machine: primo)
  - $HOME/.local/opt/neemu/bin/neemu (machine: primo)
paths_written:
  - $HOME/.local/opt/torogao/bin/torogao (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates (SK-0029)
  - ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games (SK-0030)
  - game-production-game-lessons-harvest (SK-0403)
  - game-production-remake-a-game (SK-0404)
  - game-re-intake (SK-0417)
  - game-title-build-hands-on (SK-0436)
  - game-title-build-moondeep (SK-0437)
  - game-title-develop-strobe (SK-0440)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: ardor
      provisioned_by: mcp-server
    - binary: bespoke
      provisioned_by: mcp-server
    - binary: neemu
      provisioned_by: mcp-server
    - binary: torogao
      provisioned_by: mcp-server
