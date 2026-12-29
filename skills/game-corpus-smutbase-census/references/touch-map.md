# Touch map — game-corpus-smutbase-census

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - curl
  - python3
paths_read:
  - $HOME/workspace/blender-desk-20261102/batch-01/intake-template/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-connectors/custom.blender/bin/blender_tools.py (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/smutbase-census-20261102/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/smutbase-census-20261102/phase2-batch3-runnote.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-corpus-build-doujin (SK-0356)
  - game-title-screen-strobe-assets (SK-0442)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: curl
      provisioned_by: flake
      flake_attrs: curl
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
