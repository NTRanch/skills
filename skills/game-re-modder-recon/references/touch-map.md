# Touch map — game-re-modder-recon

Reconnaissance before extraction on an unfamiliar game: a short written recon loop that fingerprints the install (layout, engine and version, managed/native code, protection, loaders, saves/config locations, host compatibility) and ends in a written plan naming the chosen route, supported by per-engine playbooks and an agent-written field-note knowledge base in bloch discipline. Originals are never modified.

mcp_servers:
  - none — the studio pipeline is a file-and-reviewer-seat workflow; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none — the recon is read-only inspection of file headers, version strings and bundle signatures plus record search; the upstream universal-modder CLI is explicitly not copied, run or depended on (read as data only)
paths_read:
  - the estate record first: field notes, bloch, and the intake manifest for the title and its engine (machine: hatch / primo, per record home)
  - the game's install tree, read-only: executables and architecture, engine/version evidence, protection in or around the folder, loaders/frameworks, and mod/save/config/log locations (machine: primo — corpus work sits in the primo seats/originals homes, of record)
paths_written:
  - the written recon plan naming the chosen extraction route, and a templated field note (versioned frontmatter, gotchas in symptom-cause-fix form) filed into the field-note knowledge base with its index — the bundle names the knowledge base's shape, not a single fixed path (machine: hatch or primo, per lane record home)
processes_services:
  - none — no unit, daemon, process or port is started; judgment gates seat a reviewer role (an agent seat), not a service
sibling_skills:
  - game-re-intake (SK-0417) — intake, which this recon feeds
  - ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games (SK-0030) — owns the extraction itself through the fathom MCP; the playbooks here tell a lane what to expect
  - ai-mcp-mcp-skill-over-mcp-async-operate-bloch (SK-0034) — filed field notes ingest there as searchable lessons
external_services:
  - github.com/rehan-remade/universal-modder (MIT) — the clean-room adaptation source, read as data only; its hosted paid asset-generation services are parked and excluded entirely under the no-spend rule, and no hosted generation service is carried or recommended

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
