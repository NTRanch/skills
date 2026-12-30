---
name: game-re-vanim-callsite-census
description: >-
  Census RPG Maker MV video-overlay (VAnim) call sites: find every
  ShowVAnimOnSpriteset / DeleteVAnim script command (event code 356)
  across CommonEvents and all Map*.json, count distinct clips,
  loop vs one-shot, slot usage and deletes, reconcile against the
  movies/ directory WebM census (ffprobe codec/size/duration), and
  state the measured overlay contract (slot model, loop flag per
  call, explicit delete) that a clean-room scene layer must
  reproduce. Distinguish VAnim overlays from MV's native Play Movie
  command (code 261) — a title can use one and never the other.
  Use when an MV title's scene video is carried by a video plugin
  (PKD_VPlayer, NIJI_VideoPlayer or similar) rather than code 261.
  Trigger keywords: VAnim, ShowVAnimOnSpriteset, DeleteVAnim,
  PKD_VPlayer, video overlay, code 356, code 261. Do not use for a title whose scene video is MV's native Play Movie (code 261) alone — VAnim overlays and code 261 are different mechanisms, and this census measures the plugin call pattern.
compatibility: Requires the title's data/*.json and www/movies/ trees read in place, with ffprobe and ffmpeg for the movie census and decode pass.
metadata:
  origin_lane: pixelart-mental-revenge-20261220
  content_label: nsfw
---

# MV VAnim call-site census

Proven on Mental Revenge (RPG Maker MV, 2026-12-20): 187
ShowVAnimOnSpriteset calls / 167 distinct clips / 155 loop /
32 one-shot; DeleteVAnim(1) ×89; Play Movie (code 261) = 0;
170 WebM VP9 1280×720 clips, 718.0 s total, every clip
decode-verified with ffmpeg to null.

## Method

1. Walk every `data/*.json` (CommonEvents + all maps). For each
   event command with code 356, record the script string; keep
   those matching `VAnim`. Code 355/655 script lines are checked
   too — a plugin that hides its calls there is still a call site.
2. Parse each call: slot id, clip name, loop flag. Count totals,
   distinct clip names, loop vs one-shot, per-slot distribution,
   and DeleteVAnim counts per slot.
3. Census `www/movies/`: ffprobe every WebM (codec, width,
   height, duration); decode-verify every clip
   (`ffmpeg -v error -i <clip> -f null -`) — a header that probes
   is not a clip that plays.
4. Reconcile: distinct called clips ⊆ files on disk; uncalled
   files and called-but-missing files are both named in the
   census, never silently dropped.
5. Count code 261 separately. The contract statement must say
   which mechanism the title actually uses.

## Output

A `vanim_calls.json` (every call, with source file) plus a census
block: calls / distinct / loop / one-shot / deletes / files /
total duration / decode failures. The contract adapted into a
clean-room build is the *call pattern* (slot, name, loop flag,
explicit delete) — never the clips themselves.

## Failure modes

- Counting only CommonEvents: most call sites live in map events.
- Trusting ffprobe headers without a decode pass.
- Reporting the plugin's existence instead of its measured
  contract (call counts are the contract).

## Guardrails

- Preconditions: the title is established to use a VAnim-class video plugin (PKD_VPlayer, NIJI_VideoPlayer or similar), and the data and movies trees in scope are the title's of record.
- Forbidden: counting only CommonEvents (most call sites live in map events); trusting ffprobe headers without the decode pass; adapting the clips themselves into a build — the contract is the call pattern, never the clips.
- Stop conditions: a called clip is missing on disk or a clip fails decode — the census records it by name and the contract statement carries the failure, never a silent drop.
- Owner escalation: admitting a title's video mechanism as a new clean-room scene-layer pattern is the Owner's act at the programme pass.
