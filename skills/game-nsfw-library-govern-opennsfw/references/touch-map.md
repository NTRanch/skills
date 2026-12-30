# Touch map — game-nsfw-library-govern-opennsfw

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - io.github.ntranch/torori
mcp_tools:
  - torori_bundle_ingest
  - torori_bundle_list
  - torori_bundle_validate
  - torori_catalogue_get
  - torori_catalogue_search
  - torori_catalogue_stats
  - torori_catalogue_transition
  - torori_comp_assemble
  - torori_library_fetch
  - torori_library_ingest
  - torori_library_manifest
  - torori_library_search
  - torori_pair_list
  - torori_pair_validate
  - torori_sfx_render
  - torori_status
  - torori_voice_generate
  - torori_voice_list
  - torori_voice_qc
binaries:
  - torori
paths_read:
  - $HOME/workspace/adult-audio-research-20261026/TOOLING.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/ntranch/audio-library/<pack>/ (machine: primo)
  - $XDG_DATA_HOME/ntranch/audio-library/nsfw/ (machine: primo)
  - $XDG_DATA_HOME/ntranch/audio-library/nsfw/opennsfw-sfx/ (machine: primo)
  - $HOME/workspace/fleet-buildout-20261201/SABLE-VOICE-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fleet-buildout-20261201/SOLENNE-VOICE-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/voice-registry-20261201/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/voice-registry-20261201/records-admitted/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - opennsfw.carrd.co

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-07 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: torori
      provisioned_by: mcp-server
