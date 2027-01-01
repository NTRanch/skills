---
name: game-nsfw-production-enforce-corrections
description: >-
  Turn a repeated NSFW production failure into an enforcement, not
  another lesson paragraph: mine lane records and Owner verdicts for
  mistake classes (a class counts at two occurrences), fix each class
  at the highest layer of the NSFW enforcement stack that can hold it
  — frozen-spec schema field, bespoke/gate validator, verdict-battery
  criterion, owning-skill checklist, prose last — and prove every new
  check fails on a real past artefact before it counts. Trigger when
  an NSFW scene, face, voice, or build fails the same way twice, when
  the Owner rejects two deliveries for the same shape of defect, or
  when a cure lane closes with a lesson nobody enforced. Do not use for a one-off incident or a code-lane software bug — a class counts at two occurrences, and fleet code classes belong to the SFW correct adaptation's stack.
compatibility: Requires the estate workspace on hatch — the NSFW lane records, verdict records, and gate reports the class is mined from, and the owning skill or validator tree the enforcement lands in.
metadata:
  domain: game-development
  content_label: adult
  category: animation-motion
---

# NSFW Correct — a repeated failure becomes a check, not a paragraph

Provenance: derived 2026-12-17 from the `correct` skill in Lauren
Tan's pstack (MIT, Copyright (c) 2026 Lauren Tan; cursor/plugins),
re-authored onto the NSFW production enforcement stack under the
Owner's 2026-12-17 derivation ruling. The baseline pushes code
mistakes into types, lints, and tests; the estate's NSFW failures
live in a different stack — spec schemas, bespoke validators, verdict
batteries — and until this skill they accumulated as prose lessons
in sealed records, where the next lane could (and did) repeat them.

## 1. Plain-English version

Prima's two production scenes were rejected on 2026-12-17 for defects
the records had already named in weaker form: specs that scoped only
the arms, and audio arcs with no dynamic range. Both lessons existed
as prose before the renders burned hours proving them again. This
skill is the loop that closes that hole on the NSFW side: when a
failure class repeats, it stops being a lesson and becomes the
highest mechanical enforcement that can hold it — a required schema
field, a validator, a verdict criterion — proven against the actual
artefact that failed.

## 2. Intake — what counts as a class

Mine: Owner eye/ear verdicts, lane records, cure records, and gate
reports across NSFW production (scenes, faces, voice, generation,
mechanics). A **mistake class** is a defect *shape*, not an incident:
it counts at **two occurrences** (two scenes, two titles, or one
incident plus a named gap in an earlier record that predicted it).
One-off accidents are fixed in their lane and never enter this loop.

Standing classes of record at derivation time, each already at two
occurrences or incident-plus-prediction:

- **Spec-scope omission** — a frozen spec enumerates the channels the
  direction named and silently leaves the rest constant (Prima
  spec-v1/v2: arms only; predicted by every earlier arm-only QA clip).
- **Arc flatness** — a performance arc assembled from static stems
  with no dynamic-range target (Prima take-1 arcs at 1.41× against a
  5–7× source; gap G-1 named in the sound record before delivery).
- **Framing divergence under deformation** — a skinning cure moves
  mass and the scene's framing silently changes character (Prima
  scene 2's train; the re-base stills showed it, no gate owned it).
- **Assumed-seat generation** — a generation lane launches against a
  model/runtime/seat it never verified present (the audio cure's
  three absent legs; the November pins were never recorded).

## 3. The NSFW enforcement stack (highest first)

Fix each class at the highest layer that can hold it:

1. **Frozen-spec schema.** A required field or enumerated set in the
   spec format itself, so an under-scoped spec *cannot freeze*.
   (Spec-scope omission → the spec must enumerate every body-region
   channel with a keyed curve or an explicit `constant: <reason>`;
   silence is a freeze failure.)
2. **Validator / gate script.** A bespoke check or a measured gate
   the artefact must pass: per-region flow-census bands against the
   source, per-segment RMS bands against the performance sheet,
   probe-still review before any full render (framing divergence →
   the probe gate, not the delivered file).
3. **Verdict battery.** A new criterion in the standing verdict sets
   (the 17-criterion intimate-scene verdict, the face plausibility /
   face-state gates), with a planted control proving the criterion
   can fail.
4. **Owning-skill checklist.** A step in the workflow skill that
   produces the artefact (e.g. seat verification in
   `game-nsfw-sfx-voice-ftune` §4).
5. **Prose lesson.** Last resort, and labelled as such in the table:
   a prose rule is a known-weak enforcement, kept only when no higher
   layer can hold the class yet, with the intended layer named.

## 4. Proof discipline

- **Fail-on-the-past proof.** Every new check must be run against a
  real artefact that carried the defect and must FAIL it: spec-v1/v2
  against the schema field, take-1 arcs against the RMS bands, the
  scene-2 re-base stills against the probe gate. A check that passes
  the defective artefact is not an enforcement; it is a decoration,
  and the class stays open.
- **Rule↔enforcer table.** Each closed class is recorded with its
  rule, its enforcer (file/tool/gate of record), and its fail-proof
  artefact. The table lives in the lane record that closes the class
  and is cited by the owning skill.
- **No silent weakening.** Moving a class *down* the stack (a gate
  becomes a checklist line) is a decision, recorded with its reason —
  never an edit.
- **§3, canon, and identity classes are Owner-layer.** A repeated
  failure whose fix would change a §3 posture, canon, or the identity
  lock is escalated, not enforced by a lane.

## 5. Boundaries

- This skill governs NSFW *production* failure classes. Code-lane
  mistake classes (fleet software) belong to the SFW `correct`
  adaptation's stack — types, lints, CI — not this one; a class that
  spans both is split at the boundary, each half enforced in its own
  stack.
- Enforcement never rewrites history: the records that carried the
  original failures keep them, with the rule-13 invalidation pointing
  at the closing record, per estate record discipline.
- A class is closed by its enforcement's fail-proof, not by the
  passage of time or by a lane's say-so.

## Guardrails

- Preconditions: the failure class is evidenced at two occurrences (or one incident plus a named earlier prediction), each occurrence cited to its record.
- Forbidden: closing a class with prose alone where a mechanical layer can hold it; rewriting the history records that carried the failures; counting a new check that has not failed on a real past artefact.
- Stop conditions: the class cannot be evidenced at two occurrences, or no enforcement layer can hold it — it is recorded as an open class, not enforced by assertion.
- Owner escalation: accepting a residual class as prose-only, or retiring a standing class of record, is the Owner's act.

## Outputs

- Artefacts and homes: the enforcement itself (schema field, validator, verdict-battery criterion, or owning-skill checklist entry) in its owning tree, with the fail-proof run against the real past artefact that exposed the class.
- Verification: the new check fails on the past artefact and passes on the cured artefact — both runs recorded; a check without its fail-proof does not count.
- Failure output: a class whose enforcement cannot be proven is recorded open with its occurrences — it is not called closed.
