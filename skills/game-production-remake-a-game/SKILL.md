---
name: game-production-remake-a-game
description: >-
  Run one D-1563 rebuild: take an NTRanch game — an original jam title or a
  Lane D study target — to native Linux + Android, Rust, English, with
  systems/play parity against its oracle. Covers population sort and rung
  verification, the R0 consolidation audit, spec assembly under the grade
  vocabulary, the D-1560 translation inventory, parity-checklist +
  obligations-ledger construction, the S4/S5 build anatomy and Android route,
  the G1–G10 gate set with the planted-error control protocol, and the lessons
  close-out that feeds skills and MCP tooling. Use when starting, staging, or
  gating a D-1563 rebuild run; writing a wave brief; consolidating an
  S5-lineage title; or closing out a rebuilt title. Trigger keywords: remake a
  game, D-1563 run, wave brief, rebuild pipeline, parity checklist,
  obligations ledger. Do not use for SFW or Qompass-side rebuilds — the D-1563
  procedure is the NTRanch lane's programme, and engine separation keeps the
  orgs' trees apart.
compatibility: Requires the estate programme of record on hatch (ntr-games-rebuild-20261116 PIPELINE.md and CENSUS.md), an isolated clone on primo for the build work, and the fathom rung for disassembly; doctrine lives in PIPELINE.md, this skill is the procedure.
metadata:
  domain: game-development
  content_label: adult
---

# Remake a Game — the D-1563 rebuild procedure

NTRanch lane (origin_lane=ntranch, content_label=nsfw on every
record the run produces). Doctrine of record:
`~/workspace/ntr-games-rebuild-20261116/PIPELINE.md` (the stage
map, gate definitions, and lessons-loop law); census of record:
`~/workspace/ntr-games-rebuild-20261116/CENSUS.md`. This skill
distils the pipeline + the Magic Coin pilot lessons
(`LESSONS-coin.md` in the programme dir) into the order of work.
v0.2 — distilled from one completed pilot; expect revision at
every close-out (§8 is how). D-1587 (2026-11-16) added the
mandatory fathom disassembly rung (§3a).

**Standing law, never re-litigated in a run:** S2c eligibility
as amended (Owner ruling, 2026-11-17; PIPELINE.md §0 Amendment,
rebuild CENSUS.md §0 Correction): the eligibility verification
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
strings are estate-authored English. The 2026-11-18 Teaching
Feeling carve-out in PIPELINE.md stands separately and is not
lifted by this amendment. ~~Torogao is the one build/runtime engine (D-457) —
proven capabilities land in a Torogao layer.~~ **Struck
2026-12-01 (rule 13):** superseded by the Owner's 2026-12-01
independence ruling — lumen and torogao are each usable
independently of the other; shared mechanisms land as
self-contained shared-core crates each app bundles on its own;
neither engine is a runtime dependency of the other. MoonDeep
itself builds in its own `moondeep-slint` crate. Proven
capabilities land in the engine or shared-core crate the work
actually serves. No pushes without
the Owner's per-push word; local commits on
`pax/<game>-rebuild-<date>` branches. Audio: files only, never
played. Eye/ear verdicts are the Owner's — gates produce D-221
verdict packs, never self-PASS art.

## 1. Population sort

Find the title in the census and verify its rung yourself —
records drift, and **no rung is ever rounded up**. Population A
(originals) enters with Lane D S0–S3 discharged by its own repo;
Population B (study targets with S4/S5 lineage) enters with
S0–S5 discharged *somewhere* — §2 finds where; Population C
executes from its first undischarged rung. If the census and the
disk disagree, the disk wins and the census gets a correction
note in the run's close-out.

## 1a. Premise-only entry mode (amendment vi, 2026-12-02)

Not every commission has a binary. **Premise-only entry:**
the premise is studied from a public page only (page census →
`docs/INTAKE.md` → `docs/DESIGN.md`), **no binary is downloaded
or executed**, and the design is estate-original. Worked
example: `where-she-asks-to-fall` (premise from the public itch
page for "100 Days of Self Hypnosis", Fadai Games; ruling
D-1140; versioned independently at 0.1.0, systems crate gated,
no playable shell yet). Rules for this mode: the hash-before-
extract and census rungs of `game-re-intake` and the §3a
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
- Work in an isolated clone on primo
  (`~/.local/share/pax/ntr-rebuild-<game>-<date>/`); the S5
  workdirs and every tree dirty in ways you didn't make are
  read-only evidence. Never commit to an existing branch.
- Baseline first: run the existing test suites in scope and
  record the numbers before changing anything.

## 3. Spec assembly

Grade vocabulary MEASURED > DERIVED > REVIEW; every number
cites its artifact (D-713); UNKNOWNs go in a register, never
filled. Corpus-first: check the Lane D corpus/spec packs before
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

## 3a. Fathom disassembly — mandatory rung (D-1587)

Every run takes the title down to source-level evidence with
fathom (the estate clean-room RE MCP; its IL2CPP native rung
for Unity titles) BEFORE the spec freezes: decompiled
pseudocode / annotated disassembly digests for the
behaviour-bearing code paths (game loop, state machines,
scheduling, numeric rules, save-format logic, UI flow control,
file formats). Rules:

- Disassembly output is **study evidence**, stored in the
  primo workdir; the shipped Rust is written from the spec.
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
- **Security audit (D-1588, Owner 2026-11-16):** the study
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
- **Routing (D-1588):** disassembly of NSFW materials runs on
  NSFW-capable lanes (the factory lane / local stack), never
  left sitting with a lane that will refuse or stall on the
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
(3 titles in its corpus — `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games`'s R2
row lists `godot 3`), but neither fathom nor
`game-re-intake` carries a codified
Godot extraction/decompile rung — the GDRE route is per-title
only (validated per-title: e.g. Vesper Isles 139/139 scripts),
never a standing gated rung. This section is the record of
that route until a rung is codified.

## 3b. Adaptation tranche — from extraction to a named first tranche

Where a run adapts a studied title's mechanisms into an estate
title (rather than rebuilding the title itself), the stage map
gains: fathom extraction → per-mechanism **ADOPT / ADAPT / AVOID**
verdicts (each citing the measured mechanism and the substrate
constraint it was judged against) → a **named first tranche**
scoped to the deterministic, presentation-safe subset, with its
gates and its festival/placement ruling stated before any build.
Pattern of record: Aura2 → MoonDeep, tranche **A2-1 "Telegraphed
Sequence + Authored Objectives"**
(`~/workspace/aura2-fathom-20261201/ADAPTATION.md`). The tranche
is named and gated in the adaptation map; it is not built by the
map lane.

## 4. Translation inventory

Produce the D-1560 manifest (id, source text, detected language
among zh/ja/ko/es/ar/it + English passthrough, direction,
English translation, provenance). Two modes: **audit** for
originals (estate-authored text — the deliverable is the sweep
proving shipped strings are English and original-free) and
**study** for study targets (the manifest inventories the
original's text as RE material; the build's strings are written
fresh against the dynamics spec). The manifest is a programme
record, never a build input.

## 5. Oracle construction

The parity checklist + D-1097 obligations ledger are authored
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
**standalone repos** (Owner ruling D-1568), not as modules
inside a programme workdir or a torogao-app host: one systems
crate (e.g. `torogao-coin`, `torogao-milkfactory`,
`torogao-modapp`, `torogao-timestop`, `torogao-fall`) + one
schema-versioned RON dynamics file + a smoke binary, and —
where a shell exists — a separate `-android` crate in the
same standalone repo. The dependency runs **app → systems
crate, never reverse**; no remake crate depends on
torogao-app at runtime. This reconciles §6 with the
2026-12-01 independence strike in the standing law above
(lumen/torogao independence; shared mechanisms as
self-contained shared-core crates): ~~in-crate shell module +
separate `-android` crate + torogao-app host (Lane D §3.4)~~
is struck as the binding shape of record — it describes the
pilot-era programme workdir, not the landed artefacts.
Constants live in exactly one schema-versioned RON file; the
loader refuses typed-UNKNOWN values. **Playable-loop rung**
(pilot lesson 4): the stage bar includes a host a person can
drive through the full session/day loop — scripted skeleton
sessions and fixture smokes are evidence, not a game, and a
run does not close on them. Android from the start: API 26,
Torogao D-212 Route 1 (winit android-activity), pinned-nightly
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
estate-authored presentation code is written against them.
Record the grammar source in the shell crate; a shell whose
presentation was improvised rather than measured is an
OPEN-WITH-REASON obligation, not a discharged one. Magic
Coin is the only one of the five with this rung landed —
the others' shells are named future work, not assumed.

## 7. Gate execution

G1–G10 per PIPELINE §6, all fresh on the final tree, under the
primo build lock (`flock -w 7200
/home/phaedrus/.local/share/pax/night-locks/build.lock`,
`RUSTC_WRAPPER=`, `nice -n 10`): tests (half validation / half
adversarial), clippy -D warnings, fmt --check, theodolite,
twin-run determinism, Linux==Android fixture-hash equality,
clean-extraction smoke, APK build proof, parity walk.
- **Theodolite control protocol** (pilot lessons 2–3): plant
  the error in a **project-linked** file — an unlinked scratch
  file's zeros prove nothing — and **a failed control voids
  every zero it was guarding**, including zeros recorded by
  earlier lanes. The bacon-ls route additionally needs a
  current `.bacon-locations` producer step in the gate script;
  without one its zeros are silent by construction — gate on
  the rust-analyzer route and say so.
- Parity walk: every obligation DISCHARGED (evidence cited) /
  OPEN-WITH-REASON / FAILED. An open half is stated as a half.

## 8. Close-out — the lessons loop

Every run closes with a lessons record (origin_lane +
content_label + evidence from birth): what the tooling got
wrong, what the pipeline lacked, what the next game does
differently. Routing: skill diffs drafted against
`game-re-intake` / `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` / this skill
and applied in-lane; qompassai-lane skill changes are STAGED
proposal files only, never applied across the lane line; MCP
gaps (fathom/torogao/lumen/theodolite) filed as issue notes
(symptom, reproduction, evidence path, suspected layer) in the
run report; bloch candidates in the programme `bloch/` shape.
Mirror into the title's standalone repo only when the gated
shape is a clean file-level correspondence — a repo-shape
change is an Owner-walk item, never a night-lane improvisation.
Record skill-trust outcomes for the skills the run materially
used. The next wave's brief is written or updated from the
lessons before the lane goes quiet.

## Guardrails

- Preconditions: the title is sorted in the population and its entry mode is named (standard or premise-only), the R0 consolidation audit is opened, and the oracle for parity is identified before any build act.
- Forbidden: downloading or executing a binary outside the intake law; committing to an existing branch; claiming parity past the checklist and obligations ledger; letting a gate pass without its planted-error control in the same run.
- Stop conditions: a gate's planted control is not caught, the parity checklist cannot be reconciled, or a lineage record cannot be verified by read — the run halts at that gate and the state is recorded.
- Owner escalation: title selection and population changes, gate waivers, and the close-out verdict on a rebuilt title are the Owner's acts.

## Outputs

- Artefacts and homes: the rebuilt title (native Linux + Android, Rust, English) with its parity checklist, obligations ledger, gate records with controls, and the lessons close-out, in the run's record home of record.
- Verification: the G1–G10 gates pass with their planted-error controls caught, parity is read off the checklist against the oracle, and the Android route is proven by a recorded run.
- Failure output: a failed gate is recorded with its control result — the title is not described as rebuilt past the gate it failed.
