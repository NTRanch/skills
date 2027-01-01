# Touch map — game-re-verify-tiers

Verifies a reimplementation against its original in risk-matched tiers — compared/excluded state lists written before comparing, bit-level comparison with ULP diagnosis, random draw-order diffing, checkpoint-digest determinism, fuzzing from real captured states, and real-save round trips — reporting compared/declined/mismatched counts so a test that checked nothing cannot pass.

mcp_servers:
  - none — the studio pipeline is a file-and-reviewer-seat workflow; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none named in the bundle — the checks run as the rebuilt slice's own test scaffolding against the original (via fathom's dynamic census, the isolated seat, or an emulator of record, per game-re-label-evidence); no verifier binary name or path is of record
paths_read:
  - the rebuilt slice and the original's ground truth: recorded inputs (demos, sessions, captured call sequences), real captured states for fuzzing, and every real file of the type for artefact round trips (saves, formats, containers) (machine: hatch or primo, per lane/seat)
paths_written:
  - the compared/excluded lists written beside the test before comparing, and the verify report (match counts, first mismatches, largest ULP difference, draw-order diffs, compared-case counts) in the rebuilding lane's record (machine: hatch or primo, per lane)
processes_services:
  - the original running under its measurement route (isolated seat / emulator of record) and the rebuilt slice running its replay/fuzz/round-trip tiers — no named unit or port
sibling_skills:
  - game-re-label-evidence (SK-0418) — a parity result is measured in that discipline's sense; ground truth is what measured means
  - game-re-run-cleanroom (SK-0425) — the verifier role in the specifier/porter split uses these tiers
external_services:
  - none — no external service is called

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
