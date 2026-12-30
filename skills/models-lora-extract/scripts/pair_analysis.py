#!/usr/bin/env python3
"""Cross-LoRA interference analysis in weight space, computed from the LoRA
factors only (no full dW materialisation):
  <dWa, dWb>_F = sa*sb * tr( (up_a^T up_b) (down_b down_a^T) )
Reports per-category (mlp/attn/other) energies of each LoRA and the pair's
energy-weighted cosine similarity per category: how much the two adapters
push the same modules in the same direction (the interference the
MLP-energy method claims lives in attention)."""
import argparse, json
import torch
from safetensors.torch import load_file

def modules(sd):
    mods = {}
    for key in sd:
        for dt, ut in (("lora_down", "lora_up"), ("lora_A", "lora_B")):
            if f".{dt}." in key or key.endswith(f".{dt}"):
                base = key[: key.rfind(f".{dt}")]
                suffix = key[key.rfind(f".{dt}") + len(dt) + 1:]
                if base + f".{ut}" + suffix in sd:
                    mods[base] = (key, base + f".{ut}" + suffix)
                break
    return mods

def canonical(base):
    b = base
    if b.startswith("diffusion_model."):
        b = b[len("diffusion_model."):]
    if b.startswith("lora_unet_"):
        b = b[len("lora_unet_"):]
        b = b.replace("blocks_", "blocks.").replace("_attn_", ".attn.")
        b = b.replace("_mlp_", ".mlp.").replace("qkv_proj", "qkv_proj")
        b = b.replace("attn.out", "attn.out")  # no-op guard
        # blocks.<n> fix: "blocks.0.attn..." came from blocks_0_ -> blocks.0. ; remaining underscores in proj names
        b = b.replace("qkv_proj", "qkv_proj").replace("out_proj", "out_proj")
    return b

def category(name):
    n = name.lower()
    if "mlp" in n: return "mlp"
    if "attn" in n or "attention" in n: return "attn"
    return "other"

def delta_factors(sd, base, dkey, ukey):
    down, up = sd[dkey].float(), sd[ukey].float()
    rank = down.shape[0]
    a = sd.get(base + ".alpha")
    scale = (float(a.item()) if a is not None else float(rank)) / rank
    return down, up, scale

def inner(fa, fb):
    da, ua, sa = fa; db, ub, sb = fb
    # tr( (ua^T ub) (db da^T) )
    m1 = ua.T @ ub          # ra x rb
    m2 = db @ da.T          # rb x ra
    return sa * sb * float((m1 * m2.T).sum())

def norm2(f):
    return inner(f, f)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    A, B = load_file(args.a), load_file(args.b)
    ma = {canonical(b): (b, v) for b, v in modules(A).items()}
    mb = {canonical(b): (b, v) for b, v in modules(B).items()}
    res = {"a_modules": len(ma), "b_modules": len(mb),
           "shared": 0, "categories": {}}
    cats = {}
    for base in sorted(set(ma) & set(mb)):
        fa = delta_factors(A, ma[base][0], *ma[base][1])
        fb = delta_factors(B, mb[base][0], *mb[base][1])
        if fa[0].shape[1] != fb[0].shape[1] or fa[1].shape[0] != fb[1].shape[0]:
            continue
        res["shared"] += 1
        cat = category(base)
        c = cats.setdefault(cat, {"ea": 0.0, "eb": 0.0, "inner": 0.0, "n": 0})
        c["ea"] += norm2(fa); c["eb"] += norm2(fb); c["inner"] += inner(fa, fb); c["n"] += 1
    for cat, c in cats.items():
        denom = (c["ea"] * c["eb"]) ** 0.5
        c["cosine"] = (c["inner"] / denom) if denom else 0.0
        res["categories"][cat] = c
    with open(args.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
