# Touch map — game-nsfw-music-run-demucs-oracle

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - apply_model
  - htdemucs_6s
  - htdemucs_ft
binaries:
  - ffmpeg
  - model_gate.py
paths_read:
  - $HOME/workspace/demucs-rung-20261216/ (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/demucs-rung-20261216/ (machine: primo)
  - /opt/model-gate/bin/model_gate.py (machine: primo)
paths_written:
  - $HOME/workspace/bin/skill-trust.py (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/demucs-rung-20261216/RECORD.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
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
    - binary: ffmpeg
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: model_gate.py
      provisioned_by: host
      note: estate gate script
