# Touch map — game-nsfw-character-extract-nsfw-personality

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - bespoke
  - neemu
  - torogao
  - torori
paths_read:
  - $HOME/.local/opt/neemu/bin/neemu (machine: primo)
  - $HOME/.local/opt/torogao/bin/torogao (machine: primo)
  - $HOME/.local/opt/torori/bin/torori (machine: primo)
paths_written:
  - $HOME/.local/opt/bespoke/bin/bespoke (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-character-produce-character-art (SK-0353)
  - game-corpus-build-doujin (SK-0356)
  - game-mechanics-design-kink-systems (SK-0391)
  - game-nsfw-face-specify-nsfw-face-states (SK-0292)
  - game-nsfw-voice-build-voice-pipeline (SK-0326)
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
    - binary: bespoke
      provisioned_by: mcp-server
    - binary: neemu
      provisioned_by: mcp-server
    - binary: torogao
      provisioned_by: mcp-server
    - binary: torori
      provisioned_by: mcp-server
