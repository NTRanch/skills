# Ardor census  — re-derived 2026-12-19 (GQ-05 refresh)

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
