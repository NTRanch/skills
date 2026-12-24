# Expression taxonomy and parameters — the three-layer map

Companion to `game-nsfw-face-author-ahegao-scenes` SKILL.md §5 A-1/A-12.
Produced at the 2026-12-24 ahegao-skills grill. This file is the MAP
between the estate's three expression vocabularies; the detail of
record stays in the homes named per layer — do not restate bands here
that those homes own.

## Layer 1 — the channel vector (authoring layer; this skill)

A face state is a vector over eight graded channels, indexed by the
shared S0–S4 stage (S0 neutral → S1 aroused → S2 heated → S3 near →
S4 climax):

| Channel | Carries |
|---|---|
| eyelid aperture | open height per eye, L/R graded separately |
| pupil | form (heart / round / spiral / dissolved), size, highlight |
| brow | pattern + tension (knit, raised-centre, relaxed, hostile) |
| mouth shape | pattern + openness (see the range note, Layer 3) |
| flush | blush amount and spread |
| tear/sweat | fluid load by kind — tears, sweat, drool are separate grades |
| tongue | out / lolling / forced / absent, graded |
| gaze | direction, roll, crossing — plus sub-parameter **eye-shake** (amount + frequency) |

The 32-code family (`torogao-ahegao/1`) is the S4 specialisation of
this layer: codes differ by vector and are admitted by anchor battery
(SKILL.md A-2, A-8).

## Layer 2 — the F-codes (still-layer vocabulary; SK-0292)

`game-nsfw-face-specify-nsfw-face-states` references/FACE-STATES.md
owns the measured bands for F-01…F-18. Use F-codes when referring to a
still ("give her F-04"); use the channel vector when authoring. The
mapping is by dominant stage, not identity — several F-codes are
deliberate off-arc states:

| F-code | State | Dominant stage |
|---|---|---|
| F-01 | Neutral | S0 (the identity anchor) |
| F-02 | Hanme | S1 |
| F-03 / F-04 | Iki-kake, even / uneven | S2 → S3 |
| F-05 | Ahegao peak | S4 (estate generation target) |
| F-06 | Torogao | S4 end state |
| F-07 | Ahetoro | S4 transition (peak → torogao) |
| F-08 | Mesugao | post-S4 afterglow |
| F-10 | Fucked silly | S4 variant (tear streams owned here) |
| F-09 | Pleading | off-arc, deliberate only (Law 4 anchors mandatory) |
| F-11 / F-12 | Crying / Scared | anti-targets — never goal states in this family |
| F-13 / F-14 | Trance, spiral / vacant | hypnosis family, off-arc |
| F-15 | Corpus peak | classification of corpus material only, NOT a target |
| F-16 / F-17 / F-18 | Defiance / compliance shock / gagging | scene states, off-arc |

## Layer 3 — a shipping game's measured parameter model (RE corroboration)

The estate's SVS_Ahegao reference (hatch
`~/workspace/svs-ahegao-ref-20261102/`, a BepInEx ahegao system for a
shipping Illusion title; read as RE evidence, never executed by this
skill) parameterises the face as a per-state full-vector preset —
states `Faintness`, `FaintnessSpeed`, `Orgasm` swapped wholesale,
which corroborates the estate's staged-preset shape (Layer 1 codes)
from production practice. Its field list (`CustomFacialExpression`)
crosswalks to the channels:

| SVS field | Estate channel |
|---|---|
| eyebrowPtn | brow (pattern) |
| eyesPtn | pupil (pattern) |
| eyesOpenMax | eyelid aperture (max) |
| eyesRollAmount (fileFace.eyeY) | gaze — roll |
| eyesCrossAmount (fileFace.eyeX) | gaze — crossing |
| eyesHighlight (bool) | pupil — highlight present/lost |
| eyesBlink (bool) | eyelid aperture — blink flag |
| eyesShake + eyesShakeAmount + eyesShakeFrequency | gaze — **eye-shake sub-parameter** |
| tearsLv (byte) | tear/sweat — tears grade |
| mouthPtn + mouthOpenMin/mouthOpenMax | mouth shape — pattern + openness **range** |
| blushAmount (fileStatus.hohoAkaRate) | flush |

Two imports from this layer, both landed at the grill: (1) eye-shake
is a named gaze sub-parameter (A-1) — a real system measures it; the
estate folds it into gaze/tremor until a receiver names it. (2) Mouth
openness is a **range** (min/max), not a point — a production face
oscillates inside the band; author vectors accordingly where the
surface supports it.

## The still-edit surface (A-12 mechanics)

**Preserve-list construction.** From the target channel vector:
editable = exactly the channels the vector names. Preserve-listed =
pose, composition, identity features (face geometry, hair, marks),
and every channel the vector does not name. The edit instruction
carries both lists verbatim; an instruction that names only the
desired change, with no preserve-list, is malformed under this skill.

**Candidate discipline.** ≥4 candidates from the one coded vector;
measure every candidate (anchor battery where the surface supports
it; F-band measurement via `game-face-measure-face-state`, SK-0385);
select at judged size. First-output-takes-all is a defect.

**Route map.**

| Surface | Route of record |
|---|---|
| rig / render still | torogao expression/material surface (coded) |
| txt2img-originated still | wai (originates all image work) |
| edit of an existing still | primo-local Qwen edit (internal only) |
| face/eyes re-unification after an edit | iris |
| scene / clip | torogao + torori coupling (A-4, A-11) |

**Refused route class.** Hosted expression-edit APIs (grill of
record: WeShop `ai-ahegao-ai` OpenAPI skill, 2026-12-24) — upload a
portrait to a third-party service, one free-text prompt (its default
is a single sentence: tongue out, eyes rolled, "don't change pose or
facial detail"), receive an image. Refused because: no code, no
staging, no calibration, no verdict discipline — and identity-locked
portraits leave the estate. The one transferable discipline in it,
the explicit preservation clause, is adopted above as the
preserve-list, in estate form. Its async submit→poll→collect job
shape is generic and already estate-standard; nothing else in it
survives the grill.
