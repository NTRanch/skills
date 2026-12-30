# Touch map — game-title-strobe-publish

Prepare Strobe for publication per PUBLICATION.md in NTRanch/Strobe: the D4 route Steam first, then EroLabs (Android), then Nutaku phase two, plus the staged itch.io upload pattern. Preparation only — submissions, uploads (including butler push), fee payments and account/tax acts are Owner acts.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - butler — itch.io CLI, named only for the Owner's staged push act (`butler login` + push + verify); this skill does not run it
paths_read:
  - $HOME/.GH/NTRanch/Strobe/PUBLICATION.md and TRACKER.md (machine: primo, of record, not live-verified)
  - CHARACTERS.md in the same repo — the adult-cast evidence base
paths_written:
  - store-page drafts, disclosure drafts and pre-flight checklists at the task's own path (per task; no fixed home named)
  - demo zips staged on primo, byte-identical and hash-verified against the gated build (staging path per act, of record)
processes_services:
  - none — no unit, process or port
sibling_skills:
  - game-title-develop-strobe (SK-0440)
  - ai-mcp-mcp-skill-over-mcp-async-operate-itchpack (SK-0636)
external_services:
  - store.steampowered.com / Steamworks — Steam Direct, $100/product fee paid by Owner, partner account + signed agreements (Owner acts)
  - erolabs.com — partnership-gated Android route, terms only in a signed agreement
  - nutaku.net — partnership-gated phase-two route, terms only in a signed agreement
  - itch.io — NTRanch / Nice Thoughts Ranch account (studio account, Owner-owned); push and payout/tax acts are the Owner's

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, evals/files (demo-manifest, store-page-draft)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: butler
      provisioned_by: flake
      flake_attrs: butler
