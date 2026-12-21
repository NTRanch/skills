# Dispatch brief template — Strobe intake screening worker

Profile: the workstation `~/.claude/strobe-intake-settings.json`.
Pre-stage into the workdir BEFORE dispatch (Breaks #1+#2):
this skill's `references/inventory.sh`, `references/inspect.py`,
`references/inspect.sh`, and the current
`~/strobe-trials/VERDICTS.md` from the workstation.

---

BRIEF — screen the new Strobe trials arrivals listed below.

Workdir: <the workstation workdir>. Inputs pre-staged: inventory.sh,
inspect.py, inspect.sh, VERDICTS.md (the running record —
match its format and verdict scale exactly).

Arrivals (in the workstation `~/strobe-trials/inbox/`):
<one path per line>

For each arrival, in this order:
1. Run inventory.sh scoped to the arrival; record sizes,
   file census, model files, license/readme files.
2. Read any license/terms IN FULL (pdftotext for PDFs).
   Quote the operative grant + every condition. No license
   file = ceiling REFERENCE-ONLY, say so and move on.
3. Technical inspection via inspect.sh for model files
   (skip .blend files that a prior round already recorded
   as loader-crashing; for NEW .blend files, one headless
   open attempt with stderr captured — a crash is a result,
   record exit code and STOP on that file).
4. Draft verdicts appended to the workdir VERDICTS-draft.md
   in the standing format: name, evidence (counts, license
   quotes, sha256 for loose model files), verdict, staging
   recommendation.

Rules: never enable Blender script auto-execution; never
run any executable found in a pack; never stage into
screened/ (that is the assistant's step after the gate); FitGirl-
marked packs (fitgirl-bins.md5, QuickSFV, fg-*.bin) are
NOT PROCESSED — list them and stop.

Report: files inspected, verdicts drafted, any crash or
anomaly with its exact evidence. Numbers from tool output
only — one fabricated count fails the run.
