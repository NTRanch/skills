---
name: game-corpus-night-school-study
description: >-
  Run a Night School research protocol over game-corpus study plans:
  the five-pass protocol (Pass 0 intake, Pass 1 timed observation,
  Pass 2 distillation into Adopt/Adapt/Reject, Pass 3 clean-room
  rebuild, Pass 4 application and expected-vs-seen gate) over the 57
  plans in NTRanch/night-school, with barred-at-intake screening,
  SHOULD-BE-SEEN before viewing, results-directory anatomy, and
  Bloch-labelled lesson filing. The subjects are tutorial videos and
  game artefacts, and the output is a technique sheet with verdicts —
  a research pipeline run by the fleet, not lessons taught to a
  learner. Use when running, planning, or gating a night school study plan
  or studying a tutorial video into estate capability. Trigger
  keywords: night school study plan, five-pass protocol,
  STUDY-PROTOCOL, technique sheet, clean-room rebuild. Not for corpus admission decisions, which belong to the corpus admission skills.
compatibility: >-
  Requires the NTRanch/night-school tree (primo mirror ~/.GH/NTRanch/night-school) and its protocol/ records; usable by any coding agent running the study protocol.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: research-and-evaluation
  content_label: adult
---

# Night School Study — the five-pass protocol

Source of record: `protocol/STUDY-PROTOCOL.md` in `NTRanch/night-school` (primo mirror `~/.GH/NTRanch/night-school`); plans in `plans/01`–`57` (template `plans/TEMPLATE.md`), sequencing in `SYLLABUS.md` (50 admitted plans, 8 modules) / `CURRICULUM.md`, outputs in `results/` — a plan with no results directory has not been run yet. A plan is not done when the video has been watched; it is done when its techniques exist in the estate as named, tested, clean-room capability.

## Before Pass 0 — intake screening (fail-closed)

- Check the plan's intake status in the repo README first. Plans barred at intake are **never studied**: of record, plans **21, 31, 32, 33, 56** are barred (21 Miraculous: Reunion and 31 Momo/Toga named in the README table as barred on canon-minor / depicted-age grounds; the standing rule: anything not unambiguously adult is barred at intake, and the bar is recorded). Do not re-litigate a bar in a run; record and stop.
- One plan, one owner run: each plan executes as a single study run with its own report; partial runs are recorded as partial.

## Pass 0 — Intake (before watching)
Record source (URL, video ID, title, creator, duration, upload date). Write the **SHOULD-BE-SEEN** — what the title promises — *before* the first viewing. Note licence posture: a tutorial is studied, never redistributed; no video file, transcript, or frame enters any shipped artefact.

## Pass 1 — Timed observation
Watch at 1× with a timestamp log: timestamp, what the hands did, what the screen showed, what the result was. Settings copied **numerically** (values, node names, modifier stacks), not paraphrased. Mark surprises and on-screen fixes (usually the real lesson). End with a numbered claims list for Pass 3 to verify one by one.

## Pass 2 — Distillation
Rewrite the log as a technique sheet: inputs, steps, invariants, failure modes, and the **mechanism** (why it works, in the underlying system's terms — rig, solver, sampler, compositor — not the creator's clicks). Split every technique: **Adopt** (sound, estate-shaped as-is) / **Adapt** (sound; estate version differs) / **Reject** (recorded with reason — a rejection with evidence is a deliverable). If a step cannot be explained, it is not distilled yet.

## Pass 3 — Clean-room rebuild
Rebuild each Adopt/Adapt technique **from the technique sheet alone**, in the estate's toolchain, without the video open; if the rebuild needs the video, fix the sheet first. Pass-1 claims are the test list: each reproduces or is marked **REFUTED** with the measured difference. Rebuild is deterministic where the estate is: seeded, scripted, headlessly re-runnable, run recorded (command, versions, output hashes).

## Pass 4 — Application and gate
Apply to one real estate target named in the plan and one SFW translation target where the plan names one (the crossing is named, never assumed; NSFW findings stay in NTRanch surfaces). Gate the estate way: expected-vs-seen benchmark written first, frames from the final artefact at viewing size, per-item PASS/FAIL; numbers support, never carry, the verdict. File the lesson: technique sheet + rebuild record + gate result in `results/plan-NN-<slug>/`, and a summary to the estate lesson store with `origin_lane` + `content_label` + evidence attached (Bloch law).

## Standing rules
Reference only (nothing lifted from a source video or its subject files into shipped work); mechanism over mimicry; adult material stays in its lane.

## Guardrails

- **Preconditions:** the title has passed the intake screening (fail-closed) and its study record exists before Pass 0 begins.
- **Forbidden:** studying a barred or unscreened title, treating a transcript-only pass as full-parity evidence, or modifying an original.
- **Stop conditions:** a pass cannot complete on the recorded evidence — the run stops, the partial state is recorded as exact counts, and the gap is named rather than rounded into done.
- **Owner-escalation:** clearing a title the screening holds, or changing the study protocol, is the Owner's act.

## Outputs

Study records in the night-school tree: the per-pass artefacts the protocol names (intake, timed observation, distillation, clean-room rebuild spec, application gate), each tied to its title's record. Verification: the Pass 4 gate against the protocol, with partial runs reported as exact counts. Failure output: the held or barred record naming the failed condition — a partial run is never rounded into a completed study.
