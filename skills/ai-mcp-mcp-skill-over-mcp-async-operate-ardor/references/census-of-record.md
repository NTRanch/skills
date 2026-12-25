# Ardor census of record — re-derived 2026-12-19 (GQ-05 refresh); refreshed 2026-12-25

## Refresh — 2026-12-25 (supersedes the 2026-12-19 census below)

Live artefacts read on the workstation (read-only, via
the workstation-ssh) in this act:

- `/opt/ardor/bin/ardor` — sha256
  `05a3e88084ded6bf3bfe5848cc4c55daee062d0b10de45dce80b22386918617d`,
  dated 2026-12-24. It still answers `--version` with
  "unknown argument" (probed 2026-12-25); version comes
  from the specs pair.
- `/opt/ardor/specs/server.json` + `agent-card.json` — both
  version **0.5.0**. The card's
  `capabilities.extensions[0].params.tools` list carries
  **170 tool names**; its `generatedFrom` reads
  {date 2026-12-24, generator "gunsmith 0.16.0",
  sourceCommit `d2b765f`}. `server.json` carries a
  `versionNote` — the 0.5.0 text (cel capability, 170
  tools in 22 groups) — current, not stale.
- Live probe of the installed server (stdio, 2026-12-25):
  `initialize` answers `-32022` even for the supported
  `2026-07-28` (its `supported` list names that version);
  `tools/list` under per-request `_meta`
  (`io.modelcontextprotocol/protocolVersion` +
  `io.modelcontextprotocol/clientCapabilities`) returns
  **170 tools** — name-for-name identical to the card's
  list (diff clean).
- Mirror the workstation `~/ardor`, branch `main`: the
  repo's own derivation (the `tools/check_tool_census.py`
  logic over `ardor/src/contracts.rs`) yields **170 tools
  / 22 groups** (1–18, 7b, 20, 21, 22) at the deployed
  commit `d2b765f` and at the fetched tip alike,
  name-for-name equal to the live surface. There are no
  installed-build extras: `sprite_get` + `sprite_register`
  are group-22 contracts on main, and 0.5.0's one new tool
  is **`scene_cel_census`** (group 22, 14 tools there now)
  — the cel law's §9 value census over a rendered PNG
  (cel capability, per the deployed `server.json`
  versionNote).
- Version-file lag cured: main's `ardor/Cargo.toml` and
  root `server.json` both read **0.5.0** (probed
  2026-12-25).

Superseded claims this refresh replaces (2026-12-19
census below, and the 2026-12-21 refresh recorded in the
authoring home): version 0.3.0 → 0.5.0; 156 tools → 170
everywhere (card, live, and main's contracts alike);
`sprite_get` + `sprite_register` as installed-build
extras → group-22 contracts on main; install sha256
`27e0c8c8…` → `05a3e880…`; binary dated 2026-12-15 →
2026-12-24; main's version files lagging at 0.3.0 →
reading 0.5.0.

Live artefacts read on the workstation (read-only, via the workstation-ssh) in this act:

- `/opt/ardor/specs/agent-card.json` — version 0.3.0; its
  `capabilities.extensions[0].params.tools` list carries
  **156 tool names**.
- `/opt/ardor/specs/server.json` — version 0.3.0, registry name
  `io.github.NTRanch/ardor`. Its versionNote still claims
  "138 tools in 20 contract groups" — stale; do not cite.
- `/opt/ardor/bin/ardor` — sha256
  `27e0c8c8d98869904a1ef6b71a34caea6085835adfd92c2b8acfa7a1eb79dec2`,
  dated 2026-12-15. It answers `--version` and `--help` with
  "unknown argument"; version comes from the specs pair.
- Mirror the workstation `~/ardor`, branch `main` @ `f496f07`
  ("fix(card): declare the live tool list, probed from the
  installed server"): `ardor/src/contracts.rs` derives, by the
  repo's own `tools/check_tool_census.py` logic, **156 tools /
  21 groups** (1, 2, 3, 4, 5, 6, 7, 7b, 8, 9, 10, 11, 12, 13,
  14, 15, 16, 17, 18, 20, 21). The name set is exactly equal
  to the /opt card's tool list. Main's `server.json`
  versionNote carries the corrected "156 tools in 21 contract
  groups" text; main's `ardor/Cargo.toml` is version 0.3.0.

Divergences noted, not smoothed over:

- The /opt agent-card's `generatedFrom` still names
  2026-12-12, sourceCommit `02abd29`. That commit's contracts
  derive 118 tools / 21 groups (with group 22, without group
  20) and it is not an ancestor of main. The card's tool list,
  not its provenance stamp, matches the live surface.
- Branch-only surface, NOT installed and NOT on main:
  `main` @ `3a6ea37` derives
  123 tools on the older lineage, including the sprite-motion
  panel tools (`sprite_preset_dump`, `sprite_clip_sample`,
  `sprite_guide_eval`, `sprite_clip_inspect`), `avatar_transfer`
  (from `main` @ `9f6b86e`, 119
  tools), and group 22 (scene building 3D). None of these names
  appear in the /opt card or in main's contracts.
- The mirror's checked-out branch at read time was
  `main` @ `0527c98` with dirty
  `server.json` / `.well-known/agent-card.json` working-tree
  state (schisma tranche-2 proving embed) — uncommitted state,
  not part of the live census above, which was derived from
  `main` via `git show`, not from the working tree.

Superseded claims this census replaces (all previously in
SKILL.md): 138 tools (header + install note), 95 tools /
19 groups (census paragraph), version 0.2.0 (body line),
16-group table, install sha256 `e9725ec0…`, build commit
`5a9ce799`.
