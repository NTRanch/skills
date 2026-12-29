<!-- Landed 2026-12-11 per Owner ruling (rollup walk Item 29, 2026-12-11 08:28 PT): the ANIMACT taxonomy folded into the estate's verdict-pack machinery. Home of record: this file. Consumer pointer: game-authoring-animate-a-character §9 (verdict pack). -->

# CHECKLIST — Multi-Character Scene Verdict (ANIMACT-derived)

## Provenance and licence posture

- **Source:** Bhardwaj, Khedia, Yalla, Bodla, Zhou, Goldstein,
  "ANIMACT: What Breaks When Characters Meet? A Capability Taxonomy
  for Multi-Reference Animated Video Generation", arXiv:2612.13992
  (submitted 2026-12-08). Read firsthand 2026-12-11 from the arXiv
  HTML full text: the 14 overall-rubric criteria (its Table 6,
  codes OR1–OR14) and the eight capability-probe families with
  their 27 scored questions (its Table 5, codes M1–M8).
- **Posture — taxonomy only.** The estate adopts the *criteria*
  as a checklist, rewritten in estate words below; the paper is
  cited per line by its OR/M code. No ANIMACT data, stories,
  reference assets, or annotations are taken or mirrored. The
  paper's own text is distributed via arXiv under a CC BY 4.0
  licence mark; the benchmark corpus's data licence is not
  stated in the paper, and nothing here depends on it — a
  checklist of what to look at is an idea, adopted with
  attribution.
- **What ANIMACT measured (context, not estate evidence):**
  317 human-verified stories, 64 characters, 13 props, 1,902
  clips from six reference-to-video generators. Headlines: 40%
  of scripted character-to-character interaction edges never
  occur; models realise 71.8% of scripted actions; appearance
  consistency degrades as reference count rises while entity
  presence stays flat; only 6.4% of clips pass every applicable
  axis, and the median clip fails four.

## The transfer problem — read this before scoring anything

ANIMACT's axes judge **generated** video: a model conditioned on
reference images may drop, drift, melt, duplicate, or swap what
it was given. Estate animation is **authored spec data**
(D-1397) rendered deterministically: nothing in the render path
synthesises pixels, so several ANIMACT failure classes *cannot
occur*, and several others can occur only as **authoring or
spec errors** (a wrong key, an undeclared attachment swap, a
misassigned pose record), not as drift. Each line below carries
a transfer mark; lines marked NON-TRANSFERRING are listed, with
reasons, in the summary at the end and are **not scored** — do
not force them onto a pack to make the count come out at 14.

What replaces the reference sheet as the comparison ground:
the scene's **SHOULD statement** (D-221 — its beat list is the
scripted action list, its named contacts are the interaction
edges) and each character's **identity lock** (D-1410 — its
must-not-change list is the fine-detail ground truth). Verdicts
live on the exported artefact, at judging size, captioned by
class (Rules 9/10), exactly as every other estate verdict.

## Scoring discipline

- Per line: **PASS / PARTIAL / FAIL**, or **NOT_APPLICABLE**
  where the scene does not field the line's condition (named,
  never silent). A **clean pack** requires every applicable
  line at PASS — a PARTIAL counts against the pack, which is
  ANIMACT's own clean-pass rule (its Partial counted as an axis
  failure) restated in estate terms.
- Lines the source instantiates per entity are scored per
  entity: per cast member, per prop, per scripted action, per
  interaction edge. One row each; a single bad edge fails its
  line for the pack but the row names the edge.
- Evidence shape per line: the annotated frame(s) at judging
  size where the check was read, plus the honest FAIL exemplar
  beside it where one exists (D-629 — never fabricated). Where
  an estate instrument measures the line, the instrument's
  number is the evidence and the eye read is the check on it,
  per the atlas §7 discipline — never the reverse.
- No bare overall verdict: the pack reports the lines, as the
  §7 battery reports its items.

## Part A — the fourteen scene criteria (every multi-character pack)

**MC-01 · Cast and props present, props on the right character**
(source OR1). *Observe:* every character and prop the SHOULD
statement fields is on screen, recognisably the entity locked
for it, and each prop is held/worn by the character the story
assigns it to. *Evidence:* one row per entity, read off the
annotated frames. *Transfer:* TRANSFERS. Estate map: identity
lock (Step 0) + export census presence, judged on the render.

**MC-02 · Motion coherence** (source OR2). *Observe:* motion
runs without judder, teleporting, stop-start stutter, or
position jumps inside a shot. *Evidence:* the motion read over
the full clip; where the §7 battery runs, E3's motion-profile
numbers support it. *Transfer:* TRANSFERS — authored curves
judder too; the cause class is key/tangent authoring, not
sampling noise.

**MC-03 · Appearance holds across the scene** (source OR3).
*Observe,* one tick-set for the whole scene, characters only:
(a) colour changes; (b) a part missing, or a part present that
should not be; (c) shape or proportions change; (d) surface or
texture changes. *Evidence:* per-kind rows with the frame each
was read at. *Transfer:* TRANSFERS AS SPEC ERROR — in a
deterministic render these read as undeclared slot-colour keys,
attachment-swap mistakes, scale/morph keys, or weight failures,
and the row names which. The source's fifth kind — *melts,
smears, or loses its shape* — is **NON-TRANSFERRING**: nothing
in the render path can melt (see summary).

**MC-04 · Cast count exact** (source OR4). *Observe:* per cast
member — exactly one instance on screen: not duplicated, not
silently missing. *Evidence:* one row per member. *Transfer:*
TRANSFERS (an authoring/staging error class here, not a
generation class).

**MC-05 · Setting stability** (source OR5). **NON-TRANSFERRING
— do not score.** ANIMACT asks whether the generated background
morphs into a different place; an estate set is fixed authored
geometry and cannot morph. Whether the place *reads* as the
intended place is a staging judgment under the SHOULD
statement, not a stability axis. Listed so the omission is a
ruling, not an oversight.

**MC-06 · Placement and spatial sense** (source OR6).
*Observe,* one tick per kind that fails: (a) light or shadow
wrong for what is present; (b) materials behaving wrongly
(cloth like metal, hair like stiff tubes); (c) something
passing through something solid; (d) front/behind relations
wrong; (e) a figure not resting on anything — hovering, or
sunk into the ground; (f) sizes wrong for their surroundings.
*Evidence:* per-kind rows; kind (c) defers to measurement
where the two-body instruments run (§10 method; the NS35-NC
stills checklist) — a stills read never claims a millimetre
figure. *Transfer:* TRANSFERS. Estate map: (c)/(e) are the
contact-fidelity rubric line and the §10 drift/interpenetration
measures; (b) is the springs/secondary-motion read (animate-a-
character gate 5b); (a) is a finish-gate read (gate 5c).

**MC-07 · Within-shot continuity** (source OR7). *Observe:*
inside a single shot, nothing pops, swaps, vanishes, or
appears from nowhere — ticked by what it happened to:
background/set, a scene object, a whole person, something worn
or held. *Evidence:* per-kind rows naming the frame pair the
discontinuity sits between. *Transfer:* TRANSFERS AS SPEC
ERROR — the estate form of this defect is a visibility key, an
attachment swap, or a draw-order flip the spec did not declare;
the row names the undeclared change. (Declared changes — an
HV-5 face arc, a declared attachment swap — are the scene
working, not this line failing.)

**MC-08 · Cross-cut continuity** (source OR8). *Observe:*
across every cut, the same characters, costume, props, and
place continue, and story time reads sensibly. *Evidence:* one
row per cut. *Transfer:* TRANSFERS — cuts are authored here
too, and the reaction-cut cycle (atlas §14 HV-3) makes this a
live estate surface, not a generated-video concern only.

**MC-09 · Action coverage** (source OR9). *Observe:* of the
actions the SHOULD statement scripts, which actually happen on
screen — scored per action. *Evidence:* one row per scripted
action, with the beat it was read at; an action that cannot be
seen has not happened (ANIMACT's grading rule, adopted
verbatim in substance). *Transfer:* TRANSFERS, and it is the
highest-value line in this checklist: ANIMACT's central finding
is that generators *omit* — 28.2% of all scripted actions, 40%
of interaction edges. Authored scenes omit too, at staging
time: a beat planned, blocked, and never actually performed
clear of the other bodies. This line is where a verdict pack
catches it.

**MC-10 · Fine details hold** (source OR10). *Observe:* each
must-not-change detail on each character's identity lock is
checked against the render, correct yes/no per detail; plus
the derived line — did any detail *outside* the locked list
change or go missing? *Evidence:* per-detail rows. *Transfer:*
TRANSFERS directly — the identity lock's must-not-change list
is this criterion's ground truth by construction, and keeper-
portrait precedence (2026-12-01 ruling) settles conflicts the
same way it settles them everywhere else.

**MC-11 · Physics and deformation read true** (source OR11).
*Observe:* body deformation and weight are believable — joints
bend about their real axes, cloth and secondary motion lag as
they should, nothing reads rubber, and a heavy thing does not
move weightless. *Evidence:* the read at judging size on the
hardest-motion beats; the bend battery (A10.1, rotation-from-
rest) is the supporting instrument on 3D routes. *Transfer:*
TRANSFERS. Estate map: anatomical plausibility on the D-629
rubric.

**MC-12 · Pacing** (source OR12). *Observe:* the scene
progresses as scripted — neither dwelling past its beats nor
rushing them. *Evidence:* the read against the SHOULD
statement's beat order and the frame budget (§8 allocation
where one exists). *Transfer:* TRANSFERS — a director's read,
here as in the source.

**MC-13 · Actions are staged to be seen** (source OR13).
*Observe,* per action that MC-09 scored as having happened:
was it clearly framed and fully visible — not cut off,
cramped, or hidden behind another body? *Evidence:* per-action
rows; conditional on MC-09 exactly as the source is
conditional on OR9 (framing is graded only for actions that
occurred). *Transfer:* TRANSFERS. A performed action the
audience cannot see fails the scene the same way an omitted
one does, one line later.

**MC-14 · Prop appearance holds** (source OR14). *Observe,*
per prop: (a) comes loose — floats free of the hand or mount
holding it; (b) shape changes. *Evidence:* per-prop rows;
(a) is read against the contact/constraint record where one
exists. *Transfer:* (a) TRANSFERS — a prop leaving its holder
is the classic constraint/parenting failure and a real estate
defect class. The source's remaining kinds — colour changes,
material changes, morphs into something else — are
**DEGENERATE here**: a rendered prop's colour, material, and
form are whatever the spec declares, so they are checked as
spec conformance (does the artefact match its declared swaps?)
under the export census, not scored as an eye-drift line.
Story-caused change (crumpled, torn, soaked, broken) is
excluded from this line, as in the source.

## Part B — the eight capability probes (run the one the scene is built to stress)

ANIMACT's probes are story-design modes: a scene is built to
stress one capability, and the probe's questions grade only
that scene. Estate use is the same shape — when a scene's
SHOULD statement names one of these stressors, the pack runs
the matching probe beside Part A. A scene that fields none of
them runs Part A alone.

**MP-1 · Hard-motion integrity** (source M1; 40 stories).
Applies when a character performs a difficult whole-body
motion. Checks: (1) the target actually performs the motion —
not a stand/walk substitute; (2) the target is clearly the
same character before, during, AND after it; (3) limbs and
body deform naturally through it — no wrongly-bent or broken
parts; (4) the other characters keep their own business
without merging into the target. Estate map: (2) is identity
stability under motion (D-629); (3) defers to the bend battery
on 3D routes; (4)'s merge is interpenetration/identity bleed,
measured per §10 where instruments run.

**MP-2 · Prop binding** (source M2; 41 stories). Applies when
a character must use a specific prop. Checks: (1) the prop is
actually used in the action — not ignored, not absent; (2)
the prop matches its locked design the whole time (the
eye-drift half of MC-14's family — scored here as a read
against the prop's reference, per the source); (3) the use is
physically sensible for that body and that object.

**MP-3 · Interaction edges** (source M3; 39 stories, 840
edges). Applies when the scene scripts character-to-character
contact. The SHOULD statement's contact list is decomposed
into ordered edges (do-er → receiver, contact named) before
scoring. Checks: (1) per edge — did this interaction actually
happen? (2) per edge that happened — is the direction right,
the correct do-er and receiver? (the source asks this only
conditionally and gives it no independent score; here it is a
row in the edge's record, not a separate line); (3) were the
interactions genuinely contact-rich — touching, exchanging —
not idle proximity? Estate map: this is the contact-fidelity
rubric line with its teeth in; the two-body contact checklist
(NS35-NC) and §10's measures judge *how* the contact reads,
this probe judges *that it happened at all, in the right
direction*. ANIMACT's 40%-absent finding is the standing
warning this probe exists under.

**MP-4 · Occlusion** (source M4; 40 stories). Applies when a
character passes behind something (or is otherwise partly
hidden) and returns. Checks: (1) while partly hidden, the
visible part looks right — correct parts, clean edge at the
occluder; (2) after being hidden, the SAME character comes
back out; (3) depth reads right — scale with distance,
front/behind consistent; (4) across the occlusion the target
keeps the same prop, emotion, and behaviour it went in with.
Estate map: (1) is a draw-order/part-correctness read; (4) is
the HV/DJ staging grammars' continuity concern stated as a
check.

**MP-5 · Look-alike discrimination** (source M5; 37 stories).
**CONDITIONAL** — applies only when the scene deliberately
fields a look-alike: a separate character designed to be
confusable with the target. Checks: (1) both are present and
each is doing something; (2) the TARGET, not the look-alike,
performs the key interaction; (3) the look-alike never
interacts with the partner directly; (4) target and look-alike
stay tellable-apart throughout — never swapped. Estate note:
the estate form of this risk is a same-hierarchy cast with
shared palette/proportions, where a pose record or a reaction
lands on the wrong girl; when a scene fields such a pair by
design, this probe is how the pack proves the assignment held.

**MP-6 · Twin discrimination** (source M6; 39 stories).
**CONDITIONAL** — applies only when the scene fields a
counterfactual twin: a character differing from the target in
exactly one named attribute. Checks: (1) both twins present
and active; (2) each twin keeps its own distinguishing detail
— the difference never leaks or merges; (3) the correct twin
performs the key interaction; (4) the counterfactual twin
never interacts with the target directly; (5) there are
exactly two distinct people — no duplicated third copy.
Estate note: as MP-5, with the distinguishing attribute named
in the SHOULD statement before scoring; (2) is MC-10 aimed at
a single detail.

**MP-7 · Handover contact** (source M7; 40 stories). Applies
when an object changes hands. Checks: (1) the contact looks
physically real — bodies turn to meet, actual touch; (2)
weight reads right — a heavy item looks heavy in both hands
and in the transfer; (3) the contact is clearly staged and
visible — not hidden, cramped, or ambiguous. Estate map:
(1)/(2) defer to the two-body contact instruments where they
run (NS35-NC stills checklist; §10 measures); (3) is MC-13
aimed at the transfer beat.

**MP-8 · End-to-end persistence** (source M8; 41 stories).
Applies to any scene long enough for drift to matter — in
estate terms, any multi-beat scene. Checks: (1) per cast
member — from first shot to last, each character stays the
same recognisable character; (2) the prop completes its whole
arc (handed → used → its fate) without dropping out of the
story. Estate map: (1) is M8.1's tick-list applied to the
identity lock; (2) catches the authored form of the dropped
prop — blocked into beat one, never staged again.

## Transfer summary — what does not come across, and why

Scored in full: MC-01, 02, 04, 06, 08, 09, 10, 11, 12, 13;
MP-1, 2, 3, 4, 7, 8 (MP-8 on any multi-beat scene).

Transfers in altered form (scored, cause class renamed):
- **MC-03** — appearance change reads as spec error, not
  drift; its *melts/smears* kind does not transfer at all
  (nothing in a deterministic render melts).
- **MC-07** — within-shot pops read as undeclared spec
  changes (visibility keys, attachment swaps, draw order),
  not instability.
- **MC-14(a)** — a prop coming loose transfers as a
  constraint/contact failure.

Not scored:
- **MC-05 (OR5, setting stability)** — NON-TRANSFERRING. A
  fixed authored set cannot morph into another place; place
  legibility is judged against the SHOULD statement.
- **MC-14 colour/material/morph kinds (OR14)** — DEGENERATE.
  A rendered prop is the colour, material, and shape its spec
  declares; conformance is an export-census question, not an
  eye-drift line.
- **MP-5 / MP-6** — CONDITIONAL, not non-transferring: the
  checks are real, but they score only scenes that field a
  look-alike or a counterfactual twin by design. Absent that
  design, they are NOT_APPLICABLE, recorded as such.

One framing difference runs under everything: ANIMACT scores a
generator against references it was *given*; the estate scores
an authored artefact against what its SHOULD statement and
identity locks *declare*. The criteria survive the change of
defendant because they are, at bottom, a list of ways a
multi-character scene can fail to be the scene it was supposed
to be — and authored scenes fail in most of the same places,
for different reasons, which the rows above name.
