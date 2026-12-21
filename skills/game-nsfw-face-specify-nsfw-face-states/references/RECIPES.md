# Generation recipes — proven stacks (Torogao rounds v5–v10)

Companion to `game-nsfw-face-specify-nsfw-face-states` SKILL.md. Every number
below is from a gated round report in
`records/`; where a weight was
never varied, it says so — do not invent precision.

## Base (all states)

- Checkpoint: **waiIllustriousSDXL_v170** (WAI-NSFW Illustrious
  v17), the workstation `~/models/strobe-gen/`.
- Sampler euler_ancestral / normal, **28 steps, CFG 5.5,
  1024×1024** for face work.
- Character identity block (hair, iris colour, heart pupils)
  fixed per character; state work never touches it.

## The gone stack (peak + torogao territory)

Expression LoRAs (the workstation strobe-gen dir):
`crossed_eyes` / `whitewash_eyes` / `MindBreak_ixl`.

- **Canonical gone stack** (v7 Face C, kept verbatim through
  v8/v9 for the torogao keeper 12305): crossed **0.45** /
  whitewash **0.85** / MindBreak **0.75**.
- Original emblem stack (first batch): crossed 0.85 /
  whitewash 0.75 / MindBreak 0.65 — stronger crossing, less
  white; superseded for faces, kept for the record.
- **Peak-height variant** (v10 O2 direction): from the gone
  stack, raise crossing toward **0.65** (v9's delta, which
  produced the only both-sides crossing) and hold whitewash at
  0.85; the roll-to-half-visible target is then selected on
  fy + solidity. Watch the known cost: whitewash dissolves
  irises into outline hearts (v6 ghosting) — if the series
  ghosts, drop whitewash a step before touching crossing.

## The edge recipe (iki-kake both variants, hanme)

Invented at v8 because the house base prompt's ahegao/torogao
tags plus ANY expression LoRA all push toward "gone":

- **LoRA-free.** No crossed, no whitewash, no MindBreak.
- Explicit **anti-gone negative**: rolled eyes, white eyes,
  empty eyes, unfocused eyes, crossed eyes, ahegao, torogao,
  tongue out — all negatived.
- **Tear hygiene** (v9 delta, load-bearing): every tear tag
  REMOVED from the positive and tears added to the negative.
  This, not a weight change, is what cleared the crying read.
- Uneven variant adds asymmetry wording ("uneven eyes,
  asymmetrical eyelids") and is selected on the shape test,
  not the wording — the model delivers a wink often; the
  measurement skill's wink test is the gate.

## Per-state deltas

- **Peak**: gone stack, peak-height variant. Negative adds:
  pleading, scared, crying, tears (fear/crying marker
  suppression). Select per the CURRENT F-05 band
  (FACE-STATES.md): visible-iris fraction 0.15–0.40 +
  crossing ≥ 80 px + solid sliver hearts. (The fy 0.13–0.30 /
  ≥ 40 px selection was the 19:32 half-visible calibration,
  superseded for F-05 by the user's 2026-10-26 20:18 ruling.)
  Revision rounds (contact sheet, 2026-10-26): sliver wording
  ("irises almost completely hidden… only the bottom sliver
  visible… pupils nearly touching at the inner corners") at
  crossed 0.65, and a crossed 0.85 round (the original emblem
  stack's crossing) for stronger convergence.
  **Round 2 (2026-10-26 20:50 ruling — target fraction
  0.08–0.18 + complete symmetric crossing):** three routes,
  12 candidates, NONE met the tightened band and NO swap was
  made (report: F05-ROUND2-REPORT.md in the sheet dir).
  (i) img2img from the 22355 keeper at denoise 0.45, stack
  0.85/0.85/0.75 — preserves the incumbent's eye geometry
  almost exactly; denoise ≤ 0.62 on this composition is
  cosmetic, it does not re-pose the eyes. (ii) img2img at
  denoise 0.62 with the lever split crossed **1.00** /
  whitewash **0.60** / MB 0.75 — the round's best route by
  measurement (seed 23355: lead fy ≈ 0.24, thickest solid
  rims) and STILL a complete-heart construction (fraction
  ≈ 0.29, lead nasal gap ≈ 90 px unchanged); one seed
  (23357) lost solidity anyway. (iii) txt2img at crossed
  1.00 / whitewash **1.00** / MB 0.90 — whitewash 1.00
  dissolves hearts to OUTLINE at scale (23359/23360) or
  detaches mini-hearts inside iris rings (23362); do not
  repeat. Crossed 1.00 produced no measurable crossing gain
  in any route. Strongest untried lever: masked eye-region
  inpainting on the keeper; a dedicated shirome LoRA does
  not exist on the workstation (census 2026-10-26).
  **Round 3 (2026-10-26 21:03 direction):** masked
  eye-region inpainting on 23355 (denoise 1.0,
  VAEEncodeForInpaint grow 4, post-composite pixel-exact
  outside the mask) broke the complete-heart geometry —
  best 24352 renders lash-clipped segments (fraction
  ≈ 0.23/0.26, gaps ≈ 52/≈ 12). Stack A (crossed 1.00 /
  whitewash 0.60 / MB 0.75) kept all hearts solid; stack B
  (0.45 whitewash / 0.85 MB) ghosted the second eye in
  3/5 — at this stack MindBreak, not whitewash, is the
  dissolution lever. **Round 4 (2026-10-26 21:14
  approval):** second pass from 24352, same stack and
  prompt, on Round-3 masks (6) and a shorter lash-band
  mask (4) — FALSIFIED: the repaint re-inflates segments
  to complete discs (median ≈ 0.35–0.40), the lead-eye
  gap stall (≈ 52 best) does not move, and the stack's
  solidity protection is single-pass only (ghosts in 5/10
  second-pass draws, 4 of them the second eye). Do not
  iterate full-repaint inpainting further on this
  composition; the remaining named lever is a shirome
  LoRA (none on the workstation; download decision).
- **Torogao**: gone stack verbatim + strengthened cum-drunk
  tail in the prompt (v8: this, not weights, separated 12305
  from the control). Drool positive; tears permitted.
  Select on solid heart mass, then slack (mouth width, drip
  length).
- **Ahetoro**: gone stack with crossed reduced toward 0.30
  (v6 Face B class: crossed 0.30 / MindBreak 0.55, no
  whitewash — it whites the irises out) and select mid-band.
- **Mesugao / pleading / neutral / hanme**: edge recipe
  family (LoRA-free). Pleading adds its Law-4 anchors in the
  positive (heart pupils, blush) rather than any LoRA.
- **Fucked silly**: MindBreak-forward from the gone stack
  (MindBreak 0.75, crossed varied per candidate), tongue-out
  positive (its home state). Since the user's 2026-10-26
  20:18 ruling the recipe is TEAR-POSITIVE (streams as
  pleasure-overflow, FACE-STATES.md F-10) and carries an
  anti-roll negative (rolled/mostly-white/empty eyes out) so
  the heart pupils stay present at mid gaze; tears are
  REMOVED from this state's negative.

## Discipline

- One variable per round: weight, wording, or negative set —
  never two (the rounds' rejection tables are the evidence
  this works).
- Seed series per face per round: 6 minimum, 12 for a new
  state. All candidates stay on the workstation; rejection reasons are
  recorded against every seed (a rejected seed with no reason
  is a lost lesson).
- GPU: the workstation A6000, CUDA_DEVICE_ORDER=PCI_BUS_ID, nice -n 10,
  serialize behind other GPU work.
