# Touch map — game-title-integrate-lovense-api

Integrate the Lovense API for Strobe: the Game Mode LAN transport (direct HTTPS POST /command to Lovense Remote on the LAN, QR bootstrap via the Lovense server), pattern design and toy discovery, under the ache safety contract. Strobe uses exactly this one Lovense API family.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none named in the bundle — the integration is strobe-bridge code (Rust) in the Strobe repo; the reference plugin implementation is at ~/strobe-stage2/plugin/ (machine: primo, of record)
paths_read:
  - primo ~/strobe-research/s1-lovense-api.md (machine: primo, of record, not live-verified) — Azoth's S1 research report
  - references/API-REFERENCE.md in this bundle (machine: hatch)
paths_written:
  - strobe-bridge code and its LovenseBridge state machine in the Strobe repo (machine: primo, per project)
processes_services:
  - Lovense Remote app on the user's LAN — Game Mode LAN endpoint POST https://127-0-0-1.lovense.club:30010/command (PC Remote of record; other Remote setups report their own domain and httpsPort); the app token is displayed on the Remote screen, never recorded here
sibling_skills:
  - game-title-develop-strobe (SK-0440)
  - ai-mcp-mcp-skill-over-mcp-async-operate-ache (SK-0032)
external_services:
  - developer.lovense.com — official docs, public, no auth
  - api.lovense-api.com — QR bootstrap POST /api/lan/getQrCode and server route POST /api/lan/v2/command; developer token auth class (issued via the Lovense developer dashboard), never secret values; the server route is rejected for Strobe, the LAN route is the surface

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/API-REFERENCE.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)
