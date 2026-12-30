# Touch map — game-nsfw-production-enforce-corrections

Turns a repeated NSFW production failure (a class at two occurrences) into an enforcement at the highest layer of the NSFW enforcement stack that can hold it — frozen-spec schema field, bespoke/gate validator, verdict-battery criterion, owning-skill checklist, prose last — and proves every new check fails on a real past artefact. It touches lane/cure records and Owner verdicts as intake, and the enforcement artefacts themselves as output.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none named in the bundle — enforcers are the bespoke validator/gate scripts created per class; no single binary is of record
paths_read:
  - Owner eye/ear verdicts, lane records, cure records and gate reports across NSFW production (scenes, faces, voice, generation, mechanics) — per class, in the producing lane's record home (machine: hatch or primo, per lane)
paths_written:
  - the enforcement itself, at the layer that holds the class: a required field/enumerated set in the frozen-spec schema, a validator/gate script, a new criterion in the standing verdict sets (the 17-criterion intimate-scene verdict, the face plausibility / face-state gates), or a checklist step in the owning skill — each recorded with its rule↔enforcer table and fail-proof artefact in the lane record that closes the class (machine: hatch or primo, per lane)
processes_services:
  - none — no unit, daemon, process or port is started
sibling_skills:
  - game-nsfw-sfx-voice-ftune (SK-0402) — named example of an owning skill whose §4 seat-verification checklist carries an enforcement
external_services:
  - none — no external service is called

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
