---
name: game-nsfw-image-matte-harness
description: >-
  The estate matting harness (matte, D-747) on primo: neural
  background removal (character stills/cel sources) under pinned,
  licence-cleared weights. Refusal discipline (banned weights refused
  by name at request layer; hosted/cloud sessions refused via same
  gate, no-egress rule); edge-mode ladder, colour decontamination as
  default; output-contract cures proven 2026-12-16: never take
  library's default cutout (premultiplies RGB against black);
  background colour estimated from SOURCE border ring, never a cutout;
  guarantee probability alpha (sigmoid on out-of-range arrays) before
  normalisation. A/B fixtures are hash-verified and compared on semi-band definitions stated in advance. Use: matting stills, changing harness,
  judging models/rungs, reviewing outputs for edge defects. Trigger
  keywords: matte, matting, rembg, birefnet, background removal,
  cutout, premultiplied alpha, edge mode, decontaminate, cloud session
  refusal, A/B fixtures. Do not use for SFW matting work — this harness skill is the NSFW-lane record.
compatibility: Requires primo with the matte harness of record and its pinned, licence-cleared weights — the harness home on primo and the hatch A/B fixture tree; GPU work pins the card by UUID, never by index.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: rembg-followons-20261216
  domain: art-and-media
  content_label: adult
---

# Matte — the estate matting harness (D-747)

Canonical harness: primo `~/.local/share/pax/matting/`
(`bin/matte` wrapper → `matte.py`, `model_pins.json`,
`MODELS.md`). Document of record: `MODELS.md` in the harness
home (hatch copy: `~/workspace/matting-ab-20261103/MODELS.md`).
This skill is the operating protocol; MODELS.md carries the
licence texts and pin table. Current harness: **matte/2**
(2026-12-16). Proof of record: hatch
`~/workspace/rembg-followons-20261216/RECORD.md` (sealed
`672551e0…`); A/B evidence: hatch
`~/workspace/matting-ab-20261103/` (AB-NOTES.md, stats.json).

**There must never be a bare `rembg` call in estate work.**
Upstream rembg's default session is BRIA RMBG-2.0
(non-commercial weights, D-747 ban) — a naive invocation mattes
with banned weights without naming them. Always call `matte`.

## Pins, models, GPU

- Models of record, pin-enforced at run time from
  `model_pins.json` (SHA-256 mismatch = refusal):
  `birefnet-general` (MIT; the production model — Owner's A/B
  verdict D-788) and `isnet-anime` (Apache-2.0; retired as the
  cel option, kept as a control). Any other model name gets the
  allow-list error (exit 2).
- GPU is pinned **by UUID** in the wrapper (the 4070 Laptop).
  Never pin by index on primo: CUDA enumeration puts the A6000
  first, so an index pin silently runs on the wrong card — the
  first A/B pass did exactly this, was caught, discarded, and
  re-run. Verify the card from the session's allocation, not
  from the pin you intended.
- Every output PNG carries provenance text chunks
  (`matting:model`, `matting:weights_sha256`,
  `matting:source_sha256`, `matting:edge_mode`,
  `matting:edge_background_rgb`, …) plus a `.provenance.json`
  sidecar. An unstamped matte is not an estate matte.

## The refusal gate — one mechanism, extended, never forked

All refusals run through the single `check_ban` pass over the
raw request strings, before any other work, exit 3 with a named
`MATTE-REFUSAL`:

- **Licence ban (D-747):** any `--model` string or `--weights`
  filename containing `bria` / `rmbg` → refused. (The banned-hash
  set ships empty deliberately: BRIA's weights are gated, and
  harvesting a hash would mean accepting the gate's terms. The
  name layer is the operative control.)
- **No-egress refusal (2026-12-16):** hosted/cloud sessions —
  `withoutbg`, `atlascloud`, `photoroom` (+ `-`/`_` separator
  variants, case-insensitive), matched against the model string
  AND any weights filename → refused, citing the no-egress
  reason: a cloud session sends the image to a third party's
  servers, and screened/NSFW estate material never leaves the
  box for matting.

When a new hosted backend or a newly-banned family appears,
**extend the existing pattern sets in `check_ban`** — same pass,
same exit code, same error shape. Never build a parallel gate;
two gates drift, and the one that isn't extended is the one
that leaks.

## The edge-mode ladder

`--edge-mode {naive, decontaminate, alpha-matte, vitmatte}`,
default `decontaminate`:

| rung | mechanism | use |
|---|---|---|
| `naive` | mask as alpha over source RGB (`putalpha`) | the honest floor; band RGB provably == source |
| `decontaminate` | ML foreground estimation recovers the unblended foreground colour in the semi-transparent band + bleed padding | **DEFAULT** — the cheap rung; default for coloured-background sources |
| `alpha-matte` | closed-form alpha matting + feather/levelling + bleed padding | softer alpha (semi-band widens); use when the edge itself is the problem |
| `vitmatte` | named, **not pinned** | fails closed (exit 2) until a gated intake pins its weights — never substitute another rung silently |

The harness's proven postprocess is mapped onto the rungs as
**finishes**, not deleted: the sigmoid guarantee (below) runs
on every rung; feather + noise-floor levelling finish
`alpha-matte`; edge-colour bleed padding finishes
`decontaminate` and `alpha-matte`.

## The output-contract cures (proven 2026-12-16)

Three traps, each reproduced before it was cured. They
generalise to any matting/segmentation library, not just rembg:

1. **The default cutout premultiplies.** rembg's default is
   `Image.composite(img, empty, mask)` — RGB premultiplied
   against black and zeroed under alpha=0. Any output taken
   from a library's default path is suspect in the
   semi-transparent band. Cure: route every rung through a
   true-RGBA cutout (mask-as-alpha, or a foreground-estimating
   cutout). Detection: compare semi-band RGB against the
   source per alpha bucket — premultiplied output darkens
   toward black as alpha falls; a true cutout's band RGB is
   the foreground's own colour. (matte/1's outputs in the wild
   are premultiplied in the band — evidence of record, not
   rewritten; consumers compositing them should know.)
2. **Background colour comes from the SOURCE, never a
   cutout.** A cutout's transparent-region RGB is padding,
   bleed, or zero — not the background. Estimate the
   background from the source image's border ring (median)
   and stamp it in provenance. The first ladder draft read
   black off its own cutout and stamped that; the cure is
   one line of discipline: *measure the input, not the
   output*.
3. **Guarantee a probability alpha before normalising.**
   Raw model output can be logits, not a probability (the
   MoonDeep lesson, 2026-11-28). `ensure_probability_alpha()`:
   identity on a byte/probability alpha, sigmoid on any
   out-of-range array. Runs first, on every rung, whether or
   not the current model needs it — the next model might.

## A/B fixture protocol (judging any matting change)

- Fixtures of record live in hatch
  `~/workspace/matting-ab-20261103/` (8 sources; the e2e pair
  is 01-valentina, painted/coloured background, sha256
  `9a8aa905…`, and 05-kaisa, cel source, sha256 `4b43b304…`).
  **Hash-verify fixtures after any transfer** before running;
  a drifted fixture invalidates the comparison silently.
- Run the candidate through the wrapper on the fixtures and
  compare coverage against the numbers of record (01 = 60.93%,
  05 = 79.99% under the default rung). A change that cannot
  reproduce the recorded coverage on unchanged settings has
  changed behaviour — name that before judging its edges.
- **State the semi-band definition before comparing shares.**
  The 2026-12-16 run's band (alpha 13–242) read 0.72% on a
  fixture whose 2026 A/B stats (a different band edge) said
  0.82 — definitional, not drift. Band shares from different
  definitions are not comparable numbers.
- Numbers support the sheets, never the reverse (D-221): the
  verdict on edge quality is the Owner's eye on composites;
  coverage and band statistics are the supporting evidence.

## Known limits (of record, not discovered per-run)

- Neither pinned model removes painted background content that
  touches the figure (cast shadows, furniture) — scene sources
  need a cleanup pass after matting.
- Neither model despills edge colour. Flat-magenta sprite
  sheets stay on the incumbent chrominance pipeline (it
  despills); a neural matte on a magenta source owes a chroma
  despill post-step.
- `vitmatte` stays dark until an intake pins its weights
  through the model gate.

## Skill-trust

Record the outcome at lane close via
`~/workspace/bin/skill-trust.py record` (self-reported unless
independently gated).

## Guardrails

- Preconditions: the source still is estate material cleared for this lane, the model name is on the pin allow-list, and the fixtures in play are hash-verified before any comparison.
- Forbidden: any bare rembg call; banned weights (the BRIA/RMBG family) by any name; hosted or cloud matting sessions — screened and NSFW material never leaves the box for matting; taking a library default cutout as an output.
- Stop conditions: a pin hash mismatches, a fixture hash drifts, or the requested rung is unpinned (vitmatte) — the run refuses with its named code and no substitute rung is used silently.
- Owner escalation: pinning a new model or rung, lifting a weight ban, or the edge-quality verdict on composites is the Owner's act (the Owner's eye, D-221).

## Outputs

- Artefacts and homes: the matte PNG with its provenance text chunks and .provenance.json sidecar, in the commissioning production's staging home; A/B comparisons as coverage and band figures against the numbers of record.
- Verification: provenance stamps present on every output, coverage reproduced against the recorded fixture numbers, and the semi-band definition stated with every share figure.
- Failure output: a refusal is recorded with its named MATTE-REFUSAL reason — no unstamped or silently substituted matte ships.
