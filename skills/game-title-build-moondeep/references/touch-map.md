# Touch map — game-title-build-moondeep

Build MoonDeep (NTRanch): core-first Rust slices (moondeep-core / moondeep-app Bevy desktop / moondeep-slint Slint 1.19.1 Android), G0–G6 gates, conditioning-track data authoring and festival/demo shipping. The repo of record is NTRanch/MoonDeep, primo mirror ~/.GH/NTRanch/MoonDeep (of record, not live-verified).

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - cargo — Rust toolchain, builds/tests/clippy/fmt for moondeep-core/-app (invoked in the repo tree on primo)
  - cargo ndk — packaging precedent `cargo ndk -t arm64-v8a -t x86_64` for the Slint/Android shell, with build.rs compiling .slint sources (of record; bundle warns the checked-out design branch carried only APK .idsig artefacts — re-verify before claiming an APK build)
paths_read:
  - $HOME/.GH/NTRanch/MoonDeep/ (machine: primo) — docs/roadmap.md, docs/design-conditioning-tracks.md, docs/design-hypnosis.md, docs/slint-android-architecture.md, .agents/memory/, and the repo-local skills/moondeep/SKILL.md (source of truth for this central copy)
paths_written:
  - $HOME/.GH/NTRanch/MoonDeep/ (machine: primo) — slice code in moondeep-core/-app/-slint, track-data records, tuning module, gate/test output, .agents/memory/decisions.md and findings inbox, demo/festival packages
processes_services:
  - none — headless core tests and desktop/Android shells are run ad hoc; no unit or port is named
sibling_skills:
  - game-nsfw-authoring-author-moondeep-animation (SK-0283) — MoonDeep animation authoring, explicitly not this skill
  - game-title-build-moondeep-plate-packages (SK-0438)
external_services:
  - github.com — NTRanch/MoonDeep repo host; account/connector auth class, no secret values recorded

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, evals/files (track-draft, shell-notes)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: estate Rust toolchain is rustup-managed (nightly default, Owner ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
