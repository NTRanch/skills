# Touch map — dev-rust-nextest-run-suites

A test-running guidance skill for this side's Rust repos. It invokes
the estate's installed test runner and, for large suites, the primo
heavy broker; it starts no server and holds no state of its own.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - /usr/bin/cargo-nextest — cargo-nextest 0.9.151, verified on primo this run
  - cargo 1.101.0 (system cargo on primo) — the doctest leg, `cargo test --doc`
  - /usr/bin/llvm-cov, /usr/bin/llvm-cov-20, /usr/bin/llvm-cov-22 — present on primo; named only to state the coverage wrapper over them is absent
paths_read:
  - ~/.GH/NTRanch/torogao/Cargo.toml — the large-workspace shape (members under crates/)
  - ~/.GH/NTRanch/torogao/crates/torogao-app/tests/ — per-crate integration-test layout (one of several)
  - ~/.GH/NTRanch/torogao/crates/torogao-cli/tests/ — per-crate integration-test layout (another)
  - ~/.GH/NTRanch/smoulder/Cargo.toml — the single-package shape (edition 2024)
  - ~/.GH/NTRanch/smoulder/src/guard.rs — in-module test layout (one of the modules carrying mod tests); 24 tests listed and run this run
  - ~/.cargo/config.toml — the sccache rustc-wrapper setting behind the verified refusal and cure
  - ~/.local/share/pax/heavy-broker/run_brokered.sh — the canonical broker driver for large suites
  - ~/.local/share/pax/heavy-broker/primo-heavy-broker.sh — the broker itself (usage read this run)
paths_written:
  - undetermined: per-run test output and lane records, written per task in the caller's seat; the skill itself writes nothing
processes_services:
  - the primo heavy broker (one brokered job at a time, 12 GiB admission floor) — only when a suite is broker-sized
sibling_skills:
  - none (no sibling skill is named in the bundle)
external_services:
  - none (no external service is called)

provenance:
  generated_from: firsthand verification on primo during authoring (tool versions, workspace manifests, a live nextest list/run/filter on smoulder, a find for nextest config across the NTRanch mirrors, a check for the coverage wrapper)
  sources: SKILL.md
  date: 2027-01-01
  verification: authored 2027-01-01 (skills-gap follow-ons, worker B1)
