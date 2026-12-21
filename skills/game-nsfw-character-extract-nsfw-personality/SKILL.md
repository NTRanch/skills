---
name: game-nsfw-character-extract-nsfw-personality
description: >-
  Extract a character's personality from a studied work into an
  project-usable, identity-locked character: the per-field provenance
  ledger discipline (EVIDENCED / INFERRED / PROPOSED / NO-DATA),
  evidence-class honesty for every inference route, the
  persona-conditioning pipeline from script text to a served persona,
  canon construction under keeper-portrait governance, signature-kink
  canon, and the face/body anchor routes; gates are the Step-0 identity
  lock, the ledger's source/quote rule, and the user's eye. Trigger
  when extracting or reconstructing a character from a game, building a
  persona from scripts, or when the request is vague — "who is she,
  really", "pull her personality from the game", "make her playable".
---

# NSFW Personality Extraction — provenance first, persona second

## 1. Plain-English version

A personality pulled from a game is only worth having if every trait
can say where it came from. The project's extraction work learned this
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
| TARGET | where the persona ships | torogao character / served persona (the tool-class) |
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
   the user's eye on recognizability is the gate, not a metric.
2. **Ledger rule** — no field without status + (for EVIDENCED) a
   source/quote pointer; a field that cannot cite is PROPOSED or
   NO-DATA, never quietly upgraded.
3. **Evidence-class honesty** — text-only and prose-derived fields are
   labelled with their class and their known failure modes (§5).
4. **Age law** — "mature" = early-20s adult portrayal; a character who
   reads young is held out of the adult pipeline pending an age-up
   redesign passing the user's eye (§3 determinations govern sources).

## 5. The lessons (RE ) + tooling

Tooling  (verified live on the workstation 2026-12-16): neemu
`/opt/neemu/bin/neemu` (15 tools; extraction of screened works),
torogao `/opt/torogao/bin/torogao` (character/expression surface),
bespoke `/opt/bespoke/bin/bespoke` (census  for this task),
torori `/opt/torori/bin/torori` (voice/audio evidence).

- **P1. The provenance ledger is the persona spec's form.** Per-field
  status ∈ {EVIDENCED, INFERRED, PROPOSED, NO-DATA} with source/quote
  pointers; 9–13 fields per character (the six-girls census ran 10–13
  fields × 6 characters with full traceability). Sibling:
  `local-six-girls` owns the census + intake discipline.
  (records/ + CHARACTER-SPEC.md, 2026-11-24.)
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
  text → cleaned dialogue corpus → conditioning artefact (the project
  route: LoRA-class adapter / persona card) → served persona with the
  ledger attached as its evidence. The served persona's register
  comes from the corpus, never from the description prose.
- **P4. Canon is keeper-governed.** The keeper portrait governs the
  canon spec's characteristics; exactly two canonical models per
  character (chibi + one mature); classify by looking. Expression is
  whole-body and unique per emotion. Sibling: `an external guide`
  owns the art set; this skill owns who the character *is*.
- **P5. Signature kink is a canon field** (): one per character,
  identity-locked, feeding the cast programme — full treatment in
  `game-mechanics-design-kink-systems` §5. (records/)
- **P6. Face/body anchors come from the census, not from taste.** The
  face-state census over the source's own art gives the expression
  inventory the character actually uses; anchors are re-derived on the
  artefact they will serve (hero-review rule 4). Sibling:
  `game-nsfw-face-specify-nsfw-face-states` for the code system.
- **P7. Voice is evidence and identity.** Per-character synthetic
  English voices under Aria discipline (locked reference, versioned,
  swap = re-approval); a character's voiceprint work routes through
  `game-nsfw-voice-build-voice-pipeline`; the user's ear admits.
- **P8. §3 + screening precede extraction.** Doujin-side extraction
  runs only on screened works via the corpus discipline (neemu
  extraction; the §3 screen is the corpus skill's gate). A character
  from an unscreened or EXCLUDED work is not extracted.
  Sibling: `an external guide`.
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

Thin spots  (harvest H4, 2026-12-16): the ledger discipline
is proven on six characters from one programme; audio-evidence
personality extraction (prosody → traits) has no project method yet;
event-flag structural extraction is title-specific craft, not a
pipeline; cross-title identity (same character, several works) has no
reconciliation rule. Name these when a new extraction leans on them.
