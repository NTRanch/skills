# Touch map — game-re-run-cleanroom

Runs a clean-room rebuild as a specifier/porter split: a source-visible specifier writes a neutral behaviour contract and keeps its evidence in a separate ledger, and a source-blind porter implements from an allow-listed, hash-manifested packet in a fresh lane — so rebuilds are independent implementations, not transcriptions. A verifier compares behaviour without leaking source, and a lander seals the record.

mcp_servers:
  - none — the studio pipeline is a file-and-reviewer-seat workflow; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none — no binary is named; deterministic checks (artifact-exists, artifact-parses, registry-intact, tests-pass, build-clean and peers) are run by helpers/the agent against project files, with no checker binary of record
paths_read:
  - source side (specifier only): the original's shipped binaries and data, census and extraction output, and seat runs — in the study lane's homes (machine: primo seats / hatch records, per title)
  - porter side: only the packet — the contract (one named revision), the implementation workspace, the estate skills/tools the build runs on, and the public references named one by one; the evidence ledger is never a packet member
paths_written:
  - the behaviour contract and its separate evidence ledger (specifier), the porter's implementation in estate tooling (torogao/lumen/ardor, under the parity-or-better gate D-456), and the lane record carrying the packet manifest (paths and hashes of every member), the contract revision built, and the verification result and its limits — no fixed path is named in the bundle; homes are the lanes' own (machine: hatch or primo, per lane)
processes_services:
  - none — no unit, daemon, process or port is started; judgment gates seat a reviewer role (an agent seat), not a service
sibling_skills:
  - game-re-label-evidence (SK-0418) — every contract clause is labelled under that discipline
  - game-re-verify-tiers (SK-0428) — the verifier compares the porter's results against the contract and, where a measurement route exists, the original
  - game-re-intake (SK-0417) — intake/fathom study material is the specifier's input, named in the bundle
external_services:
  - none — no external service is called; public references the porter may consult are named one by one in the packet

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
