# Touch map — game-re-census-bepinex-install

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none (this skill drives shell tools and seat-local plugins, no MCP surface)
mcp_tools:
  - none
binaries:
  - sha256sum
  - monodis
  - ilspycmd
  - umu-run (trial-seat runtime route only)
paths_read:
  - $HOME/workspace/third-party-tool-cleanroom-20261219/bepinex/CENSUS.md (machine: hatch)
  - $HOME/workspace/third-party-tool-cleanroom-20261219/bepinex/SPEC.md (machine: hatch)
  - $HOME/workspace/retroactive-foldback-20261219/sections/lane-e-mid-programmes.md (machine: hatch)
  - $HOME/workspace/bepinex-trial-20261206/RECORD.md (machine: hatch)
  - $HOME/workspace/re-gap-audit-20261220/REGISTER.md (machine: hatch)
  - /mnt/bulk2/originals/ (machine: primo — censused install trees, read statically only)
  - $HOME/.local/share/pax/bepinex-trial-20261206/ (machine: primo — standing trial seat)
paths_written:
  - $HOME/workspace/custom-skills/game-re-census-bepinex-install/ (machine: hatch — this bundle)
  - lane seat decompile output and census manifests (machine: primo — per-lane, named in the lane record)
processes_services:
  - none (trial-seat game runs are lane acts in the isolated seat, not services)
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games
  - ai-mcp-mcp-skill-over-mcp-async-run-fathom-game-pipeline
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/static-census-route.md, references/version-compatibility.md, references/estate-census-dump.md, skill-card.md
  date: 2026-12-20
  verification: authored with the bundle in the Class-2 skill programme act (2026-12-20); source records read firsthand the same day

provisioning:
  generated: 2026-12-20, Class-2 skill programme act, from this map's binaries field
  rows:
    - binary: monodis
      provisioned_by: system package (mono) on the census machine
    - binary: ilspycmd
      provisioned_by: dotnet tool ($HOME/.dotnet/tools on primo)
