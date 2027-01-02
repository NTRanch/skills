# Touch map — game-nsfw-face-author-ahegao-scenes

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
  - torogao
  - torori
paths_read:
  - ~/.local/opt/bespoke/bin/bespoke (machine: primo)
  - ~/.local/opt/torogao/bin/torogao (machine: primo)
  - ~/.local/opt/torori/bin/torori (machine: primo)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-mechanics-design-kink-systems (SK-0391)
  - game-motion-extract-grammar-atlas (SK-0398)
  - game-nsfw-character-extract-nsfw-personality (SK-0287)
  - game-nsfw-face-specify-nsfw-face-states (SK-0292)
  - game-nsfw-scene-author-nsfw-intimate-scenes (SK-0321)
  - game-nsfw-scene-build-nsfw-hypnosis-scenes (SK-0322)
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
    - binary: torogao
      provisioned_by: mcp-server
    - binary: torori
      provisioned_by: mcp-server

addendum:
  date: 2026-12-24
  source: ahegao-skills grill (SKILL.md A-12 still-edit surface added)
  processes_services:
    - primo-local Qwen edit (machine: primo) — raster edits of existing stills; internal only; named in text, no path of record in the bundle
    - wai — txt2img origination for stills (named in text)
    - iris — face/eyes re-unification after an edit (named in text)
  paths_read:
    - ~/workspace/svs-ahegao-ref-20261102/ (machine: hatch) — RE reference artefact for the measured parameter model; read as evidence, never executed
  sibling_skills_added:
    - game-face-measure-face-state (SK-0385) — F-band measurement for edit-surface candidates
  references_added:
    - references/expression-taxonomy-and-parameters.md — three-layer taxonomy/parameter map + preserve-list mechanics + route map
  external_services:
    - none — hosted expression-edit APIs are a refused route class under A-12 (grill of record 2026-12-24)
