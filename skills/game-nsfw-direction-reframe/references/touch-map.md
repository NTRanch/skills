# Touch map — game-nsfw-direction-reframe

Direction-reframing method for NSFW scenes: a scene's direction is re-specified from the reference clip/still and the current artefact (never from memory), producing a revised direction note for the host production; it renders nothing itself.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — direction/specification method; no binary is named in the bundle
paths_read:
  - the reference clip/still and the current artefact for the scene — paths per production
paths_written:
  - the revised direction note/spec for the scene — in the host production's records, path per production
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - game-nsfw-face-specify-nsfw-face-states (SK-0292)
  - game-nsfw-face-author-ahegao-scenes (SK-0291)
  - game-nsfw-scene-author-nsfw-intimate-scenes (SK-0321)
  - game-mechanics-design-kink-systems (SK-0391)
  - game-nsfw-voice-stage-nsfw-vocalization (SK-0327)
  - game-nsfw-sfx-voice-ftune (SK-0402)
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)
