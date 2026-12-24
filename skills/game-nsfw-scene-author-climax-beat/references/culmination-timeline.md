# Culmination timeline — beat-to-data mapping

Companion to `game-nsfw-scene-author-climax-beat`. All durations and
counts are physiology-profile/1's response data (grades A–C, ranges
not constants); per-character values live in her profile and
signature data, not here.

## The segment on the frozen timeline

| Beat | Timeline shape | Channel behaviour | Duration anchor |
|---|---|---|---|
| Approach | held floors stepping up (staircase law) toward the peak configuration | all channels climbing on her signature curves; ch7 narrowing | authored — the long segment; set by the pacing budget |
| Point of no return | a single marked beat | the surrender configuration: ch1 dissolves or locks, ch2 slackens, ch5 gathers | one beat |
| Peak | the contraction train | ch6 simultaneous multi-channel peak; ch5 contraction pattern; ch7 involuntary vocalization | train: ~0.8 s interval, 3–15 contractions, ~10–25 s total; onset ~2–4 s after first sensed |
| Aftershocks | decaying tail | tremor ring-down (~1–2 visible cycles, frequency falling); pulses softening | seconds; strictly decaying — a rise is a new culmination |
| Aftermath | resolution curve | breath slowing toward rest band (12–20/min), flush receding per her gain, oversensitivity window | `resolution_tau_s` (default order: a minute); without orgasm, slower |

## Phase data the segment reads (physiology-profile/1 `response`)

- `build_tau_s` — excitement time constant (realistic: tens of
  seconds to minutes). Sets how much approach the scene owes.
- `orgasm.contraction_interval_s` — 0.8 s default.
- `orgasm.contractions` — [3, 15] range; her value is profile data.
- `orgasm.face_bundle` — `fernandez-dols-2011` (realistic default)
  or a declared canon bundle id.
- `resolution_tau_s` — 60 s default order.
- `refractory` — present and ranged for male-rig characters
  (minutes–hours, age-dependent); no obligatory refractory in the
  classic female model — multiples are profile-permitted, and
  D-1286 progressive mode governs their staging when declared.
- `flush.gain` — drives the ch3 surface at peak; flush is optional
  and patchy in the population data and is **never** an obligatory
  arousal meter (profile, grade D as a population statistic). A peak
  rendered with maximum flush on a low-gain girl is a data error,
  not enthusiasm.

## Shape notes by route and rig

- **Female-rig, standard route:** waves over a snap — the train
  reads as a series of crests within one culmination window; the
  comedown is a slow floating descent or an immediate crash, per
  signature.
- **Female-rig, ch4 route (nipple/breast-driven):** the approach
  climbs through ch4 events (see the breast-play skill's class
  table); the train at peak is unchanged. Whether the route exists
  at all for a girl is her ch4 sensitivity gain — a signature datum.
- **Male-rig:** single sharp peak; ejaculation typically but not
  invariably coupled (a decoupled/ruined peak is a distinct authored
  beat, not an error); refractory follows immediately; the aftermath
  carries the sudden-clear-head beat where her/his M dumps.
- **Progressive mode (D-1286):** peak N+1's approach starts at peak
  N's aftermath floor; contraction counts and channel ceilings may
  grow per cycle per her ratchet parameters; the terminal regime is
  overstimulation — sustained peak channels, quivering as a resting
  state, composure/gaze-focus channels gone (Prima is the reference
  case of record).

## The separation check (run before the segment freezes)

For any two culminations in the same scene (two girls, or one girl
twice): overlay the seven channel curves. If a reviewer given only
the curves could not say which girl, or which of her crests, each
belongs to — the segment fails the D-1287 signature-separation gate
and returns to signature data. Stock substitutions (same face
bundle, same vocalization, same train count) are the usual cause.
