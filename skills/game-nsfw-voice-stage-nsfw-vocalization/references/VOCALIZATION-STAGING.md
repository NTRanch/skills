# Vocalization Staging — the S0→S4 sound surface (landed 2026-12-04)

The sound half of the stage scale the companion face-states
skill's faces live on. A staged scene specifies the face
(`game-nsfw-face-specify-nsfw-face-states`, §§1–3) **and**
the voice: which performed sounds fire at the scene's current
stage, bent by the character's vocal profile, layered over the
cast-common SFX bank under the stage curves. This file is the
operational surface — stage definitions, tuning curves, layering
law, and the dual (code / by-hand) authoring surface.

**Sources of record (cite these; they govern on any conflict):**
`~/workspace/torogao-vocalization-20261127/TAXONOMY.md` (the
`vox.*` sound catalogue, 49 entries) ·
`~/workspace/torogao-vocalization-20261127/TAXONOMY-SFX.md` (the
`sfx.*` act/body catalogue, 35 entries) ·
`~/workspace/torogao-vocalization-20261127/TUNING.md` (the vocal
profile parameter table, the render protocol, stage travel, and
the SFX stage curves) · stage scale of record:
`~/workspace/kama-programme-20261126/PROFILES.md`.

**Status discipline.** The taxonomy is CANDIDATE: a character's
*voice* may be admitted (voice-pipeline, Aria discipline), but her
*vocalization library* is admitted only by the Owner's ear, entry
by entry or as a whole. Staging may be authored against candidate
libraries; admission is never claimed by a staging spec.

**Bloch note.** This file carries mechanism only: the stage
grammar, the parameter names, the curves, the layering law.
Per-girl profile values, signature assignments, and worked
examples are NSFW-pure content of record in TUNING.md and the
example sets under the source tree — they are cited, never copied
into this skill.

**Scope wall:** NTRanch / adult lane only, same as the
companion face-states skill.

## 1. The stage scale (shared with PROFILES.md)

Stage vocabulary is PROFILES.md's shared scale — the same S0→S4
the face states and the rig beats use. One stage parameter drives
face, body, voice, and SFX in a scene; a scene whose face is at
one stage and whose voice is at another is a defect.

| Stage | Name | Definition | Rig beat |
|---|---|---|---|
| **S0** | composed | Neutral-with-intent: desire present but held; the entry state | Entry beat (rig: desire) |
| **S1** | warming | First surrender of composure — her signature tell fires | BUILD (rig: arousal rising) |
| **S2** | aroused | Full engagement; primary zones driving; body language unmistakably hers | BUILD II (rig: arousal) |
| **S3** | peak | Orgasm or its immediate edge — face state, whole-body language, and her signature peak marker all at full | PEAK (rig: bliss / overwhelmed) |
| **S4** | afterglow | Spent, soft, savoring — her specific way of coming down | AFTERGLOW (rig: trance / savoring) |

TAXONOMY.md states the same scale in sound terms: **S0**
composed · **S1** warming · **S2** aroused · **S3** peak ·
**S4** afterglow.

## 2. What fires at each stage (the `vox.*` coverage map)

The taxonomy's coverage law, by construction: **S0** rides on
breath + affect; **S1** on gasp + `vox.moan.s1-soft` + breath
beats; **S2** on the moan set + exertion; **S3** on peak + her
crest type; **S4** on the afterglow set. Per-entry firing context
(the entry's own "fires when") is TAXONOMY.md's table; the
stage-level authoring map:

| Stage | Vocal layer (from her bank) | Notes for the author |
|---|---|---|
| S0 | `vox.breath.rest`; `vox.affect.*` (laugh, hum, sigh-plain, yawn) as the beat demands | A scene with no breath track reads as a mannequin no matter what else it carries — breath is the substrate, present from S0 on |
| S1 | `vox.gasp.startle`, `vox.gasp.soft`; `vox.breath.held` / `vox.breath.released` on anticipation beats; `vox.moan.s1-soft`; `vox.affect.giggle` (the S1 tell in sound) | First contact, sudden reveal, teasing approach. Denial arcs live here and at S2's edge: held breath + `vox.verbal.refusal-soft` / `vox.verbal.plea-wait` |
| S2 | `vox.breath.exertion` under sustained tempo; `vox.moan.s2-sustained` (plateau workhorse), `vox.moan.s2-broken` (rhythmic drive), `vox.moan.s2-rising` (escalation), `vox.moan.pleading` (pleading profiles / denial arcs), `vox.moan.hummed` / `vox.moan.low` / `vox.moan.breathy` per profile; `vox.gasp.deep`; `vox.verbal.*` address and plea beats | The moan set is typed by stage **and** shape (sustained / broken / rising / pleading / phonation); the spec names the entry, the profile bends it |
| S3 | `vox.moan.s3-peak`; `vox.moan.whimper` at the edge; `vox.breath.shaken`; `vox.gasp.held-release` for breath-register profiles; her one primary crest `vox.orgasm.*` (see §3 `crest_type`) | Exactly one crest type is primary per profile; the other crest entries exist in her library as off-register variants because scenes — not profiles — sometimes ask |
| S4 | `vox.afterglow.recovery` (every arc's S4 entry), `vox.afterglow.laugh-catch` (S3→S4 hinge), `vox.afterglow.tremble-voice`, `vox.afterglow.sigh-content`, `vox.afterglow.drowse` (deep S4 / sleep transition); `vox.breath.sleep` in deep S4; `vox.breath.shaken` as aftershock | `vox.orgasm.repeated` belongs here as much as at S3: a first crest, then smaller S3-echoes that keep arriving |

Edge sounds (`vox.edge.strain`, `vox.edge.wince`,
`vox.edge.endure`, `vox.edge.overload`) are **not** a stage: they
fire on intensity events at any stage (effort holds, sudden
intensity, endurance staging, intended overload beats).
`vox.edge.overload` pairs with `vox.verbal.plea-wait`, never with
refusal; no `vox.*` entry is a distress signal, and no `vox.*`
template is a stop word — `vox.verbal.refusal-firm` is a
*performed line in a scene*, never to be confused with the
grammar's `safety.stop`.

**Duration classes** (name them in specs, they size the render):
`micro` <1 s · `short` 1–3 s · `phrase` 3–6 s · `cycle` 4–10 s,
built to loop. **Loopability:** `loop-clean` (ends where it
begins, phase-aligned) · `loop-xfade` (loops under a short
crossfade) · `one-shot`.

## 3. The vocal profile — one parameter table per character

A profile is a filled parameter table, authored from her
VOICE-SPECS.md entry (timbre, pitch centre, cadence,
distinguisher) and her PROFILES.md staging (tells, peak marker,
crest type). It changes only by Owner ruling; a profile change
re-renders the library, it never patches single files. The
parameters (TUNING.md is the table of record; per-girl values
live there, not here):

| Parameter | What it fixes | Source |
|---|---|---|
| `reference` | The locked reference WAV + its sha256 + engine + design brief verbatim | Her voice pack MANIFEST |
| `pitch_centre` | Her resting pitch placement (cast-relative: lowest … highest) | VOICE-SPECS pitch centre |
| `register` | Where the voice sits (chest / close-mic / head / mixed) and its mic distance feel | VOICE-SPECS timbre |
| `breathiness` | Air fraction at rest, 0–1 — and its *law*: how breath fraction moves with stage | Spec + profile |
| `tempo_law` | Her cadence rule (e.g. "intensity deepens, never quickens"; "desire arrives as tempo change") | Spec distinguisher |
| `intensity_curve` | The shape of her S0→S3 loudness/pitch travel: linear / late-surge / melt (falls as it rises in feeling) / inverse (gets *quieter* at intensity) | PROFILES (c) escalation |
| `crest_type` | Her primary `vox.orgasm.*` entry | PROFILES (c) S3 marker |
| `signature` | The 4–8 taxonomy entries that ARE her in sound (her S1 tell in audio, her crest, her afterglow beat, her laugh) — rendered at full care, re-rendered first on any profile change | PROFILES (c)/(d) |
| `off_register` | Entries her profile argues against — still rendered (coverage law), plainly, marked off-register in the manifest | PROFILES (b) never-class, read across |
| `verbal_register` | How her fragments sound: what her "yes", her plea, her refusal do | Spec range/distinguisher |
| `sampling` | Engine sampling block + seed protocol (§5) | Pack pattern |

The crest types a `crest_type` value names (TAXONOMY.md §D):
`vox.orgasm.plateau-break` · `vox.orgasm.overwhelming` ·
`vox.orgasm.quiet-held` · `vox.orgasm.vocal-arch` ·
`vox.orgasm.triumphant` · `vox.orgasm.repeated`.

## 4. Stage travel — how the parameters move

The profile's `intensity_curve` is applied **through the
delivery deltas, not through engine knobs**: S1 deltas say
*soft, first, surprised*; S2 *full, steady*; S3 *full-voice,
control going/gone* (per her curve — an inverse-curve S3 delta
says *quieter, held*; a melt-curve S3 delta says *melting*);
S4 *thinning, slowing, warm*. The taxonomy entry names the
sound; the stage names its size; the profile names its shape.
Three small vocabularies, composed — that is the whole system.

`breathiness` moves by its law across the same travel (air
fraction at rest is the S0 anchor; the law states how the
fraction moves with stage). `tempo_law` governs cadence across
all stages: a profile whose law is tempo-change-never-volume
expresses escalation as cadence, and the mix must not fake it
with loudness.

## 5. The render protocol (the lock, applied to sounds)

Identical discipline to the voice packs (game-nsfw-voice-build-voice-pipeline),
extended per entry:

1. **Reference**: her locked design brief verbatim is the
   instruction base. Nothing about the *voice* is re-authored
   per entry.
2. **Delivery delta**: each taxonomy entry contributes a short
   delivery clause (the sound's physical description in
   performance terms) appended to the brief. The delta steers
   the *act*, never the instrument: pitch centre, register, and
   diction stay the brief's.
3. **Phonetic text**: nonverbal entries are rendered from
   phonetic text sized to the duration class; verbal entries
   from their fragment text.
4. **Seed protocol**: seed 42, re-seeded before every entry
   (pack pattern) — each file reproduces independently of
   render order.
5. **Sampling**: the pack's explicit block, unchanged across
   the library.
6. **Manifest**: every file recorded with category, entry id,
   stage, delivery delta, phonetic/fragment text, duration,
   peak, RMS, sha256. A file without a manifest line does not
   exist.
7. **QC without listening** (audio law binds generation *and*
   review): files are checked by measurement — duration inside
   its class, peak under clipping, RMS above silence floor, no
   DC offset. Whether a render *sounds right* is the Owner's
   ear, at admission. Files failing measurement are re-rendered
   once with a strengthened delta and the failure recorded,
   never silently replaced.

**Engine route per category** (publish-clear engines only; one
character's library renders on **one primary engine** — hers,
the one her reference is locked on — because engine timbre is
part of the lock): verbal fragments (H) and afterglow (E) on
her lock engine, non-negotiable for fragments (they must be
indistinguishable from her dialogue); affect (G) on her lock
engine; breath (A) / gasp (B) on the lock engine under a
delivery instruction, with the nonverbal-specialist route named
in TUNING.md where a character's lock is built on it; moan (C) /
orgasm (D) / edge (F) on the lock engine under delivery
instruction + phonetic text, with the specialist and upgrade
routes named in TUNING.md. A second-engine clone of the
reference is the consistency check (it verifies the *profile*
travels; it never ships library files). Specialist engines
enter a character's route only by the estate adoption
discipline: provenance check + behavioural probe first
(D-1461), a candidate render of her signature set, then the
Owner's ear. Engine names and tonight's-route specifics are
TUNING.md's record, not this file's.

## 6. SFX stage curves (S0→S4) for the parameterized layers

The `sfx.*` bank's continuous layers take the scene's stage as
a parameter set, applied at mix time, identical for every girl
— the stage names the size, exactly as in the vox system. The
foley and synthesized layers are **cast-common**: her profile
never re-renders them, never pitch-shifts them into "her
version," and no per-girl SFX folder exists for them. What
varies per girl is (a) her vocal-performed stems, (b) the
*selection and gain* of bank layers in her scenes, and (c) the
reaction pairing — which vox entry an event draws from her
bank. (Per-girl SFX deltas are TUNING.md's record.)

S0 (composed) carries no parameterized SFX layer above ambient
presence. The curves run S1→S4:

| Layer | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| `wet.friction-loop` tempo | scene rhythm, slow | scene rhythm | scene rhythm, fastest | decays to rest or stops |
| `wet.friction-loop` wetness (torori `wet_layer` depth / sample-layer selection) | low — contact mostly dry-skin class | mid — full wet class | high — wettest grade, largest-bubble (lowest-centroid) selection | aftermath selection (`fluid.flow-drip` takes over) |
| Impact force (`impact.*`, torori force 0–1 / pool grade) | play grades only (0.1–0.3) | working grades (0.3–0.6) | peak grades (0.6–0.9) in discipline staging | none — impacts do not fire in afterglow |
| `body.heartbeat` rate grade | rest+ | elevated | peak, coupled to her crest approach | decaying grades, two steps down per recovery beat |
| `body.toy-motor` setting (0–10 authored steps) | low steps | mid steps, steps are events | high steps; step-ups fire register steps in her vox bank | step-down to off as its own beat |
| Fluid layers (`fluid.*`) | — | pre-crest pressure grades | the event itself | `flow-drip` bed only |

**Wetness is a curve, not a switch:** within one act the wet
layer climbs one grade per stage and never jumps two. The
torori Minnaert model's depth parameter is the synthesized form
of the same law (deeper = larger bubbles = lower centroid);
sample-layer selection follows it by grade name.

## 7. Layering rules (vox × sfx)

1. **One clock.** Every rhythmic layer in a scene (friction
   loop, suck cycle, plaps, bed creak, her broken-moan cycle)
   derives from the scene's single rhythm parameter. Two clocks
   in one scene is a defect, however good each layer sounds.
2. **The impact pair.** An impact never ships alone: each
   `sfx.impact.*` firing draws its synced vocal reaction from
   *her* vox bank (gasp/wince/edge grades by force), on the
   same frame. Early impacts in a series draw smaller reactions
   than late ones (the reddening-phase ladder: the series
   escalates, it does not repeat).
3. **Occupied-mouth rule.** While an oral cycle runs, her vox
   layer is structurally absent *except* through
   `sfx.hybrid.muffled-moan` / `sfx.oral.moan-occupied` — the
   only sanctioned way to hear her during oral. Free moans over
   a suck cycle are a layering error.
4. **Gain staging.** Foley beds sit under voice: friction and
   suck cycles at −7 dB nominal against her vocal layer, plaps
   and bed at −10 dB, impacts and fluid events at 0 dB (they
   are events, not beds), heartbeat at −14 dB (felt, not
   heard). Her crest (`vox.orgasm.*`) ducks every bed by a
   further 6 dB — the room gets quieter when she peaks, never
   louder.
5. **Fluid events are one-shots with tails.** A fluid event
   fires once, and `sfx.fluid.flow-drip` inherits the scene
   afterwards; looping a fluid event is forbidden.
6. **Her crest type selects her fluid/vocal pairing.** The
   vocal twin of `sfx.fluid.squirt` follows her profile's
   crest: plateau-break profiles build pressure in
   `vox.breath.shaken` before the release break; overwhelming
   profiles arrive already broken. The foley event is
   identical; the pairing is hers.

## 8. The dual surface — authoring a staged scene

**Code surface (code-as-animation).** A scene's vocal staging
is a parameter block in the scene spec, exact and inspectable —
stage-keyed cues against the one rhythm clock:

```
stage:            S0 | S1 | S2 | S3 | S4        (scene state; drives face + voice + sfx together)
rhythm:           <the scene's single rhythm parameter; every rhythmic layer derives from it>
vox_cues:         [{entry: vox.moan.s2-broken, at: <beat>, delta: <delivery clause>}, …]
profile:          <her TUNING.md profile id — bends every cue via intensity_curve / breathiness law / tempo_law>
crest_type:       <her profile's vox.orgasm.* — exactly one primary>
sfx:
  wet.friction-loop:  {tempo: <rhythm-derived>, wetness_grade: low|mid|high|aftermath}
  impact.force:       <0–1, inside the stage's grade band of §6>
  body.heartbeat:     <rate grade of §6>
  body.toy-motor:     <authored step 0–10; a step change is an event>
  fluid:              <one-shot event | flow-drip bed — never a looped event>
gains_db:         {beds: -7, plaps_bed: -10, events: 0, heartbeat: -14, crest_duck: -6}
```

The grammar surface this plugs into (TAXONOMY.md's adoption
table): `verb.audio_track_define` authors the track the cues
sit on, `verb.audio_bind_set` binds a cue to a character/beat,
`tool.audio-render` renders the scene's vocalization track,
`tool.audio-validate` is the gate a `vox.*` recipe passes,
`tool.audio-bake` is the bake target a vocalization library
ships through, `verb.dialogue_line_define` authors the verbal
fragments' full-line siblings, `tool.voice-check` is the
record-level check. Until a `torogao-voice-grammar/2` lift
lands, `vox.*` ids are **taxonomy ids** — cited by scene specs,
motion clips, and audio recipes, never parsed as commands.

**Human surface (direction by hand).** Direct in plain words,
in this order: (1) name the stage ("she's at S2, holding");
(2) name the sound by its taxonomy entry or its plain name
("the broken moan", "a held breath, then the release");
(3) name the shape her profile gives it ("her curve is inverse
— she gets *quieter* here, so bring the room up around her");
(4) name the layering facts that matter ("impacts land with
her reaction on the same frame; nothing vocal over the oral
cycle except the muffled stem"). A director who can say those
four things has specified the same scene the code block above
specifies.

## 9. The catalogues, verbatim ids (index to TAXONOMY.md / TAXONOMY-SFX.md)

Entry definitions, firing contexts, duration classes, and
production classes are the source files' tables; this index
exists so a spec author can name any entry without leaving the
skill. Ids only — no per-girl content.

**`vox.*` — 49 entries.** Breath (6): `vox.breath.rest`,
`vox.breath.held`, `vox.breath.released`, `vox.breath.exertion`,
`vox.breath.shaken`, `vox.breath.sleep`. Gasp (4):
`vox.gasp.startle`, `vox.gasp.soft`, `vox.gasp.deep`,
`vox.gasp.held-release`. Moan (10): `vox.moan.s1-soft`,
`vox.moan.s2-sustained`, `vox.moan.s2-broken`,
`vox.moan.s2-rising`, `vox.moan.s3-peak`, `vox.moan.pleading`,
`vox.moan.hummed`, `vox.moan.whimper`, `vox.moan.low`,
`vox.moan.breathy`. Orgasm (6): `vox.orgasm.plateau-break`,
`vox.orgasm.overwhelming`, `vox.orgasm.quiet-held`,
`vox.orgasm.vocal-arch`, `vox.orgasm.triumphant`,
`vox.orgasm.repeated`. Afterglow (5):
`vox.afterglow.recovery`, `vox.afterglow.laugh-catch`,
`vox.afterglow.tremble-voice`, `vox.afterglow.sigh-content`,
`vox.afterglow.drowse`. Edge (4): `vox.edge.strain`,
`vox.edge.wince`, `vox.edge.endure`, `vox.edge.overload`.
Affect (6): `vox.affect.laugh`, `vox.affect.giggle`,
`vox.affect.sob-edge`, `vox.affect.hum`, `vox.affect.sigh-plain`,
`vox.affect.yawn`. Verbal (8): `vox.verbal.name-call`,
`vox.verbal.plea-more`, `vox.verbal.plea-dont-stop`,
`vox.verbal.plea-wait`, `vox.verbal.yes`,
`vox.verbal.refusal-soft`, `vox.verbal.refusal-firm`,
`vox.verbal.command`.

**`sfx.*` — 35 entries.** Oral (8): `sfx.oral.suck-cycle`,
`sfx.oral.gluck`, `sfx.oral.deepthroat`, `sfx.oral.gag`,
`sfx.oral.slurp-lick`, `sfx.oral.moan-occupied`,
`sfx.oral.withdrawal-gasp`, `sfx.hybrid.muffled-moan`.
Swallow (2): `sfx.swallow.gulp`, `sfx.swallow.aftermath`.
Wet (6): `sfx.wet.friction-loop`, `sfx.wet.insertion`,
`sfx.wet.pullout`, `sfx.wet.fingering`, `sfx.wet.handjob`,
`sfx.wet.boobjob`. Impact (4): `sfx.impact.spank-hand`,
`sfx.impact.spank-instrument`, `sfx.impact.plap`,
`sfx.impact.whoosh`. Fluids (6): `sfx.fluid.squirt`,
`sfx.fluid.cum-external`, `sfx.fluid.cum-internal`,
`sfx.fluid.flow-drip`, `sfx.fluid.lactation`, `sfx.fluid.spill`.
Touch (4): `sfx.touch.nipple-play`, `sfx.touch.kiss`,
`sfx.touch.skin-slide`, `sfx.touch.clamp-gear`. Body & room
(5): `sfx.body.heartbeat`, `sfx.body.queef`,
`sfx.body.bed-furniture`, `sfx.body.fabric`,
`sfx.body.toy-motor`.

## 10. Coverage law (what "complete" means)

A character's vocalization library is **complete** when every
one of the 49 `vox.*` entries exists in her voice, rendered
from her one locked reference under her TUNING.md profile, with
the entries her profile marks *signature* rendered at full care
and off-register entries rendered plainly but present. A library
missing categories is a demo, not a library. Stage coverage is
by construction (§2). Her SFX set is complete when every
vocal-performed `sfx.*` entry exists in her voice, every layered
entry has its mix built from *her* vocal layers over the
cast-common foley, and the cast-common bank is pulled and
manifested for the project — a missing foley entry is a library
gap named in the bank's manifest, never papered over with a
voice render pretending to be a body sound.
