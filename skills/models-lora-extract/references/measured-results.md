# Measured results — the study of record (2026-12-14)

Source: `~/workspace/mlp-energy-lora-study-20261214/STUDY.md` §2–§3.
All artefacts were estate-held, `model_gate.py` PASS before any load,
processed in the isolated seat
`/mnt/bulk2/pax-seats/mlp-energy-lora-study-20261214/` on primo;
originals untouched. Full-size artefacts (models, extracts, frames)
remain in that seat.

## The regime these numbers were measured in

- **Base**: MiniMax-H3 FL2VA pruned INT8 convrot (20.97 GB) + Qwen3-VL-32B
  NVFP4 text encoder + video VAE fp16 + audio VAE fp32
  (Comfy-Org/MiniMax-H3). Route: FL2VA/T2VA, musubi-tuner.
- **LoRA A** — Comfy-Org `minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16`
  (1,956 MB): 208 modules over 50 blocks (attn qkv/out + mlp fc1/fc2
  per block, plus 8), ranks 128/384. Applied at multiplier **1.0**.
- **LoRA B** — SulphurAI/Sulphur-3 `experimental/s3_raw_lora_calibrated`
  (2,386 MB): 200 modules, rank 128 uniform, 100 attn + 100 mlp.
  Applied at the community strength **0.3**.
- **Extraction**: threshold 0.995, rank cap 8, rank floor 4, MLP-only,
  exact SVD via the QR route, fp32.
- **Render comparison**: one brokered job (heavy broker, gpu-a6000
  class; device of record NVIDIA RTX A6000), musubi-tuner
  `minimax_h3_generate_video.py`, task `t2va`, prompt *"A lighthouse
  keeper in a yellow raincoat walks along a wet pier at dawn, waves
  splashing, gulls circling, steady tracking shot"*, seed 42,
  512×768, 124 frames. BASE arm 30 steps (no LoRA); ORIG and EXTR
  arms 4 steps (the turbo LoRA's designed regime), same multipliers
  (1.0 / 0.3) in both stacked arms.
- **Metrics**: per-frame over all 124 frames, averaged; float64
  recomputation is the record (an earlier float32 pass agreed on
  PSNR/MAE/cosine/retention/flicker/clipping to ~4 decimals but had
  defective channel-mean and sharpness reductions on that numpy
  build — caught and replaced).

## Extraction results

| | LoRA A (turbo 4-step) | LoRA B (S3 calibrated) |
|---|---|---|
| Modules kept (MLP) | 104 | 100 |
| Modules dropped (attn) | 104 | 100 |
| File size | 1,956 MB → **44.8 MB** | 2,386 MB → **86.0 MB** |
| Attention share of ΔW energy | 43.8% (471.3 of 1,076.8) | 37.3% (32,041.6 of 86,011.5) |
| Within-MLP energy captured at rank ≤8 (energy-weighted) | **87.5%** | **90.7%** |
| Per-module capture at rank 8: mean / min / max | 74.2% / 30.2% / 98.9% | 89.5% / 61.3% / 98.7% |
| Rank that 99.5% energy would actually need: mean (min–max) | 105.9 (21–126) | 65.6 (17–114) |
| Total ΔW energy retained (attn dropped + downrank) | **49.2%** | **56.9%** |

Combined: 4,342 MB of LoRAs → 130.8 MB of extracts (33×). Every kept
module in both LoRAs hit the rank cap of 8.

Per-module extraction reports (ranks chosen, capture per module) are
banked verbatim in `references/sample-reports/extract_turbo4.json` and
`references/sample-reports/extract_s3cal.json`.

## Weight-space interference check

⟨ΔWa, ΔWb⟩_F over the 200 shared modules, computed from the factors
only: the two original LoRAs are nearly orthogonal in weight space —
energy-weighted cosine ≈ **0.00030** (attention) and ≈ **0.00036**
(MLP). Report of record: `references/sample-reports/pair_orig.json`.
Whatever breaks when full LoRAs are stacked is therefore not
weight-space alignment; it is functional (output-space) interference,
which is the level at which the attention-removal claim operates.
Note: LoRA B carries ~60–90× LoRA A's ΔW energy; at the applied
multipliers B still dominates the stack's total update energy.

## Render comparison (mechanical metrics)

| Metric | BASE | ORIG stack | EXTR stack |
|---|---|---|---|
| vs BASE: PSNR (dB) | — | 14.26 | 15.74 |
| vs BASE: MAE | — | 39.05 | 30.66 |
| vs BASE: cosine | — | 0.9352 | 0.9408 |
| Sharpness (Laplacian var) | 76.6 | 297.1 | 240.8 |
| Flicker (mean abs t-diff) | 4.01 | 5.13 | 4.05 |
| Clipped-pixel fraction | 0.77% | 3.24% | 2.75% |
| Mean RGB | (93.4, 98.6, 94.4) | (125.3, 119.2, 101.2) | (106.9, 109.4, 101.1) |

EXTR vs ORIG directly: PSNR 15.41 dB, MAE 30.02, cosine 0.9456.
**Effect retention: Pearson 0.528, magnitude ratio 0.841** — the
extracted stack reproduces the original stack's deviation-from-base
with moderate directional agreement at 84% of its magnitude.

Reading of record: neither stack shows a collapse signature. ORIG
does not exhibit the catastrophic interference (blur/grid/collapse)
the TenStrip card describes for attention stacking — at this pairing
and these strengths the originals stack cleanly by every mechanical
proxy, and ORIG is in fact the sharpest arm. EXTR sits between BASE
and ORIG on sharpness, its flicker is at BASE level (below ORIG's),
and it clips slightly less than ORIG. What EXTR costs is effect
fidelity: ~84% of the stack's effect magnitude at 0.53 directional
correlation — the expected price of retaining 49–57% of ΔW energy.
