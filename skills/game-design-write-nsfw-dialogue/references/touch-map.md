# Touch map — game-design-write-nsfw-dialogue

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ardor
  - neemu
  - torogao
  - torori
paths_read:
  - $HOME/.local/opt/ardor/bin/ardor (machine: primo)
  - $HOME/.local/opt/neemu/bin/neemu (machine: primo)
  - $HOME/.local/opt/torogao/bin/torogao (machine: primo)
  - $HOME/.local/opt/torori/bin/torori (machine: primo)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-lang-localize-shipped-title (SK-0387)
  - game-motion-extract-grammar-atlas (SK-0398)
  - game-nsfw-character-extract-nsfw-personality (SK-0287)
  - game-nsfw-grammar-author-dialogue-ensemble-scenes (SK-0294)
  - game-nsfw-scene-build-nsfw-hypnosis-scenes (SK-0322)
  - game-nsfw-voice-author-hypno-technique (SK-0325)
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
    - binary: neemu
      provisioned_by: mcp-server
    - binary: torogao
      provisioned_by: mcp-server
    - binary: torori
      provisioned_by: mcp-server
