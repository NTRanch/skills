# N-1 Adaptation Pack — long-cycle full-cadence (stage 4, pack 1)

Stage-4 adaptation pack for family **N-1 · Long-cycle full-cadence**,
extending `game-nsfw-grammar-author-long-cycle-full-cadence` (SKILL.md). Built
2026-11-23 under the Owner's stage-4 scoping ruling (N-1 first).

**Lane law (Bloch).** This pack distils TECHNIQUE ONLY: measured
grammar, discriminator bounds, exemplar post IDs and their measured
features. No pool media, no content descriptions. Provenance:
`origin_lane: ntranch-study` · `content_label: nsfw-pure`. Local
custom-skills tree only; never a qompassai repo or caller.

**Sources.** Every number below traces to a named artifact in the
programme dir (primo `~/.local/share/pax/favs-mass-re-20261123/`):

- Discriminator: `APPLY-V3.md` (the v3 tightening apply record).
- Census: `assignments-v7.jsonl`, sha256
  `b8383c7ba3a1d05bd015d56ec1859ca85ed830a6d1846339f8260043e86d2a8a`
  (re-confirmed at pack build; counted directly from the file).
- Founder features: `features.jsonl` (stage-3 wave measurements),
  cross-checked against `references/measured-evidence.md` in this
  skill (period seconds = lag_frames / fps from the same record).

## 1. The discriminator, exact (v3 tightened test)

Verbatim from `APPLY-V3.md` §2 — the full `t_N1` condition set,
each bound with its founder basis (n = 48 founders):

| Condition | v3 bound | Founder basis |
| --- | --- | --- |
| kind | == video | 48/48 |
| audio | sounded | 48/48 |
| cadence class | ∈ {tweened, mixed} | 39 tweened + 9 mixed, 0 held |
| period | accepted, lag ≠ 3 f | lags 8–42 f |
| period band | 0.133–1.404 s | founder min–max (kept; percentile narrowing measured to cost up to 15 founders) |
| period r | ≥ 0.60 | founder p05 = 0.6054 |
| still_run_count | ≤ 5 | founder p95 = 5.65 |
| exact_repeat_fraction | ≤ 0.03 | founders 0–0.0248 |
| median_delta | ≥ 1.0 | founder min = 1.086 |
| large_step_fraction | ≤ 0.01 | founder max = 0.0076 |

Effect of the tightening (`APPLY-V3.md` §4): pool matches
228 → 167; N-1 membership rows 220 → 168; founder check 43/48
(the 5 exceptions in §2 are members by ruling, not by test).

## 2. Membership census (assignments-v7)

Counted from `assignments-v7.jsonl` (596 rows) at pack build:

- **N-1 memberships** (rows whose `families` contains N-1): **181**
- **N-1 primaries** (`primary_family` == N-1): **63**
- **Founders: 48/48 are N-1 members, and 48/48 carry primary N-1**
  in v7 — the founding set survived every apply (v3 tightening,
  v4–v6 walks, v7 WS1 sitting) intact.

The 48 founders are the members of clusters C-03 (16), C-06 (12),
C-14 (6), C-15 (6), C-17 (5), C-28 (3), admitted by stage-3 walk
ruling 1 (2026-11-23); full table in §3.

**Members by ruling — the five founder exceptions.** These fail
exactly one tightened condition each (`APPLY-V3.md` §3) and are
members by ruling 1 regardless; the gate governs matching, they
mark the family's genuine edge:

| Post | Cluster | Failing condition | Value |
| --- | --- | --- | --- |
| 11000923 | C-03 | period r ≥ 0.60 | r = 0.504 (also the longest founder period, 1.403 s) |
| 7327893 | C-03 | period r ≥ 0.60 | r = 0.563 |
| 9418871 | C-14 | still runs ≤ 5 | 6 |
| 12253898 | C-14 | still runs ≤ 5 | 8 |
| 8837660 | C-15 | still runs ≤ 5 | 13 |

## 3. Founder exemplar table (the calibration set)

The 48 founders with the measured features a scene author
calibrates against. Period lag / r / median_delta /
large_step_fraction / still runs / cadence from `features.jsonl`;
period seconds from the same records via
`references/measured-evidence.md`.

| Post | Cluster | Period lag | Period | r | median_delta | large_step_frac | Still runs | Cadence |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 11000923 | C-03 | 42 f | 1.403 s | 0.504 | 10.730 | 0.0000 | 0 | tweened |
| 11882673 | C-03 | 21 f | 0.700 s | 0.633 | 10.056 | 0.0000 | 0 | tweened |
| 4442425 | C-03 | 14 f | 0.467 s | 0.833 | 4.823 | 0.0000 | 0 | tweened |
| 4502078 | C-03 | 13 f | 0.434 s | 0.770 | 9.679 | 0.0000 | 0 | tweened |
| 4750061 | C-03 | 15 f | 0.500 s | 0.858 | 6.010 | 0.0000 | 0 | tweened |
| 5064984 | C-03 | 15 f | 0.500 s | 0.795 | 6.117 | 0.0000 | 0 | tweened |
| 5132820 | C-03 | 12 f | 0.400 s | 0.779 | 2.906 | 0.0000 | 1 | tweened |
| 5214637 | C-03 | 16 f | 0.534 s | 0.762 | 5.869 | 0.0000 | 0 | tweened |
| 5291672 | C-03 | 15 f | 0.500 s | 0.649 | 3.192 | 0.0000 | 0 | tweened |
| 5991766 | C-03 | 13 f | 0.434 s | 0.795 | 5.533 | 0.0000 | 0 | tweened |
| 6584592 | C-03 | 18 f | 0.600 s | 0.808 | 9.219 | 0.0000 | 0 | tweened |
| 7327893 | C-03 | 15 f | 0.502 s | 0.563 | 4.586 | 0.0000 | 0 | tweened |
| 7523461 | C-03 | 11 f | 0.460 s | 0.628 | 9.931 | 0.0000 | 0 | tweened |
| 7833532 | C-03 | 16 f | 0.534 s | 0.670 | 11.762 | 0.0000 | 0 | tweened |
| 7981671 | C-03 | 21 f | 0.875 s | 0.795 | 11.825 | 0.0000 | 0 | tweened |
| 8228116 | C-03 | 12 f | 0.502 s | 0.604 | 3.496 | 0.0000 | 1 | tweened |
| 10464174 | C-06 | 8 f | 0.267 s | 0.938 | 2.042 | 0.0055 | 3 | tweened |
| 11728028 | C-06 | 8 f | 0.267 s | 0.837 | 2.922 | 0.0068 | 1 | tweened |
| 11787995 | C-06 | 8 f | 0.267 s | 0.928 | 2.473 | 0.0043 | 0 | tweened |
| 12349818 | C-06 | 14 f | 0.561 s | 0.882 | 3.056 | 0.0015 | 0 | tweened |
| 12474878 | C-06 | 10 f | 0.417 s | 0.913 | 2.505 | 0.0037 | 1 | tweened |
| 4176989 | C-06 | 8 f | 0.333 s | 0.975 | 1.086 | 0.0066 | 0 | tweened |
| 5193233 | C-06 | 8 f | 0.267 s | 0.882 | 2.985 | 0.0076 | 1 | tweened |
| 5193237 | C-06 | 8 f | 0.267 s | 0.915 | 6.171 | 0.0017 | 0 | tweened |
| 5447443 | C-06 | 8 f | 0.267 s | 0.940 | 2.215 | 0.0036 | 0 | tweened |
| 7528991 | C-06 | 10 f | 0.400 s | 0.909 | 1.911 | 0.0055 | 0 | tweened |
| 8766972 | C-06 | 8 f | 0.267 s | 0.929 | 3.268 | 0.0065 | 0 | tweened |
| 9738120 | C-06 | 8 f | 0.320 s | 0.947 | 5.428 | 0.0016 | 0 | tweened |
| 11927923 | C-14 | 8 f | 0.267 s | 0.832 | 5.564 | 0.0000 | 1 | tweened |
| 12087024 | C-14 | 19 f | 0.634 s | 0.773 | 5.812 | 0.0000 | 1 | tweened |
| 12253898 | C-14 | 11 f | 0.367 s | 0.893 | 4.781 | 0.0000 | 8 | tweened |
| 6248477 | C-14 | 10 f | 0.334 s | 0.754 | 4.524 | 0.0000 | 0 | tweened |
| 6994922 | C-14 | 10 f | 0.334 s | 0.754 | 4.499 | 0.0000 | 0 | tweened |
| 9418871 | C-14 | 17 f | 0.680 s | 0.717 | 4.519 | 0.0000 | 6 | tweened |
| 4547667 | C-15 | 14 f | 0.467 s | 0.850 | 6.074 | 0.0000 | 5 | mixed |
| 5197953 | C-15 | 11 f | 0.367 s | 0.819 | 9.063 | 0.0000 | 2 | tweened |
| 7565467 | C-15 | 8 f | 0.267 s | 0.903 | 5.082 | 0.0000 | 1 | tweened |
| 7938420 | C-15 | 15 f | 0.502 s | 0.794 | 10.906 | 0.0000 | 0 | tweened |
| 8837660 | C-15 | 8 f | 0.267 s | 0.840 | 7.281 | 0.0000 | 13 | mixed |
| 8844487 | C-15 | 20 f | 0.800 s | 0.633 | 6.333 | 0.0031 | 0 | tweened |
| 12173849 | C-17 | 8 f | 0.267 s | 0.917 | 4.181 | 0.0053 | 3 | mixed |
| 12371209 | C-17 | 30 f | 1.001 s | 0.800 | 3.168 | 0.0000 | 2 | mixed |
| 6280085 | C-17 | 8 f | 0.267 s | 0.964 | 3.778 | 0.0008 | 1 | mixed |
| 6346607 | C-17 | 8 f | 0.267 s | 0.815 | 1.547 | 0.0038 | 2 | mixed |
| 8595312 | C-17 | 8 f | 0.333 s | 0.814 | 2.466 | 0.0052 | 2 | mixed |
| 11939260 | C-28 | 8 f | 0.133 s | 0.968 | 1.658 | 0.0016 | 3 | mixed |
| 5452603 | C-28 | 8 f | 0.133 s | 0.997 | 2.220 | 0.0000 | 1 | tweened |
| 7604817 | C-28 | 22 f | 0.367 s | 0.608 | 3.733 | 0.0007 | 2 | mixed |

Calibration reading: the modal founder period is 0.267 s (13 of
48, `APPLY-V3.md` §1); founder period r median 0.817, median_delta
median 4.56 (same source). Aim at the centre — r ≥ 0.8,
median_delta 2–7, still runs 0–1 — not at the gate edges.

## 4. The grammar distilled (authoring rules)

Each rule traces to a §1 bound or a §3 founder pattern.

1. **The cycle is a duration.** State the period in seconds,
   inside 0.133–1.404 s; derive the frame lag from the delivery
   rate, never the reverse. A spec that names a frame count as
   the cycle has already left the family (walk ruling 1).
2. **All motion is phase of the one cycle.** Poses, accents and
   secondary motion share the cycle clock; at this period the
   cycle is perceptible as rhythm, so entrances and exits land
   on phase, not near it (founder pattern: every founder carries
   an accepted period at r ≥ 0.504, gate r ≥ 0.60).
3. **Cadence never parks.** Stillness is an incident, not a
   structure: no still run over 5 frames under the gate (founder
   median 0; the 6/8/13-run founders are the ruled edge, §2).
   Where a passage wants quiet, shrink phase amplitude instead
   of holding.
4. **Motion has a floor and a smoothness ceiling.** Median
   per-frame delta ≥ 1.0 (founder min 1.086) — the frame is
   never near-static; large-step fraction ≤ 0.01 (founder max
   0.0076) — motion is continuous, with no jumps or cuts inside
   the cycle. Cadence class is tweened or mixed, never held.
5. **No exact repetition inside the span.** Exact-repeat
   fraction ≤ 0.03 (founders 0–0.0248): cycles recur as rhythm,
   not as pasted frames; variation rides on the phase, not on
   duplicated material.
6. **Closure is not the discipline.** Only 4 of 48 founders
   close at the seam (`APPLY-V3.md` §1); the family is a sounded
   scene grammar, not a loop family. Do not spend the seam
   budget here — spend it on phase discipline (rule 2). (The 4
   closing founders: 7523461, 8228116, 12173849, 12371209, per
   `references/measured-evidence.md`.)
7. **The scene is a span of many cycles.** Founders run
   5.0–139.8 s with cycle counts 7.1–524 (median 87.5,
   `APPLY-V3.md` §1): author the span as an integer number of
   cycles over a sounded scene, not as a single loop with an
   outro.
8. **Sounded by construction.** All 48 founders carry sounded
   audio (onsets 14–1118, median 191; voiced spans 1–82,
   median 12 — `references/measured-evidence.md` digests). A
   silent render exits the grammar toward the loop families.

## 5. Authoring guidance — code-as-animation (D-1397)

D-1397: shipped animation is code — a frozen, hashed scene spec
compiled through a timeline compiler to rig/curve data,
double-rendered byte-identical. This section is grammar-level
guidance for writing such a spec in the N-1 grammar. **The pack
does not know the timeline compiler's spec format or interface**
— no field names, syntax or tooling are asserted here; where a
spec mechanism is needed, the guidance names what the spec must
*express*, and the compiler's own documentation governs how.

- **Cycle declaration.** The spec states the cycle period in
  seconds (rule 1) and the delivery frame rate separately; the
  frame lag is a derived quantity. If the delivery rate changes,
  the period — and therefore the scene's identity — does not.
- **Beat placement.** Place beats at cycle phases (fractions of
  the period), and place scene-level events at integer cycle
  counts across the span (rule 7). A multi-second cycle carries
  several perceptible beats; sub-beat accents belong at stated
  phase offsets, so a re-render at another rate keeps every
  accent's rhythmic position.
- **Cycle closure in the spec.** Although the measured family
  does not close at the seam (rule 6), a frozen spec must still
  state the pose/phase at the cycle boundary explicitly: under
  D-1397 the same spec renders byte-identically twice, so any
  boundary the spec leaves implicit is a place two renders can
  diverge. State the boundary; let the grammar, not the seam,
  carry the rhythm.
- **Stillness budget.** Encode quiet passages as reduced phase
  amplitude with the cycle still running (rule 3); a spec-level
  hold longer than 5 frames at delivery rate breaks the gate.
- **Two-body scenes — the stress-test note.** This grammar is
  the pacing layer for the two-body stress test: both bodies
  share the one cycle clock, and each body's beats are phase
  offsets on that shared clock, stated in the spec. Two
  independent clocks would dissolve the family's single-period
  invariant (every founder carries exactly one accepted
  period); synchrony and counterphase are both expressible as
  offsets, and the choice between them is an authoring decision
  the spec must make explicitly.
- **Gate before freeze.** Before a spec is frozen, check the
  rendered result against §1 as a measurement target: accepted
  period in band at r ≥ 0.60, still runs ≤ 5, median_delta
  ≥ 1.0, large_step_fraction ≤ 0.01, exact repeats ≤ 0.03,
  sounded track present. A scene that cannot pass its own
  family's discriminator is not an N-1 scene, whatever its
  intent was.
