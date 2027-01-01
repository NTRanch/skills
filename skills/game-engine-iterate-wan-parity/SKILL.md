---
name: game-engine-iterate-wan-parity
description: >-
  Iterate Wan native parity in torogao: hypothesis-lane discipline against
  the ComfyUI/Diffusers oracle — one hypothesis per lane, both sides' data
  extracted two independent ways, planted-perturbation controls, and verdict
  discipline where a confirmed delta is not a confirmed cause. Use when
  running or commissioning a Wan parity hypothesis lane, when comparing the
  native route against the oracle, or when reading the parity state of
  record. Trigger keywords: Wan native parity, parity hypothesis lane,
  LANE-I, sigma sequence divergence, H8 eliminated as cause, H9
  first-step prediction resumption point, oracle comparison, frame-80
  retention. Do not use for general torogao feature work or for authoring ComfyUI workflows — the oracle is a comparison target only.
compatibility: Requires primo heavy compute under the broker policy (one heavy job at a time, A6000 preferred, device verified by probe) and the ComfyUI/Diffusers oracle environment of record.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: research-and-evaluation
  content_label: adult
---

# Wan Native Parity — hypothesis-lane iteration in torogao

torogao lane (origin_lane: ntranch, content_label: nsfw — torogao owns the
estate's NSFW media workflows). Record of record:
`~/workspace/torogao-native-parity-20261130/LANE-I-RECORD.md` (§§7–12 are the
worked examples of every rule below). The native route is torogao's Wan
image-to-video path; the **oracle** is the ComfyUI/Diffusers route over the
same checkpoints, prompts, and contract.

## 1. The bar and the standing verdict

- Full-B contract of record; the discriminating measure is **frame-80
  retention** (ball-persistence instruments of record, unmodified).
- Oracle B of record: **95.27%** retained at frame 80. Native of record:
  ~41–43%.
- **Parity bar: ≥85% frame-80 retention.** Until a native run meets it,
  §7.5's verdict stands verbatim: **parity NOT ESTABLISHED**. No lane
  softens, re-scales, or re-states the bar; a lane either meets it or
  reports against it.

## 2. The standing commission (shape)

The Owner's standing commission (2026-12-01 14:21 PT) authorises iterating
this programme **without per-step permission** — hypothesis tests, follow-on
candidates, and new hypotheses as evidence demands — until parity is solved.
**The commission is currently PAUSED** under the Owner's priority order of
2026-12-01 15:44 PT (all lanes redirected to the skills/tool-calls
build-out; LANE-I §13.4): no new parity lane runs while the pause stands.
The standing commission resumes when the Owner lifts the priority order,
and **H9 (first-step prediction comparison) is the sole named resumption
point**. Surface to the Owner only on:

- **conviction** (a hypothesis confirmed *as cause* by its discriminating
  experiment),
- **intrinsic proof**, or
- **parity** (the bar met).

Hypothesis-space exhaustion is also a surfacing event: when every named
candidate is eliminated, STOP and return to the Owner rather than inventing
the next hypothesis from inside the lane (the §10.5 shape).

## 3. Hypothesis-lane discipline

1. **One hypothesis per lane.** Name it (H<n>), state the mechanism it
   claims, and fix the verdict shapes **in advance**, before any run:
   what result confirms, what result eliminates, what the lane does in each
   case. A lane varies exactly one thing against the route of record.
2. **Read both sides from their own source first.** The mechanism is derived
   from the oracle's own code and the native route's own code, firsthand,
   before extraction (H8 §12.1 is the model: both schedule constructions
   read from source, and the constructions already differed in one named
   place before any measurement).
3. **Extract both sides' data two independent ways.** Function level (each
   engine's own construction, in its own venv) **and** in-run (a capture
   hook inside the real run). The two must agree elementwise; the in-run
   hook must be proven non-perturbing (H7: the hook-instrumented oracle run
   reproduced the clip of record byte-identically; H8 names its clip
   re-proof NOT RUN, environmental, when the host OOM killed the run after
   the data was banked — named, not waived).
   Instrument dead ends are recorded so they are not re-walked (H7/H8: the
   runpy server wrapper is a dead end; the temporary custom-node pack is
   the clean oracle instrument — removed in the same act as close-out).
4. **Controls in the same session, always:**
   - **Twin control** — the identical extraction/run twice; byte-identical
     hashes or the reading is sampling luck, not a property of the path.
   - **Wrong-seed / perturbation control** — a changed input must change the
     output (seed-sensitive, not constant).
   - **Planted-perturbation control** — plant a known delta in a scratch
     copy and require the diff instrument to report it at the right index
     with the right magnitude (H8: +1e-3 at index 7 → first divergent index
     7, max |Δ| 9.99987e-04, other 20 positions exact — TRIPPED as
     designed).
   - **Instrument validation** — the measuring instruments reproduce the
     record's existing numbers on the clips of record before they are
     trusted on new runs.
   A clean result without its control in the same session is UNVERIFIED,
   not PASS.
5. **One-variable proof for any rebuild.** A test build lives in a
   lane-local variant tree; the route of record is never disturbed.
   Prove the swap is real at every layer the claim touches (H5/H6 pattern:
   weights bitwise, tree census diff = exactly the intended files,
   conditioning/probe rel_rms, run-log marker proving the claimed path
   ran). Verify the route of record unchanged at close: seat driver hash,
   live file hashes, full tree census identical to the pin.
6. **Environmental faults are recorded as environmental, never waived** —
   OOM by a foreign tenant, a host reboot mid-chain, a self-matching waiter
   (the primo waiter-loop trap family: process checks must be exe-verified
   via /proc). Dead attempts that produced no evidence are not counted as
   runs.

## 4. Verdict discipline

- **A confirmed delta is not a confirmed cause.** H8 confirmed a real
  schedule-level delta; that does not establish it causes the failure. The
  **discriminating follow-up experiment is named in the same record** that
  confirms the delta (for H8: inject the oracle's captured schedule into
  the native route through the scheduler's custom-sigmas path and re-run
  full-B under the §8 instruments — a run that then follows the oracle
  family convicts H8, and the injection is the cure's shape; one that
  still fails eliminates H8 as cause despite the delta). No cure is
  attempted inside the characterisation lane.
- **Plausibility is not proof.** A delta "of the right family" is a reason
  to commission the discriminating experiment, never a verdict.
- **Rule-13 corrections are banked in LANE-I-RECORD.md**: when new data
  corrects an earlier section, strike the superseded text in that record,
  dated, pointing at the correcting evidence, in the same act that banks
  the correction (model: §12.5's correction of §8.2's H3 arithmetic — the
  boundary claim was computed on an assumed grid; the captured grid moved
  the switch from the assumed step to step 8 and the correction is written
  at both places).
- Eliminations are stated as eliminations, with the held controls that make
  them stick. "No §X statement is contradicted" / "superseded only in that
  its open question is now answered" — say exactly which.

## 5. State of record at writing (2026-12-01, LANE-I §§7–13)

- **H1** trajectory, **H2** VAE decode, **H3** expert boundary, **H4**
  settings, **H5** text encoder (§9: fp8 UMT5 swap, embeddings rel_rms
  0.064/0.107, retention 43.18% — failure family unchanged), **H6** DiT
  dequant (§10: oracle-order dequant + activation round-trip, 24.1% of DiT
  weight elements differ, retention 41.71% — eliminated; hypothesis space
  as then named exhausted, STOP, returned to Owner), **H7** initial latents
  (§11: **bitwise identical** both routes, function-level and in-run,
  2,150,400 elements, 0 differing — eliminated at step 1; no replay run,
  because injecting the oracle latent would inject the tensor the native
  route already starts from and cannot discriminate).
- **H8 — delta CONFIRMED (§12), ELIMINATED as the cause (§13):** the
  per-step sigma sequences diverge.
  Native grid is stretched — diffusers `set_timesteps` builds its 20-point
  grid by `linspace` between sigma_max and a sigma_min that is
  `shift(0.001) ≠ 0`, while ComfyUI's `simple` scheduler subsamples the
  1000-point table at the 1/20 points. Same settings, same shift formula
  `5s/(1+4s)`, different grids — which is why H4's settings-level match
  could not see it. Indices 1–19 all diverge, monotone in size, **max |Δ|
  0.1839 at index 19**; against the fp64 textbook schedule the oracle
  matches to 6.2e-08 while the native deviates by 0.1839 — **the native
  sequence is the deviant one**. Derived consequence: the expert switch
  lands at step 8 (8/12 split) natively vs step 10 (10/10) on the oracle.
- **§13 discrimination test RAN — H8 ELIMINATED as cause:** the
  schedule-injection experiment named in §4 was executed (LANE-I §13).
  The oracle's sigma schedule was consumed **bit-exact** inside the
  native route (in-run consumption proof TRIPPED, hash-exact; sham
  control with the native's own grid through the same path TRIPPED at
  trajectory level; planted perturbation TRIPPED at index 7), and the
  native run still produced the native failure family: frame-80
  retention **43.72%** against the ≥85% bar and the oracle's 95.27%.
  The §12 sigma delta is real and mechanised, but **not causal**; the
  cure shape §12.6 hypothesised (inject the oracle schedule) is
  therefore not a cure, and no cure is landed. §7.5's parity verdict
  (**NOT ESTABLISHED**) stands unchanged.
- **H9 is the sole named resumption point** (first-step prediction
  comparison — feed both engines the proven-identical initial latent
  and identical embeddings, compare the first predicted step; the
  first divergent step localises the component). The programme is
  **PAUSED** under the 2026-12-01 15:44 PT priority order (§2 above);
  H9 runs only when the Owner lifts the pause.

Update this section only from LANE-I-RECORD.md, in the same act as the lane
that moves the state.

## 6. Lane hygiene

- Heavy compute under the primo policy: one heavy job at a time, A6000
  preferred (target by UUID / verified device probe — torch and plain-CUDA
  enumeration orders differ on primo; see TOOLS.md), good-neighbour yields.
- All H-lane work lives in the lane dir (instruments, variant trees, diag
  drivers, runs); temporary oracle hooks are removed and the server
  verified dark (unit inactive, port closed, GPU released) at close.
- Audio silence: files only, nothing played. No pushes from a parity lane.
- **Skill-trust:** the parity lanes of record filed no skill-trust outcome
  (the record and the primo trap notes governed, no custom skill materially
  used) — follow that precedent honestly: record an outcome only for a
  skill actually materially used.

## Guardrails

- Preconditions: one named hypothesis, stated before the lane runs; both sides' data extractable two independent ways.
- Forbidden: running two hypotheses in one lane; treating a confirmed delta as a confirmed cause; claiming parity from a single extraction route.
- Stop conditions: the planted-perturbation control does not register — the lane's measurements are void and the lane stops.
- Owner escalation: accepting a parity verdict that retires a hypothesis class, and any change to the standing bar, are the Owner's rulings.

## Outputs

- Artefacts and homes: the hypothesis-lane record in the parity workspace of record (LANE-I record line), carrying both extraction routes' data and the verdict.
- Verification: planted-perturbation controls register on both sides; the two independent extractions agree before any delta is claimed.
- Failure output: a void lane is recorded as void with the failed control named — never as a negative result.
