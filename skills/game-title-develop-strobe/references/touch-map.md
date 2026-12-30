# Touch map — game-title-develop-strobe

Develop Strobe (NTRanch/Strobe), the Rust+Bevy adult session game: strobe-core/-game (Bevy 0.20, pinned =0.20.0, --locked)/-bridge/-tui workspace, the Rust-vs-C# port parity proof, heroine stories and the CHARACTERS.md cast book.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - cargo — Rust toolchain, builds/tests the rust/ workspace with --locked (invoked in the repo tree on primo)
paths_read:
  - $HOME/.GH/NTRanch/Strobe/ (machine: primo, of record, not live-verified) — rust/Cargo.toml, TRACKER.md, stories/01-vivienne.md … 10-sadie.md, CHARACTERS.md, book.toml; the in-tree game/ Unity scaffold is reference only
paths_written:
  - $HOME/.GH/NTRanch/Strobe/ (machine: primo) — crate code, story files, CHARACTERS.md, mdBook output from book.toml, gate evidence in TRACKER.md (124 passed / 0 failed, golden hash 631d1066… of record)
processes_services:
  - none — no unit or port; strobe-bridge's Lovense LAN transport is covered by game-title-integrate-lovense-api (SK-0441)
sibling_skills:
  - game-title-integrate-lovense-api (SK-0441)
  - ai-mcp-mcp-skill-over-mcp-async-operate-ache (SK-0032) — bridge safety contract
  - game-title-screen-strobe-assets (SK-0442)
  - game-title-strobe-publish (SK-0443)
external_services:
  - github.com — NTRanch/Strobe repo host and GitHub Releases (demo v0.1.0-demo of record); no secret values recorded

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, evals/files (story-draft, change-note)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: estate Rust toolchain is rustup-managed (nightly default, Owner ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
