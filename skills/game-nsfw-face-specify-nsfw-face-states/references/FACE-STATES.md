# Face-state specification tables

Companion to `game-nsfw-face-specify-nsfw-face-states` SKILL.md. Bands are targets
for generation and gates for selection (measurement method:
`game-face-measure-face-state`). All measures at the generated
face's native resolution unless stated.

## Canonical reference codes (Owner-facing)

Use these codes when referring to a face ("give her F-04").
They label the contact sheet and every future candidate table.

| Code | State | Code | State |
|---|---|---|---|
| F-01 | Neutral | F-07 | Ahetoro |
| F-02 | Hanme | F-08 | Mesugao |
| F-03 | Iki-kake, even | F-09 | Pleading |
| F-04 | Iki-kake, uneven | F-10 | Fucked silly |
| F-05 | Ahegao peak (sliver roll, hard-crossed) | F-11 | Crying (deliberate; anti-target elsewhere) |
| F-06 | Torogao | F-12 | Scared (anti-target) |
| F-13 | Trance, spiral-pupil (corpus ext. 2026-11-29) | F-16 | Defiance (corpus ext.) |
| F-14 | Trance, vacant (corpus ext.) | F-17 | Compelled-compliance shock (corpus ext.) |
| F-15 | Corpus peak — recorded convention (corpus ext.) | F-18 | Gagging / oral strain (corpus ext.) |

## Conventions

- **Aperture** per eye = visible eye-opening height ÷ eye width.
- **Iris centroid (fx, fy)** = pupil/heart centroid as fractions
  of that eye's bounding box; fy 0 = top edge, 1 = bottom edge.
  **Low fy = iris rides high.** Un-rolled anchor fy ≈ 0.62–0.65
  (measured, seed 12202).
- **Crossing displacement** = pupil centroid offset toward the
  nose vs the same character's un-crossed anchor, px at 1024.
- **Heart mass** = solid heart-pupil pixel area per eye at 1024;
  solidity class (solid / outline / ghost) outranks area.
- Bands are L/R symmetric unless a Δ is specified.

## Neutral (identity anchor)

Lids 0.55–0.75 · fy 0.58–0.66 · hearts formed, solid · brows
relaxed-neutral · mouth closed or slight smile · blush none-light
· fluid none · gaze focused. Every state is measured as a
deviation from this anchor; generate the anchor first for any
new character.

## Hanme (relaxed half-lidded)

Lids 0.30–0.45, Δ ≤ 0.05 · fy 0.58–0.64 (NO roll) · hearts
solid · brows relaxed · mouth closed-soft or slight part ·
blush light-mid · fluid none · gaze focused, soft. The calm
pleasure state; the failure mode is drift into sleepy (add
blush + mouth part to hold it adult).

## Iki-kake, even (on the edge, symmetric)

Lids 0.35–0.50, Δ ≤ 0.08 · fy 0.52–0.62 (roll beginning) ·
hearts solid · brows lowered + knit · mouth parted gasp (small
oval) · blush mid · fluid: tears BANNED, drool none, sweat ok ·
gaze focused but straining. Tension is the signature: every
channel reads effortful, nothing has let go yet.

## Iki-kake, uneven (edge losing symmetry)

The v10-corrected construction. Both eyes OPEN: aperture floor
0.28 per eye, Δaperture 0.10–0.22. Asymmetry lives in iris
height (Δfy ≥ 0.08, one iris riding higher, beginning to lose
focus) and lid TENSION (the lower eye's lid strained, not
relaxed). A closed eye must show a visible iris segment — a
clean smooth arc with no iris is a wink, reject. Brows knit,
asymmetric allowed. Hearts solid both eyes. Mouth parted gasp.
Tears BANNED. Failure modes: wink (shape), crying (any tear
stream), startle (aperture of the open eye > 0.60 + arched
brow — the v9 runner-up 14103 defect).

## Ahegao peak (the intense face — middle of the arc)

**Pupils rolled HIGHER than half — bottom sliver only, and
pressed together** (Owner ruling 2026-10-26 20:18, reference:
the Serval peak frames `2441_26_yyw5.jpg` / `2439_27_y8s9.jpg`).
This band SUPERSEDES the 19:32 half-visible calibration
(fy 0.13–0.30, crossing ≥ 40 px) for F-05; that calibration is
preserved in SKILL.md Law 1 as history. Grid read of the
reference close-up: visible iris fraction ≈ 0.25–0.35 of the
full iris height (a bottom crescent riding at the very top of
the eye), centroids displaced hard toward the nose (irises
nearly meeting at the inner corners). The band, in sheet
conventions (Girl 1 at 1024, eye width ≈ 200 px):
**visible-iris fraction 0.15–0.40** (target 0.25–0.35; MORE
than ~0.40 visible = under-rolled under this ruling) ·
**crossing displacement ≥ 80 px per eye** toward the nose ·
visible-sliver centroid fy ≈ 0.08–0.22 in the tight eye box.
The sliver stays SOLID: formed heart mass in the visible
crescent, class SOLID and FINDABLE at display size — outline
or ghost hearts at any height are a reject (12302/12306 trap:
height bought with findability; Law 5 is unchanged). Lids
0.45–0.65 (open, rolled — not shut). Brows raised-centre or
knit-up (high tension — never the relaxed torogao brow).
Mouth wide open. Blush heavy. Fluid: tears BANNED, drool NONE
by default (fluid belongs to the torogao pole; a peak face
with pooling reads as the end state early). Gaze: gone
upward, hard-crossed. Failure modes: under-rolled (visible
fraction > 0.40), weak crossing (< 80 px — the two irises
must read as pressed together), ghosted, scared (inner-brow
+ tear film + small mouth marker set).

**Tightening (Owner ruling 2026-10-26 20:50, on the revised
contact sheet):** the peak target is now stricter than the
20:18 band above — **visible-iris fraction ≈ 0.08–0.18**
(bottom sliver only; the 0.15–0.40 band and its 0.25–0.35
target are superseded as the aim, kept here as history) and
**crossing must be COMPLETE and SYMMETRIC: both pupils at
full nasal convergence, each heart/iris unit pressed to its
inner corner** — a strong lead eye with a lagging second eye
(the 22355 construction: +96 px lead, second eye short) no
longer meets the peak spec. Solidity law unchanged: the
sliver must be SOLID formed heart mass. Round-2 status
(2026-10-26, F05-ROUND2-REPORT.md in the sheet dir): 12
candidates across img2img + lever-split + txt2img-extreme
routes — NONE met the tightened band (best lead fraction
≈ 0.27, lead nasal gap ≈ 90 px unchanged); the incumbent
22355 remains the F-05 cell as the closest standing
approximation, NOT as a band-meeting keeper.

**Round 3 (Owner direction 2026-10-26 21:03, from Round-2
panel A = seed 23355: pupils closer together + rolled up
more, almost not visible):** masked eye-region inpainting
on 23355 (10 candidates, F05-ROUND3-REPORT.md in the sheet
dir). The route broke the complete-heart geometry for the
first time in 74 candidates: best 24352 renders both irises
as lash-clipped segments (fraction ≈ 0.23/0.26, nasal gaps
≈ 52/≈ 12 px vs A's ≈ 0.29, ≈ 90/≈ 25) — better on BOTH
axes, but NOT at the 0.05–0.15 "almost not visible" band,
and crossing is still asymmetric: the second eye now
travels (gaps ≈ 5–12 px in four candidates) while the lead
eye's nasal travel stalls at ≈ 46–63 px in every candidate.
NO SWAP; the F-05 cell (22355) is unchanged. New lever
data: at this stack the heart-dissolution lever is
MindBreak, not whitewash — Round 3-B (whitewash 0.45 /
MB 0.85) ghosted the second eye's heart in 3 of 5, while
the 0.60/0.75 stack kept all hearts solid. Next lever:
second-pass inpainting from 24352's already-clipped
construction.

**Round 4 (Owner approval 2026-10-26 21:14 — second-pass
inpainting from 24352, plus a lash-band mask variant;
F05-ROUND4-REPORT.md in the sheet dir):** the lever is
FALSIFIED. A second denoise-1.0 pass does not refine the
clipped segment — it re-inflates it to complete discs in
7 of 10 draws (median fraction ≈ 0.35–0.40 vs the base's
0.23/0.26); the clipped segment is a tail draw, not an
attractor. The lead-eye stall DID NOT MOVE: lead gaps
≈ 40–145 px, no segment candidate beating 24352's ≈ 52
(20 draws across Rounds 3–4 now stand behind the stall as
a property of the route). The R3-A stack's solidity
protection proved SINGLE-PASS ONLY: it ghosted at least
one eye in 5 of 10 second-pass draws, 4 of the 5 ghosts
the second eye — cumulative repaint erodes the second
eye's heart first. The lash-band mask produced no thinner
open-eye segment and one aperture failure (25357 L:
nominal ≈ 0.18 by lid narrowing, not roll). NO SWAP, no
partial win; the F-05 cell (22355) is unchanged, 24352
remains the best separately-shown construction. Untried:
a dedicated shirome/eye-roll LoRA (download decision).

**Supersession (Owner ruling 2026-10-27 10:30, D-089 — the
transplant form):** the 20:50 tightened micro-band
(visible-iris ≈ 0.08–0.18) is SUPERSEDED as the aim; it is
kept above as history. It cannot coexist with the solidity
law: a formed heart is ≈ 0.35–0.45 of the iris disk's
height, so a 0.08–0.18 sliver crops the heart to a blank
strip — band and solid-complete heart are mutually
exclusive, and the heart requirement does not yield. The
peak form is now the geometry pinned from the Laplace
reference (2026-10-27 09:24) and proved by deterministic
pixel transplant in triptych v5 (Round 6 — the panel's own
disk re-cut, no generation): iris disk small at the TOP of
the opening, **visible disk ≈ 0.53–0.79 of its original
height with the solid heart COMPLETE inside it**, **sclera
field ≈ ⅔ of the opening below the disk (measured gate
0.63–0.73)**, lids heavy, gaze glazed. The 20:50 crossing
law stands unchanged: complete and symmetric, both units
pressed up-and-in toward their inner corners. Reference
exemplar: triptych v5 panel **r06-yui-peak**, Owner-selected
2026-10-27 as the middle of his keeper trio
(r03-prima-edge / r06-yui-peak / r10-alma-daze).

## Torogao (melted end state)

Iris dissolved/soft-edged, centroid mid fy 0.30–0.45, hearts
SOLID but soft (largest solid mass wins selection — 12305:
4,426 px). Lids 0.30–0.48, SLACK — no strain anywhere. Brows
relaxed or soft-up. Mouth slack hanging open, the widest of
the arc, jaw loose. Drool OWNED: strands/pooling expected,
longest drip wins ties. Tears PERMITTED here (overflow
context disambiguates them from crying) and at F-10 as
pleasure-overflow (Owner ruling 2026-10-26 20:18). Sweat ok. Gaze:
unfocused, dissolved. Failure modes: tongue thrust forward
reads active/playful, not slack (12306 defect — flat or
lolling-under-fluid only); hearts as thin outlines floating
mid-eye (12301 defect).

## Ahetoro (peak → torogao blend)

fy 0.30–0.45 with hearts still formed (not yet dissolved) ·
crossing partial (≤ 25 px) · lids 0.35–0.50, tension HALF let
go · brows mid · mouth open, slack beginning · drool trace
(one strand) · tears banned. The transition state; in a
progression it must still differ from both neighbours on ≥ 3
channels (Law 6).

## Mesugao (smug afterglow)

Lids 0.35–0.50 · fy 0.58–0.64 (no roll) · hearts solid, sharp
· brows smug: lowered with one raised, or both lowered over
the half-lids · mouth smirk or small closed smile (the ONLY
arousal-adjacent state with a closed mouth by design) · blush
mid, fading · fluid none · gaze focused, direct, knowing.
Failure mode: reads as ordinary smug anime face — anchor it
with blush + hanme + context, or it leaves the family.

## Pleading (deliberate — handle with Law 4)

Lids 0.60–0.80 wide · fy 0.58–0.65 · inner brows raised ·
tear FILM (watering) without streams · mouth small, trembling
or slightly parted. Mandatory pleasure anchors (≥ 2): solid
formed hearts, heavy blush, mouth parted rather than sealed,
head tilt. Without anchors this IS the scared face. Streaming
tears move it to Crying. Use deliberately, never as a default
mid-arc face — v8's O2 is the cautionary case.

## Fucked silly / mindbreak

The overwhelmed crying-bliss look (Owner ruling 2026-10-26
20:18, reference: the cast panels `2449_28_2oha.jpg` /
`2451_29_ri2o.jpg`). **Tear STREAMS are part of this state** —
pleasure-overflow, owned here (the Law-2 exception; see
SKILL.md). Both reference faces stream from both eyes while
the pleasure anchors hold the read: **heart pupils PRESENT
and visible at mid/low gaze** (open-eye iris centroid
fy 0.45–0.70; NOT rolled away — the rolled-away gaze is
F-05's, and a rolled F-10 collapses into it) · hearts
FINDABLE, solidity law still applies · lids uneven,
0.30–0.70 (one eye may squeeze lower; at least one eye must
show a formed heart) · brows raised-centre / knit-up,
loose · mouth WIDE OPEN, tongue-out DEFAULTS HERE (the
only state where it does) · drool OWNED (strands at the
mouth corners) · blush heavy, messy. Distinguishing anchors
vs the tear states: F-11 crying has light blush, a wobbling
or pressed mouth, and watery hearts; F-12 scared has hearts
ABSENT, mouth sealed, blush absent. F-10's streams + solid
hearts + wide-open mouth + heavy blush is a different read
from both. Failure modes: hearts rolled away (= F-05),
hearts absent (= F-12 with tears), mouth sealed or small
(= F-11/12 read), reads as comedy — hold it adult with
blush, fluid, and brow looseness rather than strain.

## Crying (deliberate state; anti-target elsewhere)

Tear STREAMS present and owned · lids 0.35–0.55, wet lashes ·
inner brows up · mouth wobbling open or pressed · hearts, if
present, watery. Any tear stream found on an edge, peak,
hanme, or mesugao candidate is this state arriving uninvited:
reject or reclassify, never ship it as the target state.

## Scared (anti-target — never a goal state in this family)

Marker set: wide lids + inner brows up + tear film + small
sealed/trembling mouth + hearts absent or broken + blush
absent or patchy. Two or more markers on an arousal-state
candidate = reject and fix the channel that invited them
(usually brows or mouth) — see the diagnosis table in
`game-face-measure-face-state`. Corpus note (2026-11-29,
`EXPRESSIONS-CENSUS.md`): drawn fear in the corpora is
carried by wide eyes + OPEN shouting mouth + tears + gritted
teeth — the opposite mouth. F-12 stands as the generation
anti-target; it is not a description of corpus fear, and its
brow geometry is UNTESTED against the corpus (extractors did
not record brow direction).

## Corpus extensions (2026-11-29)

States and variants codified from the first consumption pass
over the doujin + video corpora's EXPRESSIONS.md inventories
(97 files; full census + mapping + law verdicts:
`EXPRESSIONS-CENSUS.md`). Bands below are generation targets
in this file's conventions, derived from the inventories'
qualitative descriptors and, where marked, from the Marsha
file's in-work specs (D-326). Measurement status for each —
several are UNTESTED — lives in `game-face-measure-face-state`
§7. These extend the family; they do not amend F-01…F-12.

### Trance, spiral-pupil (F-13)

The hypnosis marker of the doujin corpus (13 works; absent
from the video corpus). Pupils: SPIRAL form replaces heart/
round, both eyes · lids 0.30–0.60 (half-lidded typical; a
wide form is attested) · iris centroid mid, fy ≈ 0.55–0.65 ·
gaze unfocused, no fixation · brows relaxed or flat-raised ·
mouth slightly open / slack small · blush mid-heavy · fluid
none, sweat ok. Failure mode: spiral + focused gaze reads
comic-dizzy — the same glyph carries shock/embarrassment/
daze outside trance contexts (sleep-with-me-ganyu,
peach-x-koopa-2), so scene context, not the pupil alone,
carries the trance read.

### Trance, vacant (F-14)

The blank-compliance marker (~17 works across both corpora).
Pupils present but diffuse/flat, detail-absent — NOT spiral,
NOT hearts · lids 0.30–0.55 · fy ≈ 0.58–0.66 with gaze
UNFOCUSED/dissolved (the fy of Neutral with none of its
fixation) · brows relaxed-neutral · mouth small open, slack ·
blush mid-heavy · fluid none · affect absent, compliance
implied. Variants:
- **Frozen** — an expression arrested mid-act: eyes
  open/blank, the pre-freeze expression (even a smile) held,
  body unresponsive (time-stop form; housewife-hypnosis-app,
  hitozuma-saimin-appli).
- **Downcast-blank** — gaze lowered, mouth small and CLOSED:
  the shutdown form, used awake as a broken/expelled status
  marker (tokumu-sousakan-rei-fuko 1/4). No drool, no melt —
  not Torogao.
- **Waking** — the offset face: gaze re-focusing, brows
  raised-confused, mouth small open, disorientation ("?"
  beat; ~7 works). The trance arc's exit state.
- **Invisible control (caveat, not a variant to generate)** —
  two video works (kyonyuu-onna-shikan 1/2) draw the
  controlled state as a normal alert face or a softened
  smirking compliance with NO trance marker. Recorded so the
  absence of F-13/F-14 markers is never read as absence of
  control in corpus material.

### Corpus peak (F-15) — recorded convention, NOT the estate target

How the corpora actually draw the peak (~48 works): lids
≈ 0 SQUEEZED SHUT or rolled with visibility unspecified ·
pupils not in frame (squeezed) or unstated (rolled) ·
crossing NOT a feature (attested in ~5 doujin works, zero
video works, never co-described with a roll) · brows knit
or raised-centre · mouth wide open, tongue out default ·
blush heavy · drool owned · tears PERMITTED as overflow
(the Law-2 extension: on squeezed/rolled/melted faces tears
read as overflow, not crying — ~38 works). F-05 remains the
estate generation target by Owner ruling; F-15 exists so
corpus material is classified honestly instead of being
force-read against F-05. Variants:
- **White-roll** — irises rolled fully gone, sclera only
  (bride-manya-fps p.18; possession-porn; Marsha N-05, whose
  file contrasts it with Law 5: hearts NOT findable). The
  anti-Law-5 form: recorded, not adopted as a target.
- **Asymmetric** — one eye wide, one squeezed shut at peak
  (splash-page form; namis-sailing-diary-special-2,
  soap-girl-tifa). Not an F-04 form — this is peak, not edge.

### Defiance (F-16)

Resistance/refusal, from Marsha N-01 (in-work bands):
lids 0.70–0.90 wide open · brows lowered, angled, hostile ·
mouth open shout, teeth/fangs visible · flush none-light
(anger flush only) · fluid none · gaze focused, direct,
hostile · forehead tension/vein marks allowed. F-12 is its
nearest neighbour and is wrong on brows, mouth, and intent
(Marsha file's own note). Anger/defiance is attested in ~30
corpus works; this state is the in-scene form. Variant note —
**dominant predator grin** (Marsha N-06): the control-side
mirror: GLOWING heart pupils, large and solid · lids
0.55–0.75, confident · brows lowered, dominant · mouth wide
grin, tongue out, fangs · form-shift markers in scene.
Form-dependent; no F-code of its own.

### Compelled-compliance shock (F-17)

From Marsha N-03 (in-work bands): lids 0.80+ wide (shock) ·
pupils CONTRACTED · brows raised-centre, high · mouth small
open, teeth clenched · flush sudden full-face (humiliation
onset) · sweat break · gaze wide, darting, shock-unfocused.
The mind/body-split face: the body complies, the face
registers it. Distinguished from F-09 in its file: F-09
shares the wide lids but has the opposite brow/mouth intent
and mandatory pleasure anchors this face lacks. It is the
corpus's closest approach to the Law-4 configuration — and
it reads as shock/humiliation, not arousal.

### Gagging / oral strain (F-18)

Attested in ~11 works across both corpora. Lids squeezed
(≤ 0.10) or watering-wide · eyes WATERING — tear film owned
here as mechanics, not emotion (the one state besides F-11
where the fluid channel's tears are distress-mechanical) ·
brows knit or raised-centre · mouth occupied/full, tongue
FORCED out (not the F-10/F-15 voluntary tongue) · blush
mid-heavy · saliva/drool expected · gaze squeezed away or
unfocused. Failure mode: without the watering eyes it
collapses into F-15; the watering + occupied mouth is the
distinguisher.

### Named variants of existing states (corpus)

- **F-02, laughing** — active laughter mid-arousal: lids
  half-closed or closed, mouth open in a laugh, blush heavy,
  head-back in scene terms (slave-nurses-2; laughing-at-
  climax beats in the doujin corpus). Hanme proper stays
  calm; this variant is not.
- **F-04, gritted defiance** — from Marsha N-04: lids
  0.30–0.45, asymmetric, strained · brows knit HARD · mouth
  teeth gritted, jaw clenched — NEVER the gasp the F-04 band
  requires · hearts ABSENT · flush heavy · sweat. An F-04
  near-miss that breaks on mouth and pupils; codified so it
  is selected deliberately, not failed as a defective F-04.
- **F-08, scheming** — from Marsha N-02: gaze sidelong,
  calculating · lids 0.30–0.45 · brows one raised, one
  lowered · mouth asymmetric smirk, teeth showing · flush
  NONE. F-08 proper is afterglow (blush mid, fading); this
  is the pre-act plotting form the corpus uses ~15 times.

### Marker notes (not states)

- **Iris recolour / glow** — ≥8 corpus works signal control
  or corruption by iris colour change or glow (red→pink,
  green→red, purple→gold, glowing pink, pink-cracked
  sclera). Under Law 7 this is recorded as a marker OVERLAY
  that may ride on F-13/F-14 or a Neutral face; it never
  rewrites a cast member's canonical iris colour and is not
  itself a state.
- **Heart pupils are a pupil FORM, not an F-10 component** —
  15 works show them at non-peak mid gaze (slight knowing
  smile, kissing, screaming) as well as inside F-10 bundles.
  The full F-10 bundle (streams + hearts at mid gaze + mouth
  wide) is the minority form of corpus tears+arousal (~6
  clean works); the majority rides F-06/F-15 overflow.
- **Nosebleed overstimulation** (tanetsuke-ojisan, single
  work) — a gag marker always paired with tears + ahegao in
  that work. Recorded here so it is not mistaken for a fluid-
  channel defect; not codified as a state.
