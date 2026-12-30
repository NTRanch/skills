#!/bin/bash
# MLP-energy study: three-arm comparison render on the A6000 (PCI 04:00.0).
# Same prompt/seed/size/frames for all arms. LoRA arms at the turbo LoRA's
# designed 4 steps; base arm at 30 steps.
set -x
export CUDA_DEVICE_ORDER=PCI_BUS_ID
export CUDA_VISIBLE_DEVICES=1
SEAT=/mnt/bulk2/pax-seats/mlp-energy-lora-study-20261214
MUSUBI=$HOME/.work/seats/cleanroom-lora-20261203/musubi-tuner
export PYTHONPATH=$MUSUBI/src
PY=$SEAT/venv/bin/python
M=$SEAT/models/comfy-org-minimax-h3
GEN=$MUSUBI/src/musubi_tuner/minimax_h3_generate_video.py
PROMPT="A lighthouse keeper in a yellow raincoat walks along a wet pier at dawn, waves splashing, gulls circling, steady tracking shot."
$PY -c "import torch; print('device:', torch.cuda.get_device_name(0), torch.cuda.get_device_properties(0).total_memory//2**30, 'GiB')"
ARGS=(--task t2va
  --dit $M/diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors
  --text_encoder $M/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
  --video_vae $M/vae/minimax_h3_video_vae_fp16.safetensors
  --audio_vae $M/vae/minimax_h3_audio_vae_fp32.safetensors
  --prompt "$PROMPT" --video_size 512 768 --video_length 124 --seed 42)
mkdir -p $SEAT/out/base $SEAT/out/orig $SEAT/out/extr
$PY $GEN "${ARGS[@]}" --infer_steps 30 --save_path $SEAT/out/base
echo "BASE_RC=$?"
$PY $GEN "${ARGS[@]}" --infer_steps 4 --lora_weight $M/loras/minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors $SEAT/models/sulphur-3/experimental/s3_raw_lora_calibrated.safetensors --lora_multiplier 1.0 0.3 --save_path $SEAT/out/orig
echo "ORIG_RC=$?"
$PY $GEN "${ARGS[@]}" --infer_steps 4 --lora_weight $SEAT/work/turbo4_mlp_e995_r8.safetensors $SEAT/work/s3cal_mlp_e995_r8.safetensors --lora_multiplier 1.0 0.3 --save_path $SEAT/out/extr
echo "EXTR_RC=$?"
echo RENDER_ALL_DONE
