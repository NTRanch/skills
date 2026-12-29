---
name: build-frame-part-sprite-mods
description: >-
  Build a frame-part sprite mod system for a 2D game: a character is a
  dictionary of named parts (body, head, weapon, ...), a skin is a directory
  tree of per-part PNG sets organised by dress state (Animation/Normal,
  Broken, Broken2, Weapon), loading a skin builds the part-replacement
  dictionary, the dress state is selected from HP fraction and attack state,
  parts missing from a state fall back to Normal, and a census reports
  missing parts per state instead of failing silently. Use when adding
  moddable character skins to an estate game, when a reverse-engineered
  title's mod contract must be adapted into torogao, or when a character's
  appearance must change with damage state. Trigger keywords: frame-part,
  DPSpriteLoader, part replacement, dress state, skin mod, Mod/Player. Do
  not use for sprite-sheet-based characters or 3D models — frame-part PNG
  sets only.
metadata:
  content_label: nsfw
  origin_lane: pixelart-sinisistar-2-20261220
allowed-tools: Read Edit Bash
compatibility: >-
  Requires the torogao tree carrying crates/torogao-frameparts (branch of record named in this skill) and a Rust toolchain for the code surface; the by-hand surface requires the clean-room build seat.
---

# Build frame-part sprite mods

The contract was measured on SiNiSistar 2 (2026-12-06 record, §3/§4):
first-class mod support where player skins ship as frame-part PNG sets
under `Mod/Player/<skin>/Animation/{Normal,Broken,Broken2,Weapon}/`,
swapped through a part-replacement dictionary (the title's
DPSpriteLoader); 5 shipped sets / 3,287 PNGs in the holding. The record
marked it ADAPT to the torogao mod surface + character pipeline.

## The contract

```
Mod/Player/<skin>/Animation/
  Normal/   body.png  head.png  wand.png  ...
  Broken/   body.png  head.png  wand.png  ...
  Broken2/  body.png  head.png  wand.png  ...
  Weapon/   body.png  head.png  wand.png  ...
```

- **Parts are named, states are folders.** A part is identified by its
  file stem; any PNG in a state folder joins that state's dictionary.
- **Dress state selection** (estate form of the source grammar):
  `Weapon` while attacking; otherwise by HP fraction — `Broken2`
  below 1/3, `Broken` below 2/3, else `Normal`.
- **Fallback:** a part missing from the active state resolves to the
  same part in `Normal` — an unswapped part keeps its base appearance.
  A skin that ships only `Normal` is valid.
- **Census, don't crash:** loading reports per-state missing parts
  against the required-part list. A partial mod is a census result,
  not an error; a missing skin directory IS an error (named by the
  caller).

## Estate homes (dual surface, both implemented in the landing lane)

- **Code surface (surgical):** torogao crate
  `crates/torogao-frameparts` — `Skin::load`, `Skin::resolve`,
  `Skin::census`, `dress_state` — branch
  `pax/torogao-frameparts-sinisistar2-20261220`, commit `7533b0f8`,
  tests 5/5 (part dictionary load, Normal fallback, missing-part
  census, dress-state thresholds incl. the max_hp<=0 guard,
  missing-skin error).
- **In-game surface (by hand):** the SiNiSistar clean-room Godot build
  (lane seat `build/sinisistar-cleanroom/`) implements the same
  contract: M key swaps Procedural ↔ Sample skin at runtime, parts are
  drawn from `Mod/Player/Sample/Animation/<State>/<part>.png`, and the
  HUD shows the live dress state. A modder adds a skin by dropping in
  a folder — no code change.

## Authoring a skin

1. Pick the part list the character rig declares (the clean-room build
   uses body/head/wand).
2. Draw each part on a transparent canvas sized to the rig's part
   frame (32×48 body, 20×20 head, 16×16 wand in the sample set).
3. Ship at minimum `Normal/`; add `Broken`/`Broken2` variants for the
   damage grammar and a `Weapon` wand pose for attacks.
4. Run the census (Rust: `Skin::census(&["body","head","wand"])`) and
   confirm the missing list is the one you intended.

## Anti-patterns

- Baking dress states into a single sprite sheet per character —
  that is the bespoke per-character route the shared core exists to
  replace; the mod contract is per-part files by state folder.
- Treating a missing part as a load failure: modders ship partial
  sets on purpose; the fallback + census is the contract.
- Renaming states per game: Normal/Broken/Broken2/Weapon is the
  grammar; new states are a contract change, not a skin choice.

## Guardrails

- **Preconditions:** the character rig's required-part list is known before a skin is authored or censused; the state grammar (Normal / Broken / Broken2 / Weapon) is fixed by the contract, not chosen per skin.
- **Forbidden:** treating a missing part as a load failure (the fallback to Normal plus the census is the contract); renaming states per game; baking dress states into a single sprite sheet.
- **Stop conditions:** a missing skin directory is an error — stop and name it to the caller; a census whose missing-part list differs from the author's intent stops the landing until the author confirms it.
- **Owner escalation:** a new dress state or any change to the state grammar is a contract change — the Owner's call, never a skin author's.

## Outputs

- **Artefacts:** the skin's per-part PNG set and the part-replacement dictionary it loads into, plus the per-state missing-part census.
- **Homes:** `Mod/Player/<skin>/Animation/<State>/<part>.png` under the game's mod root, per the contract in this skill.
- **Formats:** transparent-canvas PNGs sized to the rig's part frames; the census as a per-state missing-part list.
- **Verification:** `Skin::census` run against the rig's required-part list, and the torogao-frameparts crate tests (5/5 of record) for the code surface.
- **Failure output:** the census result itself — a partial mod is reported as a census, and a missing skin directory as a named error; neither is silently absorbed.
