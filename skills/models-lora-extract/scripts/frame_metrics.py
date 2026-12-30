#!/usr/bin/env python3
"""Mechanical comparison of three same-seed renders: base (no LoRA),
orig (two original LoRAs stacked), extr (two MLP-energy extracts stacked).
Frames are read from PNG frame directories (frame_%04d.png) produced by
ffmpeg extraction. Metrics per video pair, averaged over frames:
  psnr, mae, cosine similarity of frame vectors;
effect retention of extr vs orig relative to base:
  per-frame Pearson correlation between (orig-base) and (extr-base) and
  the effect-magnitude ratio ||extr-base|| / ||orig-base||;
per-video artefact proxies: Laplacian-variance sharpness, temporal flicker
(mean |frame_t - frame_{t-1}|), clipped-pixel fraction (0 or 255)."""
import argparse, glob, json, os
import numpy as np
from PIL import Image

def load_frames(d):
    files = sorted(glob.glob(os.path.join(d, "*.png")))
    return np.stack([np.asarray(Image.open(f).convert("RGB"), dtype=np.float32) for f in files]), files

def lap_var(frames):
    g = frames.mean(axis=3)
    lap = (-4 * g[1:-1, 1:-1] + g[:-2, 1:-1] + g[2:, 1:-1] + g[1:-1, :-2] + g[1:-1, 2:])
    return float(lap.var(axis=(1, 2)).mean())

def stats(frames):
    return {
        "sharpness_lap_var": lap_var(frames),
        "flicker_mean_abs_tdiff": float(np.abs(np.diff(frames, axis=0)).mean()),
        "clipped_frac": float(((frames <= 0) | (frames >= 255)).mean()),
        "mean_rgb": frames.mean(axis=(0, 1, 2)).tolist(),
    }

def pair(a, b):
    mse = float(((a - b) ** 2).mean())
    psnr = float("inf") if mse == 0 else float(10 * np.log10(255.0 ** 2 / mse))
    af, bf = a.reshape(a.shape[0], -1), b.reshape(b.shape[0], -1)
    cos = float((np.sum(af * bf, axis=1) / (np.linalg.norm(af, axis=1) * np.linalg.norm(bf, axis=1))).mean())
    return {"psnr_db": psnr, "mae": float(np.abs(a - b).mean()), "cosine": cos}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--orig", required=True)
    ap.add_argument("--extr", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    base, _ = load_frames(args.base)
    orig, _ = load_frames(args.orig)
    extr, _ = load_frames(args.extr)
    n = min(len(base), len(orig), len(extr))
    base, orig, extr = base[:n], orig[:n], extr[:n]
    eo, ee = orig - base, extr - base
    cors, ratios = [], []
    for t in range(n):
        x, y = eo[t].ravel(), ee[t].ravel()
        if x.std() > 0 and y.std() > 0:
            cors.append(float(np.corrcoef(x, y)[0, 1]))
        ratios.append(float(np.linalg.norm(y) / max(np.linalg.norm(x), 1e-9)))
    res = {
        "frames_compared": n,
        "orig_vs_base": pair(orig, base),
        "extr_vs_base": pair(extr, base),
        "extr_vs_orig": pair(extr, orig),
        "effect_retention": {
            "mean_frame_pearson_effect_corr": float(np.mean(cors)) if cors else None,
            "mean_effect_magnitude_ratio": float(np.mean(ratios)),
        },
        "video_stats": {"base": stats(base), "orig": stats(orig), "extr": stats(extr)},
    }
    with open(args.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
