---
name: game-nsfw-scene-pace-dual-track-arousal
description: >-
  Pace an NSFW scene on two independent tracks — the physical track
  (read off the character's physiology-profile/1 response state) and
  the mental track (an authored scene-manifest state variable driven
  by gap and meaning) — under the orgasm gate, the interleave/leash/
  plateau/budget pacing laws, and per-girl engine settings that extend
  the D-1287 kink-signature parameter sets. Use when authoring or
  repairing an intimate scene whose build rushes to culmination, when
  setting a scene's culmination point in an action/1 scene manifest,
  or when a scene's pacing must survive many beats without stalling.
  NTRanch tree and repos only. Do not use for SFW scenes or single-track pacing — this skill paces NSFW scenes on the dual-track gate, NTRanch tree only.
compatibility: Requires the estate canon of record on hatch — physiology-profile/1 response state, the D-1287 kink-signature parameter sets the per-girl engine settings extend, and the action/1 scene manifest the culmination point is set in.
metadata:
  content_label: nsfw-pure
---

# Dual-track arousal pacing — the scene-pacing layer

## §0 Provenance and licence

Estate adaptation, clean-room rewritten, of the technique reference
`arousal-system` by cpuboundeng (SexSkills collection), © the author,
licensed CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/); source listing:
https://www.skills.sh/cpuboundeng/sexskills/arousal-system — adapted
and rewritten for the estate's systems; no source text is reproduced.
The dual-track model, the orgasm gate, and the pacing laws are the
source's; every mapping onto estate machinery below is an estate
derivation, stated as such.

## What this skill is (and is not)

This is the **pacing layer** for NSFW scene authoring. It is an
extension of the estate's existing systems, not a parallel model:

- The **body of record** stays `physiology-profile/1` — desire +
  four-phase response (excitement → plateau → orgasm → resolution),
  per-character `build_tau_s`, contraction train, refractory, flush
  gain. Nothing in this skill re-models the body.
- The **expression of record** stays the seven-channel performance
  model (D-1285 channels 1–6 + D-1287 channel 7 voice), rendered per
  D-1287 (`reaction = base channels × kink profile × stimulus class`)
  and per the D-1288 doujin register where that register applies.
- The **culmination law of record** stays arousal-engine/1's
  exactly-once law and the jam port-back staircase law (held
  intensity floors, steps at phase boundaries). The climax beat
  itself is the sibling skill `game-nsfw-scene-author-climax-beat`.

What this skill adds — the layer none of those own — is **scene
dramaturgy as state**: a second, mental track with its own drivers,
a gate law that decides *when culmination is allowed to land*, and
the pacing laws that keep a build from burning its fuse.

## The two tracks

### P — the physical track (a projection, not a second body)

P is the scene author's 0–10 pacing-scale **reading** of the
character's physiology-profile response state at a beat. It is
derived, never independently simulated:

| P band | Name | Physiology state it reads |
|---|---|---|
| 0–2 | Cold | desire / pre-excitement; baseline breath and skin |
| 3–4 | Stirred | early excitement; lubrication onset window (~10–30 s after effective stimulation) |
| 5–6 | Aroused | established excitement; full responsiveness |
| 7–8 | High | late excitement → plateau entry |
| 9 | Near-edge | plateau at threshold approach; sustained direct stimulation crests within moments |
| 10 | Threshold | orgasm-phase entry condition (contraction train per profile) |

If a beat's P reading and the profile's response state disagree, the
profile is right and the reading is wrong — fix the reading.

### M — the mental track (the new estate state variable)

M is an **authored state variable carried in the scene manifest**
(action/1), per character, 0–10. It has no physiology home; it is
dramaturgy, and it is honest about being dramaturgy. M answers to
**gap and meaning**, not touch: distance, delay, words, eye contact,
risk, history, power, being seen, vulnerability, the charged space
between wanting and having.

| M band | Name | What the mind is doing |
|---|---|---|
| 0–2 | Absent | not engaged; or engaged without wanting |
| 3–4 | Noticing | attention keeps returning; the possibility is live |
| 5–6 | Wanting | clear desire; imagining, anticipating, choosing |
| 7–8 | Hungry | craving; the mind narrates what it wants; patience fraying |
| 9 | Overrun | thought collapses into need; planning stops |
| 10 | Flooded | full surrender of attention; nothing else exists |

M's rendered face is **selection, not new channels**: at equal
seven-channel values, M state selects which of a girl's D-1287
signature devices read as wanting and which read as hollow — ch1
gaze (focused/held vs dissolved/flat), ch7 voice (speech coherence
degrading *by surrender* at high M vs staying flat at low M), ch2
mouth (parted-wanting vs slack-absent). The channels carry the
values; M carries the reading of them.

### The three laws of the tracks

1. **The tracks are independent.** P 8 / M 3 (a body responding ahead
   of a reluctant or absent mind) and M 9 / P 2 (the tease, the look
   across the room) are both real, distinct, and useful states. The
   independence is the steering wheel.
2. **P answers to intensity; M answers to gap and meaning.** More
   stimulation raises P (subject to familiarity dulling — repeated
   identical stimulus classes yield less, per the profile's staging
   conventions). More distance between want and satisfaction, plus
   the meaning of who/why/what's at stake, raises M.
3. **Culmination needs P at threshold — and needs M to *mean*.**
   See the gate. A crest at low M is a *declared setting* (hollow
   crest), never a default and never an accident.

## The orgasm gate

A culmination may land only when **both** hold at the chosen beat:

- **P = 10** (the profile's orgasm-phase entry condition), and
- **M ≥ the gate** — a per-scene, per-character setting authored in
  the scene manifest:

| Scene intent | Gate | Why |
|---|---|---|
| Release-only / casual | M 3–4 | the crest is just a crest; heat is the point |
| Standard earned scene | M 7 | default: the mind is truly along |
| Emotional / first-time / reunion / confession | M 9–10 | the peak lands only when the character is wrecked first |
| Deliberately hollow (detachment, grief, going-through-motions) | gate broken **on purpose** | the emptiness is the beat — see the legibility law |

**What the gate buys:** when P reaches 10 with M below the gate, the
scene is not forced to culminate. The character sits at the edge and
cannot crest (false peak), crests hollow (only under the declared
setting), or is pulled back. "Not yet" becomes an authoring choice
with a mechanism, not a stall with an interruption pasted over it.

**The legibility law (hard rule, no exceptions).** Body response is
not consent, and body response is not satisfaction. Whenever a
character runs P-high / M-low — above all in reluctant, coerced, or
dark framings — the rendered channels must keep the character's
actual state legible: ch1/ch7 tells carry the refusal or the absence;
the scene must never let a responding body read as agreement or as
fulfilment. A gate-broken hollow crest must *show* its hollowness in
the channels, or the aftermath will read wrong and the scene has
lied. This law binds every skill in this family.

## The pacing laws (authoring rules for scene manifests)

1. **Interleave.** Every beat that moves P significantly is preceded
   or followed by a beat that moves M — words, a held look, a
   decision, a memory, a moment of vulnerability. A chain of pure
   P-beats is a fuse: it burns one way at one speed and ends the
   scene early or kills it with a contrived interruption.
   (Deliberately mechanical scenes break this law on purpose — and
   then the mechanicalness must be legible as the point.)
2. **Leash.** Do not let P run more than ~3 points ahead of M for
   more than a beat or two. When the body outruns the mind, lift M
   (words, meaning, gaze), drop P (zone switch, pace change, pause),
   or declare the gap as the beat under the legibility law.
3. **Plateau by variation.** Between P 7 and P 9 a character can
   hover — held at the lip of the edge — as long as stimulation is
   *varied*, not relentlessly direct. This is the same shape as the
   jam port-back plateau law (plateau floor dips below sustain while
   expression channels keep advancing): on the P track the floor
   dips; on the M track the scene keeps climbing. A plateau of one
   repeated act is static, not tense — plateaus need movement inside
   them: dialogue, power shifts, new stimulus classes at the held
   level, the goalpost moving up.
4. **Budget and goalpost.** Decide before the scene where the first
   culmination lands (which beat, at which M) and build so P and M
   arrive together. If they arrive early, do not slow the body —
   **move the goalpost**: a character redefines what "enough" is
   ("not here", "not yet", "I want you to watch", a new want, a
   condition). A character-driven goalpost move cools P a point or
   two while *raising* M; a plot-driven interruption (the phone, the
   knock) kills both tracks and is refused as a pacing device.

Fast-burn is a legitimate declared setting (quickie, angry, reunion):
start P high (context has done the work), set the gate low, and let
it detonate. The laws are dials with a default, not commandments —
but a scene that breaks them *undeclared* is a defect, not a style.

## Engine settings — per-girl signature parameters

The meters differ per character, and the differences are
characterization. These settings **extend the D-1287 signature
parameter set** (deterministic freeze-format data, never prose):

- **Edge distance** — how close to P 10 she runs before cresting;
  an offset on ch6 threshold staging.
- **M-dependence (gate floor)** — the lowest gate at which *this
  girl* can crest at all. A girl whose gate floor is 7 cannot be
  written to a satisfying standard crest at M 5 — her signature data
  forbids it, and the scene must either raise her M or declare the
  hollow setting.
- **Sensitivity map** — per-stimulus-class P gains (which stimulus
  classes move *her* P fastest). This is D-1287's stimulus-class
  axis read from the pacing side; one map, two consumers.
- **Refractory curve** — how the tracks reset after a crest, from
  physiology-profile/1's refractory data: P resets low; M may stay
  high (multiples, round two), transform (afterglow), or dump
  (the sudden clear head). Under D-1286 progressive mode the reset
  is overridden by the ratchet: afterglow of peak N is the floor of
  build N+1, thresholds drift, peaks grow.
- **Tell vocabulary** — her signature tells per band, which are her
  D-1288 device selections in the doujin register and her ch1/ch7
  tells in every other register.

The D-1287 signature-separation gate applies unchanged: the same
stimulus run on two girls must produce measurably different track
curves; indistinguishable engines are a defect in the signature data.

## Running a scene (the checkpoint rhythm)

Track both tracks, for **every** character, at transitions — after
every two or three beats, off the rendered page, in the manifest's
pacing notes:

1. Where are P and M now, per character? (P read off the profile
   state; M read off the authored track.)
2. Is anyone near the gate early? → plateau P, move the goalpost,
   or choose the culmination.
3. Is anyone's P more than ~3 ahead of their M? → leash: lift M or
   drop P, or declare the gap.
4. What is the next beat's job — raise P, raise M, hold, cool?
   Pick beats that do the needed job, not the easiest job.
5. When the gate opens, is this the scene's chosen moment? If not,
   move the goalpost *before* the threshold, not after.

After any culmination, **re-read both tracks before the next beat**
(post-peak state is engine data: arousal-engine/1's post-peak state,
the profile's resolution curve, D-1286's ratchet where progressive
mode is declared). The full band/tell tables and the per-scene
budget worksheet are in `references/pacing-tables.md`.

## Raising M — the toolbox (estate summary)

Announcement and deferral (the promise kept waiting); the gaze
(being seen wanting — ch1 as an M-driver, cf. Lux's OBSERVED variable
in D-1287, which modulates all channels); words (ch7 as delivery —
praise, questions, commands, pleas); power exchange (orders,
permission, denial — cf. Piper's permission-gated signature);
vulnerability (the admission with a cost); history and memory;
fantasy spoken aloud; context and risk; meaning (what the scene is
really about). M-beats are cheaper than P-beats: a line of dialogue
raises M more than a paragraph of friction raises P. When a scene
needs length, author the M.

## Holding P — the toolbox (estate summary)

Zone switch (off the target stimulus class — P-cooler and M-heater
at once); pace change (variation sustains, constant intensity
peaks); withdrawal and hover (stop contact, stay close); act
substitution (swap a P-beat for an M-beat); the verbal governor
("not yet" — hands pacing to the speaker); physical redirect
(reposition — resets rhythm without resetting heat); temperature and
texture novelty; environment and travel (cools P while M reheats).

## Common defects (named refusals)

- **The fuse ladder** — pure P-chain escalation. → Interleave.
- **The doorbell** — plot interruption as a brake. → Goalpost move.
- **The endless plateau** — one act held at P 9. → Variation inside
  the hold, or move the goalpost up.
- **One-track scenes** — all M (talk forever, nothing happens) is as
  flat as all P. → Alternate the dials.
- **POV-only tracking** — the other character's tracks are where
  mismatch, tension, and tenderness live. → Track everyone.
- **Uniform engines** — same sensitivity, same gate floor, same
  refractory for every girl. → Differentiate; the separation gate
  will catch it if you don't.
- **Undeclared hollow crests** — a low-M culmination rendered as
  satisfaction. → The legibility law.
- **Slowing a fast-burn scene** — detonation was the point. →
  Declare fast-burn and let it burn.

## Boundaries

- **Established adults only.** Scenes under this skill involve
  estate canon characters (adult canon of record) or corpus
  characters under a cited §3 determination establishing adult
  status. Unestablished adult status fails closed — no pacing work
  begins.
- **Canon identity discipline.** Characters are who their canon
  records say they are; engine settings are signature data of
  record, not per-scene inventions. A new engine setting is a
  signature-data change, made in the signature's home, not smuggled
  into one scene.
- **Consent legibility** per the gate section — a hard law of this
  skill, binding on every scene it paces.
- **Local routes only.** This skill is procedure and data over
  estate-local systems (physiology-profile/1, D-1287/D-1288,
  action/1 manifests, torogao scene systems). No hosted service, no
  API key, no external dependency.

## Consumers

`game-nsfw-scene-author-nsfw-intimate-scenes` consumes this skill's
track state and gate as pacing inputs to scene composition;
`game-nsfw-scene-author-climax-beat` owns the culmination segment
the gate admits; technique skills (e.g.
`game-nsfw-scene-author-breast-play`) declare their stimulus classes
in this skill's rate terms.

## Guardrails

- Preconditions: both tracks are read before authoring (P from her physiology-profile/1 state, M from the scene manifest), her gate floor is read from her signature data, and the scene's gate class (standard earned or a declared setting) is named.
- Forbidden: reading body response as consent or desire; a plot interruption (phone, knock) as a pacing device; overriding her signature gate floor inside one scene; rendering a hollow crest as deeply satisfying — its emptiness must be legible.
- Stop conditions: the gate is closed at the authored culmination and neither an M-raise nor a declared setting is in the draft — the crest does not author as written.
- Owner escalation: signature-data changes, declaring a gate-broken setting as canon for a character, and judged-size eye verdicts are the Owner's acts.

## Outputs

- Artefacts and homes: the paced scene beats or manifest settings with both tracks read at each checkpoint (P value, M value, gate state), in the commissioning production's scene record.
- Verification: the gate state at the culmination checks against the gate law and her signature floor, and every plateau holds by variation rather than one repeated act.
- Failure output: a pacing defect (rushed crest, static plateau, illegible hollow crest) is recorded with its named class — the scene is re-paced, not passed on intention.
