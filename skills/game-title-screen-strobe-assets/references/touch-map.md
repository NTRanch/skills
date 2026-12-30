# Touch map — game-title-screen-strobe-assets

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pass
paths_read:
  - $HOME/.claude/strobe-intake-settings.json (machine: primo)
  - $HOME/strobe-trials/README.md (machine: per-machine binding)
paths_written:
  - $HOME/factory-stage3/ (machine: per-machine binding)
  - $HOME/strobe-trackb (machine: per-machine binding)
  - $HOME/strobe-trials/VERDICTS.md (machine: primo)
  - $HOME/strobe-trials/inbox/ (machine: primo)
  - $HOME/strobe-trials/screened/ (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - fleet-census-reconcile (SK-0245)
  - media-mesh-check-repairability (SK-0476)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/dispatch-brief.md, references/extract.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
