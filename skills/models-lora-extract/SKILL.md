---
name: models-lora-extract
description: >-
  Extract a small LoRA from a trained LoRA stack member: for each MLP module,
  keep the smallest rank (floor 4, cap 8) whose cumulative
  squared-singular-value energy reaches the threshold (0.995 of record), and
  drop every attention module entirely — the TenStrip MLP-energy method,
  estate-side, measured on the estate's MiniMax-H3 LoRAs. Use when a pipeline wants a LoRA's MLP-borne
  character/motion seasoning without its attention behaviour, at a fraction of
  the size, and accepts the measured fidelity cost — or when asked to shrink,
  downrank, or make a LoRA stackable. Verification: three-arm render, frame
  metrics as diagnostics, Owner's eye as gate. Trigger keywords: MLP energy LoRA, extract a
  small LoRA from a full stack, energy downrank, resize_lora energy mode,
  attention-free LoRA patch, LoRA stackability. Do not use for full fine-tuning, for training a LoRA, or where attention behaviour must be kept — this extraction drops every attention module entirely, by design.
compatibility: Requires Python with safetensors access to the source LoRA stack, the estate study of record on hatch (~/workspace/mlp-energy-lora-study-20261214/), and a render route for the three-arm verification; source artefacts must be model_gate PASS before load.
metadata:
  origin_lane: mlp-energy-lora-study-20261214
  domain: art-and-media
  content_label: adult
---

# MLP-Energy LoRA Extraction

One job: turn a big trained LoRA into a small, attention-free patch
that keeps the LoRA's MLP-borne character — and prove, by render,
what the extraction kept and what it cost.

Banked 2026-12-14 under the Owner's ruling ("bank it as a reusable
extraction skill") from the method study of record:
`~/workspace/mlp-energy-lora-study-20261214/` (`STUDY.md`, including
the Owner's eye verdict appended 2026-12-14). The method is
TenStrip's, described on their MMH3 Sulphur3Eros model card and
cross-checked against kohya-ss/sd-scripts `networks/resize_lora.py`
(`index_sv_fro` / `rank_resize`); TenStrip's own weights were not
downloaded or used (their card states no licence). All study
artefacts are estate-held and were `model_gate.py` PASS before load.

## References index

Load this body first; open references on demand.

- `references/measured-results.md` — the study's full measured
  record: the regime (base, LoRAs, multipliers, render settings),
  the extraction table (sizes, capture, energy retained), the
  weight-space interference check, and the three-arm render metrics.
- `references/limits-and-verdict.md` — where the extraction loses
  (the unreachable 0.995 threshold at rank 8, the 49–57% total-energy
  retention, name-based category risk), the regime where the
  stackability benefit was NOT demonstrated numerically, what the
  extracts are already good for, and the Owner's eye verdict
  ("this works", 2026-12-14) as the usability ruling of record.
- `references/sample-reports/` — the study's own JSON reports,
  verbatim: `extract_turbo4.json` and `extract_s3cal.json`
  (per-module ranks and capture from `extract_energy.py`),
  `pair_orig.json` (the pair interference report).

## What the transform computes

For each targeted module, reconstruct the LoRA's weight update
ΔW = (alpha/rank)·up·down, take its SVD, and keep the smallest
number of leading components k whose cumulative squared-singular-value
energy reaches the threshold — energy = squared singular values =
squared Frobenius norm of ΔW; kohya's `index_sv_fro` returns the
smallest index where `cumsum(S²)/sum(S²) ≥ t²`. k is clamped to
[rank-floor, rank-cap]. The factors are re-emitted as
down′ = Vh[:k], up′ = U[:,:k]·S[:k], with the original scale absorbed
so alpha′ = k (alpha′/k = 1; at full rank the reconstruction is
exact). **The actual point of the method is the category filter:
only MLP modules are kept; attention (and everything else) is
dropped from the file entirely** — on the rationale, from the card,
that MLP components carry audio and motion character and are robust
to stacking, while stacked attention components push blocks out of
expected shape.

An MLP-energy patch is therefore, per MLP module, the best rank-≤cap
approximation (in Frobenius/energy terms) of the original ΔW, with
the attention ΔW zeroed by omission.

## When to reach for it

- A pipeline wants a LoRA's character/motion "seasoning" without its
  attention behaviour — e.g. patches riding on a merged base that
  already carries anatomy and motion.
- Size matters: the study's pair went 4,342 MB → 130.8 MB combined
  (33×) with no collapse signature in the extracted arm.
- Several LoRAs will be stacked and attention interference is the
  suspected failure mode (the claim the method is sold on — see the
  limits reference before relying on it).

Do **not** reach for it when full effect fidelity is the point:
the study's extract retained ~84% of the stack's effect magnitude
at 0.53 directional correlation. And never quote it as *proven* to
improve stackability — in the study's regime the originals stacked
cleanly too; the benefit was not demonstrated there (details in
`references/limits-and-verdict.md`).

## Procedure

All paths below are relative to this skill's directory. The scripts
in `scripts/` are the study's own, copied verbatim (provenance and
hashes at the end of this file).

1. **Intake.** `model_gate.py` every source LoRA before any load —
   no exceptions; extracts are derived artefacts and get the same
   gate on the way out (step 5).

2. **(Stacks only) Check pair interference in weight space** —
   cheap, factors only, no ΔW materialisation:

   ```sh
   python3 scripts/pair_analysis.py --a <loraA.safetensors> \
     --b <loraB.safetensors> --out pair.json
   ```

   Near-zero per-category cosines (the study pair: ≈0.0003) mean any
   stacking failure is functional, not weight-space alignment —
   which is the level the attention-removal claim operates at.

3. **Extract**, one LoRA at a time:

   ```sh
   python3 scripts/extract_energy.py --input <lora.safetensors> \
     --output <extract.safetensors> --report <report.json> \
     [--threshold 0.995] [--rank-cap 8] [--rank-floor 4]
   ```

   The extractor loads fp32, computes the exact SVD via the QR
   route, drops every non-MLP module, passes through non-LoRA keys,
   and stamps the output's safetensors metadata with an
   `mlp_energy_extract` provenance line (threshold/cap/floor,
   include=mlp only, method). Category classification is by module
   name substring (`mlp` / `attn` / `attention`): **on any
   architecture other than the studied H3 naming (`attn.qkv_proj` /
   `attn.out_proj` vs `mlp.fc1` / `mlp.fc2`), write the category
   taxonomy out explicitly and check the report's per-module
   categories before trusting the extract** — an unmatched module is
   silently dropped, a double-matched one is classed MLP.

4. **Read the report before rendering anything.** Per module it
   records old rank, alpha, ΔW energy, action (kept/dropped), new
   rank, `k_needed_uncapped`, and `energy_captured`; per category,
   original vs kept energy; and `overall_capture`. If
   `k_needed_uncapped` ≫ cap across modules (the study: means 105.9
   and 65.6 against a cap of 8), the threshold was not reached —
   say so, and choose the cap per-LoRA from the capture curve rather
   than treating 8 as law.

5. **Gate the extract** with `model_gate.py`. The extract is a new
   artefact with the source's provenance stamp; it does not inherit
   the source's PASS.

6. **Verify by render — three arms, everything else held constant**
   (same base, prompt, seed, size, frame count; stacked arms at the
   same multipliers; step count at the driving LoRA's designed
   regime — the study: BASE 30 steps, ORIG and EXTR 4 steps under
   the turbo LoRA):

   - **BASE** — no LoRA.
   - **ORIG** — the original LoRA(s), stacked as intended.
   - **EXTR** — the extract(s), stacked identically.

   `scripts/render.sh` is the study's harness of record (musubi-tuner
   H3 generator on the A6000 via the heavy broker) — adapt its paths
   and LoRA arguments to the run at hand; it is an example harness,
   not a turnkey runner. GPU renders go through the primo heavy
   broker, never around it.

7. **Measure, then show.** Extract each arm to a PNG frame directory
   (`frame_%04d.png`) and run:

   ```sh
   python3 scripts/frame_metrics.py --base <dir> --orig <dir> \
     --extr <dir> --out metrics.json
   ```

   It reports per-pair PSNR / MAE / cosine, per-arm sharpness /
   flicker / clipped-fraction / mean RGB, and the effect-retention
   pair (per-frame Pearson between (ORIG−BASE) and (EXTR−BASE)
   deltas; magnitude ratio ‖EXTR−BASE‖/‖ORIG−BASE‖). Note: the
   study's figures of record are a float64 recomputation — the
   script's float32 pass agreed on the headline metrics but its
   channel-mean and sharpness reductions were defective on that
   numpy build, so treat those two outputs as provisional until
   recomputed. Build a contact sheet (the study used frames
   10/62/115 of each arm) and keep the full clips.

8. **The eye verdict is the gate.** Present contact sheet + clips to
   the Owner. The metrics are diagnostics — they say what the
   extraction cost; they never carry the usability verdict. Of
   record: the study's Pearson 0.528 / ratio 0.841 reads poorly and
   the Owner's verdict on the same material was "this works"
   (2026-12-14); both stand, each for what it is about.

## Parameters and their measured effects

| Parameter | Of record | Measured effect |
|---|---|---|
| `--threshold` | 0.995 | The energy fraction each kept module's retained components must reach. **Not reached at cap 8** on either study LoRA — treat as aspirational; the cap binds first. |
| `--rank-cap` | 8 | The binding constraint in practice. At cap 8: within-MLP capture 87.5% / 90.7% (energy-weighted); per-module capture mean 74.2% / 89.5%, min 30.2% / 61.3%. |
| `--rank-floor` | 4 | Minimum rank kept even when the threshold is met earlier; guards against degenerate rank-1/2 modules. Untested as a variable in the study. |
| MLP-only filter | always on | Drops attention entirely: 43.8% (A) / 37.3% (B) of ΔW energy removed by this alone. Total ΔW energy retained after filter + downrank: **49.2% / 56.9%**. |

## Provenance of the banked scripts

Copied verbatim from `~/workspace/mlp-energy-lora-study-20261214/repro/`
on 2026-12-14; sha256 of each copy verified identical to its source
at banking time:

- `scripts/extract_energy.py` — `e7d1a3396e9f6f67071101bee922dc5d2a95afc687c7069e13b56eca87e6fab2`
- `scripts/frame_metrics.py` — `b5c05afd7d9a7794f3f25ebb4354fdcaa0e8c1d98432bcd9213c61024999fa79`
- `scripts/pair_analysis.py` — `c82e3aae1d8b6d274ff27ac73f4a76cfed78a3282a927429b896322c5648c739`
- `scripts/render.sh` — `7ff26210d93a5bf1c23e30858158b3fc70c3fbcbcee66e84a78567127216d374`
- `references/sample-reports/extract_turbo4.json` — `2747813f31910646aa1c3d73318893be7ee8e0f77608e5256732c22149e9ce73`
- `references/sample-reports/extract_s3cal.json` — `c3ee04318c984e913f998f2ac76ecd3ed002df3c7a48e415838c686519012b41`
- `references/sample-reports/pair_orig.json` — `1885185d66b908f8e4831a60d14ed117f9a495330ad24f17fb278a04f02eedab`

If a script is ever edited, it stops being the study's script: note
the edit and the reason in this section, and re-derive the hashes.

## Guardrails

- Preconditions: the source LoRA is estate-held and model-gate PASS, the threshold (0.995 of record) and rank bounds (floor 4, cap 8) are stated, and the three-arm render regime is staged.
- Forbidden: keeping attention modules in the extract; quoting frame metrics or the effect-retention correlation (Pearson 0.528 of record) as the usability verdict; downloading or using TenStrip's own weights (their card states no licence).
- Stop conditions: the 0.995 threshold is unreachable at the rank-8 cap for a module — that module's shortfall is recorded as measured, not hidden by raising the cap silently.
- Owner escalation: admitting an extract as usable is the Owner's eye verdict on the three-arm render; changing the threshold or rank bounds of record is likewise the Owner's act.

## Outputs

- Artefacts and homes: the extracted attention-free LoRA (per-module ranks at the smallest rank reaching threshold, floor 4 / cap 8), its extraction report in the shape of references/sample-reports/, and the three-arm render set (base / original stack / extracted stack).
- Verification: the extraction report's per-module capture and energy figures recompute from the artefact, the script and sample-report sha256 pins in the body verify, and the three-arm render is filed for the Owner's eye gate.
- Failure output: a module that cannot reach threshold, or a render arm that fails, is recorded with its measured numbers — the extract is filed as measured evidence, not passed on metrics alone.
