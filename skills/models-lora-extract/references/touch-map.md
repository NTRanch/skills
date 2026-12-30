# Touch map — models-lora-extract

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - model_gate.py
  - python3
paths_read:
  - $HOME/workspace/mlp-energy-lora-study-20261214/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mlp-energy-lora-study-20261214/STUDY.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mlp-energy-lora-study-20261214/repro/ (machine: hatch or primo (mirror trees exist on both))
  - /mnt/bulk2/pax-seats/mlp-energy-lora-study-20261214/ (machine: primo)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/limits-and-verdict.md, references/measured-results.md, skill.yaml
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-08 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: model_gate.py
      provisioned_by: host
      note: estate gate script
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
