# Netorare live-surface census — 2026-12-19 (GQ-05 refresh evidence)

Every load-bearing fact in SKILL.md traces to a live artefact
read firsthand in this act, via read-only `primo-ssh` commands.
No service was started; the only binary executions were
`--version` and one short-lived stdio probe that exited.

## Binary

- Path: primo `~/.local/opt/netorare/bin/netorare`
- `--version`: `netorare 0.7.0`, exit code 0 (clean bounded probe).
- `--help` (per the L06 grill): `netorare: unknown argument: --help`.
- sha256: `6a01962ed4792d53b5c59b62cdfeb26fbfe0bfa8f089da1118f1960d902e2769`
- `~/.local/opt/netorare/bin/` backups: `netorare.bak-20261216-pre-events-cure`,
  `netorare.bak-20261215-xdg`, `netorare.bak-20261215-104840`
  (the 2026-12-15 Tasks-landing install, sha256 `9d123656…` per
  `~/workspace/mcp-tasks-landing-20261215/RECORD.md`),
  `netorare.bak-20261211-pre-feature-landing`.

## Stdio probe (server/discover + tools/list, 2026-12-19)

- serverInfo: name `netorare`, version `0.7.0`; supportedVersions
  `["2026-07-28"]`.
- Advertised extensions: `io.modelcontextprotocol/tasks` {},
  `io.modelcontextprotocol/events` {delivery: ["poll"]},
  `io.modelcontextprotocol/ui` {mimeTypes: ["text/html;profile=mcp-app"]}.
- tools/list = 13 tools: netorare_info, fleet_census,
  model_census, alignment_plan, dataset_manifest_create,
  dataset_manifest_verify, abliteration_run, finetune_run,
  lora_train, job_list, job_show, artefact_registry,
  artefact_verify.
- Server instructions (live) confirm: runs take a
  `netorare-job/1` spec (inline `spec` or `spec_path`); every
  output artefact-scanned before registration (gguf-radar /
  model-gate, fail-closed); a job declaring no gates registers
  outputs UNGATED, never serving-eligible; unregistered
  artefact is `NR-NOT-FOUND`; a GGUF base refuses abliteration
  by name.
- `artefact_verify` tool description (live): re-verifies output
  bytes vs registered hash, base vs pinned `base_sha256` (tree
  hash for checkpoint directories), and the dataset manifest
  freeze when `manifest_path` is supplied; per-link states, a
  link not re-checked says so.
- `model_census` carries `_meta.ui.resourceUri`
  `ui://netorare/model-census-board`; intake states
  `unscanned | hard-excluded | not-a-gguf`.
- `job_list` reads run records under `NETORARE_JOBS_DIR`.

## Specs pair (primo `~/.local/opt/netorare/specs/`)

- `agent-card.json` + `server.json`: Netorare / 0.7.0 /
  `io.github.NTRanch/netorare`, generated 2026-12-16 by
  gunsmith 0.13.0, generatedFrom sourceCommit `d2d510b`.
  The card's tool list matches the live 13.
- `server.json` versionNote still describes the **0.4.0**
  gate-stack build — stale as a version note under a 0.7.0
  package, though the gate-stack rules it describes are live
  in 0.7.0. Regeneration is a server-side act; this skill
  does not edit primo specs.

## Mirror caveat (premise recorded, not smoothed over)

- Primo mirror `~/.GH/NTRanch/netorare`: branch
  `pax/netorare-tracks-20261203`, HEAD
  `d2d510b96ea0a44ef067575a2ffa82a6bc1f778b`, `Cargo.toml`
  version 0.3.0, no `src/tasks.rs`; local modifications to
  `.well-known/agent-card.json` and `server.json`.
- The Tasks surface was read at origin/main `7725a57` by the
  candidacy census (`~/workspace/mcp-tasks-candidacy-20261219/CENSUS.md`:
  `TASK_CAPABLE_TOOLS = abliteration_run, finetune_run, lora_train`,
  `src/tasks.rs` + `tests/tasks_wire.rs`).
- Conclusion carried in the skill: the mirror is NOT the
  installed build's source of record, and the installed
  binary's exact build commit is not established by any
  artefact read in this refresh.

## Tasks landing proof (record of record)

`~/workspace/mcp-tasks-landing-20261215/RECORD.md`, netorare
section: cherry-pick `ea62042` pushed via `ntranch`, battery
114/0 → 115/0; re-probe PASS with
`io.modelcontextprotocol/tasks` advertised (with events and
ui); declared `finetune_run` → task
`task-463978e3af08507433c08965a3d25ec2` → `completed` with
inline result; undeclared → synchronous shape; 4 cancel
attempts acknowledged, all landed `completed` (cooperative
cancel; engine outcome stands).

## Install tree

- `~/.local/opt/netorare/config/`: empty (by design). `~/.local/opt/netorare/tools/`:
  empty.
- `~/.local/opt/netorare/tracker/`: a games tracker (`TRACKER.md`,
  `.bak-20261214-*` revisions, `games/` per-title files) —
  not part of the server surface; recorded in the skill's
  install section as an unrecorded second surface whose
  owning lane is not this skill.
