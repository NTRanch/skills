---
name: game-nsfw-character-build-mature-avatars
description: >-
  Build mature-appearance full-body sprite variants with Aseprite-native
  Lua: write and gate the Lua helpers first, trial on one character with
  pixel-identical round-trip and adversarial cases, compare honestly
  against the reference implementation with pixel-diff stats, and run the
  collection only after explicit user approval. Trigger when the user asks for
  mature variants of the Light Show companions or to run/extend the mature
  pipeline.
---


# Mature-Avatar Pipeline

> **Terminology (the user's directive 2026-10-05):** the current companion
> art is **chibi** (character picker, title screen, wherever that style
> fits). The "mature" variants are **young adult** — early 20s, clearly
> adult but NOT aged up. Target the apparent age of Séraphine's mature
> sheet, never older.

Produce drop-in young-adult-appearance variants of the companion sprite sheets
— same outfits, accessories, palettes, hairstyles, and atlas grid; adult
proportions and faces — using Aseprite-native Lua instead of an external
pixel pipeline. The pipeline exists because a variant that is 99% right
but shifts one pixel row breaks its atlas indexing; helpers are
proven on one character before the collection ever runs.

> **Prerequisites:** `tiger-style-aseprite` first (batch contract, CLI flag
> order, Lua script contract), then `tiger-style-lua` for the helpers.

> **Status 2026-09-30:** the helper script and the Séraphine trial are
> complete and verified. The collection run on lattice, linka, and ondine is
> **still pending the user's explicit go-ahead** — do not start it on your own
> authority.
>
> **Update 2026-11-30 (collection run + helper promotion):** the collection ran
> under the user's D26 ruling and all three characters PASS every gate
> (record: `~/app`).
> The collection run found the trial-era helper **degraded on the workstation** (see §1)
> and repaired it in a collection copy; on the user's ruling (2026-11-30, decision
> walk item 5) that repaired build is now the **canonical helper** at
> `~/mature_variant_aseprite.lua`, sha256
> `c600e9d8015bb3e20e0815c32b21c698d955bd8103a57f1b9db97cdaac080202`.
> The degraded trial-era helper (sha256
> `6e665d7921be43c607158bf0a2b6933a4f15b737e5ca8bfcc9fd0b1b37f07896`) is
> preserved beside it as `records/`
> — evidence of the defect; never restore it as the working helper.

Plain-English version: you write the pixel-morphing scripts first and
prove they are safe, test them end to end on one character, measure exactly
how close the result is to the old pipeline's output, show a comparison the
user can read on his phone — and only then, with his word, run the rest.

## 1. Write the Lua helpers first

No character is touched until the helpers exist. Every helper script must
satisfy the `tiger-style-aseprite` Lua script contract (batch mode, no UI,
`app.params` input, transactions, version guards).

- **Gate:** `luac5.3 -p` (Lua 5.3, matching Aseprite's embedded runtime)
  must be clean on every script before it ever runs under Aseprite.
- **Known platform finding (Aseprite 1.3.18.6-dev, API 41):**
  `Image:resize()` behaved as nearest-neighbor regardless of the method
  string passed. Do not trust the method parameter — if you need bicubic or
  Lanczos-3, implement the filter in Lua and verify the output against a
  reference. Re-probe on newer Aseprite before assuming this is fixed.
  **This trap bit in production (2026-11-30 collection run):** the trial-era
  helper resampled via `Image:resize{method="bilinear"}` and silently
  produced nearest-neighbor output on the workstation — a Séraphine control re-run
  measured 22.6% exact / max 176 against the trial standard (53.813% /
  max 10). The canonical helper (see Status) therefore resamples
  **hand-rolled**: separable PIL-style resampling, Keys bicubic (a=−0.5)
  for the body, Lanczos-3 for the head, support widened by the downscale
  factor — and it writes the mood bar **per pixel** (`drawPixel` replaces;
  `drawImage` alpha-composites and erases stored RGB under transparent
  bar rows). Re-trialling the repaired build on Séraphine measured
  95.220% exact / max 9, exceeding the trial standard. Any future helper
  change re-runs that Séraphine control before touching a character.

## 2. Trial on ONE character in scratch space

Pick one character (Séraphine was the trial subject). Run headless:

```
aseprite -b <input.aseprite> --script mature_variant.lua --script-param ...
```

Verify the full contract before anything else:

- **Tags:** exactly the 6 expected tags — `idle`, `blush`, `wink`,
  `pout`, `celebrate`, `alarmed`.
- **Frames:** 24 frames, correct durations (0.18 s each in the trial).
- **Round-trip:** export PNG → reimport → compare against the `.aseprite`
  render. Must be **pixel-identical**. Any difference is a pipeline bug,
  not noise.

## 3. Adversarial cases

Feed the script malformed inputs (missing sprite, wrong color mode,
missing params, out-of-range values) and verify each is rejected with a
**precise error message** and **no stray output files**. A script that
fails messily in batch mode will poison a collection run silently.

## 4. Compare against the reference — honestly

If a reference implementation exists (the Python pipeline in the trial),
diff its output against the Aseprite output over **all** pixels and
report:

- % of pixels exactly equal
- maximum absolute channel difference
- mean absolute difference
- count of pixels differing by more than 5

Trial numbers (Séraphine, 442,368 px): 53.813% exact, max abs diff 10,
mean diff 0.238, 190 px differed by more than 5, none by more than 10.
Report the numbers you get — never claim parity the numbers do not
support. Small systematic differences (resampling kernels, rounding) are
expected; unexplained large ones are not.

## 5. Phone-readable comparison, then collection approval

Build a side-by-side montage (standard vs. reference-mature vs.
Aseprite-mature) the user can read on his phone. The collection run on the
remaining characters happens **only after explicit user approval** of the
trial — and the script is committed/pushed only with its own
authorization.

## 6. Atlas contract is sacred

Variant sheets keep the identical grid as the base sheets (the game:
96x192 cells, 4 frames/row, 6 mood rows) so they stay drop-in compatible.
PNG and its Rust constants are authoritative; JSON sidecars are
documentation only. Never add a runtime variant selector without new
authorization.

## Activation

A dedicated activation tool wraps this skill at load time. The
`<skill_content>` envelope is applied by the harness — it is never baked
into this file. This skill ships no bundled resources, so the envelope
carries an empty manifest:

<skill_resources>
</skill_resources>

- **Dedup:** the harness tracks activated skills per session. If this skill
  is already in context, skip re-injection — never load it twice.
- **Subagent delegation:** recommended. The trial is one bounded
  deliverable; each collection character is one bounded deliverable per worker.
  Keep the atlas contract and the approval gate in every brief.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
