# Touch map — game-re-census-protection

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (standalone census over the intake copy)
binaries:
  - primo /usr/bin/file, readelf, objdump, strings (on decompressed data only), sha256sum; a bounded python3 entropy pass
paths_read:
  - the title's intake copies only
paths_written:
  - the seat workdir: protection census record with the per-artefact disposition table
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - game-re-deobfuscate-il2cpp-metadata (de-obfuscation route)
  - game-re-intake (upstream)
  - game-re-run-assetripper-rung / game-re-read-bundle-native (downstream rungs consuming the disposition)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
