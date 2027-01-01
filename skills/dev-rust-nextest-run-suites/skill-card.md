# Skill Card: dev-rust-nextest-run-suites

## Description: Run this side's Rust test suites with cargo-nextest: list, run, filter and profile use on the estate's real workspace shapes (the torogao multi-crate workspace and single-package crates like smoulder), reading failures, the doctest split owed to cargo test, the primo heavy-broker route for large suites, and the honest coverage state.

This skill is ready for use within the Owner's estate.

## Owner — the Owner

### License/Terms of Use: Apache-2.0

## Use Case: Run, filter, and honestly report an NTRanch-side Rust test suite: nextest for unit and integration tests, cargo test for the doctest leg, the broker for workspace-scale runs.

## Requirements / Dependencies:

- cargo-nextest 0.9.151 at /usr/bin/cargo-nextest on primo, and cargo 1.101.0
- The primo heavy broker for workspace-scale suites
- references/ in this skill (estate artefacts the facts rest on)

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** A nextest-only report is read as full-suite green while doctests never ran

**Mitigation:** The skill names the doctest split as a leg still owed to `cargo test --doc` and requires both legs in a complete report.

**Risk:** A coverage number is quoted from a tool that is not installed

**Mitigation:** The skill states cargo-llvm-cov is not installed on primo, names the enablement step as a toolchain act, and bars stating any coverage number until it lands.

**Risk:** A workspace-scale run is launched unbrokered or re-registered under fresh job-ids until it starves

**Mitigation:** The skill routes large suites through the canonical broker driver with one job-id per logical job.

## Reference(s):

- references/ in this skill
