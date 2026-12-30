#!/usr/bin/env python3
"""MLP-energy LoRA extraction, implementing the method described on the
TenStrip MMH3_Sulphur3Eros model card (resize_lora.py --mode energy
--energy-threshold 0.995 --new-rank 8 --rank-floor 4 --include-category mlp),
cross-checked against kohya-ss/sd-scripts networks/resize_lora.py
(index_sv_fro / rank_resize / extract_linear).

Per kept (MLP) module: reconstruct dW = (alpha/rank) * up @ down in fp32,
exact SVD via the QR route (kohya --svd_method qr), keep the smallest k
(clamped to [rank_floor, rank_cap]) whose cumulative squared-singular-value
energy reaches the threshold, re-factor as down' = Vh[:k],
up' = U[:,:k] * S[:k] with the original scale absorbed into S and
alpha' = k (so alpha'/k = 1, preserving dW exactly at full rank).
All non-MLP modules are dropped entirely. Emits a JSON report.
"""
import argparse, json, sys
import torch
from safetensors.torch import load_file, save_file
from safetensors import safe_open

def find_modules(sd):
    mods = {}
    for key in sd:
        for down_tag, up_tag in (("lora_down", "lora_up"), ("lora_A", "lora_B")):
            if f".{down_tag}." in key or key.endswith(f".{down_tag}"):
                base = key[: key.rfind(f".{down_tag}")]
                suffix = key[key.rfind(f".{down_tag}") + len(down_tag) + 1:]
                up_key = base + f".{up_tag}" + suffix
                if up_key in sd:
                    mods[base] = (key, up_key, suffix)
                break
    return mods

def category(name):
    n = name.lower()
    if "mlp" in n:
        return "mlp"
    if "attn" in n or "attention" in n:
        return "attn"
    return "other"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--threshold", type=float, default=0.995)
    ap.add_argument("--rank-cap", type=int, default=8)
    ap.add_argument("--rank-floor", type=int, default=4)
    args = ap.parse_args()

    sd = load_file(args.input)
    with safe_open(args.input, framework="pt") as f:
        metadata = f.metadata() or {}
    mods = find_modules(sd)
    print(f"modules found: {len(mods)}", file=sys.stderr, flush=True)

    out = {}
    report = {"input": args.input, "threshold": args.threshold,
              "rank_cap": args.rank_cap, "rank_floor": args.rank_floor,
              "modules": [], "cat_energy_orig": {}, "cat_energy_kept": {}}
    cat_e_orig, cat_e_kept = {}, {}

    for base, (dkey, ukey, suffix) in sorted(mods.items()):
        down, up = sd[dkey].float(), sd[ukey].float()
        if down.dim() != 2 or up.dim() != 2:
            print(f"SKIP non-2D module {base} shapes {down.shape} {up.shape}", file=sys.stderr)
            continue
        rank = down.shape[0]
        alpha_t = sd.get(base + ".alpha")
        alpha = float(alpha_t.item()) if alpha_t is not None else float(rank)
        scale = alpha / rank
        # ||dW||_F^2 from the factors only: scale^2 * tr(down^T up^T up down^T)
        gram = (up.T @ up) @ (down @ down.T)
        e_total = float(scale * scale * torch.trace(gram))
        cat = category(base)
        cat_e_orig[cat] = cat_e_orig.get(cat, 0.0) + e_total

        entry = {"module": base, "category": cat, "old_rank": rank,
                 "alpha": alpha, "energy": e_total}
        if cat != "mlp":
            entry["action"] = "dropped"
            report["modules"].append(entry)
            continue

        # Exact SVD of dW via QR of up: up = Q R, SVD of (rank x in) R@down.
        Q, R = torch.linalg.qr(up)
        U2, S_raw, Vh = torch.linalg.svd(R @ down, full_matrices=False)
        U = Q @ U2
        S = S_raw * scale  # dW = U diag(S) Vh
        cum = torch.cumsum(S * S, 0) / float((S * S).sum())
        k_needed = int(torch.searchsorted(cum, args.threshold).item()) + 1
        k = max(args.rank_floor, min(k_needed, args.rank_cap, rank))
        cap_energy = float(cum[k - 1])
        new_down = Vh[:k].contiguous()
        new_up = (U[:, :k] * S[:k]).contiguous()
        new_alpha = float(k)  # alpha'/k = 1; S already carries the old scale
        out[dkey] = new_down.to(sd[dkey].dtype)
        out[ukey] = new_up.to(sd[ukey].dtype)
        out[base + ".alpha"] = torch.tensor(new_alpha)
        cat_e_kept[cat] = cat_e_kept.get(cat, 0.0) + e_total * cap_energy
        entry.update({"action": "kept", "new_rank": k, "k_needed_uncapped": k_needed,
                      "energy_captured": cap_energy, "new_alpha": new_alpha})
        report["modules"].append(entry)

    mod_keys = set()
    for base, (dkey, ukey, suffix) in mods.items():
        mod_keys.update([dkey, ukey, base + ".alpha"])
    for key, val in sd.items():
        if key not in mod_keys and key not in out:
            out[key] = val
            report.setdefault("passthrough", []).append(key)

    report["cat_energy_orig"] = cat_e_orig
    report["cat_energy_kept"] = cat_e_kept
    tot_o = sum(cat_e_orig.values()); tot_k = sum(cat_e_kept.values())
    report["total_energy_orig"] = tot_o
    report["total_energy_kept"] = tot_k
    report["overall_capture"] = (tot_k / tot_o) if tot_o else 0.0

    metadata = dict(metadata)
    metadata["mlp_energy_extract"] = (f"energy>={args.threshold} cap={args.rank_cap} "
                                      f"floor={args.rank_floor} include=mlp only; "
                                      f"method: TenStrip card / kohya resize_lora sv_fro")
    save_file(out, args.output, metadata=metadata)
    with open(args.report, "w") as fh:
        json.dump(report, fh, indent=1)
    kept = [m for m in report["modules"] if m["action"] == "kept"]
    dropped = [m for m in report["modules"] if m["action"] == "dropped"]
    print(f"kept {len(kept)} mlp modules, dropped {len(dropped)} non-mlp; "
          f"overall capture {report['overall_capture']:.4f}", file=sys.stderr)

if __name__ == "__main__":
    main()
