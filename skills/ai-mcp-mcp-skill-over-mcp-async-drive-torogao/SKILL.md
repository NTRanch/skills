---
name: ai-mcp-mcp-skill-over-mcp-async-drive-torogao
description: >-
  Drive Torogao through its CLI, MCP and A2A surface: the torogao
  binary (crates/torogao-cli, server.json registry listing
  io.github.NTRanch/torogao), the decide-apply-op-log manifest
  verbs (49 rig verbs, 27 game verbs), torogao-format and
  torogao-canon-gap work, the generation/edit brokers and the
  ComfyUI migration (native routes ; ComfyUI is
  migration residue, never a dependency), torogao-model and
  torogao-model-mcp, l2d_intake and puppet_contract, render3d
  rung gates, the mobile Slint/GPUI bake-off, and release
  version sync. Use when calling torogao as a tool/server,
  scripting it, checking its tool census, migrating formats,
  running render3d gates, or cutting a Torogao release.
  Distinct from game-engine-operate-torogao-editor (the GUI
  app) and an external guide (animation
  construction). Trigger keywords: torogao cli, torogao mcp,
  server.json, torogao-cli, edit-broker, gen-broker, canon-gap,
  render3d rung, mobile bake-off, torogao release sync,
  torogao-model, l2d_intake, puppet_contract.
---

# Torogao CLI — the tool/server surface

The `torogao` binary package is `crates/torogao-cli` (crates.io
name `torogao`). Run with no arguments it prints its verb line:
`inspect|validate|export-rig|physics-preview|list-templates|instantiate-template|mcp|a2a|registry-dump`
(read live 2026-12-19). In `mcp` mode it serves MCP. Registry
listing: `server.json` — name `io.github.NTRanch/torogao`,
description "Torogao CLI tools: registry, MCP/A2A servers,
scenes, writer, tutorials, toolbox, and conversion". Source
modules in `crates/torogao-cli/src/` (`mcp.rs`, `mcp_server.rs`,
`a2a.rs`, `registry.rs`, `scenes.rs`, `writer.rs`,
`tutorials.rs`, `tracking.rs`, `video.rs`, …) — read the
module, never guess a verb.

**Census discipline:** the agent card 
(`/opt/torogao/specs/agent-card.json`-generated
2026-12-16 from commit `97cf6a1f`) lists **105 tools**, and a
live modern-era stdio probe re-run 2026-12-19
(`server/discover` + `tools/list` against
`/opt/torogao/bin/torogao mcp`) confirms **105 tools, 0
malformed**. Re-probe the installed binary before citing a
count; a count from memory is not evidence. Handshake shape:
this server is modern-era only (2026-07-28) — a legacy
`initialize` is refused by the era guard with the designed
`-32022` "Unsupported protocol version" frame, by design, not
as a fault; open with `server/discover` and carry the
per-request `_meta` fields (`io.modelcontextprotocol/protocolVersion`,
`io.modelcontextprotocol/clientCapabilities`).

## Manifest verbs: decide → apply → op-log

Authoring mutations (`torogao-author`) flow through one pipeline:
`decide()` returns a verdict, `apply` runs only on
`Verdict::Apply`, and every applied op lands in the op-log. There
is no direct-mutation route.

- **Rig verbs: 49 accounted** — 41 implemented, 8 descoped by
  recorded ruling with each capability's home named (CHANGELOG
  0.5.0, ).
- **Game verbs: 27 implemented** — the Amendment's 22 plus Phase 2
  additions (G-01/), same pipeline, with expression evaluator,
  interpreter, and game save schemas.

## Format and canon-gap

- `torogao-format` — the format crate (container, model, limits,
  facecurves, mmd_ingest, jsonfmt). Migrations land here; spec
  files serialize as CPython `json.dumps(indent=1)`, no trailing
  newline (foundry convention).
- `torogao-canon-gap` — census a character's canonical surface
  (foundry spec and/or rig `Fac_` set) against
  `torogao-canon-expected-surface/1` and apply **governed** fills
  only: palette DERIVED fills are labelled derived, never dressed
  as canon; morph fills only via the AUTHOR route with the
  artefact supplied; AUTHORED_FILL spec blocks are refused by
  name; a measurement fill without a complete evidence record is
  refused, always. `remove_fills` must restore byte-identical
  pre-fill state. Cast records live in `docs/cast-records/`.
  Keeper portraits govern canon where portrait and pin conflict
  (project law) — report the conflict, don't resolve it silently.

## Frozen dialogue-graph and scene-spec formats (Hypnosis Master, 2026-12-19)

Two collection crates landed in the Hypnosis Master build
(branch `main`, gated
S1/S4; their torogao-main landing is a separate chartered
step — do not cite them as main state until it lands).
This skill is their home: they are torogao format/interpreter
surfaces in the same family as `torogao-format` and the
game verbs above, and no other skill's scope fits them
without distortion (close-time census  in the
Hypnosis Master consolidation manifest: ai-mcp-mcp-skill-over-mcp-async-operate-ardor,
game-nsfw-grammar-author-dialogue-ensemble-scenes, an external guide,
game-nsfw-3d-author-scenes and this skill were read; ardor
routes to these surfaces, it does not own them).

- **`torogao-dialogue`** — frozen format
  `torogao-dialogue/1`: dialogue graphs with stable node
  IDs, typed kinds (`Say` / `Option` / `Gate` / `Effect` /
  `Jump`), ports as explicit edges, a **closed effect
  vocabulary** (every censused `HotCall` mapped to a named,
  typed effect with declared parameters; unmapped values
  refused by name), a deterministic interpreter, and an
  importer from GameStateNode typetrees + ConfNPC bindings.
  Gate  (S1, commit `57db1adf`): **256 graphs
  frozen, 3,327/3,327 nodes, 0 orphans/dangling**;
  vocabulary 130/130 accounted — 129 mapped, 1 refused by
  name (`FunSetEndContinuData`, no trace in the 536
  decompiled hot-update files); twin-run corpus freeze
  byte-identical (FNV-1a `edcb33b7f62ccc98`).
- **`torogao-scene-spec`** — frozen format
  `torogao-scene-spec/1`: Timeline-class scene specs —
  participants, per-beat animation/face/sound cues, camera
  keys, a success/fail timing window, exit jump — frozen
  and hashed like clips, the render a compiled output of
  the frozen scene. Gate  (S4, commits `319ceba4`
  / `1ec0a1e3`): 168/168 gate names + 314/314 clips frozen
  twin-identical; 17/17 scenes playable with timing
  windows; transitions **re-derived from the fathom
  HM-T2 AnimatorController census** (241 states / 169
  transitions / 53 conditions over the 17 SEX controllers),
  replacing the name-authored rings (Rule 13 correction
  in the S4 record).

## Generation and edit routes — the ComfyUI migration

**Doctrine (project law): torogao must not depend on or use
ComfyUI at all.** The native executor (Phase A) landed
2026-12-13; full retirement of the ComfyUI seats is Phase G.
The standing instruction is **native-first**: route every job
through a native seat; a ComfyUI seat is migration residue
with a named disposition, never the route , and
never a dependency a new workflow may take.

The front door is `torogao-gen-broker` — one the workstation service
fronting the generation seats under the facade engine
contract (`GET /health`, `POST /jobs`, `GET /jobs/<id>`,
`GET /jobs`, `POST /jobs/<id>/interrupt`; FIFO, one job at a
time, per-job deadline). Its three routes, as the live tree
carries them (read 2026-12-19):

- `route: "origination"` — the **native** `torogao-gen` seat
  (wai txt2img; `crates/torogao-gen` — diffusion inference
  behind the generation seam, built to take the stills pass
  over from the external ComfyUI runtime). This is the
  origination route .
- `route: "edit"` — forwarded byte-for-byte to
  `torogao-edit-broker`, the edit engine  (below).
- `route: "comfy"` — the `torogao-comfy` C1 driver
  (hash-pinned workflow registry at `workflows/comfy/`,
  declaration validation, scoped approvals, instance custody
  for the clone's ports — edit 8189, trellis 8190, stills
  8191). **Migration residue**: it exists so the registered
  legacy graphs stay governed until their families are
  native; it is not a route new work chooses.

`torogao-edit-broker` owns the edit queue under the same
facade contract: tasks submit jobs and poll instead of
racing waiter scripts. Two seats sit behind its contract —
the ComfyUI driver (`edit-local.py`, Qwen-Image on :8189;
**migration residue**, same disposition as the `comfy`
route) and the **native sd.cpp seat**
(`torogao-edit-sd-driver`, spawned with `--native-driver`,
accepts the same driver argv, produces the same artefacts,
and runs no ComfyUI at all). Prefer the native seat. Job
config `faithful` is the chain-safe default; `turbo` is
labelled NOT chain-safe; `omni` is refused by name.
`/opt/comfyui` still exists on the workstation — residue awaiting the
Phase G retirement, not an install any pass provisions
against.

## torogao-model and torogao-model-mcp (Sculta mesh tooling)

Co-located members of the /opt torogao install, with their own registry pair at
`/opt/torogao/specs/torogao-model/` (name
`io.github.NTRanch/torogao-model`, version **0.1.0**-generated 2026-12-16 from `dc8f4550`):

- **`torogao-model`** — the code-as-CAD CLI (sha256
  `37dba513…`). Verbs, from its own usage text:
  `eval <script|-> [--out PATH] [--format stl|obj|glb|3mf|step] [--render PATH.png] [--view …] [--scene] [--unit …]`,
  `inspect <script|-> [part]`, `render <script|-> --out PATH.png`,
  `repl`, `spec [--topic NAME]`.
- **`torogao-model-mcp`** — the MCP face (sha256 `13099ac2…`),
  invoked bare over stdio. Its card lists **4 tools** —
  `eval`, `export`, `inspect`, `tx` — and a live probe
  re-run 2026-12-19 confirms 4 tools under that exact census.

## l2d_intake — Live2D/Cubism intake pipeline

`/opt/torogao/bin/l2d_intake` (sha256 `28bb7ef1…`, 2026-12-16
build; crate `torogao-l2d-intake`) is the front end of the
image-to-Live2D workflow: it judges whether an anchor image
is suitable for intake, and — only as filed candidates —
redraws an unsuitable anchor into an A-pose or completes a
named hidden surface. It landed on torogao main as
`abb6b922` (cherry-pick of `4b62561b`, branch
`main`) with `puppet_contract`
below; landing record the authoring machine
`records/`, pass record
the authoring machine `records/`
(M1 + M4b legs). Verb surface, verbatim from the binary's own
usage string (re-probed live 2026-12-20; `--help`, no args,
and an unknown verb all print it to stderr, exit 2):

`l2d_intake check <image.png> | l2d_intake redraw <anchor.png> [--seed N] [--driver PATH] [--work-dir DIR] | l2d_intake complete <anchor.png> <surface...> [--seed N] [--driver PATH] [--work-dir DIR]`

- **`check <image.png>`** — the intake-suitability checklist
  (full body, both eyes open, plain background, arms
  lowered) as a scored, deterministic classical gate: no
  model, no network. Prints the report as JSON. Exit 0 =
  suitable, 1 = unsuitable, 2 = usage or load error. An
  unsuitable report names each failure with its measured
  numbers — `BackgroundNotPlain`, `NotFullBody`,
  `EyeNotFound{side}`, `EyeClosed{side}`, `EyesAsymmetric`,
  `ArmRaised{side}`, `SubjectMissing`. A checklist failure
  is a routing decision (→ the redraw leg), never a
  rejection of the character.
- **`redraw <anchor.png> [--seed N] [--driver PATH] [--work-dir DIR]`**
  — the M1 leg. Runs the checklist first: an anchor that
  already satisfies it needs no redraw and none is made
  (prints the PASS line, exit 0). Otherwise the project's
  the workstation-local Qwen edit route (`--driver` overrides the
  driver path; default seed 1) produces an A-pose redraw
  CANDIDATE, filed beside the anchor under
  `candidates/a-pose-redraw/`. The anchor is never
  modified: the store hashes it before and after filing (a
  change refuses) and refuses any target resolving to the
  anchor itself.
- **`complete <anchor.png> <surface...> [--seed N] [--driver PATH] [--work-dir DIR]`**
  — the M4b leg: the same edit route completes the named
  hidden wide surface (the positional words after the
  anchor, joined) into a full-size CANDIDATE, filed beside
  the anchor under `candidates/wide-surface-completion/`.

Outputs of both generative legs are a candidate PNG plus a
`candidate.json` manifest (format `torogao-l2d-candidate/1`:
mechanism, route, seed, licence fence, the anchor's and
candidate's SHA-256, and — for redraw — the checklist
report). Candidates are **construction-class** material
pending the user's keeper verdict (identity lock Step 0);
nothing here promotes one, and canon changes only through
that verdict. Generation is the the workstation-local Qwen edit route
only (internal, non-commercial) — there is no hosted API in
this tool and no fallback route behind a generation
failure. Load errors are named on stderr with exit 2
(probed 2026-12-20: `l2d_intake: read /nonexistent.png: No
such file or directory (os error 2)`).

## puppet_contract — the puppet-build contract gate

`/opt/torogao/bin/puppet_contract` (sha256 `638e61e8…`,
2026-12-16 build; `crates/torogao-rig/src/bin/puppet_contract.rs`)
is the M6 no-regression gate for puppet builds (image-to-
Live2D evaluation, user ruling 2026-12-15), landed in the
same commit as `l2d_intake` above: a rebuild that silently
loses a part, an axis, a gesture, or a physics output
refuses **by name** instead of shipping the loss. It is the
closing gate of the Live2D workflow whose front end is
`l2d_intake` — intake files candidates, the puppet is
built, and this gate decides whether a new build may stand
in for the registered one. Verb surface, verbatim from the
binary's own usage string (re-probed live 2026-12-20;
`--help`, no args, and an unknown verb all print it to
stderr, exit 2):

`puppet_contract emit <model.inx> | puppet_contract check <registered.json> <model.inx>`

- **`emit <model.inx>`** — print the model's contract
  manifest as JSON (format `torogao-puppet-contract/1`):
  parts, axes, gestures, and physics outputs, every entry
  named and carrying a SHA-256 content hash. All identity
  is by declared name, never arena index, so arena
  reordering does not trip the gate. Register the output
  when a build is accepted; it becomes the baseline the
  next build is gated against.
- **`check <registered.json> <model.inx>`** — emit the new
  build's manifest and diff it against the registered one
  (multiset semantics). Exit 0 = pass, printed as
  `contract gate: PASS (<n> parts, <n> axes, <n> gestures, <n> physics outputs)`
  (smoke  against the task's Aka fixture:
  79 parts, 56 axes, 0 gestures, 19 physics outputs).
  Exit 1 = refusals: one `contract gate: REFUSED: …` line
  per registered entry absent in the new build, each naming
  the lost part, axis, gesture, or physics output.
  Additions, and content changes under a surviving name,
  are **not** refusals — they show in the diff.

Failure behaviour: exit 2 is usage or load error, message
on stderr (probed 2026-12-20: `puppet_contract: read
/nonexistent.inx: No such file or directory (os error 2)`;
a missing registered manifest reports `open <path>: …`).
Manifests are validated on parse (format tag, per-class
and name caps, hashes must be 64 lowercase hex) — malformed
input is a typed error, never a panic.

## actor-mcp

`actor-mcp` (sha256 `58b5c704…`, the 2026-12-14 build) is the
stateless inspection surface for the actor-machine: every
tool is a pure read over an `actor-snapshot/1` document the
caller already holds. A live modern-era probe re-run
2026-12-19 handshakes cleanly (`server/discover`, era
2026-07-28; server version 0.1.0) and lists **7 tools**:
`actor_snapshot`, `actor_current`, `actor_history`,
`actor_pending`, `actor_evaluate`, `actor_dry_run`,
`actor_strategy`. The era-guard handshake abort recorded
against the older `b03edeb5` build is **cured** in this
build — do not cite it as a live partial.

## geofunc_probe

`/opt/torogao/bin/geofunc_probe` (sha256 `03bc45df…`,
2026-12-18 build) is the geometry-function probe, with spec
artefacts at `/opt/torogao/specs/geofunc/` and a Python
sidecar at `/opt/torogao/tools/geofunc/` (plus
`geofunc-venv`). Ownership settled (M-3 determination,
2026-12-20, engine separation doctrine): torogao owns
this copy in its own tree; the engine owns a separate copy
under `~/app` (different sha256 by construction
— the sources differ only in the crate-name and `use`
lines). Neither engine consumes the other's artefact or
pin; parity is identical verb sets + the same gate
discipline in each tree, not hash equality. (This
closes the L03 open census item of 2026-12-19.)
Torogao's own deployment cure for this bundle — a
DEPLOY.md-class record for the `/opt/torogao` layout —
remains owed in this tree, unchanged.

## render3d rung gates

`torogao-render3d` is the in-engine 3D renderer programme
(gap analysis: `docs/GAP-ANALYSIS.md`, ; bar = Laplace3D).
Gates are the proving tests in `crates/torogao-render3d/tests/`
(`proving.rs`, `toon_proving.rs`, `skin_proving.rs`,
`surface_proving.rs`, `familyb_proving.rs`, `film_proving.rs`,
`gapfix_proving.rs`, `surface_response.rs`, `surface_trial.rs`)
plus the rung records in `docs/render3d/` (M1 reports and
ratifications, M2 gate plan). Run the proving tests for the rung
you touch and cite the rung record; replay-hash determinism is
part of the claim — a green build without the rung's proving
evidence is UNVERIFIED, not PASS.

## Mobile bake-off

Five crates: `torogao-mobile-core`, `-rig`, `-facade`, `-slint`,
`-gpui`. Slint and GPUI are competing faces over the same core
and the governed facade; the facade speaks the same engine
contract as the broker/gen seats. Build and test the face you
touch through the facade — never wire a face directly to an
engine seat. Which face is winning is a recorded ruling, not a
vibe: check the repo record before asserting one.

## Release / version sync (known scatter — handle explicitly)

Version  **0.6.0**. As read live in the the workstation mirror
2026-12-19, the checker question — workspace == CLI ==
server.json ×2 == CHANGELOG top == tag — answers **yes**:
root `Cargo.toml` `[workspace.package]` is 0.6.0,
`crates/torogao-cli/Cargo.toml` is 0.6.0, both
`/opt/torogao/specs/server.json` version fields are 0.6.0
(its versionNote records the 0.5.3 CLI line cut over to
0.6.0), `CHANGELOG.md` top entry is 0.6.0 (2026-11-27), and
tag `v0.6.0` exists (the retired first 0.6.0 line is kept as
`archive/torogao-0.6.0-old-line`). Known scatter that
remains, reported not hidden: `torogao-accel` is an excluded
workspace crate hand-kept in step (0.6.0, read live), and
creator/garment-build crates sit at 0.1.0. A release is not
synced until the checker question is answered in the record.
Generic cargo publishing mechanics: `an external guide`;
this skill owns only Torogao's multi-stamp sync. Pushes still
need per-push user authorization ().


## Install  (/opt) — refreshed 2026-12-19

The surface  is the /opt install on the workstation.
`/opt/torogao/bin/torogao` (sha256 `70cbad11…`), version
0.6.0; the MCP face is `torogao mcp`, probe-verified
2026-12-19 at **105 tools** (see Census discipline above).
Registry pair: `/opt/torogao/specs/server.json` +
`/opt/torogao/specs/agent-card.json` (Torogao / 0.6.0 /
io.github.NTRanch/torogao 0.10.0, generated
2026-12-16 from `97cf6a1f`). Also in `/opt/torogao/bin/`:
`torogao-app` (sha256 `9662114b…`, executes), `actor-mcp`
(7 tools, handshake clean — see above), `torogao-model` and
`torogao-model-mcp` (see above), `l2d_intake` and
`puppet_contract` (see above), and `geofunc_probe` (see
above). `/opt/torogao/tools/rig-check` (sha256 `b6acb217…`)
is the second torogao-cli binary. `/opt/torogao/config/`
holds exactly one artefact, `geofunc.env` (the geofunc
seat's config); Torogao ships no other config artefacts.
The retired `~/.cargo/bin/torogao` is gone; do not cite it.

Checkout states (one line each, not census status): local
`main` in the the workstation mirror stands at `3dc9d65d` (schisma
title embedding landed 2026-12-19; the remote has diverged
from it). The the workstation mirror checkout itself sits on branch
`main` at `5f9acdd1`, dirty
(`server.json` and `.well-known/agent-card.json` modified,
untracked scratch) — the /opt card and installed binaries
above govern what this skill states as live.
