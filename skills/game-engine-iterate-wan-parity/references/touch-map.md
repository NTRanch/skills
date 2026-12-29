# Touch map — game-engine-iterate-wan-parity

Hypothesis-lane discipline for Wan native parity in torogao: it compares the native torogao route against the Wan oracle route on primo, in lane-local variant trees, under the primo heavy-compute policy, and banks verdicts in the lane record.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - python3 — each engine's own construction/extraction in its own venv, per the bundle; exact venv paths are lane-local and not fixed by the bundle
  - the Wan oracle route (ComfyUI-based oracle of record) — temporary custom-node pack as the in-run instrument, removed at close-out; the runpy server wrapper is a recorded dead end
paths_read:
  - $HOME/workspace/torogao-native-parity-20261130/LANE-I-RECORD.md (machine: hatch) — §§7–12 worked record of record
  - the lane dir on primo — instruments, variant trees, diag drivers and runs; path per lane (machine: primo)
paths_written:
  - LANE-I-RECORD.md (machine: hatch) — hypothesis verdicts and rule-13 corrections banked in the record
  - lane-local variant trees and run outputs (machine: primo) — the route of record is never disturbed
processes_services:
  - primo heavy-compute broker — one heavy job at a time, A6000 preferred (targeted by UUID / verified device probe)
  - the oracle server — temporary during a lane; verified dark at close (unit inactive, port closed, GPU released); port number not stated in the bundle
sibling_skills:
  - none
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
