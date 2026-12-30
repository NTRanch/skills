# Touch map — game-nsfw-character-produce-kotama-style

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - remote-storage
paths_read:
  - $HOME/workspace/kotama-style-pipeline-20261201/STYLE-SPEC.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/kotama-style-pipeline-20261201/census/CAST-REFERENCE-INDEX.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/kotama-style-pipeline-20261201/census/STYLE-SPEC-DRAFT.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/kotama-style-pipeline-20261201/census/PIPELINE-BUILD-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/hatch/bin/remote-storage (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates (SK-0029)
  - game-character-produce-character-art (SK-0353)
  - media-art-direction-run-loop (SK-0469)
  - media-manga-produce-pages (SK-0475)
  - media-qa-run-gate (SK-0485)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/job-file-schema.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: remote-storage
      provisioned_by: host
      note: platform CLI
