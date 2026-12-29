# Touch map — game-lang-translate-image-text

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - ardor
mcp_tools:
  - loc_artifact_register
  - loc_image_pipeline_job
  - loc_job_result
  - loc_job_status
  - loc_ocr_image
  - loc_translate_job
binaries:
  - none named in the bundle text
paths_read:
  - $HOME/workspace/localization-tooling-20261211/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/papakatsu-english-20261211/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/research_notes/image-text-translation-research-20261212-0024/report.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-lang-localize-shipped-title (SK-0387)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-06 sample)
