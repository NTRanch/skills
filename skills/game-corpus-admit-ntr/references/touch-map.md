# Touch map — game-corpus-admit-ntr

Admission and catalogue-versioning discipline for the NTRanch/ntr-corpus multi-media corpus: it reads and writes the corpus repo on primo, verifies manifests/SHA-256, uses the catq tool for catalogue versioning, and runs Hugging Face push preflight.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - catq — path of record not stated in the bundle; invoked in script mode against a working copy of the catalogue
paths_read:
  - $HOME/.GH/NTRanch/ntr-corpus/ (machine: primo) — repo of record: _standards/ADMISSION.md, _standards/CORPUS-FACTORY.md, CORPUS-SPECS-C/H, EXPRESSIONS.md, KEEPERS.md, manifest-template.json, _catalog/catalog-v8.jsonl (601 rows) and prior catalogue versions read-only
  - ntranch-hf-20261022/CORPUS-DESIGN.md — design of record (IDEA-0081), referenced by the bundle; machine/path as named there
paths_written:
  - $HOME/.GH/NTRanch/ntr-corpus/ (machine: primo) — admitted items in lanes images/ animation/ video/ live2d/ 3d/ game-assets/ manga/, _internal-index/ (Tier-I, never copied into a lane), dated _struck-* quarantine dirs, and a new _catalog/catalog-v<N+1>.jsonl (prior version never written)
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - game-corpus-build-doujin (SK-0356) — screening law referenced, different corpus
external_services:
  - Hugging Face (huggingface.co) — push target for admitted batches; NFAA-tagged, gated repos (G1 agreement, G3 manual approval for training-ready bundles), logged-out post-push verification; account auth, no secret values recorded
  - Danbooru — tag/rating vocabulary source only (pixai-tagger tag set, Danbooru rating taxonomy); no API call is named in the bundle

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: catq
      provisioned_by: host
      note: estate tool
