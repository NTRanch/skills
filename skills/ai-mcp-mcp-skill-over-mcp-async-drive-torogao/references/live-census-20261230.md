# Live census — torogao, 2026-12-30 (census refresh)

All facts read firsthand on primo from the install of
record (`~/.local/opt/torogao` on primo) and the primo mirror
(`~/.GH/NTRanch/torogao`). This file supersedes
`live-census-20261219.md` (the 2026-12-19 census, version
0.6.0); the 2026-12-19 figures are a dated record for the
older build, not current state.

## Registry pair of record

- `~/.local/opt/torogao/specs/server.json` — name
  `io.github.NTRanch/torogao`, version **0.7.0** in both the
  top-level `version` and `packages[0].version`; versionNote
  records the cel-capability release line, deployed to /opt
  on 2026-12-25; generated 2026-12-28 by gunsmith 0.16.0
  from sourceCommit `3a1535c9`.
- `~/.local/opt/torogao/specs/agent-card.json` — name Torogao,
  version **0.7.0**, invocation `~/.local/opt/torogao/bin/torogao
  mcp`, protocolEra 2026-07-28, transport stdio,
  implementation rmcp; generatedFrom: 2026-12-28, gunsmith
  0.16.0, sourceCommit `3a1535c9`; the capabilities
  extension lists exactly **105 tools**.
  Noted discrepancy inside the card itself: its
  `description` prose still calls the registry "(57
  tools)" — the tools array (105) governs; the prose is a
  stale card field, not a second census.

## Live probe (2026-12-30)

- `~/.local/opt/torogao/bin/torogao registry-dump` — returns
  **105 tools**, identical name-for-name with the agent
  card's tools list (set comparison run 2026-12-30).
  The 2026-12-19 modern-era stdio probe
  (`server/discover` + `tools/list`) was not re-run in
  this refresh; the registry-dump and the card are the
  two sources for the 105 count here.
- Re-probe (2026-12-31): the modern-era stdio probe
  (`server/discover` + `tools/list`) was re-run against
  the installed binary — **105 tools, 0 malformed**,
  agreeing with the `registry-dump` and the agent card;
  the binary sha256 below was re-read the same day and
  is unchanged.
- Binary sha256, read from the installed binary itself:
  `~/.local/opt/torogao/bin/torogao` =
  `a0963b417fdab938bb1ad7a8c250ba604bb016d441a0ef9b9d045d5bb50ab5ae`.

## Installed binaries (`~/.local/opt/torogao/bin/`, sha256 read live 2026-12-30)

| Binary | sha256 (prefix) | Notes |
| --- | --- | --- |
| torogao | `a0963b41…` | usage: `inspect\|validate\|export-rig\|physics-preview\|list-templates\|instantiate-template\|mcp\|a2a\|registry-dump` |
| torogao-app | `9662114b…` | editor app (see the torogao-editor skill) |
| actor-mcp | `58b5c704…` | 2026-12-14 build; 7 tools, handshake clean (2026-12-19 census) |
| torogao-model | `b1ba746d…` | changed since the 2026-12-19 census (`37dba513…`) |
| torogao-model-mcp | `41aa4d93…` | changed since the 2026-12-19 census (`13099ac2…`); its card still lists 4 tools |
| l2d_intake | `28bb7ef1…` | `check\|redraw\|complete <anchor.png>…` |
| puppet_contract | `638e61e8…` | `emit <model.inx>` \| `check <registered.json> <model.inx>` |
| geofunc_probe | `03bc45df…` | 2026-12-18 build; specs at `~/.local/opt/torogao/specs/geofunc/`, Python sidecar at `~/.local/opt/torogao/tools/geofunc/` |
| tools/rig-check | `b6acb217…` | second torogao-cli binary, under `~/.local/opt/torogao/tools/` |

`~/.local/opt/torogao/config/` holds exactly `geofunc.env`.

## Version stamps (primo mirror `~/.GH/NTRanch/torogao`, read 2026-12-30)

- Root `Cargo.toml` `[workspace.package]`: 0.7.0.
- `crates/torogao-cli/Cargo.toml`: 0.7.0.
- `CHANGELOG.md` top: **torogao-model 0.2.0 — 2026-12-24**;
  a **0.7.0 — 2026-12-24** entry stands below it.
- Tags: `v0.6.0` present; no `v0.7.0` tag found; retired
  first 0.6.0 line kept as `archive/torogao-0.6.0-old-line`.
- `crates/torogao-accel/Cargo.toml`: 0.7.0 (excluded
  workspace, hand-kept). `torogao-creator` /
  `torogao-garment-build`: 0.1.0.
- Local `main` ref: `e40821c0`. Mirror checkout: branch
  `pax/avatar-transfer-adapter-20261219` at `7568d376`,
  clean — checkout state, not census status.

## ComfyUI migration state (tree, read live)

Unchanged in this refresh: the 2026-12-19 census section
on the ComfyUI migration stands as written there (native
routes in tree, ComfyUI seats as migration residue, Phase
G retirement); this refresh re-verified only the census
figures above, not the migration state.
