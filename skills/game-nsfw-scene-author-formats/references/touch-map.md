# Touch map — game-nsfw-scene-author-formats

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
paths_read:
  - $HOME/workspace/torogao-vocalization-20261127/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/.cargo/bin (machine: per-machine binding)
  - $HOME/workspace/audio-scene-build-20261217/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/audio-scene-build-20261217/fixtures/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/audio-scene-build-20261217/tools/ (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: estate Rust toolchain is rustup-managed (nightly default, Owner ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
