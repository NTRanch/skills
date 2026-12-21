---
name: game-motion-extract-grammar-atlas
description: >-
  Extract an animation-grammar atlas from screened clips and score a
  recreation against it: Danbooru metadata route (full JSON, surrogate-only,
  paced), byte-exact download verification against post metadata, measure.py
  motion pipeline (frame-diff series, autocorrelation cycle, FFT
  phase-correlation camera class, stated limits as law), three-beat face-state
  reads in F-codes, per-clip atlas artifact, exact counts, and beat_eval.py
  E1-E8 CV battery gating a recreation, with self-test/calibration discipline.
  Pass: NTRanch RE; reference material Tier A ANALYSIS ONLY. Use when
  building/extending a reference atlas, measuring a clip's
  motion/camera/expression grammar, or scoring a recreation beat. Trigger
  keywords: grammar extraction, motion grammar, atlas, beat eval,
  autocorrelation cycle, phase correlation camera, recreation reference. Also:
  long-form limited-animation grammar from hentai corpus (§14: episode-scale
  holds, reaction-cut cycle, internal cutaway insert, state-change face arc).
---

<!-- SPLIT AT NEXT MATERIAL EDIT — this SKILL.md exceeds the Agent Skills 500-line recommendation (723 body lines at the 2026-12-12 census). At the next material edit, split the overflow into references/ rather than growing the body. -->

# Animation-Grammar Atlas — measurement, grammar, beat eval

Built 2026-11-02 from the  atlas run (`records/`: `ATLAS.md`,
`SCREEN.md`, `MANIFEST.md`, `measure.py`, `build/beat_eval.py` + `build/BUILD-REPORT.md`,
`pilot/PILOT-REPORT.md`). The atlas is the measurement contract a recreation is produced against:
grammar transfers, nothing else.

Terminology: when a beat's evidence names model structure, platform
terms follow the project register at
`records/` ().

## 0. Pass, tier, and the screening gate

- **Pass: NTRanch RE.** All reference material is **Tier A ANALYSIS ONLY** — measurement and grammar
  extraction only; never training input, never shipped, and no reference frame is copied into any
  deliverable.
- **This skill starts AFTER screening clears a work.** Screening law is NOT here: it lives in
  `an external guide` §3 — the project blocklist (`check_blocklist` / `BLOCKLIST_TERMS` imported
  verbatim from `records/`) run over the full tag
  string, plus cast-coding judgment, fail-closed. An EXCLUDED work is never downloaded and
  contributes no beat, grammar, or casting. If a work has not cleared, stop and screen it there
  first.

## 1. Metadata route

- Fetch `GET https://danbooru.donmai.us/posts/<id>.json` through the project connector's credential
  mechanism (`~/custom-connectors/custom.danbooru`, `CONNECTOR.md`): the `api_key` is
  handled surrogate-only (`hsurr:` via `dynamic_credentials.py`, swapped by the proxy on egress to
  the registered host only), with `login=NTRanch` as a query parameter. Never print, log, or store
  the key, a URL carrying it, or the surrogate.
- The connector helper (`danbooru.py posts`) prints **trimmed** fields only, so the atlas fetcher
  does its own read of the full post JSON (the  `fetch_meta.py` pattern: same surrogate
  mechanism, redirects refused) and retains the **full JSON** in `meta/<id>.json` — screening,
  `file_size`, and `file_url` all read from that retained copy.
- Pace at **one request per >= 2 s**; stop entirely on a 429 and report partial progress instead of
  retrying.

## 2. Download verification — size mismatch is a bug report

- Verify **every** media fetch byte-exact against the post metadata's stated `file_size`, then
  record the file's **sha256** in the manifest (`MANIFEST.md` / `manifest.json`). A file whose size
  does not match is not media; it is a bug report.
- Proven failure: the first urllib pass silently truncated **all 18 files** through the egress proxy
  (silent early EOF, no Content-Length check). The size check caught it. Recovery — and the starting
  path for any future fetch — is **curl with resume** (`curl -sfL --retry 3 --retry-all-errors -C
  -`), re-verified against `file_size` before the file counts as downloaded. Only CLEARED posts are
  ever fetched.

## 3. Motion measurement (`measure.py` pipeline)

- `ffprobe` for duration / fps / frames / dimensions. Decode the clip to **160 px-wide grayscale at
  up to 12 fps** (ffmpeg); per step, compute in numpy the mean |frame difference| and the diff
  centroid.
- **Dominant cycle** = the autocorrelation peak of the mean-diff series in lag range [0.3 s,
  duration/2], reported only at **r >= 0.30**, with its r value.
- Limits, stated as law:
  - **Instrument correction (2026-12-01, audit U6): the autocorrelation
    instrument reads T/2 (the fold).** Proven on known controls in-session:
    shot 1's control-osc and control-pulse (T = 1.25 s known) both read
    0.633 s at r = 0.91 — the instrument is calibrated to report half the
    true period, so a raw autocorrelation figure is doubled before it is
    cited as a cycle, and a source with no clean periodicity (r = 0.07 on
    the source's sliding-hands close-up) carries **no cadence verdict** at
    all. A composite diff signal (camera drift + counter-oscillation) can
    additionally bias the peak — named, never smoothed over. Source:
    `records/` §4 G7.
  - **L-168 (face-weight polarity):** never count OE-1b cycles on performed
    face weights — a polarity count with no amplitude/period
    discrimination counts the authored blinks as strobes and FAILs any
    living performance. Cycle counting belongs on **luminance** series,
    only when the swing reaches 8/255 **and** the half-cycle completes
    within 20 frames; slower/smaller swings are reported raw, never
    counted. (Rig-lessons ledger L-168.)
  - **L-169 (crossing-measure corruption):** never measure a transition's
    duration as a 10–90% crossing width — a plateau blink sitting on the
    start plateau crosses the next segment's levels spuriously, and
    in-ramp overshoot compresses the crossing width (19.95f reported
    against a true 32f ramp). The robust measure is the
    **last-exit → first-arrival span** (1%-of-delta tolerance at both
    plateaus); under it authored 32/16/24f ramps measure
    31.4/15.7/23.6f and the 12f baseline still fails every band.
    (Rig-lessons ledger L-169.)
  - On long-form video the "cycle" is the **ACTION's bounce rate, not a file loop**. True loops are
    only source-tagged `looping_animation` clips or actual short loops (: the 0.9 s GIF and the
    two tagged clips).
  - The peak-|diff| beat can land on a **cut/fade** in long edits — one  atlas beat frame is a
    black transition (5447477). Record the artefact in the analysis file; never hide it or re-pick
    silently.
  - Short-clip statistics are thin: label period figures from a handful of steps low-confidence.

## 4. Camera classification — zoom is never claimed

- FFT **phase correlation** between sampled frames (measure.py: ~4 shift estimates/s) gives per-step
  translation; the class follows the **median shift + directional consistency**: `static` / `pan` /
  `shake/handheld` / `slow drift / mixed`.
- **Zoom is NOT measurable by this method and is never claimed** — in any clip, in any atlas row.
- When the numeric class and the visual read disagree, **the visual read governs** and the
  disagreement is recorded in the clip's analysis file. Proven case: the 0.9 s GIF (2349212)
  classified "pan" over only 8 steps against a visually static backdrop.

## 5. Face-state reads — NOT READABLE beats estimating

- Read **three beat frames per clip** at native size — loop start / peak-motion / late-or-one-
  period-later — in the project eight-channel FACE-STATES language (`game-nsfw-face-specify-nsfw-face-states`; F-codes
  **F-01..F-18** — F-01..F-12 are the Torogao header-round family; F-13..F-18 and the named
  variants are the corpus extensions codified 2026-11-29 from the two hypnosis corpora's
  EXPRESSIONS inventories, census  in that skill's `references/EXPRESSIONS-CENSUS.md`).
  The read is a visual read of the sampled stills; no aperture/fy numbers are
  fabricated from a face that cannot be measured (see also `an external guide` §2).
  The corpus-extension bands are generation targets, several UNTESTED as measurements —
  `an external guide` §7 states each one's status; do not gate on an UNTESTED band.
- Where no sampled beat has a readable face, the atlas says **NOT READABLE** instead of estimating.
  Proven in : **2 of 18 withheld entirely** (8497331, 11927923 — face never in frame /
  withheld), **2 partial/profile-only** (5447477, 5517035).

## 6. The atlas artifact — counts are always exact

Per run, produce and keep together: `analysis/<id>.md` per clip (+ its measurement JSON) and
`measurements.json` for the whole set; `ATLAS.md` with methods + limits + the **summary table**
(duration, fps, frames, dimensions, dominant cycle + r, camera class, face arc) and a spirit spec
per cleared clip — signature motion · rhythm/period · expression arc · camera/framing · the one
element that must survive recreation; and `MANIFEST.md` (bytes + sha256 + verified status per file,
§2). Counts are stated exactly, never rounded into prose. The  run: **18 cleared + analysed, 4
excluded at screening, 0 unavailable, 0 download failures.**

## 7. The beat-eval battery (`build/beat_eval.py`, E1–E8)

The CV gate a recreation is scored against: `beat_eval.py REFERENCE CANDIDATE SPEC.json [--out
RESULT.json] [--overlay-dir DIR]` (the workstation, system python3, cv2 5.0.0; exit 0 PASS / 1 FAIL / 2
UNVALIDATED). Per item it emits PASS / FAIL / UNVALIDATED / NOT_APPLICABLE with measured values —
never a bare overall verdict.

| Item | What it measures |
|---|---|
| E1 duration_exactness | frame count + fps vs spec/reference, tolerance in frames |
| E2 loop_period | autocorrelation peak of the frame-diff series |
| E3 motion_profile | Farneback flow: magnitude-curve correlation + mean direction agreement + magnitude ratio |
| E4 expression_arc | face-ROI aperture-proxy series correlation (Haar box → eye-band gradient) |
| E5 palette | HSV histogram distance (Bhattacharyya + chi-square) |
| E6 framing | subject-bbox (background-difference) centre / scale similarity |
| E7 dead_frames | blank / near-uniform / exact-duplicate census |
| E8 loop_closure | first↔last frame diff vs median inter-frame diff, vs the reference; NOT_APPLICABLE if the spec does not mark a loop |

Self-test discipline (BUILD-REPORT §2, run before the battery is trusted on any new content class):
reference vs itself **passes 8/8**; reference vs a different clip **fails E2/E3/E5/E6** (E4 may go
UNVALIDATED — that is the discipline working, not a miss); reference vs a static freeze-frame loop
**fails E3/E4/E7**.

Calibration lessons, encoded — do not re-derive them:

- **Duplicate-frame line: 0.03** mean-abs gray levels. A slow-motion reference carries 1.1% of steps
  under it; an encoded static loop carries 100% (~0.002). The looser 0.10 line misread slow motion
  as death (20.2% of the reference's steps).
- **E2 noise-floor guard:** if either clip's mean frame-diff is < 0.05, E2 reports UNVALIDATED — an
  autocorrelation peak in encoder noise is not a period. E8 floors its denominator at 0.05 for the
  same reason.
- **Cascade path:** the workstation's cv2 5.0.0 has **no `cv2.data`**; cascades resolve from
  `/usr/share/opencv5/haarcascades/` (the resolver tries `cv2.data` first, then system paths).
- **E4 is an ROI proxy — no landmark model exists in the project.** Its detection is overlay-
  validated on a real frame and must pass plausibility (hit rate >= 0.40, median box area 2–85% of
  frame) or E4 reports **UNVALIDATED**. E4 outcomes carry that discipline and are never dressed up
  as landmark measurements. E6 carries the same overlay/UNVALIDATED discipline (bbox in < 50% of
  sampled frames → UNVALIDATED).

## 8. Frame allocation for a montage

`build/frame_allocator.py --beats N [--total-frames 1800] [--fps 60] [--clip-pattern ...] --out
shot_list.json [--clips-out shots.txt]` distributes **exact whole-frame budgets summing to the
master length at 60 fps**, Bresenham-spread so the long beats never cluster, and emits both the JSON
shot list (budgets, ranges, timecodes, the assemble command) and the one-path-per-line clips file
`assemble_clips.py --clips-file` takes. : N=18 → **18 × exactly 100 frames = 1,800** (30.0 s
master, sum verified in the JSON's `budget_check`); the N=22 demo ran 18 × 82 + 4 × 81.

## 9. What the atlas is FOR — the loop closes here

The atlas is the **measurement contract** a recreation is produced against, not a gallery: the shot
plan (`SHOT-PLAN.md`) casts **project-original characters** (Strobe heroines for rating-e source
grammar), locks a style canon per beat, assigns a production pass per beat, and budgets frames per
§8; each produced beat is then scored by the §7 battery against its reference under a written spec.
The pilot beat forks the **face-led class ruling — Wan vs Torogao measured** (; `pilot/PILOT-
REPORT.md`): Wan carried face-led beats on measured identity (DINO 0.88–0.94 vs a 0.49 different-
person control) while the Torogao parameter pass hit the period and arc bands exactly but had no
presentable cast rig to perform with — the ruling is re-run the day one exists. Grammar transfers;
characters, designs, frames, and assets never do.

## 10. Two-body method comparison + sustained-scene direction (Night School Plans 19/20)

Landed 2026-11-08 (per ). Pass-neutral method; records:
`records/`, `runs/plan-20/`.

**The comparison method.** When two animation methods compete for
a two-body programme, build both on the same pair and measure on
identical terms — **drift / interpenetration / seam / hand-dev** —
then name the default **per problem** from the numbers, not by
preference. Plan 20's worked example (Plan 01 solved-registration
vs the Bonnie authored method, same project pair): drift 0.393 vs
9.853 mm; interpenetration post-cure 5.46 vs 0.0 mm; seam 0.000
both; hands 0.49/4.94 vs 49.04/33.22 mm; determinism bit/pixel-
identical both. Named split: contact lock → Plan 01; phase/
reaction → hybrid (Plan 01 grammar + Bonnie counter-phase);
hands → Plan 01 (Bonnie finger-posing as pre-solve craft);
penetration → hybrid (Bonnie blocking-for-clearance + Plan 01
measure/cure); loop closure → Plan 01.

**Composition findings of the 60 s sustained-scene protocol:**
(i) **lag composes** — a follow-lag signature (+8) composes onto
an authored reaction (+7) to land at +15±1; reaction-placement
criteria must be composition-aware or a correct build fails its
own gate; (ii) **drift is travel-relative** — judge drift against
the travel it rides, not as an absolute; (iii) **exempt chains
ride varied carriers** — channels exempted from a lock/lag regime
must be carried by varied authored motion, not left static.

**Director's hand rules for sustained scenes (Plan 19, V-5…V-8 —
hand-authoring items, no mechanism):** V-5 **cut length before
polish** (the test length is a director's decision, recorded at
intake); V-6 **diagnostic mode survey** (one viewport pass over
the middle sample in a diagnostic shading before the aliveness
frames are judged); V-7 **still-render checkpoint** (stills at
the three aliveness samples, at delivery settings, before motion
is judged — the eye gate consumes these); V-8 **pose idea first**
(the tableau stated in one sentence before building).

**Gate artifact:** the two-body contact / interpenetration
checklist (NS35-NC series, ) lives at
`references/CHECKLIST-TWO-BODY-CONTACT.md`.

## 11. Loop construction grammar — NS10 "Three-Layer Loop" (Night School Plan 10)

Landed 2026-11-08 (per ). The construction order for a
keyed loop (~~the project idle length is 12 frames~~
**Correction, 2026-12-01 (rule 13; audit U6): the 12-frame
atom is struck. Admitted MoonDeep idle loops are 72f = 3.0 s,
inside the measured Kotama idle band 2.67–3.33 s — see §16.
The 12f figure survives only as this section's historical
key-spacing example, not as a project idle length.** A
torso-bob cycle is the shared atom of the idle and two-body
programmes):

1. **Range first** — frames 1–12 with matched end values
   (f12 = f1 at rest; wrap step 0.000000).
2. **Keys second, sparse** — 1, 3, 6, 9, 12.
3. **Curves last** — Auto family for the action; one deliberately
   pulled Free handle into the settle key.

**The three-layer audit** (any key list; `plan-10 stage/
fcurve_exercises.py` measurement core): loop closure (wrap
step = 0); dead frames (0 exact-duplicate consecutive pairs,
decoded-pixel comparison — the §7 E7 form); key-jump audit (the
Auto spacing series has no piecewise-constant runs — the Vector
signature); settle-overshoot audit (the deliberate pull shows as
a steeper approach into the settle key, +23 % measured in
Pass 3; the only past-rest excursion is the known auto-tangent
artifact, recorded, not hidden). Gate evidence: `runs/plan-10/
stage/pass4-measurements.json` (closure PASS; SFW strip
measurement row identical — fundamentals are pass-neutral).

---

## 12. Night School as corpus — shelves and syllabus (added 2026-11-27)

Night School (NTRanch/night-school, user-confirmed corpus
2026-11-27) is the project's own NSFW-animation curriculum: 57
five-pass study plans on three shelves (1: tutorials 01–41;
2: YouTube track 42–47; 3: favourites performance studies 48–57),
plus the SYLLABUS overlay (8 modules, Torogao-girl faculty) that
sequences plans into lessons — reading (the plan) → lecture (the
teacher's frozen scene-spec demonstration on her rig) → exercise
(the technique reproduced on a DIFFERENT girl) → gate (the plan's
Pass 4/5 criteria). Sections 10–11 above are this corpus already
landed (Plans 19/20 method comparison; NS10 three-layer loop).
The shelf-3 studies are the atlas's performance-grammar feedstock
(hypnosis eye-state/reaction grammar — Lux's department; the
PiP reaction inset; a phase-lock NEGATIVE finding in Plan 53 is
recorded as a finding, not smoothed). ~~Adoption state is partial
and tracked in the favourites audit
(`records/`): of the
founding set, 6 codification-closed, 1 closed by design, 11
distilled-but-not-fully-landed — unrun adoption work on held
material, not missing extraction.~~ **Struck 2026-11-30 —
superseded by the adoption closure of the same date:** the
favourites audit's tracing, not the project's files, was the
gap (its own §7.7 caveat); the 2026-11-24 follow-on wave
verified the 11 in fact landed by the  repair, and the
2026-11-30 closure re-verified every item against the live
trees, re-landing the two Plan 16 sub-items (P3-2, P3-3)
whose `runs/`-tree hosts no longer exist. Final state: all
18 ledger items closed — 16 codification-closed, Plan 09
closed as not-adopted by ruling, Plan 05 closed by design.
Closure :
`records/`
and AUDIT.md §8 in the favourites audit tree. Screening exclusions bind the
whole corpus absolutely and are enumerated in the synthesis
record (`records/
SYNTHESIS.md` §5): excluded items are never planned, linked, or
adapted, in Night School or anywhere else.

## 13. Corpus supplement — Pornhub tutorials + Danbooru favourites (added 2026-11-27)

Two census facts the atlas's consumers need, from the synthesis
supplement (same record, §7). (a) The anime-nyan tutorial corpus
(§1.2 of the synthesis) is Pornhub-sourced in full: all 14
determined works carry per-work determination records
(`held_reference`, Tier A, hash-bound INTAKE.md, decider the assistant
2026-11-26); the 7 transcribed-but-unextracted works stay refused
at ingest — no determination, no use. (b) The Danbooru favourites
pool is a living set, larger than its screened snapshot: the
2026-11-23 programme  (725 screened → user one-by-one
walk → 113 cleared to the RE pool; WS2's 16 family skills + W-8
cards in this skill family are its technique record) still
governs what may be adapted. A live metadata census 2026-11-27
found ≥600 animated favourites (enumeration stopped at 600 by
rate discipline) and zero `tutorial`-tagged favourites. New
favourites are NOT admitted by favouriting: they enter only
through the screen → walk → clear route. Fail-closed flags from
the live census (academy/student-coded franchise items at sexual
ratings; the Mona character class, indeterminate per the
synthesis §5) are recorded in the supplement §7.5 — counted,
never catalogued for reuse.

### Faves-batch remainder (fold-back note, 2026-12-19)
> The 2026-11-21 faves batch (23 posts, `records/`) was never given its per-item STUDY files; the atlas work in this skill derives from the  22-post set and the  census, not from that batch. Until Brief G1 (records/) lands, do not cite the 23-post batch as atlas evidence.

## 14. Hentai video corpus — long-form limited-animation grammar (added 2026-11-29)

**Adoption status (2026-11-29):** HV-1…HV-8 are admitted
as proven authoring practice — user's eye PASS on the HV
proof scene "The Pendant" (`~/hv-proof-scene-
20261129/`, verdict pack in its `verdict/` dir), decision
walk item 5, 2026-11-29. HV-4 and HV-8 were not exercised
by the proof scene; they are adopted as grammar from the
corpus harvest below, with scene-scale proof outstanding
for those two.

Harvest of the animation-style records filed per work in the
hentai video corpus (`~/hypnosis-video-corpus-
20261128/`, census + mapping :
`records/` in that tree). All 37 filed
STYLE.md records were censused. **Evidence class, stated
before any entry:** these records are visual reads from
paused 10-second-grid stills, not frame measurements — 15
of the 37 files explicitly disclaim motion claims, 1 files
no cadence record at all, and no entry below is a measured
period, rate, or camera class in the §3/§4 sense. Where a
corpus record says "slow pan/zoom", that is an observed
staging read; §4's law (zoom is never claimed from the
measurement pipeline) is untouched and nothing in §§10–13
was rewritten for this section. Grammar fundamentals here
are pass-neutral (the §11 precedent); entries cite works
by slug only.

**HV-1 · Episode-scale hold economy** (extension of B2-4
held-cel, `game-nsfw-grammar-author-held-cel-animation`). B2-4's measured
holds top out at 36–65 frames; this corpus runs the same
economy at episode scale — the hold is the default state
across whole 15–30 min works (28 of 37 records mention
holds), with single poses held 30–60+ s
(`tanetsuke-ojisan-to-papakko-jd-saimin-seikatsu-1`) and a
named sub-form, the **terminal/credits hold**: one still
carried under the credits for minutes (`aku-no-onna-kanbu-
full-moon-night`; `tokumu-sousakan-rei-fuko-4` — a single
rooftop still for ~5 min). Authoring rule: at episode
scale, budget motion as interruption across the whole
runtime, not per scene, and treat the credits still as a
composed frame, not an afterthought.

**HV-2 · Long drift over a near-still** (span extension of
W-7 held-composition, `game-nsfw-grammar-author-held-composition-2d`). W-7's
slow push-in over a held composition is evidenced to
115.9 s; the corpus extends the same device to ≈260 s as a
dialogue carrier — one near-still frame, one subtitle line
held across 27 consecutive samples, 6:10–10:30
(`heartful-maman-the-animation-1`). Same grammar, longer
span; the composition still never changes.

**HV-3 · The reaction-cut cycle** (new grammar). A scene
built as a repeating sequence of **shot classes** rather
than motion within a shot: action close-up → face reaction
→ (optional internal insert, HV-4) → face reaction, looped
for the scene's duration (`kyonyuu-onna-senshi-dogeza-
saimin-1`, `kyonyuu-onna-senshi-dogeza-saimin-2`,
`kyonyuu-onna-shikan-sennou-saimin-1`, `kyonyuu-onna-
shikan-sennou-saimin-2`, `slave-nurses-2`, `tokumu-
sousakan-rei-fuko-1`, `tokumu-sousakan-rei-fuko-2`,
`bakunyuu-maid-gari-2`). The cycle's period is editorial:
it is counted in cuts, not frames, and it corroborates
§3's law at episode scale — every loop in the corpus is
scene-internal, never a file loop. Variant: **strand
cross-cutting** — parallel strands intercut with the cuts
landing on reaction faces (`okusama-wa-michael-1`;
`tokumu-sousakan-rei-fuko-2`, three strands). Authoring
rule: when a scene's motion budget is near zero, its
rhythm lives in the shot-class sequence; write the
sequence down as the scene's cycle and hold it.

**HV-4 · Internal cutaway insert** (new device). A
full-screen internal view dropped into an act as an
insert, in the clearest case with **no transition at all**
(`kyonyuu-onna-senshi-dogeza-saimin-2`); also `ane-wa-
yanmama-junyuu-chuu-2`, `heartful-maman-the-animation-1`,
`kyonyuu-onna-senshi-dogeza-saimin-1`,
`tanetsuke-ojisan-to-papakko-jd-saimin-seikatsu-1`,
internal anatomical cutaways in `himekishi-olivia-2`, and
a diegetic variant — the insert rendered as a program
interface overlay inside the fiction (`kyonyuu-onna-
shikan-sennou-saimin-1`). Recorded negative: a work can
carry the device as a page tag and never depict it
(`kyonyuu-onna-shikan-sennou-saimin-2`) — tag presence is
not depiction, in either direction.

**HV-5 · State-change face arc + eye insert** (new
grammar). A narrative state change carried by an **ordered
face-state sequence** — the taxonomy is `local-nsfw-face-
states`; the arc is the grammar — punctuated by an extreme
eye close-up at the turning beat. Limit case:
`kyonyuu-onna-shikan-sennou-saimin-2`, where the arc
(wide-eyed defiance → half-lidded ahegao → closed-eye
smiling compliance) is the **sole** visual code for the
state change, with no effect layered on; `kyonyuu-onna-
shikan-sennou-saimin-1` pairs the arc with the HV-4
interface variant. Eye-state coding recurs in
`kyonyuu-onna-senshi-dogeza-saimin-1`, `okusama-wa-
michael-2`, `tokumu-sousakan-rei-fuko-3`,
`tokumu-sousakan-rei-fuko-4`, `tanetsuke-ojisan-to-
papakko-jd-saimin-seikatsu-1`. This codifies, from a
second corpus, the eye-state/reaction grammar §12 names
as Night School shelf-3 feedstock. Authoring rule: a state
change the audience must *see* happen is an arc of at
least three ordered face states with the eye insert at
the hinge — a single swapped expression reads as a cut,
not a transition.

**HV-6 · Push-in as turning-beat emphasis** (extension,
authoring-side). A slow push-in on a single eye or face
reserved for the moment a scene turns (`kyonyuu-onna-
shikan-sennou-saimin-1` — push-ins at memory-lapse and
confrontation beats; `kyonyuu-onna-shikan-sennou-saimin-2`
— push-in at submission; `night-shift-nurses-3-ep-1` —
slow pushes in place of motion). Codified as a staging
directive only: as a reference claim it remains a visual
read under the HV preamble, never a §4 measurement.

**HV-7 · Frame punctuation and split devices** (new
devices). (a) **Flash/white-out punctuation** — a white or
yellow flash frame, or a white-out, marking a climax or a
section break, with black fades as the low-energy form
(`ride-of-the-valkyries-2-ep-3`, `ane-wa-yanmama-junyuu-
chuu-2`, `mistreated-bride-2`). (b) **Full-screen effect
beats** — the frame surrendered to a graphic effect for
one beat (`okusama-wa-michael-2`; transformation by
glow/pulse in `okusama-wa-michael-1`). (c) **Split-frame
and inset devices** — split-screens (`aku-no-onna-kanbu-
full-moon-night`, `ane-wa-yanmama-junyuu-chuu-2`,
`heartful-maman-the-animation-1`, `ntr-kishi-1`), the
split-screen face-off (`princess-knight-catue-3`), a face
inset over a body frame (`ano-danchi-no-tsuma-tachi-wa-2`),
and the picture/monitor-within-frame (`tanetsuke-ojisan-
to-papakko-jd-saimin-seikatsu-1`, `tokumu-sousakan-rei-
fuko-4`) — the last two extend the PiP reaction inset
§12 names from Night School. No cadence family covers
punctuation or split composition; both are scene-scale
devices, used sparingly in every exemplar.

**HV-8 · Graphic accents as motion substitute**
(extension of B1-1 drawn pose cadence, `local-drawn-pose-
cadence`). B1-1's accent elements run on independent
tracks over pose substitution; the corpus's accents
**replace** motion on a held drawing at scene scale —
speed lines, sweat, and expression stills conveying an
act the frame budget never animates (`okusama-wa-
michael-2`, stated outright in its record). Authoring
rule: when a beat must read as violent motion on a held
frame, spend the budget on accents, not on partial
tweening — a fully committed accent field reads as
motion; a half-tween reads as a mistake.

**What this corpus does not contain:** any full-cadence
exemplar. The B2-5 / N-1 / N-4 families (frame never
parks) have zero support here — all 37 works sit at the
limited/hold pole — and this corpus must not be cited
for or against that grammar. Its dialogue holds,
mouth/blink-only animation, slow pans, and short motion
loops duplicate W-7 / B2-4 / B2-2 grammar in kind and are
mapped, not re-codified, in the harvest record.

## 15. Doujin corpus — mechanism staging grammar (added 2026-11-30)

Harvest of the animation-relevant mechanism devices
filed in the hypnosis doujin corpus
(`records/`; census +
mapping : `records/` in
that tree). The mechanism catalogue (36 entries,
`mech-<slug>` IDs) and the mechanism→Torogao crosswalk
already map these devices to format categories; this
section codifies the *staging grammar* — how the device
is performed as animation — which no host carried.
**Evidence class, stated before any entry:** doujin
records are page-evidence analyst reads, not frame
measurements; no entry below is a measured period, rate,
or camera class in the §3/§4 sense, and nothing here
rewrites §§10–14. Grammar fundamentals are pass-neutral
(the §11/§14 precedent); worked examples stay in-pass
and are cited by catalogue ID and work ID only. Every
device below binds into the project's consent-forward
Wakener/Aftercare architecture in any adaptation — the
catalogue's standing ADAPT-MODIFIED condition.

**DJ-1 · Time-stop staging** (`mech-time-stop`;
crosswalk: partial, TG-CLIPBODY + TG-SCENE). The device
is a *differential*: one actor's every channel is held
(Stepped interpolation / moving-hold keys; the frozen
face is the F-14 "frozen" variant — eyes open-blank,
mouth arrested mid-shape, never a neutral hold) while
the operator's clip advances at full rate. There is no
scene-level time-stop primitive; it is composed per
actor, and the composition is the grammar. On release,
the accumulated reaction lands as **one beat on the
resume frame** (the release-surge), not spread over the
following seconds — the surge is what sells that time
passed for the frozen actor all at once. Corpus
evidence: app form, work 97320 Ch.1 (pp.4–23); frozen-
face inventories in the EXPRESSIONS census under F-14.

**DJ-2 · Split-state convergence** (`mech-split-state-
display`; crosswalk: partial, TG-SCENE). Two state
displays of the same actor run **simultaneously** —
ON (smiling, heart eyes, begging) against OFF (crying,
resisting) — and the device's point is that the OFF
display **migrates** toward ON across repetitions until
the two agree (work 44714, PLOT-DEVICES pp.23–25; a
dedicated "Compliance / split consciousness" device
record in work 54985). Distinct from HV-7's split-frame
composition (a framing device) and from HV-5's
sequential face arc (one display, ordered states): here
both states are on screen at once and the drama is the
migration. Authoring rule: stage the convergence as the
OFF side stepping through intermediate states — a
toggle between the two panels reads as a switch, not a
conversion. The project's partial-format form is the PiP
reaction inset (§12) carrying the second state.

**DJ-3 · Doll-state performance** (`mech-doll-speech-
state`; crosswalk: partial, TG-CLIPFACE + TG-CLIPBODY).
Awareness without agency, performed as **stillness +
register**: the body channel is held (the doll does not
gesture, fidget, or self-adjust) while the dialogue
register shifts to third-person self-reference — the
state is read off the *combination*, not off a face
swap (work 105559, PLOT-DEVICES pp.194–196, 203;
installed by `mech-suggestion-repurposing` under a kept
keyword). Authoring rule: resist animating the doll
body to "help" the read — any secondary motion on the
held body dissolves the device; what moves is the scene
around her and the register of her lines.

**DJ-4 · Replay-block authoring** (`mech-replay-block`;
crosswalk: direct, TG-SCENE + TG-CLIPBODY;
SFW-reclassified mechanism extract — the mechanism
crosses, its worked example stays in-pass). Whole scene
spans are re-presented later under controlled variation
in three named classes — **identical / variant /
escalation-variant** — and the classes are the authoring
unit: a tranche is planned as a base scene plus its
replay set, not as linear scenes (work 57447, verified
page by page: pp.227–265 replay pp.188–226; pp.339–364
and pp.365–390 are variants of pp.313–338; pp.421–428
replay pp.417–420). The format form is native: one base
clip re-instantiated under different scoped, weighted
layer stacks. Authoring rule: the variation budget is
spent on the layers (face, gaze, intensity), never on
re-authoring the base — a replay whose base differs is
a new scene wearing the device's name.

**Mapped, not re-codified** (the harvest record carries
the full table): `mech-dream-dissociation` — face half
is the F-14 family in `game-nsfw-face-specify-nsfw-face-states`; staging
half is `an external guide`. `mech-touch-
compulsion` — contact→reaction timing is governed by
§10's two-body method; the corpus attests the device
but adds no timing measurement. `mech-hypno-eye-state`
— F-13 (spiral trance) in the face taxonomy plus the
`mat.iris_pattern_spiral` contract on the Torogao side;
its receivers are Stage 5 work, and beats naming
unlanded channels are surfaced by the crosswalk
conformance checker (corpus-adaptation plan item 4),
never silently dropped. `mech-colour-coded-attribution`
— a dialogue-presentation device (attribution by text
colour alone, with a cast-growth breakdown mode); no
named Torogao UI device carries it, so it lands as a
presentation note here, not as grammar.

## 15. SFM hand-keyed craft — channel time, control groups, spline practice (added 2026-11-30)

Measurement notes for Source Filmmaker material, from the
PteJack/SFM study programme
(`records/`, extractions
A-23/A-39; MAPPING.md M-1 secondary host; : SFW
mechanism). SFM is the corpus's one purely hand-keyed
authoring host: its performances are graph-editor spline work
by a human animator, which makes it a calibration reference
for what "human-animated, not AI-animated" measures as.

- **Measure channel time, not clip time.** An SFM shot's clip
  can be extended past the 60 s default while a model's
  animation channel (animSetEditorChannel) is not — past the
  channel's length the model freezes or disappears (A-23, the
  author's own diagnosis). A measured SFM performance whose
  channels go static late in a long shot is exhibiting a
  channel-length artefact until proven otherwise; scoring it
  as an animator's hold is a measurement error. The honest
  duration of a performance is its channel's, per animation
  set.
- **Census the control groups before reading a performance.**
  SFM presents a model's bones/flexes for keying only through
  its declared control groups (`sfm_defaultanimationgroups.txt`,
  exact-name matching; A-39). A channel that reads static in
  an SFM reference may be an *Unknown-group* channel — never
  effectively keyable in that session — not an authored hold.
  Group completeness is a census fact about the model/session
  pair, taken before any grammar claim about the performance.
- **Spline practice is the signature.** SFM hand-keying lives
  in the graph editor: pose-to-pose keys with hand-set
  tangents, per channel. When SFM material is measured
  against the Laplace3D bar (), the §7 battery applies
  unchanged; the expected SFM signature is sparse keys with
  deliberate tangent shaping, distinct from both dense
  mocap-style keys and per-frame generative smoothness — a
  classification input to §3/§4-style reads, not a verdict by
  itself. Motion compiled into the model as sequences
  (Blender-authored, C1 Pt10 class) carries its authoring
  tool's tangent semantics through compile; census which
  class a measured channel belongs to (session-keyed vs
  compiled sequence) before comparing signatures. (C1's
  extraction is a named programme remainder — YouTube 429,
  2026-11-30; this paragraph stands on the census + A-23/A-39
  records until resumption.)

## 16. Kotama grammar — the build-input grammar  (added 2026-12-01, audit U6)

Measured 2026-12-01 from the extracted Kotama artefact set
(9,314/9,314 bundles; zip sha256 `ec903498…`). This is now
the grammar project battle and interaction builds are
authored against — the build-input grammar .
Sources: `records/`
and `INTERACTION-ANIMATION.md`; first application:
`records/`.

**Battle census.** 4,215 clip instances / 1,704 unique
names, of which **1,669 (97.9%) are body/character clips**
and only 35 are effect clips. Sample rate **30 fps,
everywhere**. Every attack is a chain of phase clips
(`AttackN_Start → _Middle → _End`, plus Blocked and Hit
chains); **contact timing is never baked into clips** —
zero AnimationEvents in all 4,215 clips; hit timing lives
in Timeline staging + hitbox events. Phase medians
(unique clips, @30 fps):

| Phase | n | Median |
|---|---|---|
| Anticipation (`Attack*_Start`) | 80 | **30f** (1.00 s) |
| Strike (`Attack*_Middle`) | 24 | **18f** (0.60 s) |
| Recovery (`Attack*_End`) | 73 | **38f** (1.27 s) |
| Enemy hit reaction (`*_Hit`) | 53 | 54f |
| Idle (`*_Idle`) | 78 | 40f |

Recovery is the longest phase — longer than the wind-up.
Weight comes from duration, not speed. Spectacle is
dressing fired from Timelines (≈10 particle instances per
clip instance on the character side), never a substitute
for the phase grammar.

**Spine portrait / interaction grammar.** 34 Spine 4.2.20
skeletons, 127 animations: 63 are 0-second expression
**poses** (held by the dialogue system) and 64 are timed
(0.6–5.33 s). Idle loops run **2.67–3.33 s**. Faces are
swaps, colour, and bone micro-motion — **zero deform
timelines in the whole set**; the nuance channels are slot
colour (112 animations) and attachment swaps (59).
Grammar-timed expression transitions, measured on the
source's most-acted portrait (CLARE_101) and applied as
the project's transition bands: **settle 32f / peak 16f /
settle-after 24f** (@24 fps in the MoonDeep application;
0.6–1.33 s scale in the source), plus the **emphasis
pulse** — the signature beat is a pulse, not a plateau:
the blush slot steps alpha 0 → 1 inside a 0.4–0.6 s window
within the transition and back to 0, with a matching
scale pulse, the animation returning to neutral.

**Admitted project application.** MoonDeep's admitted idle
loops are **72f = 3.0 s**, inside the measured 2.67–3.33 s
band (EMULATION-RESTAGE §1.4); the emulation restage's
gate G-EMU-T proves the timed-transition bands separate
the grammar application from the 12f interim baseline,
which FAILs all three bands (measured 11.8f).

## 17. Multi-character scene verdict checklist (ANIMACT fold, 2026-12-11)

Landed 2026-12-11.
Gate artifact: `references/CHECKLIST-MULTI-CHARACTER-ANIMACT.md`.

The ANIMACT capability taxonomy (arXiv:2612.13992 — 14
overall criteria + 8 targeted probes, extracted firsthand
from the paper's Tables 5/6) rewritten as a project verdict
checklist for scenes with two or more characters: fourteen
scene criteria scored per entity (per cast member, prop,
scripted action, interaction edge) plus the eight probes,
run when a scene's SHOULD statement is built to stress that
capability. Taxonomy only — no ANIMACT data or assets; the
criteria are project-worded with the paper cited per line.

The fold is not a transcription. ANIMACT judges *generated*
video; project verdicts judge authored spec data, so the
checklist carries a transfer mark per line: criteria whose
failure class cannot occur in a deterministic render are
named and **not scored** (setting stability; a prop's
colour/material/morph drift; the melt/smear appearance
kind), appearance/continuity lines are re-grounded as spec-
error checks, and the look-alike/twin probes score only
scenes that field confusable characters by design. The
comparison ground is the SHOULD statement (its beat list is
the action list, its contacts the interaction edges) plus
each character's identity lock. Consumer: the verdict pack,
`an external guide` gate 9 — a clean pack requires
every applicable line at PASS, PARTIAL counting against it,
per the source's own clean-pass rule.
