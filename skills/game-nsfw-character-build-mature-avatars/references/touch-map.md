# Touch map — game-nsfw-character-build-mature-avatars

Builds mature pixel-art character variants with Aseprite batch Lua helpers: helpers are gated with luac, trialled on one character, compared pixel-by-pixel against the reference pipeline, and only then run over the fleet with the Owner's go-ahead.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - aseprite — batch mode, headless: `aseprite -b <input.aseprite> --script mature_variant.lua --script-param ...` (Aseprite 1.3.18.6-dev / API 41 of record); install path not stated in the bundle
  - luac5.3 — `luac5.3 -p` syntax gate on every helper script before it runs under Aseprite (Lua 5.3, matching Aseprite's embedded runtime)
paths_read:
  - $HOME/workspace/mature_variant_aseprite.lua (machine: hatch, as named in the bundle) — canonical helper, sha256 c600e9d8…; the degraded trial-era helper is preserved beside it as mature_variant_aseprite.lua.bak-20261130-degraded, never to be restored
  - $HOME/workspace/light-show-mature/fleet-20261130/FLEET-RECORD.md (machine: hatch) — fleet run record
  - the subject character's .aseprite source sheets — path per character
paths_written:
  - variant .aseprite sheets and PNG exports in scratch/project space — identical atlas grid to the base sheets (light-show: 96x192 cells, 4 frames/row, 6 mood rows), path per character
  - a phone-readable side-by-side comparison montage for the trial — path per trial
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - dev-lua-aseprite-apply-tiger-style (SK-0132) — the tiger-style-aseprite prerequisite named in the bundle (batch/CLI/Lua script contract)
  - dev-lua-tiger-style-apply-tiger-style (SK-0146) — the tiger-style-lua prerequisite named in the bundle
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: aseprite
      provisioned_by: host
      note: nixpkgs aseprite is not a clean substitute for the estate install of record
    - binary: luac5.3
      provisioned_by: flake
      flake_attrs: lua5_3
