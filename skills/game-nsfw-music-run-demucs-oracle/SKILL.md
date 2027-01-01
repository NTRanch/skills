---
name: game-nsfw-music-run-demucs-oracle
description: >-
  Run Demucs (adefossez/demucs, MIT) as an oracle in its isolated
  primo seat for music source separation: four-stem separation
  (drums / bass / other / vocals) of estate and extracted game
  audio under a fixed deterministic harness, with the pretrained
  weights gated by model_gate before any load. Use for vocal
  isolation ahead of viseme / lip-sync source prep, BGM/vocal
  splits for trailer stem work, accompaniment extraction, and
  per-stem census of extracted corpus audio. Trigger keywords:
  demucs, source separation, stem separation, vocal isolation,
  two-stems, htdemucs, separate this track, stem census. Do not use for shipped audio or for training a separator — Demucs here is an oracle whose outputs are analysis artefacts only.
compatibility: Requires primo with the Demucs oracle seat of record — the isolated primo seat with demucs pinned and the model-gated HTDemucs safetensors; torch device identity is verified by probe, never assumed from nvidia-smi.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: research-and-evaluation
  content_label: adult
---

# Demucs oracle — source separation in the primo seat

Demucs is a **third-party oracle** (MIT, `adefossez/demucs`),
run under the estate's third-party spike allowance inside
authorised work. It is never adopted into estate trees, never
trained here, and its outputs are analysis artefacts — files
plus metrics, never shipped audio in themselves. The estate
route for anything product-shaped is a clean-room mechanism
built on what this seat measures (see the mechanism notes).

Why this shape: training a competitive separator is
programme-sized with no estate dataset advantage; the reusable
estate value is (1) the separations themselves as RE/finishing
inputs and (2) the deterministic inference harness below, which
is the pattern for wrapping any stochastic-adjacent model into
a reproducible tool.

## The seat

- Primo `~/.local/share/pax/demucs-rung-20261216/` — venv
  (uv, Python 3.12.16), **`demucs==4.1.0`** pinned,
  torch 2.15.0+cu132; exact set frozen in the seat's
  `requirements.lock.txt`. Scripts in the seat's `scripts/`
  (`demucs_harness.py`, `make_control.py`, `score_control.py`;
  copies of record in hatch
  `~/workspace/demucs-rung-20261216/`).
- Proof record: hatch
  `~/workspace/demucs-rung-20261216/RECORD.md`.
- GPU: on primo, **torch `cuda:0` is the RTX A6000**
  (nvidia-smi shows it at index 1 — torch enumeration is the
  opposite of nvidia-smi's; verify with a torch probe, never
  assume). CPU is the determinism surface (below).

## Weights gate — before ANY load, every time weights change

Standing intake law: every model artefact passes
`model_gate.py` (primo `/opt/model-gate/bin/model_gate.py`)
before load; FAIL/SUSPICIOUS quarantines by move.

The v4 HTDemucs bag lives on the HF hub as
`adefossez/HTDemucs` (repo sha `cbc8a9b1…`). Artefacts and
their gate verdicts of record (2026-12-16):

| Artefact | sha256 | Verdict |
| --- | --- | --- |
| `955717e8.safetensors` (84,025,440 B) | `d9fa1413…` | **PASS** — 533 tensors, structure ok |
| `955717e8.json` (12,087 B) | `12540373…` | SUSPICIOUS — format-unrecognised |
| `htdemucs.yaml` (21 B) | `239c445d0…` | SUSPICIOUS — format-unrecognised |

The two SUSPICIOUS verdicts are the gate having no handler for
plain-text config, not content findings — both files were read
in full (the JSON is the HTDemucs klass + declarative kwargs;
the YAML is the one line `models: ['955717e8']`) and **moved
to the seat's `quarantine/`**. The load path never touches
them: the harness loads **only the PASS safetensors** via
`demucs.hf.load_safetensors_model`, which reads klass/kwargs
from the safetensors' own metadata. Never load via
`get_model('htdemucs')` in the seat — that path re-downloads
hub artefacts around the gate. New bags (`htdemucs_ft`,
`htdemucs_6s`) go through this same procedure before use.

## The deterministic harness

`scripts/demucs_harness.py --weights <gated safetensors>
--input <wav/ogg 44.1 kHz> --outdir <dir> --device cpu|cuda:0`

The discipline (this is the deliverable shape — reuse it for
other model oracles):

- **Fixed segment** — the model's own training segment
  (7.8 s), chunked with **overlap 0.25** and the standard
  triangular transition weighting (demucs `apply_model`).
- **Shift-averaging, seeded** — `shifts=4`; `apply_model`
  draws its shift offsets from Python's `random.randint`, so
  `random.seed(20261216)` (plus torch/numpy seeds) makes the
  shift set reproducible. Seeding only torch is NOT enough —
  the offsets are not torch's.
- **Deterministic algorithms on**, cuDNN benchmark off,
  fixed CPU thread count (4).
- **Normalisation** — the demucs CLI convention: the mix is
  centred/scaled by its channel-mean waveform's mean/std
  before inference; estimates live in that normalised space
  (divide by the same scale to return to mix units). The
  harness manifest records per-stem RMS/peak in that space.
- Input must be 44.1 kHz (the harness asserts); convert with
  ffmpeg first if a source differs.

**Proven behaviour (2026-12-16, proof record):** on CPU the
harness is **byte-identical across repeat runs** — all four
stems' raw-tensor SHA-256 equal, twice, on two different
controls. On the A6000 the output is *not* byte-identical to
CPU but is numerically bounded: max |Δ| ≤ 2.5e-2 in
normalised space (relL2 ≤ 6.1e-3 on energy-bearing stems).
So: CPU for proof/reproducibility runs, GPU for production
separations, and state which device produced any artefact.

## What the numbers said (proof of record)

Synthetic control (four synthesised stems mixed by exact
summation — ground truth known bit-for-bit; 44.1 kHz stereo,
24 s), gain-fit SDR per stem:

| Stem | SDR | corr | Reading |
| --- | --- | --- | --- |
| drums | 23.7 dB | 0.998 | competitive with real-music figures |
| bass | 25.6 dB | 0.999 | competitive |
| other | 1.5 dB | 0.764 | the hard case (see below) |
| vocals | −7.6 dB (raw 0.0) | 0.395 | the hard case (see below) |

The split that fails on the synthetic control is pad↔voice:
two stationary harmonic stacks are genuinely hard to
disentangle, and the synthetic voice lacks the consonants,
phrasing and production cues the model was trained on. Read
the drums/bass figures as the pipeline proof and the
pad/voice figures as a synthetic-control limit, not a model
verdict — on real music the model's published MUSDB HQ
figure is 9.00 dB average SDR.

Real game audio (census-grade): an 84.2 s instrumental BGM
from a §3-CLEARED title separated on the A6000 in ~10 s;
stem energy landed ≈99.9 % in `other`, bass line extracted
(RMS 0.042 normalised), drums/vocals at bleed floor — the
correct shape for a track with no kit and no singer.

## Product shapes

- **Vocal isolation** (`--two-stems` equivalent): vocals stem
  vs the sum of the other three — source prep for
  viseme/lip-sync work and voice-line extraction.
- **Accompaniment / BGM split**: drums+bass+other as the
  backing track under a replaced or repaired vocal.
- **Per-stem census**: run the harness over extracted corpus
  audio and record per-stem RMS/energy share per track — a
  census of what a game's audio actually contains (which
  tracks have vocals, which are BGM-only) before any
  translation/finishing decisions.
- Outputs feed **torori** as files (torori's transport is
  files + manifests; its lanes do mix/QC/comp). This skill
  does not call torori tools and torori does not call demucs.

## Standing law for this seat

- **Audio silence** (torori law, applied here too): no
  playback path is used; every output is a file plus its
  metrics. Ear verdicts are the Owner's acts on delivered
  files.
- **§3 discipline:** separate audio only from titles whose
  determination covers the work; census-grade use of a
  CLEARED title's extracted audio is the proven shape.
  Recovered keys and seat-held material stay in the seat.
- **No training, no fine-tune, no code adoption** — oracle
  use and mechanism study only. The mechanisms worth
  clean-room study: the hybrid time/frequency dual-encoder
  with a cross-attention bottleneck, and this harness's
  segment/overlap/shift discipline.

## Skill-trust

Record the outcome at lane close via
`~/workspace/bin/skill-trust.py record` (self-reported unless
independently gated).

## Guardrails

- Preconditions: the weights in play have passed model_gate in their current state, and the input is estate or extracted corpus audio at the harness's stated format.
- Forbidden: loading weights via the get_model shortcut or any ungated artefact; loading the quarantined config files; fine-tuning or shipping stems as product audio; adopting Demucs code into an estate tree.
- Stop conditions: the gate returns FAIL or SUSPICIOUS on a load artefact, or the seat or harness is absent — no separation runs.
- Owner escalation: admitting a new weights artefact past a SUSPICIOUS reading, or promoting any stem to shipped audio, is the Owner's act.

## Outputs

- Artefacts and homes: the four stems (drums, bass, other, vocals) plus per-stem metrics, in the seat's output home for the commissioning analysis, never in a product tree.
- Verification: the deterministic harness's control scores and the gate verdicts of record are cited with the run; device identity is probe-verified.
- Failure output: a gated or failed run is recorded with its gate verdict or harness error — no stems are produced by another route.
