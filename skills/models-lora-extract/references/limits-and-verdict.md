# Limits, the not-demonstrated regime, and the verdict of record

Source: `~/workspace/mlp-energy-lora-study-20261214/STUDY.md` §2, §4,
and the Owner eye verdict appended to it 2026-12-14.

## Where the extraction loses

1. **The 0.995 threshold is unreachable at rank 8 for trained LoRAs
   of this size.** Every kept module in both study LoRAs hit the
   rank cap. Their ΔW spectra are far flatter than the threshold
   assumes: reaching 99.5% energy would need rank ~106 (mean) for
   the turbo LoRA and ~66 (mean) for the S3 LoRA. What rank 8
   actually delivers is ~87–91% of MLP energy (energy-weighted),
   which sits at the bottom of TenStrip's own "90–95% capture at
   rank 8 is enough" band for LoRA B and below it for LoRA A. The
   extracts are **approximations with a measured fidelity cost, not
   lossless repacks**. Treat the threshold as aspirational; select
   the cap per-LoRA from the extraction report's capture curve.
2. **Total ΔW energy retained is only 49.2% / 56.9%** — attention is
   dropped by design (37–44% of ΔW energy) and the MLP downrank
   takes the rest. Effect fidelity pays for it: effect retention
   Pearson 0.528, magnitude ratio 0.841 against the original stack.
3. **Per-module capture varies widely** (rank-8 mean 74.2%, min
   30.2% on LoRA A). A single flat cap treats the worst-captured
   modules as silently as the best; read the report per module
   before trusting an extract.
4. **Category classification is name-based.** The reference script
   classifies by substring (`mlp` / `attn` / `attention` in the
   lowercased module name). On a new architecture this must be an
   explicit taxonomy, not substring luck — a module whose name
   matches neither is silently dropped as non-MLP, and one matching
   both is classed MLP. (H3 of record: `attn.qkv_proj` /
   `attn.out_proj` vs `mlp.fc1` / `mlp.fc2` per block.)

## The regime where the benefit was NOT demonstrated

The method is sold on stackability: dropping attention prevents the
blur / square-grid / collapse that stacked attention components
allegedly cause. **This study does not demonstrate that benefit,
because the failure it prevents did not occur in the control arm.**
The test regime was two LoRAs — one at full strength (1.0), one at
0.3 — on the INT8 FL2VA base at 4 steps; in that regime the original
stack was already mechanically clean by every proxy, and the
extracted stack was also clean, with measurably *less* of the
intended effect. TenStrip's use case — several content LoRAs at full
strength on an already-merged base — is a harsher regime; the benefit
may well appear there, but it is **not proven by this study and must
not be quoted as proven**.

A validation that could demonstrate it (from the study's §4, not yet
run): ≥3 content LoRAs at full strength on a merged base, originals
vs extracts, same three-arm protocol.

## What the extracts are already good for

Lightweight "character/motion seasoning" patches in the card's
intended sense — small (33× combined in the study), attention-free,
and mechanically tame (base-level flicker) — when a pipeline wants a
LoRA's MLP-borne character without its attention behaviour and
accepts the measured fidelity cost.

## The Owner's eye verdict — usability ruling of record

On 2026-12-14 the Owner judged the study's sample motion clips
(base / original stack / extracted stack) directly and ruled:
**"this works."** The extracted MLP-energy LoRA arm tracks the
original stack acceptably by eye, notwithstanding the numeric frame
correlation (0.528). Per estate rule, **the eye verdict governs
usability**: the extraction route is viable as a technique. The
study's "benefit claim NOT demonstrated" stands as the numeric
record (about the *stackability* claim, in the regime above) and is
superseded as a usability verdict by this eye ruling. Neither half
cancels the other: quote both, for what each is about.

Banked under the Owner's ruling 2026-12-14 11:51 PT ("bank it as a
reusable extraction skill").
