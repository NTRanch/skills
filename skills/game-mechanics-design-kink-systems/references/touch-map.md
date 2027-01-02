# Touch map — game-mechanics-design-kink-systems

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ache
  - ardor
  - bespoke
  - boudoir
  - torogao
paths_read:
  - $XDG_DATA_HOME/boudoir (machine: per-machine binding)
  - $HOME/.local/opt/ache/bin/ache (machine: primo)
  - $HOME/.local/opt/ardor/bin/ardor (machine: primo)
  - $HOME/.local/opt/bespoke/bin/bespoke (machine: primo)
  - $HOME/.local/opt/boudoir/bin/boudoir (machine: primo)
paths_written:
  - $HOME/.local/opt/torogao/bin/torogao (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-mechanics-rebuild-nsfw-mechanics (SK-0392)
  - game-nsfw-character-bind-cup-grade (SK-0284)
  - game-nsfw-face-author-ahegao-scenes (SK-0291)
  - game-nsfw-face-specify-nsfw-face-states (SK-0292)
  - game-nsfw-scene-build-nsfw-hypnosis-scenes (SK-0322)
  - game-nsfw-voice-author-hypno-technique (SK-0325)
  - game-title-build-hands-on (SK-0436)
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
    - binary: ache
      provisioned_by: mcp-server
    - binary: ardor
      provisioned_by: mcp-server
    - binary: bespoke
      provisioned_by: mcp-server
    - binary: boudoir
      provisioned_by: mcp-server
    - binary: torogao
      provisioned_by: mcp-server
