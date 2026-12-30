# Touch map — game-nsfw-character-build-fleet-parametric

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
  - none named in the bundle text
paths_written:
  - $HOME/workspace/fleet-buildout-20261201/MATRIX.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/panel-completion-cure-20261201/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/rig-lessons-20261127/LESSONS.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-card-audit-20261201/buildout/D2.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-nsfw-character-bind-cup-grade (SK-0284)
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
    - binary: blender
      provisioned_by: host
      note: estate pins the official Blender build on primo (/opt/Blender); nixpkgs blender is not the build of record
