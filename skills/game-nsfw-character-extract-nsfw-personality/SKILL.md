---
name: game-nsfw-character-extract-nsfw-personality
description: >-
  Extract a character's personality from a studied work into an
  estate-usable, identity-locked character: the per-field provenance
  ledger discipline (EVIDENCED / INFERRED / PROPOSED / NO-DATA),
  evidence-class honesty for every inference route, the
  persona-conditioning pipeline from script text to a served persona,
  canon construction under keeper-portrait governance, signature-kink
  canon, and the face/body anchor routes; gates are the Step-0 identity
  lock, the ledger's source/quote rule, and the Owner's eye. Trigger
  when extracting or reconstructing a character from a game, building a
  persona from scripts, or when the request is vague — "who is she,
  really", "pull her personality from the game", "make her playable". Do not use for asset or model extraction — this skill extracts personality and persona only.
compatibility: Requires the studied work's script corpus in the estate workspace and the keeper/intake records of record; persona serving rides the estate persona route of record.
metadata:
  domain: art-and-media
  content_label: adult
  category: character-art
---

# NSFW Personality Extraction — provenance first, persona second

## 1. Plain-English version

A personality pulled from a game is only worth having if every trait
can say where it came from. The estate's extraction work learned this
the hard way: persona specs rot into vibes unless each field carries
its provenance and its confidence, and the two cheap inference routes
(text-only LLM, description-prose) provably hallucinate register. This
skill routes character extraction through the ledger discipline, the
evidence classes, and the canon pipeline — evidence-grade fields,
clearly-marked proposals, and a persona that can actually be served.
Done means the character exists as a ledger + canon + conditioned
persona, identity-locked, with every gap named rather than filled.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| SOURCE WORK | the game/work extracted from, §3 status checked | screened doujin corpus work |
| CHARACTER | who, with keeper/governing reference if one exists | named heroine |
| TARGET | where the persona ships | torogao character / served persona (phlow-class) |
| EVIDENCE BUDGET | which classes are reachable (text / audio / census) | script text + census |

## 3. Stage table

| Stage | Artefact | When |
|---|---|---|
| Identity lock (Step 0) | the governing reference + recognizability check | always first, hard gate |
| Census the evidence | script lines, event flags, face census, audio — what exists | before any field is written |
| Write the ledger | per-field status + source/quote fields | the deliverable's spine |
| Build canon | keeper-governed spec (two-model rule) | the character will be drawn/animated |
| Condition the persona | the persona-conditioning output (LoRA / prompt stack) | the persona will be served |
| Gate | §4 stack | before the character is used anywhere |

## 4. The gate stack

1. **Step-0 identity lock** — the governing reference governs canon;
   the Owner's eye on recognizability is the gate, not a metric.
2. **Ledger rule** — no field without status + (for EVIDENCED) a
   source/quote pointer; a field that cannot cite is PROPOSED or
   NO-DATA, never quietly upgraded.
3. **Evidence-class honesty** — text-only and prose-derived fields are
   labelled with their class and their known failure modes (§5).
4. **Age law** — "mature" = early-20s adult portrayal; a character who
   reads young is held out of the adult pipeline pending an age-up
   redesign passing the Owner's eye (§3 determinations govern sources).

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): neemu
`$HOME/.local/opt/neemu/bin/neemu` (15 tools; extraction of screened works),
torogao `$HOME/.local/opt/torogao/bin/torogao` (character/expression surface),
bespoke `$HOME/.local/opt/bespoke/bin/bespoke` (census of record for this lane),
torori `$HOME/.local/opt/torori/bin/torori` (voice/audio evidence).

- **P1. The provenance ledger is the persona spec's form.** Per-field
  status ∈ {EVIDENCED, INFERRED, PROPOSED, NO-DATA} with source/quote
  pointers; 9–13 fields per character (the six-girls census ran 10–13
  fields × 6 characters with full traceability). Sibling:
  `local-six-girls` owns the census + intake discipline.
  (six-girls-20261124/census/ + CHARACTER-SPEC.md, 2026-11-24.)
- **P2. Evidence classes, honestly graded.** Script-text census =
  EVIDENCED-grade for speech/behaviour; event-flag maps = structural
  evidence (what the game *can* do); face-state census = expression
  evidence. The two cheap routes are weak by measurement: text-only
  LLM inference hallucinates register (it invented formality the
  scripts contradict), and description-prose is marketing copy, not
  behaviour. Use them only as PROPOSED seeds.
  (six-girls census method notes, 2026-11-24; doujin-corpus screen
  records.)
- **P3. Persona conditioning is a pipeline, not a prompt.** Script
  text → cleaned dialogue corpus → conditioning artefact (the estate
  route: LoRA-class adapter / persona card) → served persona with the
  ledger attached as its evidence. The served persona's register
  comes from the corpus, never from the description prose.
- **P4. Canon is keeper-governed.** The keeper portrait governs the
  canon spec's characteristics; exactly two canonical models per
  character (chibi + one mature); classify by looking. Expression is
  whole-body and unique per emotion. Sibling: `game-character-produce-character-art`
  owns the art set; this skill owns who the character *is*.
- **P5. Signature kink is a canon field** (D-802): one per character,
  identity-locked, feeding the cast programme — full treatment in
  `game-mechanics-design-kink-systems` §5. (strobe-kink-stylesheet-20261103.)
- **P6. Face/body anchors come from the census, not from taste.** The
  face-state census over the source's own art gives the expression
  inventory the character actually uses; anchors are re-derived on the
  artefact they will serve (hero-review rule 4). Sibling:
  `game-nsfw-face-specify-nsfw-face-states` for the code system.
- **P7. Voice is evidence and identity.** Per-character synthetic
  English voices under Aria discipline (locked reference, versioned,
  swap = re-approval); a character's voiceprint work routes through
  `game-nsfw-voice-build-voice-pipeline`; the Owner's ear admits.
- **P8. §3 + screening precede extraction.** Doujin-side extraction
  runs only on screened works via the corpus discipline (neemu
  extraction; the §3 screen is the corpus skill's gate). A character
  from an unscreened or EXCLUDED work is not extracted.
  Sibling: `game-corpus-build-doujin`.
- **P9. Gaps stay gaps.** NO-DATA fields are a deliverable: they name
  what a deeper extraction (audio census, event-map RE) would need.
  Filling them by invention is the one unforgivable defect in this
  domain — it poisons every downstream canon, voice, and scene.

## 6. Exit conditions

The character exists as: identity-locked governing reference, a ledger
with every field statused and sourced, a canon spec under keeper
governance, and (where serving is in scope) a conditioned persona
whose register traces to the corpus. Any field upgraded without
evidence voids the exit until re-graded.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H4, 2026-12-16): the ledger discipline
is proven on six characters from one programme; audio-evidence
personality extraction (prosody → traits) has no estate method yet;
event-flag structural extraction is title-specific craft, not a
pipeline; cross-title identity (same character, several works) has no
reconciliation rule. Name these when a new extraction leans on them.

## Guardrails

- Preconditions: the work is in scope for the NSFW lane (not an excluded work) and the per-field provenance ledger is opened before any persona is drafted.
- Forbidden: stating a personality field without its provenance class (EVIDENCED / INFERRED / PROPOSED / NO-DATA); extracting from an excluded work; building persona from description prose instead of script evidence.
- Stop conditions: a field has no source/quote basis — it stands as NO-DATA or PROPOSED, never upgraded silently; the Step-0 identity lock has not passed — no persona ships.
- Owner escalation: canon construction under keeper-portrait governance and persona admission are the Owner's eye acts.

## Outputs

- Artefacts and homes: the identity-locked character package: provenance ledger, persona-conditioning output and the served persona, in the commissioning workspace of record.
- Verification: the gate stack of §4: Step-0 identity lock, the ledger's source/quote rule on every field, and the Owner's eye on the artefact that will serve.
- Failure output: an unverifiable field is recorded at its honest provenance class with the gap named — never filled from plausibility.
