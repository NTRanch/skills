---
name: game-nsfw-mechanism-design-audio-mechanisms
description: >-
  Design guidance for the estate's two studied audio mechanisms: RVQ audio
  tokenization (EnCodec mechanism — prefix-nested codebook grids as an
  estate-internal analysis/census representation, spec shape audio-token/1)
  and localized audio watermarking (AudioSeal mechanism — a tiled 16-bit
  in-band provenance payload with per-sample detection, spec shape
  audio-mark/1). Use when designing torori storage/transmission for audio,
  planning a corpus audio census representation, deciding whether a token
  grid or a watermark belongs in a flow, or scoping a clean-room build of
  either mechanism. Do not use to operate torori or to build either mechanism — this skill is the design layer only. Trigger keywords: EnCodec,
  RVQ, audio tokenizer, codebook grid, audio-token/1, AudioSeal, watermark,
  provenance marking, audio-mark/1, stem census representation.
compatibility: Requires the estate workspace on hatch — the audiocraft-mechanisms study records of record; design work only, no weights are downloaded or run under this skill.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: art-and-media
  content_label: adult
---

# Audio Mechanisms — RVQ token grids + localized watermarking (design layer)

Two mechanisms studied clean-room from the audiocraft lineage (link-review
RECORD §2, STUDY-ONLY for generation; studies of record:
`~/workspace/audiocraft-mechanisms-20261216/STUDY-encodec.md` and
`STUDY-audioseal.md`). Both are **BUILD-LATER**: the specs below are settled
enough to design against; neither mechanism is built, and no audiocraft
artefact is in any estate tree.

## Standing fences (read first, every time)

1. **Weights are CC-BY-NC.** EnCodec and AudioSeal pretrained weights are
   never downloaded, loaded, or run — not for evaluation, not "just to
   check". Any estate instance of either mechanism is a clean-room build
   trained on estate-legal data. (The *code* is MIT and may be read as
   study material; mechanisms here are stated in the estate's own words.)
2. **Generation is not on the table.** This skill covers tokenization as a
   *representation* and watermarking as *provenance*. MusicGen/AudioGen
   generation stays fenced (CC-BY-NC weights, D-145, ACE-Step incumbent).
3. **Audio Silence Rule** (from the torori skills) governs every flow
   designed here: files, hashes, metrics only; no playback path; ear
   verdicts are the Owner's acts.
4. **Canon is never lossy.** Locked references, admitted voices, and
   bit-exact DSP SFX are stored lossless. Token grids and watermarks are
   working/in-band layers around canon, never replacements for it.

## Mechanism 1 — RVQ token grid (spec shape: audio-token/1)

A neural encoder downsamples a waveform to a latent frame sequence; a stack
of residual vector quantizers replaces each frame by codebook indices,
coarse first, each later codebook encoding only the previous stack's
residual. The stored artefact is an integer grid `[codebooks, frames]`.

Numbers that define the shape (24 kHz reference design):

- Hop 320 samples → **75 frames/s** (13.3 ms/frame); latent dim 128.
- Codebook size 1024 → **10 bits/index → 0.75 kbps per codebook**.
- Prefix ladder: 2/4/8/16/32 codebooks = 1.5/3/6/12/24 kbps. **Any prefix
  decodes**; codebook 1 must be standalone-decodable. Truncation degrades,
  never corrupts.
- Loudness travels out-of-band as a per-file `scale` scalar in the record
  header, never in codes.
- Grids are time-aligned and spliceable at frame boundaries.

### When designing with it

- **Census/surrogate tier (the live use):** 50 Hz, 2–4 codebooks over RE or
  library audio as a fingerprint-grade, queryable surrogate. Frame-aligns
  with event censuses; a game's whole audio is a few MB of integers.
- **Take triage for voice packs:** token distance against the locked
  reference as a *triage* metric before the Owner's ear pass. Thresholds
  need calibration on real pack data (open experiment, see study §2c).
- **Never** for: archival of canon, rendered bit-exact SFX, deliverables
  (nothing outside the estate decodes an estate tokenizer), or any flow
  where a human must hear the artefact (use Opus/PCM).
- **Record wrapper is mandatory:** `{tokenizer_id, version, sample_rate,
  n_q_stored, scale, source_hash}` rides in the torori record (§5.2
  manifest discipline). A bare grid is not self-describing.
- Estate sizing defaults until evidence says otherwise: voice tier 24 kHz,
  ≤8 codebooks; census tier 16 kHz/50 Hz, ≤4. Stereo is per-channel
  composition, not a wider model.

## Mechanism 2 — Localized watermark (spec shape: audio-mark/1)

A generator network emits a masking-shaped additive signal spelling a
**16-bit payload, tiled continuously**; a detector emits per-sample
(marked?, payload bits). Detection is one forward pass; results aggregate
to **intervals**, not a boolean.

- **Payload is an index, not a record:** 4 bits class (estate-generated /
  candidate / admitted / comp-material) + 12 bits registry counter,
  resolved against the torori/bloch record that carries real provenance.
- **Mark at the gate:** embedding happens in the torori finishing path in
  the same act as candidate labelling; the mark record (payload, strength,
  model version, source hash, marked hash) files with the candidate
  record. Status changes update the *registry record*, never the audio.
- **Mark at the deliverable's native rate.** The of-record design is a
  16 kHz speech mark; music/SFX marking is a separate derivation, only on
  a named need.
- **Tool shapes:** `torori_mark_embed(file, class)` →
  marked file + record; `torori_mark_scan(file)` →
  `{present, coverage: [intervals], payload, confidence}`.
- **Robustness envelope (trained-for):** MP3/AAC re-encode, neural-codec
  round-trip, resample, speed 0.8–1.2×, echo, noise, band filtering,
  ±20 dB level, smoothing; crops/splices are *localised*, not defeated.
- **Honest limits, state them whenever the mark is cited:** stripping is
  possible (re-synthesis, dedicated removal); a present mark means
  "consistent with estate origin", an absent mark proves nothing; short
  fragments (< ~0.3 s) are effectively unmarkable; scan results over
  foreign audio are leads for record-checking, never findings, until the
  detector is validated on estate negative controls.

## Composition

The two mechanisms compose and the order matters: **tokenize for analysis,
mark for provenance, and never mark a token grid** (mark the waveform at
delivery; grids are internal). An EnCodec-class re-encode is inside the
watermark's trained robustness battery, so a marked deliverable survives
being tokenized for census — the census surrogate of a marked file can be
scanned back to its payload region only via the waveform, which is why the
marked waveform, not the grid, is the deliverable of record.

## Build-later shapes (from the studies' verdicts)

- **audio-mark/1 first** (nearer need: candidate audio already leaves the
  building via HF uploads). Build = generator + detector pair, masking
  loudness loss, the edit battery above as training augmentation, and an
  estate validation set (estate voices/SFX as positives, held foreign
  audio as negatives) gated before any scan output is trusted.
- **audio-token/1 second**, spec-first into the torori design record; the
  build waits for a named consumer (census at scale or an estate audio-LM)
  and its schedule risk is training data, not architecture.

Primary sources: arXiv:2210.13438v1 (EnCodec), arXiv:2401.17264v2
(AudioSeal); studies of record in `~/workspace/audiocraft-mechanisms-20261216/`.

## Guardrails

- Preconditions: the design question is about representation (token grid) or provenance (watermark), and the flow it lands in is named.
- Forbidden: downloading, loading, or running EnCodec or AudioSeal pretrained weights (CC-BY-NC); music or audio generation under this skill; storing canon (locked references, admitted voices, bit-exact SFX) lossily in a token grid.
- Stop conditions: a design needs a built mechanism that does not exist yet — it is recorded as BUILD-LATER with its spec shape, never faked with the studied weights.
- Owner escalation: commissioning a clean-room build of either mechanism, or admitting a generated-audio lane, is the Owner's act.

## Outputs

- Artefacts and homes: the design decision as a spec-shaped note (audio-token/1 or audio-mark/1) with its numbers, in the commissioning programme's record.
- Verification: the design's numbers check against the study records of record (frame rate, bitrate ladder, payload shape) and the standing fences are stated on the note.
- Failure output: an undecidable design is recorded as open with the missing evidence named — no mechanism is claimed built or measured.
