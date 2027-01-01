---
name: game-title-screen-strobe-assets
description: >
  Screen third-party models, rigs, and packs for the publishable
  Strobe game (Track B): inventory a drop in the Strobe trials
  inbox on primo, read its license in full before any technical
  inspection, run Blender headless dumps (armatures, meshes,
  shape keys, actions, textures), and verdict it on the
  PUBLISHABLE-CLEAN / REFERENCE-ONLY / REJECT / NOT PROCESSED
  scale into VERDICTS.md, staging only publishable-clean
  material with attribution. Use when the Owner drops files into
  the Strobe trials inbox, when screening any third-party
  asset for Strobe, or when asked what a dropped model/rig/pack
  actually is and whether it can ship. Trigger keywords:
  strobe asset intake, strobe trials inbox, third-party asset
  screening, publishable-clean, asset verdict. Do not use for developing the Strobe game (game-title-develop-strobe), for publishing it (game-title-strobe-publish), or for SFW/Qompass-side asset work — this skill screens third-party assets for the publishable Strobe game only.
compatibility: Requires Blender headless for the technical dumps and pdftotext for license PDFs; the primo trials tree it operates on is not extant at grill time — see the layout note in the body, which must be re-established by the Owner before an intake round runs.
metadata:
  domain: research-and-evaluation
  content_label: adult
---

# Strobe Asset Intake — screening third-party models, rigs, and packs

Use when the Owner drops files into the Strobe trials inbox
(primo `~/strobe-trials/inbox/`), when screening any
third-party asset for the publishable Strobe game (Track B),
or when asked what a dropped model/rig/pack actually is and
whether it can ship. Born from the first intake round,
2026-10-19 (verdicts at primo `~/strobe-trials/VERDICTS.md`).

## The layout (primo)

> **Layout note (grill, 2026-12-30):** the primo trials tree below
> (`~/strobe-trials/`, with `~/strobe-trackb` and `~/factory-stage3/`)
> was verified NOT EXTANT on primo at grill time, with no successor
> located; the loss is recorded here, not repointed. The layout
> stands as the shape to re-establish (an Owner act) before the
> next intake round; the screening procedure itself is unchanged.
> The per-job profile cited below resolves on primo at its XDG home
> `~/.config/claude/strobe-intake-settings.json`.

- `~/strobe-trials/inbox/` — the Owner's drop box. Archives,
  loose models, anything. Untracked by git; a workbench.
- `~/strobe-trials/screened/` — PUBLISHABLE-CLEAN material
  only, staged as hardlink trees (`cp -al`) with an
  ATTRIBUTION.txt and an INDEX.tsv of usable clips/files.
- `~/strobe-trials/VERDICTS.md` — the running verdict record.
- `~/strobe-trials/README.md` — the rules the Owner sees.

Quarantine rule: nothing crosses from the trials tree into
`~/strobe-trackb` except PUBLISHABLE-CLEAN material, copied
deliberately, attribution file attached. The trials tree
never touches the factory trees (`~/factory-stage3/`,
lumen) — different quarantines, different purposes.

## The screening order — provenance BEFORE technology

1. **Inventory.** Sizes, file census, model files, and every
   license/readme/credits file in the pack. Script:
   `references/inventory.sh`. A pack with NO license file
   has already told you its ceiling: REFERENCE-ONLY at best.
2. **Read the license in full** — PDF terms via `pdftotext`,
   never the store-page summary. License evidence hierarchy:
   terms file inside the pack > publisher's own terms page >
   store page > filename vibes (worthless). Record the
   license's CONDITIONS, not just its permission:
   attribution text, redistribution limits, AI clauses.
3. **Technical inspection** (only after 1–2). Blender
   headless dumps: armatures + bone names/count, per-mesh
   verts/tris, shape keys, actions, images/materials.
   Script: `references/inspect.py` driven per
   `references/inspect.sh`. FBX/GLB/OBJ import fine.
   Loose `.stl` / `.3mf` files in a drop are print-format, not rigs:
   route them to **media-mesh-check-repairability** for a trial-repair
   repairability verdict instead of the Blender dump. That verdict
   never changes the license ceiling set in steps 1–2.
4. **Verdict** on the scale below, written into VERDICTS.md
   with the evidence (counts, license quotes, hashes).
5. **Stage the clean.** Hardlink tree into `screened/`,
   write ATTRIBUTION.txt from the license's own words,
   generate INDEX.tsv (`find -printf '%s\t%p'`).

## The verdict scale

- **PUBLISHABLE-CLEAN** — license read, and it permits
  embedding in a finished commercial game. Conditions
  recorded verbatim-ish; attribution file staged.
  (Round 1: OpenNSFW VA — perpetual, commercial games
  explicit, attribution + no-repackaging + no-AI-likeness.
  VoxAfterHours demo — embed-in-finished-projects license.)
- **REFERENCE-ONLY** — study the technique, design, or
  vocabulary; nothing ships. Default for: no license file,
  credits-only packs, all 2D art without terms, all games
  (the Owner's own copies are design reference — the BASEDKICK
  rule: knowledge transfers, assets never do).
- **REJECT** — do not use. Includes: no license AND a
  technical disqualifier; self-declared non-game-ready
  sources; loader-crashing files (below).
- **NOT PROCESSED** — the standing piracy boundary: FitGirl
  or other repacks of commercial games (tells:
  `fitgirl-bins.md5`, QuickSFV, `fg-*.bin`) are not
  screened at all. Legitimate purchase routes are the
  answer, parked or taken as the Owner decides.

## Hard lessons from round 1 (do not relearn these)

- **`.blend` is executable content** (drivers, scripts).
  All three third-party blends in round 1 SEGFAULTED
  Blender 5.2.2 on load (exit 139). A file that kills the
  loader is untrusted: record hash + crash, verdict REJECT,
  and NEVER retry with script auto-execution enabled or
  weakened sandboxing "to get it open". Unopenable =
  unvalidatable = unusable, whatever it contains.
- **Extracted ≠ extracted for tarballs.** `7z x` on
  .tar.gz/.tar.bz2 produces the intermediate .tar; a second
  pass over `*.tar` (including inside first-pass folders)
  is required. Multipart RAR: open part 1 ONLY; later parts
  are pulled in automatically; a set missing part 1 is
  unextractable, say so plainly.
- **A technically superb asset with no license ships
  nothing.** The round-1 mage (19,676 tris, 106-bone Rigify,
  22 facial shape keys, 17 animations) is the standing
  example: REFERENCE-ONLY, and genuinely valuable as the
  animation-vocabulary/expression reference for the
  retarget proof and W6 tickets — which is the correct way
  for reference material to pay rent.
- **GLB ≠ self-contained.** Check `IMAGES` in the inspect
  dump; a GLB may embed zero textures while its pack's
  loose PNGs carry them (FBX wiring). Count both.
- **Textures-present is an intake gate** (Night School
  Plan 16, P3-1; landed 2026-11-08 per D-1088): a
  third-party model is not intake-complete until its
  texture payload is present and counted beside the model
  file, checked BEFORE first open. Two independent
  creators state the requirement at download ("you need
  both of them"); a pink render discovered after the fact
  is the failure path — File → External Data → Find
  Missing Files is the repair, never the workflow.
- **A credits file is not a license.** "Original model by X"
  grants nothing. If the pack wanted reuse, it would say so
  (the two audio packs both did, in full legal text).
- **Performer/creator folder names are attribution data.**
  Audio packs organized by performer make the license's
  credit condition mechanical — preserve those names in
  the INDEX exactly.

## Extraction commands (for the Owner's terminal)

7-Zip on primo covers every format in the box. The standing
two-pass block lives in `references/extract.md` — quote
filenames (spaces are common), `-o` takes NO space,
`-y` pre-answers overwrites.

## Dispatching a screening worker

Use the per-job profile (primo
`~/.claude/strobe-intake-settings.json` — enumerates
blender/7z/pdftotext/file/find/python3, and per the local-
only audit rule explicitly denies `Bash(git push:*)`) and
the brief template at `references/dispatch-brief.md`.
Pre-stage every input INTO the workdir before dispatch
(Strobe Breaks #1+#2): the inventory/inspect scripts, the
current VERDICTS.md, and the inbox path. Pax gates the
worker's verdicts against the raw dumps before anything
is staged or reported to the Owner.

Census integrity (the inventory step above all): filenames are
data — enumeration is NUL-delimited only, a filename never passes
through an unquoted shell expansion, and where an inventory count
is a gate figure it is reportable only after two mechanically
independent enumerations agree (the fleet-census-reconcile driver
or equivalent). A surprising count is a harness defect until
reconciliation proves otherwise.

## Guardrails

- Preconditions: the drop is inventoried (sizes, file census, every license/readme/credits file) before any technical inspection begins.
- Forbidden: technical inspection before the license is read in full; staging anything above its license ceiling (a pack with no license file caps at REFERENCE-ONLY); crossing material from the trials tree into the game tree except PUBLISHABLE-CLEAN material copied deliberately with attribution; letting the trials tree touch the factory trees.
- Stop conditions: no license file, license terms that bar the intended use, or a Blender dump that cannot complete — the pack's verdict records the stop, never a workaround.
- Owner escalation: accepting a pack whose license is ambiguous for publication, and any purchase or license negotiation, are the Owner's acts.

## Outputs

- Artefacts and homes: the verdict entry in VERDICTS.md on the PUBLISHABLE-CLEAN / REFERENCE-ONLY / REJECT / NOT PROCESSED scale with the license's conditions recorded, and staged PUBLISHABLE-CLEAN trees with ATTRIBUTION.txt and INDEX.tsv.
- Verification: the verdict cites the license evidence actually read (terms file over store page), the Blender dump output for the technical claims, and attribution is present on every staged file.
- Failure output: an unprocessable or unlicensed pack is recorded NOT PROCESSED or REFERENCE-ONLY with the reason — never silently dropped or optimistically staged.
