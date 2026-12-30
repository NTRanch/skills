# Touch map — game-nsfw-sfx-voice-ftune

Fine-tunes one character's NSFW voice effects on the S0–S4 stage scale: writes a per-character performance sheet (per-segment level targets and dynamic-range bands at 48 kHz mono), verifies the generation seat before any take, runs directed continuous takes on estate-local voice routes under the character's locked voice of record, and accepts or re-takes by measured per-second RMS against the sheet — never by ear alone, never by gain-riding.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - undetermined: binaries — the bundle names the estate-local routes (Qwen3-TTS VoiceDesign, Kokoro, Chatterbox) and requires the model snapshot at its pinned revision, hash-checked, and the runtime importable in the running env, but names no binary path or snapshot path; those pins are written into each sitting's record at seat verification
paths_read:
  - the character's stage arc (S0–S4 segments) from the owning scene skill, and the character's locked voice of record (machine: primo, of record — the 2026-12-17 cure found model snapshot, staging seat and runtime absent on primo)
paths_written:
  - undetermined: paths_written — the sitting record (environment pins: model, snapshot, seed, sampling, env versions, written before generation), the performance sheet, and the take files in the output seat; the bundle requires the output seat to exist and be writable but does not name its path (machine: primo)
processes_services:
  - estate-local TTS generation on primo under the seat-verification discipline — no named unit or port in the bundle; a restore follows the LAUNCH.md pattern ending in one detached brokered job (primo heavy broker, of record)
sibling_skills:
  - game-nsfw-voice-stage-nsfw-vocalization (SK-0327) — catalogue stems (vox.* / sfx.*), staging, profiles and layering that support the takes
  - game-nsfw-voice-build-voice-pipeline (SK-0326) — voice lock and admission
  - game-nsfw-face-specify-nsfw-face-states (SK-0292) — faces and stage display, named boundary neighbour
  - game-nsfw-production-enforce-corrections (SK-0319) — this skill's §4 seat verification is cited there as an owning-skill checklist enforcement
external_services:
  - Azoth/Grok-bot access — the realtime/interactive leg only, DESIGNED and UNVERIFIED in the bundle; the baseline's hosted api.x.ai route is explicitly never used and no paid signup is taken

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
