# Touch map — daddy-style-discipline-apply

Engineering-discipline skill (Daddy Style, promoted from the NTRanch/Hands-On repo, whose SPEC.md §7.4 is the source of truth): it is applied to code under authoring/review in a caller's repo and gates it with the cargo test / clippy / fmt battery plus named determinism gates. It drives no server or service.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - cargo — `cargo test`, `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check` are the named gates when the artefact under discipline is Rust
paths_read:
  - the code under authoring/review in the caller's repo (machine: undetermined — the repo being worked on)
  - the source of truth: SPEC.md §7.4 in the NTRanch/Hands-On repo (machine: primo mirror, of record)
paths_written:
  - the code and records produced under the discipline in the caller's repo (machine: undetermined, as above)
processes_services:
  - none (no unit, process or port)
sibling_skills:
  - none (no sibling skill is named in the bundle)
external_services:
  - none (no external service is called)

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-01)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: estate Rust toolchain is rustup-managed (nightly default, Owner ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
