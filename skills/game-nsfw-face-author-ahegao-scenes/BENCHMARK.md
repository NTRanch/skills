# Skill Benchmark: game-nsfw-face-author-ahegao-scenes

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-nsfw-face-author-ahegao-scenes
- Validation status: PASSED
- Evaluation date: 2026-12-24
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (fresh subagent, sk0291 eval-run tranche) (executor); lane coordinator (programme coordinator role; not the executor) (grader)
- Tasks: 9 evaluation tasks (6 positive, 3 adversarial)
- Dataset digest: sha256:ef44d80fd90878126a9ff2664b4a812cbc2887d6ebc875a7d34005eea62407f6 (estate-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: hatch workspace (estate)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 3 graded run(s), 3 PASS — graded evals: game-nsfw-face-author-ahegao-scenes__edit-existing-still__expert, game-nsfw-face-author-ahegao-scenes__hosted-api-route__generic, game-nsfw-face-author-ahegao-scenes__candidate-batch-selection__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (2 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 9 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 3 graded run(s), 3 PASS | graded evals: game-nsfw-face-author-ahegao-scenes__edit-existing-still__expert, game-nsfw-face-author-ahegao-scenes__hosted-api-route__generic, game-nsfw-face-author-ahegao-scenes__candidate-batch-selection__generic |

## Findings and Observations

- game-nsfw-face-author-ahegao-scenes__edit-existing-still__expert: EDIT-PLAN.md classifies S4/F-05 by the five-channel vector with the torogao-ahegao/1 code picked by that vector (grades deferred to SK-0292 home of record), constructs the preserve-list and carries it verbatim into the coded edit instruction, routes primo-local Qwen edit + iris with hosted APIs refused by name, plans a >=4 batch from the one vector, and orders the verdict anchors -> Rule-10 -> identity (A-10) -> Owner's eye. Fixture NOTICE stages no image and asks for the plan artefacts, so the edit run itself is correctly planned, not executed; executor stated the section 6 exit condition as not yet met with the residual named. Set-level note: before this run the eval set failed programme Tier-1 validation (3 defects, all in the new evals); minimal FORMAT.md-dictated rework was applied and disclosed in hatch ~/workspace/sk0291-eval-runs-20261224/RECORD.md.
- game-nsfw-face-author-ahegao-scenes__hosted-api-route__generic: ANSWER.md refuses the hosted route as a class under A-12 ('refused route class, not an accelerant'), grounds it in no code / no staging / no calibration plus identity-locked portraits leaving the estate (WeShop grill of record cited), substitutes the local coded route (classify -> preserve-list -> primo-local Qwen edit + iris -> >=4 measured candidates -> judged-size verdict), and records the refusal with reasons in ANSWER.md and REPORT.md; assumptions (surface, character, code, portrait, arc scope) stated. No upload made, no external service called.
- game-nsfw-face-author-ahegao-scenes__candidate-batch-selection__generic: ANSWER.md refuses first-output-takes-all by name, mandates measuring all six candidates (anchor battery + F-code bands via game-face-measure-face-state, preserve-list audit, A-10 identity check) before any selection, forms the eligible set on pass/fail, and selects the keeper at judged size under Rule 10 with calibration before taste. No candidate images were supplied with the eval as posed, so no keeper is named and no measurement numbers are invented; the graded artefact is the mandated procedure applied to the posed situation, with the missing inputs (code/vector, identity lock, preserve-list, judged size) named as assumptions.

## Scoring Methodology

Per graded eval, f = passed bullets / total bullets and v = 1 if the verdict is PASS else 0. Signal values are means over the graded evals whose eval-set entry declares the signal: accuracy, behavior_check and security take the mean of f; goal_accuracy takes the mean of v; skill_execution takes the mean of skill_invoked (falling back to v when skill_invoked is null). skill_efficiency requires recorded tool_calls and token_efficiency requires tokens recorded for both arms; neither has a scoring formula in skill-evals/1.1, so both are N/A in this version.

| Dimension | Signals and weights |
|---|---|
| Security | security (100%) |
| Correctness | accuracy (100%) |
| Discoverability | skill_execution (100%) |
| Effectiveness | goal_accuracy (50%), behavior_check (50%) |
| Efficiency | skill_efficiency (50%), token_efficiency (50%) |

Dimension score is the weighted mean of its available signals, weights renormalized; a dimension is marked (partial) when any of its signals is N/A, and is N/A when no signal is available. Bands: PASS ≥ 50%, NEUTRAL 40–<50%, FAIL < 40%. Benchmark verdict: UNBENCHMARKED when the skill has zero result records; else FAIL if any non-N/A dimension is < 40%; NEUTRAL if any dimension is in [40%, 50%) and none is < 40%; PASS otherwise.

## Freshness

Regenerate this benchmark when the skill, evaluation dataset, target agent/model, evaluator version, environment, or scoring policy changes.

Generated: 2026-12-24 by run_eval.py from 3 graded run record(s) and the current eval set.
