# Touch map — game-motion-extract-grammar-atlas

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ffprobe
paths_read:
  - $HOME/workspace/custom-connectors/custom.danbooru (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/danbooru-recreation-20261102/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/favorites-extraction-audit-20261124/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hv-proof-scene- (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-doujin-corpus-20261027/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-video-corpus- (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/kotama-re-20261201/BATTLE-GRAMMAR.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/legal-nsfw-scraper-20261025/legal_scraper.py (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/night-school-20261105/ADOPTION-CLOSURE-20261130.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/ptejack-sfm-tutorials-20261129/ (machine: hatch or primo (mirror trees exist on both))
  - /usr/share/opencv5/haarcascades/ (machine: unspecified in bundle text)
paths_written:
  - $HOME/workspace/moondeep-kotama-battle-20261201/EMULATION-RESTAGE-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/nsfw-animation-tutorial-synthesis-20261127/ (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-authoring-animate-a-character (SK-0341)
  - game-corpus-build-doujin (SK-0356)
  - game-face-measure-face-state (SK-0385)
  - game-nsfw-face-specify-nsfw-face-states (SK-0292)
  - game-nsfw-grammar-author-held-cel-animation (SK-0299)
  - game-nsfw-grammar-author-held-composition-2d (SK-0300)
  - game-scene-build-dream-transitions (SK-0432)
external_services:
  - danbooru.donmai.us

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/CHECKLIST-MULTI-CHARACTER-ANIMACT.md, references/CHECKLIST-TWO-BODY-CONTACT.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: ffprobe
      provisioned_by: flake
      flake_attrs: ffmpeg
