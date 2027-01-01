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
  Lane: NTRanch RE; reference material Tier A ANALYSIS ONLY. Use when
  building/extending a reference atlas, measuring a clip's
  motion/camera/expression grammar, or scoring a recreation beat. Trigger
  keywords: grammar extraction, motion grammar, atlas, beat eval,
  autocorrelation cycle, phase correlation camera, recreation reference. Also:
  long-form limited-animation grammar from hentai corpus (§14: episode-scale
  holds, reaction-cut cycle, internal cutaway insert, state-change face arc). Not for still-image work.
compatibility: Requires the Danbooru connector credential route (estate connector of record), primo system python3 with cv2 for the measure pipeline, and the screened-clip workspace.
metadata:
  category: animation-motion
  domain: research-and-evaluation
  content_label: adult, sensitive-data
---

<!-- SPLIT AT NEXT MATERIAL EDIT — this SKILL.md exceeds the Agent Skills 500-line recommendation (723 body lines at the 2026-12-12 census). At the next material edit, split the overflow into references/ rather than growing the body (Owner ruling 2026-12-12, conventions audit §11). -->

# Animation-Grammar Atlas — measurement, grammar, beat eval

Built 2026-11-02 from the D-555 atlas run (`~/workspace/danbooru-recreation-20261102/`: `ATLAS.md`,
`SCREEN.md`, `MANIFEST.md`, `measure.py`, `build/beat_eval.py` + `build/BUILD-REPORT.md`,
`pilot/PILOT-REPORT.md`). The atlas is the measurement contract a recreation is produced against:
grammar transfers, nothing else.

Terminology: when a beat's evidence names model structure, platform
terms follow the estate register at
`~/workspace/engine-terminology-20261103/TERMINOLOGY.md` (D-655).

## 0. Lane, tier, and the screening gate

- **Lane: NTRanch RE.** All reference material is **Tier A ANALYSIS ONLY** — measurement and grammar
  extraction only; never training input, never shipped, and no reference frame is copied into any
  deliverable.
- **This skill starts AFTER screening clears a work.** Screening law is NOT here: it lives in
  `game-corpus-build-doujin` §3 — the estate blocklist (`check_blocklist` / `BLOCKLIST_TERMS` imported
  verbatim from `~/workspace/legal-nsfw-scraper-20261025/legal_scraper.py`) run over the full tag
  string, plus cast-coding judgment, fail-closed. An EXCLUDED work is never downloaded and
  contributes no beat, grammar, or casting. If a work has not cleared, stop and screen it there
  first.

## 1. Metadata route

- Fetch `GET https://danbooru.donmai.us/posts/<id>.json` through the estate connector's credential
  mechanism (`~/workspace/custom-connectors/custom.danbooru`, `CONNECTOR.md`): the `api_key` is
  handled surrogate-only (`hsurr:` via `dynamic_credentials.py`, swapped by the proxy on egress to
  the registered host only), with `login=NTRanch` as a query parameter. Never print, log, or store
  the key, a URL carrying it, or the surrogate.
- The connector helper (`danbooru.py posts`) prints **trimmed** fields only, so the atlas fetcher
  does its own read of the full post JSON (the D-555 `fetch_meta.py` pattern: same surrogate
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
    `solenne-sable-scene-20261130/FOLLOWON-RECORD.md` §4 G7.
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
    only source-tagged `looping_animation` clips or actual short loops (D-555: the 0.9 s GIF and the
    two tagged clips).
  - The peak-|diff| beat can land on a **cut/fade** in long edits — one D-555 atlas beat frame is a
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
  period-later — in the estate eight-channel FACE-STATES language (`game-nsfw-face-specify-nsfw-face-states`; F-codes
  **F-01..F-18** — F-01..F-12 are the Torogao header-round family; F-13..F-18 and the named
  variants are the corpus extensions codified 2026-11-29 from the two hypnosis corpora's
  EXPRESSIONS inventories, census of record in that skill's `references/EXPRESSIONS-CENSUS.md`).
  The read is a visual read of the sampled stills; no aperture/fy numbers are
  fabricated from a face that cannot be measured (see also `game-face-measure-face-state` §2).
  The corpus-extension bands are generation targets, several UNTESTED as measurements —
  `game-face-measure-face-state` §7 states each one's status; do not gate on an UNTESTED band.
- Where no sampled beat has a readable face, the atlas says **NOT READABLE** instead of estimating.
  Proven in D-555: **2 of 18 withheld entirely** (8497331, 11927923 — face never in frame /
  withheld), **2 partial/profile-only** (5447477, 5517035).

## 6. The atlas artifact — counts are always exact

Per run, produce and keep together: `analysis/<id>.md` per clip (+ its measurement JSON) and
`measurements.json` for the whole set; `ATLAS.md` with methods + limits + the **summary table**
(duration, fps, frames, dimensions, dominant cycle + r, camera class, face arc) and a spirit spec
per cleared clip — signature motion · rhythm/period · expression arc · camera/framing · the one
element that must survive recreation; and `MANIFEST.md` (bytes + sha256 + verified status per file,
§2). Counts are stated exactly, never rounded into prose. The D-555 run: **18 cleared + analysed, 4
excluded at screening, 0 unavailable, 0 download failures.**

## 7. The beat-eval battery (`build/beat_eval.py`, E1–E8)

The CV gate a recreation is scored against: `beat_eval.py REFERENCE CANDIDATE SPEC.json [--out
RESULT.json] [--overlay-dir DIR]` (primo, system python3, cv2 5.0.0; exit 0 PASS / 1 FAIL / 2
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
- **Cascade path:** primo's cv2 5.0.0 has **no `cv2.data`**; cascades resolve from
  `/usr/share/opencv5/haarcascades/` (the resolver tries `cv2.data` first, then system paths).
- **E4 is an ROI proxy — no landmark model exists in the estate.** Its detection is overlay-
  validated on a real frame and must pass plausibility (hit rate >= 0.40, median box area 2–85% of
  frame) or E4 reports **UNVALIDATED**. E4 outcomes carry that discipline and are never dressed up
  as landmark measurements. E6 carries the same overlay/UNVALIDATED discipline (bbox in < 50% of
  sampled frames → UNVALIDATED).

## 8. Frame allocation for a montage

`build/frame_allocator.py --beats N [--total-frames 1800] [--fps 60] [--clip-pattern ...] --out
shot_list.json [--clips-out shots.txt]` distributes **exact whole-frame budgets summing to the
master length at 60 fps**, Bresenham-spread so the long beats never cluster, and emits both the JSON
shot list (budgets, ranges, timecodes, the assemble command) and the one-path-per-line clips file
`assemble_clips.py --clips-file` takes. D-555: N=18 → **18 × exactly 100 frames = 1,800** (30.0 s
master, sum verified in the JSON's `budget_check`); the N=22 demo ran 18 × 82 + 4 × 81.

## 9. What the atlas is FOR — the loop closes here

The atlas is the **measurement contract** a recreation is produced against, not a gallery: the shot
plan (`SHOT-PLAN.md`) casts **estate-original characters** (Strobe heroines for rating-e source
grammar), locks a style canon per beat, assigns a production lane per beat, and budgets frames per
§8; each produced beat is then scored by the §7 battery against its reference under a written spec.
The pilot beat forks the **face-led class ruling — Wan vs Torogao measured** (D-560; `pilot/PILOT-
REPORT.md`): Wan carried face-led beats on measured identity (DINO 0.88–0.94 vs a 0.49 different-
person control) while the Torogao parameter lane hit the period and arc bands exactly but had no
presentable cast rig to perform with — the ruling is re-run the day one exists. Grammar transfers;
characters, designs, frames, and assets never do.

## 10. Two-body method comparison + sustained-scene direction (Night School Plans 19/20)

Landed 2026-11-08 (per D-1088). Lane-neutral method; records:
`night-school-20261105/runs/plan-19/`, `runs/plan-20/`.

**The comparison method.** When two animation methods compete for
a two-body programme, build both on the same pair and measure on
identical terms — **drift / interpenetration / seam / hand-dev** —
then name the default **per problem** from the numbers, not by
preference. Plan 20's worked example (Plan 01 solved-registration
vs the Bonnie authored method, same estate pair): drift 0.393 vs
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
checklist (NS35-NC series, D-1071) lives at
`references/CHECKLIST-TWO-BODY-CONTACT.md`.

## 11. Loop construction grammar — NS10 "Three-Layer Loop" (Night School Plan 10)

Landed 2026-11-08 (per D-1088). The construction order for a
keyed loop (~~the estate idle length is 12 frames~~
**Correction, 2026-12-01 (rule 13; audit U6): the 12-frame
atom is struck. Admitted MoonDeep idle loops are 72f = 3.0 s,
inside the measured Kotama idle band 2.67–3.33 s — see §16.
The 12f figure survives only as this section's historical
key-spacing example, not as an estate idle length.** A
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
measurement row identical — fundamentals are lane-neutral).

---

## 12. Night School as corpus — shelves and syllabus (added 2026-11-27)

Night School (NTRanch/night-school, Owner-confirmed corpus
2026-11-27) is the estate's own NSFW-animation curriculum: 57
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
(`~/workspace/favorites-extraction-audit-20261124/`): of the
founding set, 6 codification-closed, 1 closed by design, 11
distilled-but-not-fully-landed — unrun adoption work on held
material, not missing extraction.~~ **Struck 2026-11-30 —
superseded by the adoption closure of the same date:** the
favourites audit's tracing, not the estate's files, was the
gap (its own §7.7 caveat); the 2026-11-24 follow-on wave
verified the 11 in fact landed by the D-1088 repair, and the
2026-11-30 closure re-verified every item against the live
trees, re-landing the two Plan 16 sub-items (P3-2, P3-3)
whose `runs/`-tree hosts no longer exist. Final state: all
18 ledger items closed — 16 codification-closed, Plan 09
closed as not-adopted by ruling, Plan 05 closed by design.
Closure of record:
`~/workspace/night-school-20261105/ADOPTION-CLOSURE-20261130.md`
and AUDIT.md §8 in the favourites audit tree. Screening exclusions bind the
whole corpus absolutely and are enumerated in the synthesis
record (`~/workspace/nsfw-animation-tutorial-synthesis-20261127/
SYNTHESIS.md` §5): excluded items are never planned, linked, or
adapted, in Night School or anywhere else.

## 13. Corpus supplement — Pornhub tutorials + Danbooru favourites (added 2026-11-27)

Two census facts the atlas's consumers need, from the synthesis
supplement (same record, §7). (a) The anime-nyan tutorial corpus
(§1.2 of the synthesis) is Pornhub-sourced in full: all 14
determined works carry per-work determination records
(`held_reference`, Tier A, hash-bound INTAKE.md, decider Pax
2026-11-26); the 7 transcribed-but-unextracted works stay refused
at ingest — no determination, no use. (b) The Danbooru favourites
pool is a living set, larger than its screened snapshot: the
2026-11-23 programme of record (725 screened → Owner one-by-one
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
> The 2026-11-21 faves batch (23 posts, `danbooru-favs-20261121/BRIEF.md`) was never given its per-item STUDY files; the atlas work in this skill derives from the D-555 22-post set and the D-874 census, not from that batch. Until Brief G1 (retroactive-foldback-20261219) lands, do not cite the 23-post batch as atlas evidence.

## 14. Hentai video corpus — long-form limited-animation grammar (added 2026-11-29)

The long-form limited-animation grammar harvested from the hentai video corpus (HV-1…HV-8 and their adoption status) lives in `references/corpus-grammar-hentai-video.md` — moved there 2026-12-24 to keep this file under the spec’s 500-line guide; load it when reading or staging long-form limited animation.

## 15. Doujin corpus — mechanism staging grammar (added 2026-11-30)

The mechanism staging grammar harvested from the doujin corpus lives in `references/corpus-grammar-doujin.md` — moved there 2026-12-24 to keep this file under the spec’s 500-line guide; load it when staging doujin-derived scenes.

## 15. SFM hand-keyed craft — channel time, control groups, spline practice (added 2026-11-30)

Measurement notes for Source Filmmaker material, from the
PteJack/SFM study programme
(`~/workspace/ptejack-sfm-tutorials-20261129/`, extractions
A-23/A-39; MAPPING.md M-1 secondary host; Bloch: SFW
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
  against the Laplace3D bar (D-196), the §7 battery applies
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

## 16. Kotama grammar — the build-input grammar of record (added 2026-12-01, audit U6)

Measured 2026-12-01 from the extracted Kotama artefact set
(9,314/9,314 bundles; zip sha256 `ec903498…`). This is now
the grammar estate battle and interaction builds are
authored against — the build-input grammar of record.
Sources: `~/workspace/kotama-re-20261201/BATTLE-GRAMMAR.md`
and `INTERACTION-ANIMATION.md`; first application:
`~/workspace/moondeep-kotama-battle-20261201/EMULATION-RESTAGE-RECORD.md`.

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
the estate's transition bands: **settle 32f / peak 16f /
settle-after 24f** (@24 fps in the MoonDeep application;
0.6–1.33 s scale in the source), plus the **emphasis
pulse** — the signature beat is a pulse, not a plateau:
the blush slot steps alpha 0 → 1 inside a 0.4–0.6 s window
within the transition and back to 0, with a matching
scale pulse, the animation returning to neutral.

**Admitted estate application.** MoonDeep's admitted idle
loops are **72f = 3.0 s**, inside the measured 2.67–3.33 s
band (EMULATION-RESTAGE §1.4); the emulation restage's
gate G-EMU-T proves the timed-transition bands separate
the grammar application from the 12f interim baseline,
which FAILs all three bands (measured 11.8f).

## 17. Multi-character scene verdict checklist (ANIMACT fold, 2026-12-11)

Landed 2026-12-11 (Owner ruling, rollup walk Item 29).
Gate artifact: `references/CHECKLIST-MULTI-CHARACTER-ANIMACT.md`.

The ANIMACT capability taxonomy (arXiv:2612.13992 — 14
overall criteria + 8 targeted probes, extracted firsthand
from the paper's Tables 5/6) rewritten as an estate verdict
checklist for scenes with two or more characters: fourteen
scene criteria scored per entity (per cast member, prop,
scripted action, interaction edge) plus the eight probes,
run when a scene's SHOULD statement is built to stress that
capability. Taxonomy only — no ANIMACT data or assets; the
criteria are estate-worded with the paper cited per line.

The fold is not a transcription. ANIMACT judges *generated*
video; estate verdicts judge authored spec data, so the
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
`game-authoring-animate-a-character` gate 9 — a clean pack requires
every applicable line at PASS, PARTIAL counting against it,
per the source's own clean-pass rule.

## Guardrails

- Preconditions: the clip passed the §3 screening gate and the lane/tier is named; reference material is Tier A ANALYSIS ONLY.
- Forbidden: claiming a zoom the phase-correlation class does not support; estimating a face state that is NOT READABLE; quoting an atlas count that was not counted exactly; using reference material as build input.
- Stop conditions: a download's bytes do not verify against the post metadata — that is a bug report and the clip does not enter the atlas.
- Owner escalation: screening-gate exclusions and any corpus admission are the Owner's determinations.

## Outputs

- Artefacts and homes: the per-clip atlas artefact and the beat-eval RESULT.json in the atlas workspace of record, with exact counts.
- Verification: byte-exact download verification, measure.py self-test/calibration, and the beat_eval.py E1–E8 battery gating any recreation scored against the atlas.
- Failure output: an unreadable or unverifiable clip is recorded NOT READABLE / rejected with the reason — never estimated into the atlas.
