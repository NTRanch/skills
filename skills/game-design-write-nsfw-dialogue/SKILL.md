---
name: game-design-write-nsfw-dialogue
description: >-
  Write and build NSFW dialogue from the estate's dialogue-mechanism
  lessons: speaker attribution as a solved mechanism, the
  reaction-is-the-edit ensemble discipline, dialogue as state-writes
  (choice + conditional read-back), voice-per-character under Aria
  discipline, English production with idiomatic UI strings, and the
  translation QA route through the launcher; gates are attribution
  accuracy on planted controls, register traced to corpus evidence,
  and the Owner's ear for voice. Trigger when writing scene dialogue,
  building dialogue systems, attributing speakers in extracted scripts,
  or when the request is vague — "write her lines", "the dialogue
  feels flat", "who says this line". Do not use for SFW dialogue, or for voice casting — voice admission is the Owner's ear gate.
compatibility: Requires the primo fleet tooling of record (torogao, ardor, torori, neemu under /opt) and the estate workspace.
metadata:
  domain: game-development
  content_label: adult
  category: animation-motion
---

# NSFW Dialogue — attribution, register, and the reaction cut

## 1. Plain-English version

Dialogue in the studied games is a mechanism before it is prose:
lines are attributed by a speaker system, choices write state that
later lines read back, and scenes are edited on reactions, not on
speakers. This skill routes dialogue work through those mechanisms —
attribute first, write register from corpus evidence, bind lines to
state, and cut on the reaction. Done means the dialogue exists as
attributed, state-bound lines in the estate's drama/dialogue formats,
with voice casting named per character.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| SCENE | the scene/beat the dialogue serves | session suggestion body |
| SPEAKERS | cast + their ledger registers | per `game-nsfw-character-extract-nsfw-personality` |
| STATE | what the dialogue must write/read | suggestion choice → flags |
| VOICE | per-character voice status (locked reference?) | Aria-discipline casting |

## 3. Stage table

| Stage | Artefact | When |
|---|---|---|
| Attribute | speaker map for any extracted/source script | working from a studied work |
| Bind state | choice/state-write table for the scene | the dialogue affects the game |
| Write lines | register from the character's corpus evidence | always |
| Stage the exchange | reaction-cut plan + ensemble timing | multi-character scenes |
| Voice + QA | casting + translation QA pass | the scene ships voiced/localised |

## 4. The gate stack

1. **Attribution accuracy** — the speaker-attribution mechanism is
   validated on planted controls before its output is trusted
   (the mechanism is one of the four SFW-crossable extracts; its
   *use* here is NSFW-lane).
2. **Register evidence** — a character's register (formality, verbal
   tics, address forms) traces to their script corpus or ledger;
   invented register is the P2 hallucination failure
   (`game-nsfw-character-extract-nsfw-personality` §5).
3. **English production law** (D-472) — all shipped text English,
   UI strings idiomatic ("Start"/"Continue"); foreign text in studied
   games is RE material, never shipped.
4. **Voice gate** — per-character synthetic English voices, locked
   reference, versioned; swap = re-approval; the Owner's ear admits.

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): torogao
`$HOME/.local/opt/torogao/bin/torogao` (drama/dialogue formats), ardor
`$HOME/.local/opt/ardor/bin/ardor` (maker dialogue surface), torori
`$HOME/.local/opt/torori/bin/torori` (19 tools; voice/SFX), neemu
`$HOME/.local/opt/neemu/bin/neemu` (script extraction from screened works).

- **D1. Speaker attribution is a mechanism, not a reading task.** The
  estate's attribution extract assigns lines from structural evidence
  (script command shapes, voice-file keying, name-box records) with
  measured accuracy and named failure classes; unattributed lines are
  labelled, never guessed. (Speaker-attribution mechanism extract,
  SFW-crossable of record; hypnosis2 drama records §3.2 — line files
  keyed separately from command records.)
- **D2. The reaction is the edit.** Ensemble scenes cut on the
  listener's reaction, not the speaker's line; the reaction beat is
  a first-class scene unit with its own timing (HV-3 reaction-cut
  cycle). Sibling: `game-nsfw-grammar-author-dialogue-ensemble-scenes` owns the staging
  discipline; `game-motion-extract-grammar-atlas` §14 the grammar.
- **D3. Dialogue is state-writes.** In the app titles, a line/choice
  exists because a later conditional reads its flag; author dialogue
  as choice + state-write + read-back sites, and census any line that
  writes nothing as colour — allowed, but known. (hypnosis2-re
  RECORD §3.4; `game-nsfw-scene-build-nsfw-hypnosis-scenes` §5.)
- **D4. Voice↔lipsync pairing is data.** Studied titles pair each
  voice file with its LipSync asset 1:1 in the record stream; estate
  form: the pairing is authored data in the clip/dialogue record,
  never a runtime guess. (hypnosis2-re RECORD §3.3.)
- **D5. Register lives in the corpus.** A character's lines are
  written from their extracted dialogue corpus + ledger fields; the
  persona-conditioning route (P3) is the same evidence, served.
  (`game-nsfw-character-extract-nsfw-personality` §5.)
- **D6. Trance/suggestion dialogue has its own grammar** — pacing and
  leading, nominalization, tone as meta-message, permissive forms;
  the craft layer is `game-nsfw-voice-author-hypno-technique` T6, and session dialogue
  follows the block architecture (induction → deepener → suggestion →
  emergence) of `game-nsfw-scene-build-nsfw-hypnosis-scenes` §5.
- **D7. Translation is a pipeline with QA, not a pass.** Per-game
  English packs via the ardor loc pipeline; the launcher (sortie) is
  the translation driver + QA surface; UI strings idiomatic; original
  texts never modified. Sibling: `game-lang-localize-shipped-title` owns the
  route; this skill owns the NSFW scene-writing side.
- **D8. Subtitle/text presentation is part of the mechanism** —
  dialogue blips and text presentation carry speaker identity in the
  studied works (the light-show dialogue-UI lineage); presentation
  choices are authored per character, not themed globally.
- **D9. Silence and held lines are dialogue too.** Hold economy
  (HV-1) applies to text: a held line with a reaction cutaway beats
  three explanatory lines; graphic accents can replace motion on held
  drawings (HV-8). (`game-motion-extract-grammar-atlas` §14.)

## 6. Exit conditions

The scene's dialogue exists as attributed, state-bound lines in the
estate format, registers trace to evidence, voice casting is named
per character, and the QA pass is filed. Prose in a document with no
attribution or state binding is a draft, not an exit.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H4, 2026-12-16): attribution accuracy is
measured on the titles it was built from — a new engine's script shape
re-runs the planted controls before trust; improvisational/branching
dialogue generation has no estate mechanism (all estate dialogue is
authored); multi-party overlap/chorus timing has no measured grammar.
Name these where a scene leans on them.

## Guardrails

- Preconditions: the scene's cast, state and corpus evidence are identified; speaker attribution runs on planted controls before production lines are trusted.
- Forbidden: inventing register without corpus evidence; writing dialogue as narration instead of state-writes where the mechanism applies; admitting a voice on an agent's judgement.
- Stop conditions: attribution accuracy fails on the planted controls — production stops until the mechanism is fixed, not worked around.
- Owner escalation: voice admission and any synthetic-voice swap are the Owner's ear verdicts.

## Outputs

- Artefacts and homes: the dialogue artefacts in the estate drama/dialogue formats of record (torogao/ardor surfaces), with attribution and register evidence recorded beside them.
- Verification: attribution accuracy on planted controls, register traced to corpus evidence, and the translation QA route through the launcher where lines ship.
- Failure output: a failed gate is reported with its control result; no line ships on an unverified attribution.
