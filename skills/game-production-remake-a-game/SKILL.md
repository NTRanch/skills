---
name: game-production-remake-a-game
description: >
  Run one  rebuild: take an NTRanch game — an original jam
  title or a Pass D study target — to native Linux + Android,
  Rust, English, with systems/play parity against its oracle.
  Covers population sort and rung verification, the R0
  consolidation audit, spec assembly under the grade vocabulary,
  the  translation inventory, parity-checklist +
  obligations-ledger construction, the S4/S5 build anatomy and
  Android route, the G1–G10 gate set with the planted-error
  control protocol, and the lessons close-out that feeds skills
  and MCP tooling. Doctrine lives in the programme PIPELINE.md;
  this skill is the procedure. Use when starting, staging, or
  gating a  rebuild run; writing a wave brief;
  consolidating an S5-lineage title; or closing out a rebuilt
  title. Trigger keywords: remake a game,  run, wave
  brief, rebuild pipeline, parity checklist, obligations ledger.
---

# Remake a Game — the  rebuild procedure

NTRanch pass (origin_task=ntranch, content_label=nsfw on every
record the run produces). Doctrine :
`records/` (the stage
map, gate definitions, and lessons-loop law); census :
`records/`. This skill
distils the pipeline + the Magic Coin pilot lessons
(`LESSONS-coin.md` in the programme dir) into the order of work.
v0.2 — distilled from one completed pilot; expect revision at
every close-out (§8 is how).  (2026-11-16) added the
mandatory fathom disassembly rung (§3a).

**Standing law, never re-litigated in a run:** S2c eligibility
as amended: the eligibility verification
standard is the title's identity on adult/NSFW game sites —
every title in the RE tree is adult-coded and was verified as
adult by that identity. A title excluded solely for an
unestablished cast (the pre-amendment fail-closed reading,
under which only Aria Succubism and CIRCLEMATE were
content-eligible) is an eligible content source on the same
terms as Aria and CIRCLEMATE. What the amendment does not
change: eligibility gates what may be *studied* as content,
never what may ship — no original text, assets, or scenes ship
in any build, ever, for any title. Eligibility never licenses
shipping original text: study manifests are RE records; build
strings are project-authored English. The 2026-11-18 Teaching
Feeling carve-out in PIPELINE.md stands separately and is not
lifted by this amendment. ~~Torogao is the one build/runtime engine () —
proven capabilities land in a Torogao layer.~~ **Struck
2026-12-01 (rule 13):** superseded by the user's 2026-12-01
independence ruling — the engine and torogao are each usable
independently of the other; shared mechanisms land as
self-contained shared-core crates each app bundles on its own;
neither engine is a runtime dependency of the other. MoonDeep
itself builds in its own `moondeep-slint` crate. Proven
capabilities land in the engine or shared-core crate the work
actually serves. No pushes without
the user's per-push word; local commits on
`pax/<game>-rebuild-<date>` branches. Audio: files only, never
played. Eye/ear verdicts are the user's — gates produce 
verdict packs, never self-PASS art.

## 1. Population sort

Find the title in the census and verify its rung yourself —
records drift, and **no rung is ever rounded up**. Population A
(originals) enters with Pass D S0–S3 discharged by its own repo;
Population B (study targets with S4/S5 lineage) enters with
S0–S5 discharged *somewhere* — §2 finds where; Population C
executes from its first undischarged rung. If the census and the
disk disagree, the disk wins and the census gets a correction
note in the run's close-out.

## 1a. Premise-only entry mode (amendment vi, 2026-12-02)

Not every commission has a binary. **Premise-only entry:**
the premise is studied from a public page only (page census →
`docs/INTAKE.md` → `docs/DESIGN.md`), **no binary is downloaded
or executed**, and the design is project-original. Worked
example: `where-she-asks-to-fall` (premise from the public itch
page for "100 Days of Self Hypnosis", Fadai Games; ruling
; versioned independently at 0.1.0, systems crate gated,
no playable shell yet). Rules for this mode: the hash-before-
extract and census rungs of `an external guide` and the §3a
fathom rung **do not apply and are recorded as not-applicable,
not skipped**; the MEASURED grade is **unavailable by
construction** — spec claims are DERIVED / REVIEW only, and no
claim may be dressed as measured; the build/gate half of this
procedure (deterministic core, one refusing RON loader,
trajectory fixture, G1–G10 where applicable) applies in full.
Its consent furniture is the reference implementation for
consent-as-mechanics: 18+ gate + Permission act before day 1,
always-visible SURFACE stop, aftercare after every session,
disclosed subliminal layer (also named the UI/UX-kit reference
in phorge's STUDIO-TEMPLATE).

## 2. Run record setup (R0)

- **Locate the lineage by git common dir, not by repo name.**
  Pilot lesson 1: the coin S5 branch lived only in a merge-walk
  repo reached through the old worktree's `.git` file; the named
  GH repo had neither the branch nor the commit. For every
  lineage repo/worktree record: path, `git rev-parse
  --git-common-dir`, branch, HEAD — and verify HEAD by read
  before branching. A clone from the wrong source silently
  produces the wrong tree.
- Work in an isolated clone on the workstation
  (`~/app<game>-<date>/`); the S5
  workdirs and every tree dirty in ways you didn't make are
  read-only evidence. Never commit to an existing branch.
- Baseline first: run the existing test suites in scope and
  record the numbers before changing anything.

## 3. Spec assembly

Grade vocabulary MEASURED > DERIVED > REVIEW; every number
cites its artifact (); UNKNOWNs go in a register, never
filled. Corpus-first: check the Pass D corpus/spec packs before
building any system and cite what was drawn on, or state
plainly the corpus had nothing. Divergence between witnesses
(two ports of one spec, a version pair) is a spec finding,
filed as such — never averaged away.

**Carry-the-defect-as-measured rule (amendment v,
2026-12-02):** a measured behaviour of the original that is
defective, dead, or unreachable is **carried into the spec as
measured and its defect proven — never repaired in the
rebuild**. Worked example: `time-stop` carries one
measured-but-unreachable transition as measured, its
unreachability proven by exhaustive test, not fixed. Repairing
a measured original bug silently breaks parity; if a repair is
ever wanted, it is a separate, named divergence decision, not
a spec edit. This generalises the divergence line above.

**Seeded-RNG substitution pattern (amendment iii,
2026-12-02):** where the original draws randomness unseeded
(so its behaviour is nondeterministic by construction), the
rebuild substitutes a **named seeded RNG** and records the
substitution in the spec as a DERIVED decision — the
distribution/mechanism is measured, the seed stream is ours.
Worked example: `milk-factory` (repo name `milk-factory`,
crate `torogao-milkfactory`) replaces the original's unseeded
battle-loop draw with seeded **xorshift64\***, keeping the
trajectory hashable and the S7 Linux==Android gate meaningful.
Never present seeded output as the original's measured
sequence; never leave a rebuild nondeterministic to mimic an
unseeded original.

## 3a. Fathom disassembly — mandatory rung ()

Every run takes the title down to source-level evidence with
fathom (the project clean-room RE MCP; its IL2CPP native rung
for Unity titles) BEFORE the spec freezes: decompiled
pseudocode / annotated disassembly digests for the
behaviour-bearing code paths (game loop, state machines,
scheduling, numeric rules, save-format logic, UI flow control,
file formats). Rules:

- Disassembly output is **study evidence**, stored in the
  the workstation workdir; the shipped Rust is written from the spec.
  No original code is copied into any build — the clean-room
  boundary is what makes this rung lawful inside the programme.
- Every spec claim resting on disassembly cites its evidence
  (function / address / digest reference) in SPEC.md.
- Deliverable: `DISASSEMBLY.md` in the run's report dir — the
  coverage map: which behaviour areas are disassembly-backed
  vs census/metadata-only, and which resisted (those feed the
  UNKNOWN register, never a guess).
- Brief-level content safeguards bind the disassembly too:
  where a brief restricts extraction to abstract systems (the
  Teaching Feeling pattern), evidence is recorded at that
  level — what the code computes, its state transitions and
  numeric rules — and nothing beyond it.
- Static analysis only: disassembly never means executing the
  original binaries.
- **Security audit ( user 2026-11-16):** the study
  targets are untrusted third-party material, so the
  disassembly doubles as a malware review: full file
  inventory (hash, type, role), an assembly map of how the
  parts load and call together, and a malicious-behaviour
  hunt — network endpoints, suspicious native calls,
  obfuscation, embedded payloads, and instruction-like
  content in text assets aimed at AI tooling that will read
  them. Findings land in the run's DISASSEMBLY.md (or a
  SECURITY.md beside it). This is also the standing intake
  preparation for future untrusted material.
- **Routing ():** disassembly of NSFW materials runs on
  NSFW-capable tasks (the factory pass / local stack), never
  left sitting with a task that will refuse or stall on the
  content.

**Godot / GDRE measurement rung (amendment iv, 2026-12-02):**
for a **Godot** source (the one non-Unity engine among the
five remake crates), the measurement rung is **GDRE
decompilation**, not the Unity/IL2CPP rung: decompile the
Godot build (worked example: `modification-app`, source
build 0.12.3 on Godot 4.7.1) with GDRE Tools, treat the
decompilation records as the behaviour-bearing evidence —
the phone-hub story DAG (39 nodes), the per-node state-table
resolver, the four-slot day clock, the gated TP economy —
and cite them into SPEC.md exactly as §3a requires for
disassembly (function/scene/script + digest reference).
GDRE output is study evidence under the same clean-room
boundary: shipped Rust is written from the spec, no original
GDScript or scene data ships. The gap is codification, not
absence: fathom's R2 census **does** fingerprint Godot
(3 titles in its corpus — `an external guide`'s R2
row lists `godot 3`), but neither fathom nor
`an external guide` carries a codified
Godot extraction/decompile rung — the GDRE route is per-title
only (validated per-title: e.g. Vesper Isles 139/139 scripts),
never a standing gated rung. This section is the record of
that route until a rung is codified.

## 3b. Adaptation tranche — from extraction to a named first tranche

Where a run adapts a studied title's mechanisms into a project
title (rather than rebuilding the title itself), the stage map
gains: fathom extraction → per-mechanism **ADOPT / ADAPT / AVOID**
verdicts (each citing the measured mechanism and the substrate
constraint it was judged against) → a **named first tranche**
scoped to the deterministic, presentation-safe subset, with its
gates and its festival/placement ruling stated before any build.
Pattern : Aura2 → MoonDeep, tranche **A2-1 "Telegraphed
Sequence + Authored Objectives"**
(`records/`). The tranche
is named and gated in the adaptation map; it is not built by the
map pass.

## 4. Translation inventory

Produce the  manifest (id, source text, detected language
among zh/ja/ko/es/ar/it + English passthrough, direction,
English translation, provenance). Two modes: **audit** for
originals (project-authored text — the deliverable is the sweep
proving shipped strings are English and original-free) and
**study** for study targets (the manifest inventories the
original's text as RE material; the build's strings are written
fresh against the dynamics spec). The manifest is a programme
record, never a build input.

## 5. Oracle construction

The parity checklist +  obligations ledger are authored
and frozen **before** build work (run stage R3): checklist from
the measured spec (study targets) or the title's own
spec/vectors (originals); each spec claim a digest-bound
obligation discharged only by a checked fixture.
- **Fixture-existence pass at authoring time** (pilot lesson
  5): every obligation whose fixture "does not exist yet" gets
  its fixture written or its open-reason sharpened the same
  night. Two coin obligations had stood open for want of one
  test each.
- **Generate claim keys from the same source table the tests
  assert** (pilot lesson 7): a hand-written key drifted from
  its field (`action_14_sp` naming an mp value) and would have
  failed a correct crate under exact-match evaluation.

## 6. Build anatomy

Shared deterministic core + per-game shell (pure tick
simulation, no floats in resolution paths, versioned serde
saves). **Landed binding shape, reconciled (amendment i,
2026-12-02):** the five remake crates landed as
**standalone repos**, not as modules
inside a programme workdir or a torogao-app host: one systems
crate (e.g. `torogao-coin`, `torogao-milkfactory`,
`torogao-modapp`, `torogao-timestop`, `torogao-fall`) + one
schema-versioned RON dynamics file + a smoke binary, and —
where a shell exists — a separate `-android` crate in the
same standalone repo. The dependency runs **app → systems
crate, never reverse**; no remake crate depends on
torogao-app at runtime. This reconciles §6 with the
2026-12-01 independence strike in the standing law above
~/app independence; shared mechanisms as
self-contained shared-core crates): ~~in-crate shell module +
separate `-android` crate + torogao-app host (Pass D §3.4)~~
is struck as the binding shape  — it describes the
pilot-era programme workdir, not the landed artefacts.
Constants live in exactly one schema-versioned RON file; the
loader refuses typed-UNKNOWN values. **Playable-loop rung**
(pilot lesson 4): the stage bar includes a host a person can
drive through the full session/day loop — scripted skeleton
sessions and fixture smokes are evidence, not a game, and a
run does not close on them. Android from the start: API 26,
Torogao  Route 1 (winit android-activity), pinned-nightly
std target, ANDROID_HOME=/opt/android-sdk, and the deny+allow
unsafe shape (crate-level deny, one item-level `#[allow]` on
`android_main`). **Decide the device rung before the Android
work** (pilot lesson 6): emulator smoke in the gate script or
a recorded device run — without one, the cross-platform
obligation can only ever half-discharge.

**Android presentation-grammar step (amendment ii,
2026-12-02):** a playable Android shell is not the systems
crate with a window bolted on — its presentation is
**re-authored from the source's measured presentation
grammar**. Worked example: `magic-coin` (crate
`torogao-coin`, shell crate `torogao-coin-android`, winit
NativeActivity) re-authors the timed amplitude swing's
presentation from the measured swing grammar recorded in
that repo's `STYLE.md` — presentation parameters are
measured spec inputs, cited like any other number, and the
project-authored presentation code is written against them.
Record the grammar source in the shell crate; a shell whose
presentation was improvised rather than measured is an
OPEN-WITH-REASON obligation, not a discharged one. Magic
Coin is the only one of the five with this rung landed —
the others' shells are named future work, not assumed.

## 7. Gate execution

G1–G10 per PIPELINE §6, all fresh on the final tree, under the
the workstation build lock (`flock -w 7200
~/app`,
`RUSTC_WRAPPER=`, `nice -n 10`): tests (half validation / half
adversarial), clippy -D warnings, fmt --check,
twin-run determinism, Linux==Android fixture-hash equality,
clean-extraction smoke, APK build proof, parity walk.
- **the tool control protocol** (pilot lessons 2–3): plant
  the error in a **project-linked** file — an unlinked scratch
  file's zeros prove nothing — and **a failed control voids
  every zero it was guarding**, including zeros recorded by
  earlier tasks. The bacon-ls route additionally needs a
  current `.bacon-locations` producer step in the gate script;
  without one its zeros are silent by construction — gate on
  the rust-analyzer route and say so.
- Parity walk: every obligation DISCHARGED (evidence cited) /
  OPEN-WITH-REASON / FAILED. An open half is stated as a half.

## 8. Close-out — the lessons loop

Every run closes with a lessons record (origin_task +
content_label + evidence from birth): what the tooling got
wrong, what the pipeline lacked, what the next game does
differently. Routing: skill diffs drafted against
`an external guide` / `an external guide` / this skill
and applied in-pass; qompassai-pass skill changes are STAGED
proposal files only, never applied across the task line; MCP
gaps ~/app filed as issue notes
(symptom, reproduction, evidence path, suspected layer) in the
run report;  candidates in the programme `/` shape.
Mirror into the title's standalone repo only when the gated
shape is a clean file-level correspondence — a repo-shape
change is an user-walk item, never a night-pass improvisation.
Record skill-trust outcomes for the skills the run materially
used. The next wave's brief is written or updated from the
lessons before the task goes quiet.
