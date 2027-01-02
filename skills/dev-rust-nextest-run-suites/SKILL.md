---
name: dev-rust-nextest-run-suites
description: "Run this side's Rust test suites with cargo-nextest: list, run, filter and profile use on the estate's real workspace shapes (the torogao multi-crate workspace and single-package crates like smoulder), reading failures, the doctest split owed to cargo test, the primo heavy-broker route for large suites, and the honest coverage state. Use when asked to run, list, filter, or triage Rust tests in an NTRanch repo, or to say what a suite's result was."
compatibility: "Requires cargo-nextest 0.9.151 at /usr/bin/cargo-nextest and cargo 1.101.0, both on primo; large suites run through the primo heavy broker."
content_label: nsfw
metadata:
  domain: research-and-evaluation
  language: rust
---

# Rust Test Suites — cargo-nextest (NTRanch side)

## Purpose

This side's Rust work has a test runner and, until now, no skill for
it. The runner of record is cargo-nextest, verified on primo this
authoring run: cargo-nextest 0.9.151 at /usr/bin/cargo-nextest , run
with cargo 1.101.0. This skill is the running leg only: listing,
running, filtering, reading failures, and reporting results. It
teaches no test-writing doctrine, no CI configuration (estate repos
carry no CI), and no coverage numbers.

## The two workspace shapes on this side

Verified firsthand in the NTRanch mirrors on primo:

- **The large workspace — torogao.** The root manifest —
  ~/.GH/NTRanch/torogao/Cargo.toml — is a [workspace] whose members
  live under the crates directory (well over a hundred member
  crates). Tests live in two places: per-crate tests directories
  (the torogao-app and torogao-cli crates both carry one) and
  in-module test modules. A full workspace run is a heavy job —
  see the broker section below.
- **The single-package crate — smoulder.** The repo —
  ~/.GH/NTRanch/smoulder — is one [package] (edition 2024), no
  workspace. Its tests are in-module (mod tests inside the src
  modules). Verified this run:
  `cargo nextest list` reports 24 tests and `cargo nextest run`
  passes 24/24. This is the scale that runs directly, no broker.

## Core commands

Run from the repo root (the workspace root for torogao):

- `cargo nextest list` — build and list every test nextest will run,
  without running them. Use it to prove a filter or a package
  selection names what you think it names before a long run.
- `cargo nextest run` — build and run the whole selection, each test
  in its own process, in parallel.
- `cargo nextest run -p <crate>` — one workspace member only. On the
  torogao workspace this is the normal way to run a lane's suite
  without paying for the whole tree.
- `cargo nextest run --no-run` — compile the test binaries and stop.
  Use it to separate a build failure from a test failure.
- `cargo nextest run -E 'test(<substring>)'` — filterset selection.
  Verified on smoulder: `-E 'test(guard)'` selected exactly the 8
  `guard::tests::*` tests (8 run, 16 skipped). Positional arguments
  are substring name filters: `cargo nextest run guard` selects the
  same family less precisely.
- `cargo nextest run --retries 2` — retry failing tests; a test that
  passes on retry is reported flaky, not passed-clean. Report it as
  flaky when you report the run.
- `cargo nextest run --no-capture` — run serially with test output
  shown live; the debugging form for one failing test, not the
  suite form.

## Profiles — the honest state

There is **no nextest configuration anywhere on this side**: a find
across every NTRanch mirror on primo returns zero files under the
nextest configuration name. Consequences:

- Only the built-in `default` profile exists. `cargo nextest run
  --profile <name>` with any other name fails, because the profile
  is not defined anywhere.
- Everything a profile would set (retries, failure output, test
  threads) must be passed as command-line flags per run, as above.
- Writing a nextest configuration file for a repo is a repo change
  with its own review, not a step in running a suite. Do not create
  one as a side effect of a test run.

## Reading failures

- The run ends with a summary line of the form
  `Summary [ <time>] N tests run: X passed, Y failed, Z skipped`.
  That line is the result of record: quote its numbers exactly.
- Failing tests are listed as `FAIL` lines with their duration and
  full test path (`<binary> <module>::tests::<name>`); the failing
  test's captured output is shown with the failure. To see one
  failure in full, re-run just it:
  `cargo nextest run -E 'test(<name>)' --no-capture`.
- A compile failure is not a test failure: nextest stops at the
  build and no summary line appears. Report it as a build failure
  and name the crate cargo names.
- Skipped counts come from filters and `#[ignore]`, not from
  failures. A run with skips you did not select is a finding —
  check the filter before reporting green.

## The doctest split — the cargo test leg still owed

nextest does not run doctests; it runs unit and integration tests
only. Verified on smoulder: its nextest list is exactly the 24
in-module tests, and the doctest leg is a separate command,
`cargo test --doc`, which runs and reports on its own (smoulder
currently carries 0 doctests, so its leg passes empty — the leg is
still owed wherever doc examples exist). A suite report that claims
"all tests pass" from a nextest run alone is incomplete wherever
the crate carries doctests: run `cargo test --doc` for the same
selection and report both legs.

## The primo sccache refusal — verified cure

primo's cargo config — ~/.cargo/config.toml — sets the
rustc-wrapper to /usr/bin/sccache . In some shells the run dies
before listing anything with:

```
sccache: incremental compilation is prohibited: Unset CARGO_INCREMENTAL to continue.
```

Verified this run: prefixing the command with an empty wrapper —
`RUSTC_WRAPPER= cargo nextest run` — bypasses sccache and the suite
lists and runs normally (smoulder 24/24, filter run 8/8). Use that
prefix when you see the refusal; do not edit the shared cargo
config to cure a single run.

## Large suites go through the heavy broker

This side's lanes run large cargo suites under primo's heavy
broker: one brokered job at a time across all classes, admitted
under a declared memory peak with a 12 GiB floor. The route:

1. Put the nextest invocation in a script file in your seat.
2. Submit the script — never an interpreter line — through the
   canonical driver:
   ~/.local/share/pax/heavy-broker/run_brokered.sh [--job-id <id>] [--class cpu] [--peak-gb <N>] <script>
3. One logical job keeps one job-id across every retry and driver
   generation; minting a fresh id per retry resets the job's place
   in line and starves it.

Single-crate suites at smoulder scale run directly. If in doubt
whether a run is broker-sized, list first (`cargo nextest list`)
and judge by the test count and the workspace size.

## Coverage — stated honestly

There is **no working coverage command on primo today**:

- The cargo-llvm-cov wrapper is **not installed** (verified: no
  cargo-llvm-cov binary on primo). The cargo llvm-cov subcommand
  therefore does not run, and this skill does not teach it as a
  route.
- The underlying LLVM tools exist — /usr/bin/llvm-cov , with the
  versioned llvm-cov-20 and llvm-cov-22 beside it — but the
  wrapper that wires them into cargo is the estate route, and it
  is absent.
- The enablement step is a toolchain install — putting
  cargo-llvm-cov on primo — which is an Owner/toolchain act, not
  something a test run does on the side.
- Until that lands: never state a coverage number for any suite on
  this side, and never present a coverage command as if it works.
  A request for coverage gets this paragraph, plainly.

## Scope fences

- No test-writing doctrine: what a test should assert is not this
  skill's subject.
- No CI YAML: estate repos have no CI; do not author any.
- No database test tooling: this side carries zero sqlx manifests
  (verified across the NTRanch mirrors), so no sqlx leg exists here.
- Results are reported from the summary line of an actual run.
  A suite that was not run has no result.
