---
name: daddy-style-discipline-apply
description: >-
  Apply Daddy Style, the Hands-On lane's engineering discipline
  (SPEC 7.4): explicit contracts, assertions stay in, bounded work
  with named bounds, typed errors, determinism, no hidden behaviour,
  safety > performance > developer experience. Use when writing,
  regenerating, refactoring, or reviewing code in NTRanch/Hands-On
  (Rust crates, Lua launchers, trial tooling), or when a Hands-On
  gate requires cargo test / clippy -D warnings / fmt plus a named
  seed and twin-run hash. Trigger keywords: Daddy Style, Hands-On
  engineering discipline, SPEC 7.4, milking-core determinism gates. Not for general Rust style outside Hands-On, or for non-code writing.
compatibility: >-
  Requires the NTRanch/Hands-On tree (primo mirror
  ~/.GH/NTRanch/Hands-On) and a Rust toolchain (cargo test / clippy /
  fmt). Host code is Rust under SPEC 7.4.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: software-development
  content_label: adult
---

# Daddy Style — Hands-On engineering discipline (central promotion)

> **Provenance:** Promoted centrally 2026-12-02 from the repo-local skill `skills/daddy-style/SKILL.md` in `NTRanch/Hands-On` (primo mirror), whose canonical statement is that repo's `SPEC.md` §7.4. Repo file stays source of truth. Added below: the milking-core determinism gates as a named procedure.


# Daddy Style

## Purpose

Apply this lane's engineering discipline to every line of
code in this repository. The discipline evokes the positive
side of a daddy-dom dynamic: **strict requirements set by a
firm, caring authority, for the student's own benefit.** The
rules are known in advance, applied consistently, never
arbitrary. Follow them and the work thrives — deterministic,
safe, predictable, gates pass. Break them and poor outcomes
follow mechanically — nondeterminism, gate failures,
defects — as *consequence, not punishment*. Discipline as
care; the strictness is protective.

Priority order, always: **Safety > Performance > Developer
Experience.**

## The rules

1. **Explicit contracts.** Every function states what it
   requires and what it guarantees. Preconditions are
   checked, not assumed; invariants are named where they
   live. A caller should never have to read a body to know
   its contract.
2. **Assertions stay in.** Contract violations are defects,
   and defects fail loudly at the point of violation — in
   tests and in debug runs alike — never as silent
   fallbacks, defaulted values, or swallowed errors.
3. **Bounded work, named bounds.** Every loop, queue,
   buffer, retry, and accumulation has a bound, and the
   bound is a named constant with a reason. Unbounded growth
   is a defect even when it has not bitten yet.
4. **Typed errors.** Failures travel as typed error values
   that name the refusal (the crate's `LoopOpen { start,
   end }` is the house shape). No stringly-typed errors, no
   panics across module borders, no `unwrap` on a path a
   user action can reach.
5. **Determinism.** Progression is a pure function of ticks
   and events. Fixed-step simulation; rendering and I/O live
   outside the core. A behavior that cannot be reproduced
   from a named seed and an event log is not finished.
6. **No hidden behavior.** No hidden allocation on hot
   paths, no ambient state, no side effects a signature
   does not declare, no configuration that changes behavior
   from outside the record. What the code does is what its
   contracts say it does.
7. **Safety first.** When a rule here conflicts with speed
   or convenience, safety wins and the tradeoff is written
   down where the next reader will find it.

## Gates

Work in this repository is done when all of these pass, per
change:

- `cargo test` — the full suite, including the refusal-path
  cases. Tests here treat locked doors as first-class
  behavior: an affordance that must refuse, refuses with a
  typed error, and a test says so.
- `cargo clippy --all-targets -- -D warnings` — zero
  warnings.
- `cargo fmt --check` — clean.
- Any animation or bake claim carries its determinism
  evidence: a named seed and a twin-run hash that came out
  byte-identical.

## Review checklist

- [ ] Every new loop/queue/buffer names its bound.
- [ ] Every refusal is a typed error value, tested.
- [ ] No new ambient state; the core stays a pure function
      of ticks and events.
- [ ] No hidden allocation or behavior a signature hides.
- [ ] Gate numbers are reported as run — actuals, not
      expectations.


## milking-core determinism gates (centrally added)

`milking-core` is the deterministic fixed-step core: simulation, reaction profiles, expression ladder, authoring gates — no rendering, no I/O, pure functions of ticks and events. A change is gated only when all hold:
- Progression is a pure function of ticks + events from a **named seed**; rendering/I/O stay outside the core.
- Any animation/bake/loop claim carries a **twin-run hash that came out byte-identical** (worked example of record: `codeanim-trial/`, 204/204 artefacts byte-identical across twin runs, hashes shipped with the record).
- Bakes sample a curve to a fixed-step frame table; after the bake, playback is a table lookup, identical everywhere.
- Refusal paths are first-class tests: an affordance that must refuse, refuses with a typed error, and a test says so.

## Guardrails

- **Preconditions:** the work is inside the NTRanch/Hands-On tree, and SPEC.md §7.4 (the repo file) has been read — it stays the source of truth over this summary.
- **Forbidden:** skipping a gate for speed, stripping assertions from a build that ships, silent fallbacks or swallowed errors, stringly-typed errors, and reporting a gate as passed when it was not run.
- **Stop conditions:** a gate cannot run in the current environment — stop and report the gate as unrun with the reason; a claim never stands on an unrun gate.
- **Owner-escalation:** changing SPEC 7.4 itself, or waiving one of its rules for a change, is the Owner's act, never a local edit.

## Outputs

Code changes inside the Hands-On tree, in the repo's existing layout, plus a gate report naming the actuals as run: `cargo test`, `cargo clippy --all-targets -- -D warnings`, and `cargo fmt --check` results, and — for any animation or bake claim — the named seed and the twin-run hash. Verification: the gates themselves, re-run and reported with their real numbers. Failure output: the failing gate's own output or the typed refusal, reported as run — never a summary claim without the run behind it.
