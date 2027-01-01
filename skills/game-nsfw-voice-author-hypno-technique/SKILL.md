---
name: game-nsfw-voice-author-hypno-technique
description: >
  Author estate-original hypnosis audio for Torogao under the NTRanch/adult lane: the studied
  Bambi-genre corpus and its confidence discipline, SSB-AM subliminal encoding (T1/T2), layered-track
  construction (T3-T5), induction/session script architecture (T6), Addition D production law, and the
  named Torogao build gaps. Use when authoring a hypnosis session, encoding or verifying a subliminal
  layer, structuring an induction script, or planning hypno-track bindings. Trigger keywords: hypnosis
  authoring, subliminal encode, SSB-AM, binaural session, induction script, Addition D, hypno track. Do not use for SFW narration or any non-hypnosis voice work — this skill authors estate-original hypnosis audio under the adult lane and its copyright spine.
compatibility: Requires the estate workspace on hatch — the hypno-corpus programme records of record and the Torogao tree of record (hatch mirror ~/.GH/NTRanch/torogao) whose §§4–6 build state the authoring binds to; the studied corpus itself sits on primo and is read in place, read-only.
metadata:
  domain: art-and-media
  content_label: adult
---

# Hypno Technique — subliminal authoring for Torogao

Landed 2026-11-02 from the hypno-corpus programme (`~/workspace/hypno-corpus-20261102/`: `CENSUS.md`,
`TECHNIQUE-SPEC.md` T1–T11, `TOROGAO-HYPNO-CAPABILITY.md`). Skill-first: this skill teaches the
technique and the authoring discipline around atelier / torori / Torogao as they exist today. The
Torogao build it names (§5) **has landed** — torogao `e4cb21d1` (branch
`pax/fathom-trio-20261107`), with the G-1 glide extension at `9d89769`; §5 records the build
state as last verified against that tree (2026-11-07). **Re-verified 2026-12-01:** both
`e4cb21d1` and `9d89769` are ancestors of the primo mirror's `origin/main` at
`e8a7847dc0625dc173b9666a2daee913dde1f3e7` (`~/.GH/NTRanch/torogao`, observed via
primo-ssh 2026-12-01); §§4–6 were corrected below where that tree contradicts them.
**Pin refreshed 2026-12-01 (drift lane D1):** all three hashes re-verified as
ancestors of current `origin/main` `d452f9b97ed5f81b8b628d4cc4f45a43e33db171`, and
every verb named in §§4–6 re-censused present at that ref — the landed-state claims
stand; only the pin moved (drift item S2, `skill-card-audit-20261201/buildout/D1.md`).
Practice: a skill that names build state
cites the tree revision it was last verified against — a stale claim here cost the 2026-11-07
trio study its first hour in re-survey.

**Lane: NTRanch / adult lane only.** Hypnosis material is adult-lane estate work. It is never
registered in the ai.qompass registry, never routed to Azoth, and public artifacts carry studio
attribution (Nice Thoughts Ranch) only.

## 1. Copyright discipline — the spine of this skill (LAW)

The corpus's affirmation and script **texts are study material only**. They are never reproduced,
shipped, quoted into a project, or used as generation fodder — verbatim or near-verbatim. Everything
the estate ships is **estate-original text authored from the structural specs** in §3: the grammar,
the block architecture, the encoding parameters. Methods are adopted; words are not.

This is law, not boilerplate. It is also what makes shipped material Torogao-authorable data (§5d)
rather than lifted content: affirmation-set records carry a licence/provenance field, and the
validator posture is to refuse a set whose provenance names a studied creator. When in doubt about
whether a line is estate-original or remembered corpus text, stop and rewrite it from the structure,
not from memory of the text.

## 2. The corpus and its evidence discipline

The corpus is a **text-side decomposition of a Bambi-genre subliminal-audio catalogue**, at primo
`~/.local/share/ntranch-game-re/hypno/`: **1,777 files**, and **no audio** except the AAC track inside
one visuals `.mp4`. Per studied track there is a narration transcript (audible layer) and, where
reported, a hidden-layer transcript, all compiled by one third-party pipeline. It is method/structure
evidence about how these tracks are built — not a media library.

**Census method:** in-place, read-only filename/structure census via `primo-ssh`; sha256 on evidence
files; nothing moved, played, or extracted.

**Confidence tiers govern everything.** Of 726 hidden layers, only **7 VERIFIED + 44 CONFIRMED + 72
PARTIAL = 123** are corroborated; **603 are UNCONFIRMED** single-transcriber outputs the corpus itself
warns "may be invented". Pattern claims in this skill rest on the corroborated subset plus corpus-wide
structural features (file pairs, headers, the filename variant system). The UNCONFIRMED bulk is
evidence of what the genre *attempts*, never of what any specific track contains — and never ground
truth for any gate.

## 3. The techniques, parameterised (our words)

**T1 — SSB-AM encoding, fixed-carrier form.** Band-limit spoken affirmations to **300–3,000 Hz**
(8th-order HP/LP). Multiply by a **16,000 Hz** sine carrier. Isolate the **upper sideband** with
iterated 8th-order high-passes at **16,300 Hz** (carrier + 300). Encoder gain **×5**; lookahead
limiter, ceiling **0.8**. Decode is the inverse: multiply by the same carrier, low-pass to 3,000 Hz,
gain **×4**. Minimum sample rate **44,100 Hz**.

**T2 — SSB-AM, adjustable-carrier form.** Carrier is a parameter: default **17,500 Hz**, allowed
**14,000–20,000 Hz**, clamped to Nyquist − 3,000 Hz. Precondition with an **80 Hz** high-pass;
modulator low-pass cutoff = **min(carrier/2, Nyquist − carrier)** (the anti-alias bound); gain **×2**;
sideband isolated by iterated high-passes at the carrier. Practical carrier window at 44.1/48 kHz:
**~16–17.5 kHz** — higher squeezes the anti-alias margin, lower risks audibility.

**T3 — Layered architecture.** A finished track is a stack of separable, separately authorable
layers: (1) audible narration; (2) hidden affirmation layer (T1/T2-encoded, or buried by level);
(3) optional background drone (T5); (4) music/beat/bed. Keep layers as stems through the whole
pipeline (T8).

**T4 — Hidden-layer construction grammar.** Not a speech: a **small closed affirmation set** cycled
at very high repetition density for the full duration. A fixed short **cue phrase is the cycle head**
restarting each pass. Statements are short, **present-tense** clauses in two voices — first-person
identity/state declarations and second-person imperatives. Producers lean **second-person**
(load-bearing for T11). Themes cluster on identity, attention, and association; the set is thematic,
never narrative.

**T5 — Drone layer.** A self-contained first-person script **looped continuously** under the
narration — hidden by *prominence*, not encoding. No induction, no emergence: the narration layer
owns session structure. One explicit corpus instance; no loop/gain parameters survive.

**T6 — Induction/session script architecture.** Stable block sequence across creators: set-up
(comfort, permission) → induction (eye-fixation or progressive eye-heaviness) → deepener (counted
descent, e.g. 100→1 with an action bound to number parity, or 10→1 staircase) → suggestion body
(short phrase-per-breath lines) → trigger installation (a phrase or signal explicitly conditioned to
a response) → emergence (counted return). The "everyday" variant adds a post-hypnotic accumulation
frame: effect framed as growing with each daily listen, designed for background listening.

**T7 — Binaural/beat construction.** The corpus carries almost **no** parametric binaural evidence —
no carrier frequencies, beat rates, or waveforms are stated anywhere. Nothing is extracted and
nothing may be invented to fill the slot. The estate's parametric binaural anchor is its own Addition
D session builder: carrier `baseHz` + per-phase `beatHz` pacing curve (§4).

**T8 — Layer-subset publishing.** One master session, many mixes: editions differ by **which layers
are present** (full, lite, less-lite, no-one-theme, takeover, playlist, remaster). The edition is a
mix decision over kept stems, never a re-record.

**T9 — Visual accompaniment.** Sessions pair with a short **looping visual**: the one specimen is
portrait 720×1280, 60 fps, exactly 120.000 s, H.264 + AAC — an attention/fixation anchor for
phone-era viewing. No flash-text schedules, overlay timings, or spiral parameters exist in evidence;
estate visual primitives (§5c) are designed, not extracted.

**T11 — Null-calibrated layer detection (the verification method).** Decode + transcribe a candidate
**and** a bed-only null through the identical pipeline; a real layer must beat the null ceiling (the
false-positive floor the nulls set). Corroboration outranks signal. **Recorded detection limit:** the
corpus's own signal test measures first-person statement rate, so it structurally misses the
second-person layers producers actually lean on (T4) — never treat a first-person test as a general
detector.

(T10, corpus-as-data production — text pools as structured data rendered to filename-addressed
assets — is the adjacent pipeline pattern; it is why §5d models pools as project records.)

## 4. Production law — Addition D, the estate anchor

- Procedural hypnosis audio is **deterministic and seeded**. House sample rate **48 kHz**. Provenance
  standard: **−16 LUFS / −1 dBTP**; renders carry **recipe hash + seed + licence fields**.
- A subliminal is specified by **depth below the bed** (`levelDb < 0`), **never** by absolute level.
  Refusals: `TG-SESSION-SUBLIMINAL-LEVEL` (level not < 0) and `TG-SESSION-SUBLIMINAL-PEAK` (solo peak
  over ceiling). A recipe that would exceed the ceiling is **refused, never clipped into compliance**.
- **What exists today (re-verified 2026-12-01, torogao `origin/main` `e8a7847d`; verbs re-censused at `d452f9b9` the same day):** the
  `torogao-audio-recipe/1` renderer (binaural / noise / tone / file stems)
  and the `torogao-session/1` builder — phases with a `beatHz` pacing curve, a noise bed, crossfades
  shorter than every phase. Scope the old gap claims precisely: the **v1** session "subliminal"
  is still a **bare contentless tone** (a constant sine at `freqHz`, no content, no envelope —
  `sessionbuild.rs` compiles it as a `tone` stem), and a tone placeholder is **not** a subliminal
  and must never be labelled one. But the blanket form of the gap is **stale**: `torogao-session/2`
  carries an **encoded subliminal with content** (per-phase `affirmationSet` / `sourceStem`,
  encoded via `subliminal-encode/1` at depth below the bed; gate test
  `v2_compiled_subliminal_carries_content`), and authoring verbs **do** now create AudioBinding
  rows — `audio_binding_set` in `crates/torogao-author/src/hypnosis.rs` ("the first verb that
  creates `AudioBinding` rows at all"), alongside `audio_track_define` / `audio_bind_set` in
  `crates/torogao-author/src/audio.rs`.

## 5. The named build (BUILT — torogao e4cb21d1, verified 2026-11-07; re-verified on origin/main e8a7847d, 2026-12-01; pin refreshed to d452f9b9, 2026-12-01)

Build order from `TOROGAO-HYPNO-CAPABILITY.md`. Landed state: (a) as
`crates/torogao-cli/src/subliminal.rs` (SSB-AM encode + decode-verify); (b) as
`HypnosisTrackBinding` in `crates/torogao-author/src/hypnosis.rs`; mapping table in
`~/workspace/fathom-video-study-20261107/trio/TOROGAO-SPEC.md` §1. Re-verification
(2026-12-01): both files are present at `origin/main` `e8a7847d`, `e4cb21d1` and the
G-1 glide `9d89769` are ancestors of that main, and §4's gap claims have been
corrected in place above (v1 tone scoped to v1; v2 encoded subliminal and the
AudioBinding verbs now exist) — the earlier "§4 predates this build" caveat is
discharged for those two claims.

- **(a) Converters first.** `subliminal-encode/1` (T1/T2 math as a deterministic stem: band-limit →
  carrier multiply → upper-sideband isolation → limiter 0.8) and `subliminal-decode-verify/1` — decode
  is a **gate instrument only, never a shipped feature**.
- **(b) Layered-track model** on the AudioBinding seam: a `HypnosisTrack` binding kind (session ref +
  layer map + per-layer edition masks, making T8 data), the A3 verbs `audio_track_define` /
  `audio_bind_set`, and voice stems placed on the session timeline at sample-accurate offsets.
- **(c) Visual induction primitives:** phase-synced loop playback binding, frame-accurate flash-text
  cues (text by reference, never literals in cues), seeded spiral/overlay hooks — all on the
  session's shared sample clock.
- **(d) Authorable session format** (`torogao-session/2`): induction → deepener → suggestion → anchor
  → emergence as **typed blocks with content** — voice-line refs, affirmation-set records
  (estate-original, versioned, person/tense/theme metadata), triggers as data, and an optional
  everyday accumulation frame. V1 documents keep compiling.

**Encoder gate shape:** byte-identical double render; **≥99%** of encoded band energy inside
**[carrier+300, carrier+3,000] Hz** and **none below the carrier**; decode-verify transcript beats
the T11 null floor; carrier **20,000 Hz at 48 kHz fails typed**, never aliased.

## 6. Authoring workflow

1. **Study** the corpus — corroborated subset only (§2).
2. **Author estate-original text** (§1 law): session script structured per T6; hidden set per T4.
3. **Voice via torori** — locked reference performance per heroine (Aria discipline); a reference
   swap is a re-approval.
4. **Assemble layers** per T3, stems kept separate for T8.
5. **Encode the hidden layer** with T1/T2 via converter (a) — landed (§5; `subliminal-encode/1`
   in `crates/torogao-cli/src/subliminal.rs`, present at `origin/main` `e8a7847d`,
   2026-12-01). A v1 tone placeholder still ships no subliminal claim at all (§4).
6. **Verify** with T11 null-calibrated decode (§3). **Ship** only with the Addition D provenance
   manifest (§4).

**AUDIO SILENCE RULE:** generation and QC are by file metrics only — waveform, loudness, spectrum,
transcripts. Nothing is played aloud on any machine; samples reach the Owner as files, and his ear,
on his own press-play, is the only audition gate.

## 7. Hard rules recap

- NTRanch/adult lane only; never ai.qompass; never Azoth.
- Corpus texts are study material — never reproduced, shipped, or fed to generation (§1).
- UNCONFIRMED corpus bulk is never ground truth for a gate.
- Subliminal = depth below bed, `levelDb < 0`; refusal, never clipping; the tone placeholder is
  never called a subliminal.
- Decode-verify is a gate instrument, never a shipped feature.
- Silent QC only; the Owner receives audio as files.

## Guardrails

- Preconditions: the material being authored is estate-original text written from the structural specs (T1–T11), and the Torogao build state is read at its pinned revision before any binding is planned.
- Forbidden: reproducing, shipping, quoting, or generating from studied corpus texts — verbatim or near-verbatim; claiming a build state past the pinned revision the skill was verified against; registering this work in the ai.qompass registry or routing it to Azoth.
- Stop conditions: a line cannot be shown estate-original rather than remembered corpus text — authoring stops and the line is rewritten from the structure, not from memory of the text.
- Owner escalation: new corpus admissions, changes to Addition D production law, and any public release of hypno material are the Owner's acts.

## Outputs

- Artefacts and homes: the estate-original session material (induction/session script, layered-track construction, SSB-AM encoding parameters) as Torogao-authorable data with its licence/provenance fields, in the commissioning production's record.
- Verification: provenance fields name estate-original authorship, the encode verifies by its decode check, and the binding claims match the Torogao tree at the pinned revision.
- Failure output: a set whose provenance names a studied creator is refused by the validator posture — it is rewritten from the structure or not shipped.
