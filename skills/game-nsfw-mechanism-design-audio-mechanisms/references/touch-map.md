# Touch map — game-nsfw-mechanism-design-audio-mechanisms

Design guidance (BUILD-LATER, nothing built) for two studied audio mechanisms — RVQ audio tokenization (EnCodec mechanism, spec shape audio-token/1) and localized audio watermarking (AudioSeal mechanism, spec shape audio-mark/1) — for torori storage/transmission, corpus audio census representation, and provenance marking. It touches study records and design records only; no mechanism, model or weight is run.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none — both mechanisms are BUILD-LATER and unbuilt; the bundle names only proposed tool shapes torori_mark_embed(file, class) and torori_mark_scan(file), which do not exist as binaries
paths_read:
  - $HOME/workspace/audiocraft-mechanisms-20261216/STUDY-encodec.md and STUDY-audioseal.md, and the link-review RECORD §2 cited there (machine: hatch)
paths_written:
  - design/spec entries in the torori design record — audio-token/1 record wrapper {tokenizer_id, version, sample_rate, n_q_stored, scale, source_hash} and audio-mark/1 mark records — in the host torori project; no fixed path is named in the bundle (machine: hatch or primo, per project)
processes_services:
  - none — no unit, daemon, process or port is started
sibling_skills:
  - game-nsfw-library-operate-torori-catalogue (SK-0316) — torori operations, the companion this design layer serves
  - game-nsfw-voice-build-voice-pipeline (SK-0326) — Aria voice admission, named companion for take triage against locked references
external_services:
  - none at runtime — EnCodec/AudioSeal pretrained weights are CC-BY-NC and are never downloaded, loaded or run; the arXiv papers (arXiv:2210.13438v1, arXiv:2401.17264v2) are cited as primary sources only, not called

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)
