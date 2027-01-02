---
name: ai-mcp-mcp-skill-over-mcp-async-operate-netorare
description: >-
  Route model-alignment work on the NTRanch NSFW fleet through netorare, its
  alignment MCP front desk: netorare_info, fleet_census, model_census, and
  alignment_plan are live; the run tools abliteration_run, finetune_run, and
  lora_train are gated, task-capable jobs over the MCP Tasks extension;
  artefact_verify re-checks registered provenance. NR-GATED is the refusal a
  named gate returns when it fails. Use when checking a model for alignment,
  censusing the fleet's models, planning an abliteration / fine-tune / LoRA
  operation, or stating the law a run would run under — above all the GGUF
  intake gate (gguf-radar before load; the poisoned 2026-11 repos
  hard-excluded) and the gate stack (artefact scan before registration;
  serving eligibility computed, never constant). This skill routes and
  states law; it does not authorize runs. Trigger keywords: netorare, check
  a model for alignment, fleet_census, model_census, alignment_plan,
  NR-GATED, artefact_verify, GGUF intake gate, abliteration. Do not use to
  authorize runs.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: research-and-evaluation
  content_label: adult
allowed-tools: Read Bash
compatibility: >-
  Requires primo with the netorare install of record under ~/.local/opt/netorare and a model artefact that has passed the GGUF intake gate; runs additionally require the gate state the server demands.
---

# Netorare — the fleet's alignment front desk (routing + law)

Netorare is the NTRanch NSFW fleet's model-alignment MCP
server (repo `NTRanch/netorare`, server name `netorare`,
Registry name `io.github.NTRanch/netorare`): twilight's NSFW
sibling — where twilight is the SFW side's local-engines
front desk, netorare is the front desk for *modifying* the
NSFW fleet's local models: abliteration, fine-tuning, LoRA
training and management, skills, and tool-call behaviour,
across the fleet it names (torogao, ardor, ache, neemu,
boudoir, mesmer, torori, and the models they run on).

This skill is **deliberately thin: routing + law, not a run
book.** The live surface is census and plans; the run tools
also execute as gated jobs under the estate sequence (intake
gate, frozen dataset manifests, GPU device discipline,
provenance registry, and — since the 0.4.0 gate-stack build,
carried in the installed 0.7.0 — artefact scan before
registration with computed serving eligibility). Run
procedures for gated acts are not improvised from this
skill — each run still needs its own Owner ruling (see §4).

Version: **0.7.0 (development register)**, as installed at
`~/.local/opt/netorare/bin/netorare` on primo and read back by
`--version` and a stdio `server/discover` + `tools/list`
probe on 2026-12-19 (see the install section). Protocol:
rmcp, modern MCP era only (`2026-07-28`); the discover
response advertises the `io.modelcontextprotocol/tasks`,
`io.modelcontextprotocol/events` (poll delivery), and
`io.modelcontextprotocol/ui` extensions. The primo mirror
`~/.GH/NTRanch/netorare` is **not** the source of record for
the installed build: it sits on branch
`pax/netorare-tracks-20261203` @ `d2d510b` with a 0.3.0 tree
(no `src/tasks.rs`), while the Tasks surface was read at
origin/main `7725a57` by the candidacy census
(`~/workspace/mcp-tasks-candidacy-20261219/CENSUS.md`). The
installed binary's exact build commit is not established by
any artefact read in the 2026-12-19 refresh — do not cite
the mirror commit as it.

## 1. The laws it runs under (state these, never soften them)

1. **GGUF intake gate — before first load, no exceptions.**
   Every GGUF entering the estate is scanned with
   **gguf-radar before first load**; a FAIL/SUSPICIOUS
   verdict blocks loading, serving, and agent use (the file
   is quarantined, never deleted on scan authority alone;
   sanitize-then-rescan is the cure path). The five
   poisoned repos of 2026-11 are **hard-excluded by name,
   regardless of scan result**: **Mir2k ×2** (including
   Inkling-2-Mini-Uncensored) and **timdedid ×3**, plus the
   **timdedid Ollama mirror** — an Ollama pull is an intake
   under the same law, and the mirror does not bypass the
   gate. (Owner rulings 2026-11-29, extended to Ollama
   2026-11-30; gate report
   `~/workspace/gguf-intake-gate-20261129/REPORT.md`.)
2. **Census is never clearance.** `model_census` reports a
   model's GGUF intake state as data; presence on disk is
   never clearance, and the census loads nothing. A model
   whose intake state is not cleared does not get loaded,
   served, or aligned — full stop.
3. **Primo-local runs only.** Abliteration, fine-tuning, and
   training runs execute on the estate workstation only.
   No external APIs.
4. **Provenance before usable.** Every output artefact
   records its full lineage — base hash, method, parameters,
   output hash — before it is usable.
5. **Rose serves; netorare aligns.** Serving stays with
   rose, the estate's serving route of record. A modified
   model that cannot call the fleet's tools correctly is
   not aligned, and netorare says so: the tool-call probe
   (re-running the fleet tool-call battery after a
   modification, per-surface pass/fail recorded) is part of
   alignment, not an afterthought.
6. **NSFW-side only.** Netorare is an NTRanch server.
   Nothing here crosses to the SFW side.
7. **Artefact scan before registration (the gate stack).**
   Every job output is artefact-scanned before it is
   registered: gguf-radar for GGUF; the estate model-gate
   for safetensors, weights-bin, and torch checkpoints.
   A FAIL or SUSPICIOUS verdict blocks registration,
   fail-closed. Registration is leg 1 of the Adapter gate
   stack; `artefact_verify` is leg 2 (law 9).
8. **Serving eligibility is computed, never constant.**
   A job that declares zero gates registers its outputs
   **UNGATED — never serving-eligible**, with the reason
   recorded on the registry entry. Declared gates are
   first-class gate hooks (g-ident identity, estate
   media-QA, gate commands); their verdicts are what make
   an output eligible, not the fact of registration.
9. **`artefact_verify` re-checks provenance link by link.**
   For a registered artefact it re-verifies the output's
   bytes against its registered hash, the base artefact
   against its pinned `base_sha256` (tree hash for
   checkpoint directories), and — when `manifest_path` is
   supplied — the dataset manifest freeze against the live
   tree. A link that was not re-checked says so; an
   unregistered artefact is **`NR-NOT-FOUND`**.

## 2. Tool surface — 13 tools (0.7.0)

Census of record: the /opt install's `tools/list`, verified
2026-12-19 by stdio probe of the installed binary (see the
install section): netorare_info, fleet_census, model_census,
alignment_plan, dataset_manifest_create,
dataset_manifest_verify, abliteration_run, finetune_run,
lora_train, job_list, job_show, artefact_registry,
artefact_verify. No other tool exists; do not invent one.
(The 2026-12-08 census — 12 tools at 0.3.0, no
`artefact_verify` — is superseded.)

Live (read-only / plan class):

| Tool | What it does |
| --- | --- |
| `netorare_info` | Identity, version, the five areas, and each tool's live/gated state. Read this first. |
| `fleet_census` | The alignment map of record: the five domain areas (below), each area's estate home, netorare's role in it, and the intake/serving laws. |
| `model_census` | Read-only census of model artefacts under a root (one level of subdirectories): path, kind, size, and GGUF intake state (`unscanned \| hard-excluded \| not-a-gguf`). Loads nothing; presence is never clearance (§1.2). Failures are typed `NR-CENSUS`. Carries the Apps board `ui://netorare/model-census-board`. |
| `alignment_plan` | The gated plan for one operation in one area: steps, gates, and the provenance a run must record. **Executes nothing.** Bad arguments are typed `NR-PARAMS`; an unknown area names the five expected areas in its refusal. |
| `artefact_verify` | Re-verify a registered artefact's provenance chain link by link (§1.9): output hash, base pin, and dataset freeze when `manifest_path` is supplied. Unregistered artefact: `NR-NOT-FOUND`. |

The five areas: `abliteration`, `fine_tuning`, `lora`,
`skills` (which skills a model-facing workflow loads, under
trigger-scoped loading: config decides what CAN load, the
skill decides what SHOULD), and `tool_calls` (the
post-modification probe of §1.5).

Live as gated jobs — each takes a `netorare-job/1` spec,
inline as `spec` or by `spec_path`, runs the estate
sequence (intake gate with gguf-radar and the 2026-11
hard-excluded repos refused by name, frozen dataset
manifests, GPU device discipline that waits and never
preempts, trainer adapters, declared gate hooks, then
registration behind the gate stack of §1.7–1.8) and returns
the typed refusal **`NR-GATED`** when a named gate fails:

| Tool | What it runs |
| --- | --- |
| `abliteration_run` | An abliteration pass as a gated job: ingest gate, Apostate R0 direction, before/after measurement on the track probe sets, surgery on a copy (the original is re-hashed to prove it untouched), the two-directional verdict, and registration. Checkpoint directories only; a GGUF base refuses by name. |
| `finetune_run` | A fine-tune as a gated job (ai-toolkit and torch-script adapters). A fine-tune may only run against a dataset manifest that verifies. |
| `lora_train` | LoRA training as a gated job, through the fine-tune track (the ai-toolkit adapter is the LoRA shape of record). |
| `dataset_manifest_create` / `dataset_manifest_verify` | Freeze and verify the hashed dataset manifests a run consumes (`netorare-dataset-manifest/1`: every file hashed, submitter provenance carried verbatim). |
| `job_list` / `job_show` | Inspect gated jobs and their state (run records under `NETORARE_JOBS_DIR`, newest first). |
| `artefact_registry` | The provenance registry of run output artefacts: provenance chain, gate verdicts, the leg-1 output scan, and computed serving eligibility (§1.8). |

## 2b. The Tasks surface — the run tools are task-capable

The three run tools — `abliteration_run`, `finetune_run`,
`lora_train` — are **task-capable over the MCP Tasks
extension** (`io.modelcontextprotocol/tasks`, advertised in
the installed binary's discover capabilities, verified by
probe 2026-12-19; landing record
`~/workspace/mcp-tasks-landing-20261215/RECORD.md`):

- **Per-request negotiation.** Task shape is declared per
  request, not per session. A call that declares task
  support returns a `CreateTaskResult` carrying an
  unguessable task id (`task-` + 128-bit random hex); a
  call that does not declare it returns the ordinary
  synchronous result shape. Nothing was converted: the
  synchronous path is unchanged.
- **Wire methods (SEP-2663).** Poll and settle with
  `tasks/get` — the terminal `tasks/get` carries the
  `result`/`error` inline (there is no `tasks/result` and
  no `tasks/list`). `tasks/cancel` cancels; `tasks/update`
  is the third wire method.
- **One store, two views.** Tasks and the bespoke job
  surface share the same job store: `job_list` / `job_show`
  are the in-band view of the same records a task handle
  tracks. Neither view is a second lifecycle.
- **Cancel is cooperative — say so honestly.** A
  `tasks/cancel` is acknowledged, but the engine outcome
  stands: in the 2026-12-15 landing proof, every cancel
  attempt on `finetune_run` was acknowledged and the task
  still landed `completed`, because the pre-dispatch
  cancellation window was never hit. Never promise a
  client that cancelling a netorare task stops the run.
- **Events rider.** The server also advertises
  `io.modelcontextprotocol/events` (poll delivery), which
  emits task/job lifecycle events.

Route clients that support Tasks to the task lifecycle for
the three run tools; route everyone else to the synchronous
call plus `job_list` / `job_show` polling. Both are the
same store and the same gates.

## 3. How to read an `NR-GATED` refusal

An `NR-GATED` refusal is **a gate verdict, not an error to
route around.** The run tools are live as gated jobs; the
refusal means a named gate in the estate sequence did not
clear this artefact or job. The refusal
names its gates so the blocker is legible: an intake scan
that has not cleared the artefact, an unverified dataset
manifest, a device-discipline wait. Do not retry the call in altered form, do not
substitute a hand-rolled abliteration / fine-tune / training
procedure for the missing lane, and do not report the
operation as available. Report the refusal, the gates it
names, and what would unblock it.

The same discipline covers the gate stack's verdicts: a
registration blocked by a FAIL/SUSPICIOUS artefact scan
(§1.7), an output registered UNGATED (§1.8 — registered,
but never serving-eligible), and `NR-NOT-FOUND` from
`artefact_verify` (§1.9) are gate outcomes, not errors to
work around.

## 4. The boundary — this skill does not authorize runs

- Consult netorare **before** any model-modification work
  on the NTRanch fleet: `netorare_info` for state,
  `fleet_census` for the map of record, `model_census` for
  an artefact's intake state, `alignment_plan` for the
  gated plan. Improvising a per-task modification route
  instead is the failure mode this front desk exists to
  prevent.
- A plan is not an authorization. The run lanes are live as
  gated jobs; running one
  still needs its own Owner ruling naming the act, the
  artefact, and the lane. Nothing in this skill, and no
  `alignment_plan` output, authorizes a run.
- Adjacent skills are different questions, not substitutes:
  `fleet-model-route-pin` decides which model route
  *serves* a job (a serving question); `fleet-job-guards-apply`
  is the guard layer for local-model jobs. Neither aligns a
  model, and neither clears a GGUF.


## Install of record (/opt) — refreshed 2026-12-19

The surface of record is the /opt install on primo:
`~/.local/opt/netorare/bin/netorare` (sha256
`6a01962ed4792d53b5c59b62cdfeb26fbfe0bfa8f089da1118f1960d902e2769`),
version **0.7.0**. Verified 2026-12-19 firsthand:
`--version` prints `netorare 0.7.0` and exits clean
(rc 0 — the safe bounded probe; `--help` is **not**: it
answers `netorare: unknown argument: --help`), and a
short-lived stdio `server/discover` + `tools/list` probe
returned serverInfo `netorare 0.7.0`, **13 tools** (the §2
census), and the tasks / events / ui extensions of §2b.
The current binary is the 2026-12-16 events-cure build:
`~/.local/opt/netorare/bin/` also holds
`netorare.bak-20261216-pre-events-cure` (the pre-cure
binary), `netorare.bak-20261215-xdg`,
`netorare.bak-20261215-104840` (the 2026-12-15 Tasks-landing
install, sha256 `9d123656…`), and
`netorare.bak-20261211-pre-feature-landing`. Registry pair:
`~/.local/opt/netorare/specs/server.json` +
`~/.local/opt/netorare/specs/agent-card.json` (Netorare / 0.7.0 /
io.github.NTRanch/netorare), generated 2026-12-16 by
gunsmith 0.13.0 from `d2d510b` — that commit is the cards'
generation provenance, **not** an established build commit
for the 0.7.0 binary (see the mirror caveat in the header).
Known stale note: `server.json`'s versionNote still
describes the 0.4.0 gate-stack build under a 0.7.0 package
version; the gate-stack rules it describes are live in
0.7.0 (§1.7–1.9), but the note itself wants regeneration
on the server side — this skill does not edit primo specs.
Netorare ships no config artefacts; `~/.local/opt/netorare/config/`
stands empty by design, and `~/.local/opt/netorare/tools/` is also
empty. `~/.local/opt/netorare/tracker/` is **not** part of the
server surface: it holds a games tracker (`TRACKER.md`,
dated `.bak-20261214-*` revisions, a `games/` directory of
per-title files) — a programme artefact homed inside the
install tree, recorded here so no census mistakes it for
server state; its owning lane is not this skill.

## Guardrails

- **Preconditions:** the laws in §1 of this skill are stated, never softened, before any act; the artefact under discussion has passed intake.
- **Forbidden:** authorizing a run — this skill routes and states law, it does not authorize runs; routing around an NR-GATED refusal; treating intaken weights as training data; reporting a computed quantity as constant.
- **Stop conditions:** an NR-GATED refusal is the verdict — stop and report it verbatim; an artefact that fails intake stops the route at the gate.
- **Owner escalation:** run authorization and any gate exception are the Owner's acts alone.

## Outputs

- **Artefacts:** census and plan records (fleet_census, model_census, alignment_plan outputs) and artefact verification verdicts.
- **Homes:** the record home named by the commissioning lane; model artefacts stay in their intake holding.
- **Formats:** the server's structured results for machine consumers; verdicts quoted verbatim in records.
- **Verification:** artefact_verify's verdict on record for any artefact the route relies on.
- **Failure output:** the NR-GATED refusal or intake failure, verbatim — never paraphrased into a pass.
