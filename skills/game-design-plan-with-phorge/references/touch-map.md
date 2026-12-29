# Touch map — game-design-plan-with-phorge

Phorge planning discipline: it reads the phorge pipeline docs in NTRanch/phorge on primo, walks a title through the eleven axes and the T0–T9 studio template, and writes a phorge-path record / PHORGE-PLAN in the target game's repo.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — planning method; no binary is named in the bundle
paths_read:
  - $HOME/.GH/NTRanch/phorge/ (machine: primo, mirror of NTRanch/phorge) — README.md, docs/PIPELINE.md, docs/DECISION-TREES.md, docs/SLATE-SCORING.md, docs/STUDIO-TEMPLATE.md
paths_written:
  - docs/PHORGE-PLAN.md in the target game's repo (machine: primo) — per-repo shape carried by the remake repos; includes the phorge-path record and any TOROGAO-MODEL-GAP record
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - game-production-remake-a-game (SK-0404) — downstream handoff for an already-chosen rebuild
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)
