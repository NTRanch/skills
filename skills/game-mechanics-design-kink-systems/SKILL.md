---
name: game-mechanics-design-kink-systems
description: >-
  Design and build kink mechanics as game systems from the estate's RE
  lessons: the 36-entry mechanism catalogue's four-axis classification,
  the wakener as a first-class consent primitive, triggers as data,
  session block architecture, corruption/kink progression ladders,
  consent-and-content gating patterns, signature-kink character law, and
  the gated ache haptics channel; gates are catalogue-ID citation,
  consent-architecture binding, and adversarial sim tests. Trigger when
  designing a kink system, classifying a mechanism from a studied work,
  adding a fetish mechanic to a title, or when the request is vague —
  "give her a kink system", "how does this game's hypnosis/corruption
  work as a mechanic", "make the fetish playable". Do not use for writing scene prose — that is game-design-write-nsfw-dialogue's surface.
compatibility: Requires the primo fleet tooling of record (torogao, ardor, ache, boudoir under /opt) and the estate workspace.
metadata:
  domain: game-development
  content_label: adult
  category: game-production
---

# NSFW Kink Systems — mechanisms, not tags

## 1. Plain-English version

A kink in a studied game is a *system*: an induction form, a trigger
type, a wakener state, a state display, a progression shape. This skill
routes kink work through the estate's mechanism catalogue and its
torogao crosswalk — classify the mechanism by ID, bind it into the
consent-forward session architecture, and build it as data (triggers,
blocks, ladders), never as ad-hoc script. Done means the mechanism is
classified, its estate mapping is named (including "narrative-only —
no format exists" where that is the truth), and its gates pass.

## 2. Parameters

| Parameter | Set before starting | Example |
|---|---|---|
| MECHANISM | the kink/mechanism in scope, catalogue ID if known | mech-trigger-word |
| SOURCE | the studied work it comes from, if any | doujin corpus work / Papakatsu |
| CHARACTER | who carries it (signature-kink law, §5) | one heroine, one kink |
| SURFACE | where it ships | torogao session / Strobe / Hands-On |

## 3. Stage table

| Stage | Artefact | When |
|---|---|---|
| Classify | the catalogue determination (4 axes + finding class) | always first |
| Crosswalk | the torogao mapping row (direct / partial / narrative-only) | before any build claim |
| Bind consent | wakener/aftercare binding (ADAPT-MODIFIED) | every adapted device, no exceptions |
| Build as data | session blocks / trigger data / ladder / pattern template | the mapping has a format |
| Gate | §4 stack | before the mechanism is called done |

## 4. The gate stack

1. **Catalogue citation** — every mechanism claim cites a `mech-<slug>`
   entry or is filed NEW-CANDIDATE; force-fitting is a defect.
2. **Consent architecture** — every adapted device binds into the
   estate Wakener/Aftercare architecture, never the reverse
   (ADAPT-MODIFIED, corpus-wide law).
3. **Ache gate law** — any haptic output passes ache's pure `decide()`
   (master-off default, synchronous stop, over-ceiling refused whole,
   never clamped) via `~/.local/opt/ache/bin/ache`.
4. **Adversarial sim gates** — kink simulations carry conservation /
   threshold tests with planted failure cases, not tuning alone
   (Hands-On lesson, §5).

## 5. The lessons (RE of record) + tooling

Tooling of record (verified live on primo 2026-12-16): torogao
`~/.local/opt/torogao/bin/torogao` (105 tools, census of record), ardor
`~/.local/opt/ardor/bin/ardor` (156), ache `~/.local/opt/ache/bin/ache` (16), boudoir
`~/.local/opt/boudoir/bin/boudoir` (10; catalogue at primo
`~/.local/share/boudoir`), bespoke `~/.local/opt/bespoke/bin/bespoke`
(census + `skill-verify` validation route for this lane).

- **Classify on four axes, not tags.** The catalogue's 36 `mech-*`
  entries each carry induction form, trigger type, wakener state, and
  finding class (DEPICTED / ASSERTED-ONLY / ABSENT / NOT-HYPNOSIS). A
  hypnosis tag is not evidence of a session.
  (hypnosis-doujin-corpus-20261027/MECHANISM-CATALOGUE.md, 2026-11-29.)
- **The wakener is a first-class primitive; its absence is the
  corpus's largest structural variable.** Release forms are evidence:
  paired reset phrase, app clear-screen (imperfect wipe), a CONDITION,
  a sealed OBJECT, timed EXPIRY. Estate form: torogao-session/2's
  **emergence** block, present by construction; release forms are
  trigger data. (Catalogue, `mech-wakener-system`; crosswalk
  MECHANISM-TOROGAO-CROSSWALK.md, 2026-11-29/30.)
- **App-mediated induction is function-specific.** Named subsystems
  (freeze / status / behaviour / appearance), each with its own
  on-screen rule set (show screen ≥3 s; CLEAR ≥3 s to undo); titles
  structure as function chapters. Gap of record: no diegetic device
  system exists in torogao — an app device is authored as
  session/trigger data wearing a UI. (Catalogue,
  `mech-app-mediated-induction`.)
- **Triggers are data; a trigger can be re-purposed in place.** A
  trigger word fires speaker-independently; a resonance cue is a
  second, non-vocal trigger class riding the session track's **sfx**
  layer; re-purposing swaps the suggestion type, never removes the
  trigger. (Catalogue, `mech-trigger-word` / `mech-resonance-trigger`
  / `mech-suggestion-repurposing`.)
- **Session architecture:** induction → deepener → suggestion →
  anchor → emergence, with layered tracks (voice / carrier / bed /
  subliminal / sfx, each with gain + envelope + loop flag) and visual
  bindings on the session clock. Converters `subliminal-encode/1` /
  `subliminal-decode-verify/1` — decode is a gate instrument, never
  shipped. Sibling: `game-nsfw-voice-author-hypno-technique` owns the technique layer;
  `game-nsfw-scene-build-nsfw-hypnosis-scenes` owns scene authoring.
- **Installed states are performance states with face/body receivers.**
  Trance onset, doll state (awareness without agency, third-person
  register), split-state ON/OFF convergence — the face half rides the
  `mat.*` material channels (weights sum ≤ 1 per frame); caveat of
  record: material receivers are Stage 5 work, beats naming them are
  censused as named drops until receivers exist. Sibling:
  `game-nsfw-face-specify-nsfw-face-states` via `game-nsfw-face-author-ahegao-scenes`.
- **State-coupled body marks: the display is the state.** Curse-seal
  vs lust-crest are distinct entries and must not be merged; the crest
  is a functional compulsion with agency retained. Gap of record: no
  body-side material channel — marks are production-side build specs.
  (Catalogue, `mech-demonic-curse-seal` / `mech-lust-crest-brand`.)
- **Arousal agents display; they do not control.** Aphrodisiac /
  biological / touch compulsion classes all map display-only through
  the eight-channel face taxonomy; clip data cannot distinguish why a
  face is flushed — stated as a limit, not hidden. (Crosswalk §5.)
- **Corruption is a progression system:** numeric track, named stages,
  visible deltas (hair-colour arc is the primary glanceable signal),
  gated transitions, a 2.8 s code-authored stage-up transformation.
  Route: the ladder machinery of `game-mechanics-rebuild-nsfw-mechanics` §5;
  per-stage baked variants on geometry-first region labels.
  (strobe-corruption-ladder-20261211/RECORD.md, 2026-12-11.)
- **Consent/content gating is a mechanic, harvested as data.**
  Per-route opt-in flags read by ending evaluation; pre-play content
  toggles; hidden accumulators that rewrite behaviour at thresholds;
  timed instruction overlays; command-paced scene scripts. Route:
  boudoir `game-pattern-template/1` via `~/.local/opt/boudoir/bin/boudoir`,
  instantiated in ardor. (Boudoir catalogue templates, AGW harvest
  2026-12-01.)
- **One signature kink per character, identity-locked** (D-802):
  a canon datum, not a runtime system; it feeds the cast programme
  whose arcs run on the corruption ladder.
  (strobe-kink-stylesheet-20261103/REPORT.md, 2026-11-03.)
- **Lactation is a conserved simulation, not a meter graphic.**
  Yield splits once into retained/expressed; the conservation law
  holds at every tick, gated by test; arousal is a separate meter with
  per-host SensitivityProfiles. The bug census is part of the lesson:
  kink sims need adversarial gates. Sibling: `game-title-build-hands-on`,
  `game-nsfw-character-bind-cup-grade` for the measurement side.
  (hands-on-full-20261027/REPORT-SYSTEMS.md, 2026-10-27.)
- **Replay-block:** whole scene spans re-present as identical /
  variant / escalation-variant — in torogao, the same base clip under
  different scoped, weighted layer stacks. (Catalogue,
  `mech-replay-block`.)

## 6. Exit conditions

The mechanism is classified by catalogue ID (or filed NEW-CANDIDATE),
its crosswalk mapping is named with its gaps, its consent binding is
in place, and its build exists as data in the named surface. A kink
described only in prose, with no classification, is not an exit.

## 7. Failure-mode catalogue pointer

Thin spots of record (harvest H1, 2026-12-16): the catalogue base is
hypnosis-heavy by construction — non-hypnosis kink families (bondage
as a *system*, pet play, service dynamics, exhibitionism) have no
mechanism-level census; 12 of 36 mechanisms are narrative-only in
torogao (no character-state format exists, deliberately unproposed);
no body-side material channel; doujin extraction coverage is 60/187
works. Any design leaning on those families starts from the gap,
named — not from an invented census.

## Guardrails

- Preconditions: the mechanism is identified in the 36-entry catalogue, and the consent architecture is designed before any progression ladder.
- Forbidden: a kink system without the wakener/consent primitive bound; triggers as code instead of data; driving the ache channel outside its gates (master off by default, synchronous stop).
- Stop conditions: the adversarial sim tests break the consent architecture — the design stops at the failed test, not around it.
- Owner escalation: signature-kink character law changes and any ache-channel admission are the Owner's rulings.

## Outputs

- Artefacts and homes: the kink-system design (catalogue-ID citations, four-axis classification, session block architecture, progression ladder) in the commissioning title's design record.
- Verification: catalogue-ID citation on every mechanism, consent-architecture binding checked, adversarial sim tests run and reported.
- Failure output: a mechanism with no catalogue entry is recorded as a catalogue gap — never classified by analogy alone.
