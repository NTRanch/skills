---
name: ai-mcp-mcp-skill-over-mcp-async-drive-torogao
description: >-
  Drive Torogao via its CLI, MCP and A2A surface: the torogao binary
  (crates/torogao-cli; server.json: io.github.NTRanch/torogao), the
  decide-apply-op-log manifest verbs (49 rig verbs, 27 game verbs),
  torogao-format and torogao-canon-gap, the generation/edit brokers and the
  ComfyUI migration (native routes of record; ComfyUI is migration residue,
  never a dependency), torogao-model and torogao-model-mcp, l2d_intake and
  puppet_contract, render3d rung gates, the mobile Slint/GPUI bake-off, and
  release version sync. Use when calling torogao as a tool/server, scripting
  it, checking its tool census, migrating formats, running render3d gates,
  or cutting a Torogao release. Distinct from
  game-engine-operate-torogao-editor (the GUI app) and
  game-authoring-animate-a-character (animation construction). Trigger
  keywords: torogao cli, torogao mcp, server.json, torogao-cli, edit-broker,
  gen-broker, canon-gap, render3d rung, torogao-model, l2d_intake,
  puppet_contract. Do not use for lumen or any SFW engine work.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: game-development
  content_label: adult
allowed-tools: Read Edit Bash
compatibility: >-
  Requires primo with the torogao install of record under ~/.local/opt/torogao and the torogao MCP server (torogao 0.7.0 of record); crate work additionally requires the Rust toolchain and the primo mirror tree.
---

# Torogao CLI — the tool/server surface

The `torogao` binary package is `crates/torogao-cli` (crates.io
name `torogao`). Run with no arguments it prints its verb line:
`inspect|validate|export-rig|physics-preview|list-templates|instantiate-template|mcp|a2a|registry-dump`
(read live 2026-12-30, from the install of record
`~/.local/opt/torogao/bin/torogao`). In `mcp` mode it serves MCP. Registry
listing: `server.json` — name `io.github.NTRanch/torogao`,
description "Torogao CLI tools: registry, MCP/A2A servers,
scenes, writer, tutorials, toolbox, and conversion". Source
modules in `crates/torogao-cli/src/` (`mcp.rs`, `mcp_server.rs`,
`a2a.rs`, `registry.rs`, `scenes.rs`, `writer.rs`,
`tutorials.rs`, `tracking.rs`, `video.rs`, …) — read the
module, never guess a verb.

**Census discipline:** census refreshed 2026-12-30 from
the install of record on primo, and the live probe
re-run 2026-12-31. The agent card of record
(`~/.local/opt/torogao/specs/agent-card.json`, gunsmith 0.16.0,
regenerated 2026-12-28 from sourceCommit `3a1535c9`) lists
**105 tools** and version **0.7.0**, and the installed
binary's own `registry-dump`
(`~/.local/opt/torogao/bin/torogao registry-dump`, re-run
2026-12-30) likewise returns **105 tools**, and a live
MCP probe of the installed binary (`server/discover` +
`tools/list`, re-run 2026-12-31) likewise returns
**105 tools, 0 malformed**. Re-probe the
installed binary before citing a count; a count from memory
is not evidence. Handshake shape:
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
  0.5.0, G-10).
- **Game verbs: 27 implemented** — the Amendment's 22 plus Phase 2
  additions (G-01/G-02), same pipeline, with expression evaluator,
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
  (estate law) — report the conflict, don't resolve it silently.

## Frozen dialogue-graph and scene-spec formats (Hypnosis Master, 2026-12-19)

Two fleet crates landed in the Hypnosis Master build
(branch `pax/hypnosis-master-build-20261219`, gated
S1/S4; their torogao-main landing is a separate chartered
step — do not cite them as main state until it lands).
This skill is their home: they are torogao format/interpreter
surfaces in the same family as `torogao-format` and the
game verbs above, and no other skill's scope fits them
without distortion (close-time census of record in the
Hypnosis Master consolidation manifest: ai-mcp-mcp-skill-over-mcp-async-operate-ardor,
game-nsfw-grammar-author-dialogue-ensemble-scenes, game-authoring-author-animation,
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
  Gate of record (S1, commit `57db1adf`): **256 graphs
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
  the frozen scene. Gate of record (S4, commits `319ceba4`
  / `1ec0a1e3`): 168/168 gate names + 314/314 clips frozen
  twin-identical; 17/17 scenes playable with timing
  windows; transitions **re-derived from the fathom
  HM-T2 AnimatorController census** (241 states / 169
  transitions / 53 conditions over the 17 SEX controllers),
  replacing the name-authored rings (Rule 13 correction
  in the S4 record).

## Generation and edit routes — the ComfyUI migration

**Doctrine (estate law): torogao must not depend on or use
ComfyUI at all.** The native executor (Phase A) landed
2026-12-13; full retirement of the ComfyUI seats is Phase G.
The standing instruction is **native-first**: route every job
through a native seat; a ComfyUI seat is migration residue
with a named disposition, never the route of record, and
never a dependency a new workflow may take.

The front door is `torogao-gen-broker` — one primo service
fronting the generation seats under the facade engine
contract (`GET /health`, `POST /jobs`, `GET /jobs/<id>`,
`GET /jobs`, `POST /jobs/<id>/interrupt`; FIFO, one job at a
time, per-job deadline). Its three routes, as the live tree
carries them (read 2026-12-19):

- `route: "origination"` — the **native** `torogao-gen` seat
  (wai txt2img; `crates/torogao-gen` — diffusion inference
  behind the generation seam, built to take the stills lane
  over from the external ComfyUI runtime). This is the
  origination route of record.
- `route: "edit"` — forwarded byte-for-byte to
  `torogao-edit-broker`, the edit engine of record (below).
- `route: "comfy"` — the `torogao-comfy` C1 driver
  (hash-pinned workflow registry at `workflows/comfy/`,
  declaration validation, scoped approvals, instance custody
  for the clone's ports — edit 8189, trellis 8190, stills
  8191). **Migration residue**: it exists so the registered
  legacy graphs stay governed until their families are
  native; it is not a route new work chooses.

`torogao-edit-broker` owns the edit queue under the same
facade contract: lanes submit jobs and poll instead of
racing waiter scripts. Two seats sit behind its contract —
the ComfyUI driver (`edit-local.py`, Qwen-Image on :8189;
**migration residue**, same disposition as the `comfy`
route) and the **native sd.cpp seat**
(`torogao-edit-sd-driver`, spawned with `--native-driver`,
accepts the same driver argv, produces the same artefacts,
and runs no ComfyUI at all). Prefer the native seat. Job
config `faithful` is the chain-safe default; `turbo` is
labelled NOT chain-safe; `omni` is refused by name.
`/opt/comfyui` still exists on primo — residue awaiting the
Phase G retirement, not an install any lane provisions
against.

## torogao-model and torogao-model-mcp (Sculta mesh tooling)

Co-located members of the /opt torogao install (Owner ruling
2026-12-16), with their own registry pair at
`~/.local/opt/torogao/specs/torogao-model/` (name
`io.github.NTRanch/torogao-model`, version **0.1.0**,
gunsmith-generated 2026-12-16 from `dc8f4550`):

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

`~/.local/opt/torogao/bin/l2d_intake` (sha256 `28bb7ef1…`, 2026-12-16
build; crate `torogao-l2d-intake`) is the front end of the
image-to-Live2D workflow: it judges whether an anchor image
is suitable for intake, and — only as filed candidates —
redraws an unsuitable anchor into an A-pose or completes a
named hidden surface. It landed on torogao main as
`abb6b922` (cherry-pick of `4b62561b`, branch
`pax/l2d-puppet-contract-20261215`) with `puppet_contract`
below; landing record hatch
`~/workspace/paxdir-land-l2d-20261216/RECORD.md`, lane record
hatch `~/workspace/l2d-generative-routes-lane-20261215/RECORD.md`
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
  (prints the PASS line, exit 0). Otherwise the estate's
  primo-local Qwen edit route (`--driver` overrides the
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
pending the Owner's keeper verdict (identity lock Step 0);
nothing here promotes one, and canon changes only through
that verdict. Generation is the primo-local Qwen edit route
only (internal, non-commercial) — there is no hosted API in
this tool and no fallback route behind a generation
failure. Load errors are named on stderr with exit 2
(probed 2026-12-20: `l2d_intake: read /nonexistent.png: No
such file or directory (os error 2)`).

## puppet_contract — the puppet-build contract gate

`~/.local/opt/torogao/bin/puppet_contract` (sha256 `638e61e8…`,
2026-12-16 build; `crates/torogao-rig/src/bin/puppet_contract.rs`)
is the M6 no-regression gate for puppet builds (image-to-
Live2D evaluation, Owner ruling 2026-12-15), landed in the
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
  (smoke of record against the lane's Aka fixture:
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

`~/.local/opt/torogao/bin/geofunc_probe` (sha256 `03bc45df…`,
2026-12-18 build) is the geometry-function probe, with spec
artefacts at `~/.local/opt/torogao/specs/geofunc/` and a Python
sidecar at `~/.local/opt/torogao/tools/geofunc/` (plus
`geofunc-venv`). Ownership settled (M-3 determination,
2026-12-20, engine separation doctrine): torogao owns
this copy in its own tree; lumen owns a separate copy
under `~/.local/opt/lumen/bin` (different sha256 by construction
— the sources differ only in the crate-name and `use`
lines). Neither engine consumes the other's artefact or
pin; parity is identical verb sets + the same gate
discipline in each tree, not hash equality. (This
closes the L03 open census item of 2026-12-19.)
Torogao's own deployment cure for this bundle — a
DEPLOY.md-class record for the `~/.local/opt/torogao` layout —
remains owed in this tree, unchanged.

## render3d rung gates

`torogao-render3d` is the in-engine 3D renderer programme
(gap analysis: `docs/GAP-ANALYSIS.md`, D-1213; bar = Laplace3D).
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

Version of record **0.7.0** (install of record on primo,
read 2026-12-30: `~/.local/opt/torogao/specs/agent-card.json`
version and both `~/.local/opt/torogao/specs/server.json` version
fields are 0.7.0). As read live in the primo mirror
2026-12-30, the checker question — workspace == CLI ==
server.json ×2 == CHANGELOG top == tag — no longer answers
yes in full: root `Cargo.toml` `[workspace.package]` is
0.7.0, `crates/torogao-cli/Cargo.toml` is 0.7.0, and both
server.json version fields are 0.7.0, but `CHANGELOG.md`'s
top entry is now torogao-model 0.2.0 (2026-12-24; a 0.7.0
entry dated 2026-12-24 stands below it) and no `v0.7.0` tag
was found in the mirror (tag `v0.6.0` exists; the retired
first 0.6.0 line is kept as `archive/torogao-0.6.0-old-line`).
Known scatter that remains, reported not hidden:
`torogao-accel` is an excluded workspace crate hand-kept
in step (0.7.0, read live 2026-12-30), and
creator/garment-build crates sit at 0.1.0. A release is not
synced until the checker question is answered in the record.
Generic cargo publishing mechanics: `dev-rust-cargo-publish-crates`;
this skill owns only Torogao's multi-stamp sync. Pushes still
need per-push Owner authorization (D-1304).


## Install of record (/opt) — refreshed 2026-12-30

The surface of record is the /opt install on primo.
`~/.local/opt/torogao/bin/torogao` (sha256
`a0963b417fdab938bb1ad7a8c250ba604bb016d441a0ef9b9d045d5bb50ab5ae`,
read from the installed binary itself 2026-12-30), version
0.7.0; the MCP face is `torogao mcp`, and the binary's
`registry-dump` re-run 2026-12-30 returns **105 tools**
(see Census discipline above).
Registry pair: `~/.local/opt/torogao/specs/server.json` +
`~/.local/opt/torogao/specs/agent-card.json` (Torogao / 0.7.0 /
io.github.NTRanch/torogao, gunsmith 0.16.0, regenerated
2026-12-28 from sourceCommit `3a1535c9`). Also in `~/.local/opt/torogao/bin/`:
`torogao-app` (sha256 `9662114b…`, executes), `actor-mcp`
(7 tools, handshake clean — see above), `torogao-model` and
`torogao-model-mcp` (see above), `l2d_intake` and
`puppet_contract` (see above), and `geofunc_probe` (see
above). `~/.local/opt/torogao/tools/rig-check` (sha256 `b6acb217…`)
is the second torogao-cli binary. `~/.local/opt/torogao/config/`
holds exactly one artefact, `geofunc.env` (the geofunc
seat's config); Torogao ships no other config artefacts.
The retired `~/.cargo/bin/torogao` is gone; do not cite it.

Checkout states (one line each, not census status, read
2026-12-30): local `main` in the primo mirror stands at
`e40821c0`. The primo mirror checkout itself sits on branch
`pax/avatar-transfer-adapter-20261219` at `7568d376`, clean
— the /opt card and installed binaries above govern what
this skill states as live.

## Guardrails

- **Preconditions:** the /opt install of record is the surface driven; manifest work follows the decide → apply → op-log order in this skill.
- **Forbidden:** authoring or building in any external engine (native-tooling doctrine — external engines are oracles/study only); any dependence on ComfyUI; citing or invoking the retired `~/.cargo/bin/torogao` path; bypassing the op-log for a state change.
- **Stop conditions:** a contract gate (puppet_contract, rig-check, geofunc_probe) refuses — stop, record the refusal, and do not route around the gate.
- **Owner escalation:** a canon-gap that would change a frozen spec, or a release/version-sync act, is the Owner's call, named in the record.

## Outputs

- **Artefacts:** op-log entries for every applied change; built or edited artefacts in the torogao tree and the /opt install of record; census and gate reports where a verb produces them.
- **Homes:** primo ~/.local/opt/torogao (install of record) and the primo mirror tree for source changes; nothing is landed from a seat copy without the sync step of record.
- **Formats:** the server's own structured results (server.json / agent-card.json shapes) for machine consumers; Markdown records for human readers.
- **Verification:** the named contract gates for the surface touched (puppet_contract for puppet builds, rig-check for rigs), run and quoted — a green claim without the run is not a pass.
- **Failure output:** the gate's refusal or the typed error, recorded verbatim — never a paraphrase and never a silent retry loop.
