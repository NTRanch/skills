# Touch map — game-re-gametoml-cure

Cures a re-home game.toml whose checker reports a stale removal path ([REMOVAL-PATH-GONE]) after the named path was removed by an attributed act: reproduce the finding firsthand, close the attribution from sealed records, confirm the vanished path's bytes are capture-accounted, back the file up inside the home's scratch/, append the disposition to the declaring part's provenance, drop the path from [removal].paths, diff-verify, and re-run the checker to CLEAN. Bookkeeping only — it moves no content and never papers over an unattributed disappearance.

mcp_servers:
  - none — the studio pipeline is a file-and-reviewer-seat workflow; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - python3 — primo /mnt/bulk2/re-homes/_meta/check_game_home.py — invoked as `check_game_home.py --full <home>` (live-verified present on primo in this batch's probe, 2026-12-20)
paths_read:
  - primo /mnt/bulk2/re-homes/<home>/game.toml — the declaration under cure (machine: primo)
  - sealed records closing the attribution: an Owner statement, a sealed removal record (preflight CLEAN, exact-path, verified absent), and the home's capture of record (CAPTURED / RULED, 0 unaccounted) (machine: primo / hatch, per record)
  - $HOME/workspace/ikisaw-gametoml-cure-20261216/RECORD.md and $HOME/workspace/dojo-ntr-gametoml-cure-20261216/RECORD.md — the two sealed proofs of record for this protocol (machine: hatch)
paths_written:
  - primo /mnt/bulk2/re-homes/<home>/scratch/game.toml.bak-<date>-gametoml-cure — the pre-edit backup, hash-verified identical before editing; inside scratch/ deliberately, because the checker's coverage rule fails unmanifested top-level files (machine: primo)
  - primo /mnt/bulk2/re-homes/<home>/game.toml — exactly two edits: the disposition appended to the declaring part's provenance, and the gone path dropped from [removal].paths (machine: primo)
processes_services:
  - none — no unit, daemon, process or port is started; judgment gates seat a reviewer role (an agent seat), not a service
sibling_skills:
  - none named in the bundle as a registry sibling — the checker and the re-home programme are estate tooling, not a sibling skill
external_services:
  - none — no external service is called

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
