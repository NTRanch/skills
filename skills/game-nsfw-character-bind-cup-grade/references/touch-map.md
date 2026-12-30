# Touch map — game-nsfw-character-bind-cup-grade

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - blender
paths_read:
  - $HOME/workspace/cups-measured-20261201/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/one-import-pipeline-20261201/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/one-import-pipeline-20261201/BUST-EXT-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/one-import-pipeline-20261201/L5-EXTENSION-RECORD.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-nsfw-character-build-fleet-parametric (SK-0285)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-06 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: blender
      provisioned_by: host
      note: estate pins the official Blender build on primo (/opt/Blender); nixpkgs blender is not the build of record
