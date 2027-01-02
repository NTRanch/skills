# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-netorare

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - netorare
mcp_tools:
  - abliteration_run
  - alignment_plan
  - artefact_registry
  - artefact_verify
  - dataset_manifest_create
  - dataset_manifest_verify
  - finetune_run
  - fleet_census
  - job_list
  - job_show
  - lora_train
  - manifest_path
  - model_census
  - netorare_info
  - tool_calls
binaries:
  - netorare
paths_read:
  - $HOME/workspace/gguf-intake-gate-20261129/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mcp-tasks-candidacy-20261219/CENSUS.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.local/opt/netorare/bin/ (machine: primo)
  - $HOME/.local/opt/netorare/config/ (machine: primo)
  - $HOME/.local/opt/netorare/specs/ (machine: primo)
  - $HOME/.local/opt/netorare/specs/agent-card.json (machine: primo)
  - $HOME/.local/opt/netorare/specs/server.json (machine: primo)
  - $HOME/.local/opt/netorare/tools/ (machine: primo)
  - $HOME/.local/opt/netorare/tracker/ (machine: primo)
paths_written:
  - $HOME/.GH/NTRanch/netorare (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mcp-tasks-landing-20261215/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.local/opt/netorare/bin/netorare (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - fleet-job-guards-apply (SK-0253)
  - fleet-model-route-pin (SK-0259)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/live-surface-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: netorare
      provisioned_by: mcp-server
