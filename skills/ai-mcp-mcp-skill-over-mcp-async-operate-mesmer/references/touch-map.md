# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-mesmer

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - mesmer
mcp_tools:
  - canon_show
  - composite_deliver
  - consent_profile_amend
  - consent_profile_create
  - consent_profile_get
  - consent_revoke
  - engagement_respond
  - envelope_check
  - playlist_create
  - playlist_show
  - playlist_start
  - session_close
  - session_open
  - theme_pack_deliver
  - theme_pack_show
binaries:
  - cargo
  - mesmer
  - pass
paths_read:
  - $XDG_DATA_HOME/mesmer (machine: per-machine binding)
  - $XDG_STATE_HOME/mesmer (machine: per-machine binding)
  - $HOME/.local/opt/mesmer/bin/ (machine: primo)
  - $HOME/.local/opt/mesmer/config/ (machine: primo)
  - $HOME/.local/opt/mesmer/specs/ (machine: primo)
paths_written:
  - $HOME/.GH/NTRanch/mesmer (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.local/opt/mesmer/bin/mesmer (machine: primo)
  - $HOME/.local/opt/mesmer/specs/agent-card.json (machine: primo)
  - $HOME/.local/opt/mesmer/specs/server.json (machine: primo)
processes_services:
  - mesmer@.service
sibling_skills:
  - game-nsfw-voice-author-hypno-technique (SK-0325)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/live-surface-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: cargo
      provisioned_by: host
      note: estate Rust toolchain is rustup-managed (nightly default, Owner ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
    - binary: mesmer
      provisioned_by: mcp-server
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
