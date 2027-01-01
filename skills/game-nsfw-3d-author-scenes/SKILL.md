---
name: game-nsfw-3d-author-scenes
description: >-
  Author 3D scenes/games, Hypno Worker / Papakatsu manner: study
  reference architecture (UnityPy serialized-scene census:
  composition/lighting rigs/cameras/character staging/UI overlay;
  mechanisms only, nothing ships), then compose scene-3d/1 (nodes
  piece/character/light/camera/anchor; named lighting group; one
  active camera), light: baked-style base + practical point/spot rig,
  stage data-composed characters at anchors (never hand-placed),
  overlay 2D UI grammar, gate on twin-run hash-equal proof frame.
  Engine: torogao-render3d (scene3d.rs, scene3d-still). Maker: ardor
  group 22 scene_build_* + MCP Tasks jobs; scaffolds
  staging-lounge/tutorial-overlay; boudoir templates, 5 recurring
  scene shapes. Use: build/review/extend 3D scenes, 3D title
  presentation, estate 3D scene capability. Trigger keywords: 3d
  scene, scene-3d/1, scene_build, scene3d-still, staging lounge,
  tutorial overlay, practical lights, portrait capture rig, additive
  environment, clean-room scene, Hypno Worker manner. Not for SFW scenes.
compatibility: Requires primo — the torogao mirror of record (torogao-render3d, scene3d-still) and the ardor group-22 scene_build_* surface; the hatch census records of record.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: cleanroom-3d-capability-20261211
  domain: art-and-media
  content_label: adult
---

# 3D Scene Authoring — the clean-room scene route

The estate's 3D scene route, built 2026-12-11 (programme record:
`~/workspace/cleanroom-3d-capability-20261211/RECORD.md`; censuses in
the same directory: `census-references.md`, `census-torogao.md`,
`census-ardor.md`). References: none — this body is complete; the
census files above are the evidence it stands on.

Plain-English version: the reference games are not level chains,
they are *stages* — one dressed set, one named lighting rig, a
character presented in it, and the UI floating over the top. This
route builds scenes the same way: a document describes the stage,
the engine renders it deterministically, and a hash-equal proof
frame is the gate. A scene you cannot re-render byte-identically is
not done.

## The shape of the target (what the study proved)

Both references (Unity 6 + URP, mechanisms only — census §3):

- **Very few scenes.** Five recurring shapes cover a whole game:
  title/bootstrap shell · staging/lounge · session/director layer
  over the same stage · tutorial overlay · additive environment
  swap under a persistent system scene.
- **Cameras are few, fixed-purpose, code-driven.** Three shapes
  only: first-person head camera, orbit-around-target, fixed
  capture camera (the portrait rig: second camera + its own light
  rig + render target). No virtual-camera framework.
- **Light is baked base + a small grouped realtime rig.** Ambient
  from the bake; the realtime budget goes to local Point/Spot
  practicals grouped under ONE named lighting root.
- **Characters are never scene-placed.** They are data-composed
  model libraries, spawned from presets at named anchors, with
  pose/expression players on top.
- **UI is prefabs under one canvas root over the 3D frame** — one
  visual language across tutorial pages and game UI (the Hypno
  Worker grammar: borderless dark composition, one accent,
  typography-led hierarchy).

## The workflow — study → compose → light → stage → overlay → gate

### 1. Study (only when a new reference enters)

Census the build's serialized scenes with UnityPy (estate venv on
primo has it): scene roles, light counts by type, camera set,
character anchors/spawners, canvas organisation, asset containers.
Mark every claim EVIDENCED or INFERRED. Mechanisms only — no asset,
code, text, or art leaves the reference; file names, component
names, counts, and structure are the census grain.

### 2. Compose — the scene-3d/1 document

One JSON document per scene (`torogao-render3d/src/scene3d.rs`,
fail-closed loader, `deny_unknown_fields` at every level):

- Nodes form a hierarchy: `id`, `parent`, local TRS
  (`position` / `rotation_deg` XYZ euler / `scale`), world matrices
  composed through parents. Flat runtime field shape — kind data
  lives on the node, not in nested blocks.
- Kinds: `piece` (procedural box/cylinder/sphere/torus XOR a GLB
  reference; material required), `character` (GLB + pose),
  `light`, `camera` (eye/target/up or transform; `fov_y_deg` or
  tangents), `anchor` (named empty — the staging marker).
- The scene names `active_camera` and `lighting_group`, and carries
  exactly one `sun` (directional, owns the one shadow map) plus at
  most one `fill`.
- Maker surface (ardor group 22, `scene_build_*`): `open` a
  document or instantiate a scaffold, `apply` edits as data
  (validated before commit), `check` for structured findings,
  `job` for Tasks-backed builds. Ardor's authoring shape (nested,
  slug ids, `{param}` scaffolds) is a build-time surface; the job's
  runtime export strips bookkeeping fields to the runtime shape —
  the two shapes are a documented seam, kept in agreement by
  `ardor/tests/scene3d_agreement.rs` (the lounge fixture passes
  both loaders; 40 adversarial documents are refused by both for
  the same reason class). When the two validators disagree, the
  ENGINE loader is the contract and ardor moves.
- Start from a shape, not a blank page: ardor scaffolds
  `staging-lounge` and `tutorial-overlay` (executable, with
  `ardor-build-config/1` instantiation), and boudoir
  `game-pattern-template/1` records for all five shapes
  (title-bootstrap-shell, staging-lounge-set,
  session-director-layer, tutorial-overlay-sequence,
  additive-environment-swap).

### 3. Light — practicals under one root

- Directional pair (sun + fill) + world ambient is the base; the
  sun owns the only shadow map.
- Interior life comes from point/spot practicals (≤16 locals —
  the packet bound; a 17th is a typed refusal): range-windowed
  attenuation, spot cone smoothstep, no point/spot shadows.
  Group them under the scene's named `lighting_group`; light-group
  reception is per-light in the toon path.
- Witness discipline: a scene with its locals zeroed must render
  bit-identical to the same scene on the pre-locals engine — if
  adding the light rig changes an unlit scene, the plumbing is
  wrong, not the scene.

### 4. Stage — characters arrive by data

- A `character` node loads the cast GLB, applies its pose (rest
  pose from a named static pose, or a torogao-motion-clip
  reference through the ArcPose machinery), and premultiplies the
  node's world transform into the joint matrices. Place the node
  at an `anchor`; never bake a character into a set piece.
- Phase-1 bound, enforced by the loader: ONE character per scene.
  A second character node is a typed refusal (multi-character
  staging is Phase 2) — split the shot or record the gap; do not
  work around it in the document.
- Identity work (which model, which proportions) is upstream of
  this route: the keeper/canon gates govern the model; this route
  only stages it.

### 5. Overlay — the 2D grammar rides on top

The scene is the stage; the shipped UI grammar draws over it,
untouched. In a Bevy shell (the Strobe pattern): Camera3d at order
0 carrying the room + character, the existing Camera2d UI raised
to order 1 with `ClearColorConfig::None`. In torogao's own shells,
UI compositing over a render3d frame is Phase 2 — render3d output
today is offscreen frames; do not promise a composited torogao UI
until that landing exists. Tutorial content has two proven
mechanisms: a per-locale slide-deck overlay (images as data) or a
live anchored step-sequence overlay driven by data assets — pick
per title, both are scene shapes, neither is code in the scene.

### 6. Gate — the proof frame is the verdict

- Render with `scene3d-still --scene <doc> --out <png>` (torogao
  `pax/scene3d-runtime-20261211` @ 86ab6ff7): it renders TWICE and
  asserts byte-identical readback hashes. The lounge fixture of
  record hashes `2e0abf10…` — a composed interior (set + staged
  character + warm point practical + cool spot key + directional
  pair, two named cameras).
- Through the maker: configure `scene-engines.json` (operator
  config, never a repo default) to the torogao bin and run
  `scene_build_job`; a completed non-degraded job whose PNG is
  byte-identical to a direct engine run is the joined proof.
  Relative asset paths resolve against the document's directory.
- Batteries: torogao-render3d 155/0 (scene3d suite half
  validation / half adversarial), ardor 323/0 on the scene branch,
  boudoir catalogue census green. A landing that moves a battery
  without naming it has not landed.

## Phase-2 remainder (named, unproven — do not claim)

Camera direction (paths/cuts/follow into the renderer — the
segments player's follow/shake data is not yet wired to render3d) ·
GLB environment-asset catalogue convention (loader supports GLB
pieces; the proof fixture is procedural) · toon-graded staged
character (the proof character renders on the legacy path) ·
clip-posed staging exercised end-to-end with a real clip fixture ·
UI compositing over a torogao 3D frame · hand editor with the
command stack (the hand-authored JSON document is the Phase-1
by-hand surface) · idle/presence in 3D · multi-character staging ·
point/spot shadows · shared-core extraction of the scene runtime ·
interactive presentation in torogao (offscreen only today).
Harvest candidates from the first trial (Strobe): the
Bevy-3D-in-shell module pattern as an ardor template · procedural
glasses fitting on generated meshes · the TRELLIS→real-time
decimation recipe (voxel remesh first — never collapse decimation
on the raw blockout) · a finished-class face/hair/garment path for
the parametric canonical base.

## Guardrails

- Preconditions: the scene's shape is one of the five recurring shapes (or a new reference has been censused under §1), and the maker/engine config of record is identified.
- Forbidden: copying any reference asset, code, text or art out of a studied build (mechanisms only); hand-placing a character into a set piece; a second character node in a Phase-1 document; claiming any Phase-2 remainder item as proven.
- Stop conditions: the twin-run proof frame is not byte-identical, or the engine and ardor loaders disagree — the engine loader is the contract and the scene does not land.
- Owner escalation: admitting a new scene shape or a Phase-2 capability claim is the Owner's / gate lane's act.

## Outputs

- Artefacts and homes: the scene-3d/1 JSON document in the title workspace of record, plus its proof-frame PNG from scene3d-still.
- Verification: scene3d-still renders twice and asserts byte-identical readback hashes; through the maker, a completed non-degraded scene_build_job whose PNG is byte-identical to a direct engine run.
- Failure output: a non-identical proof frame or a loader disagreement is reported with its hashes/findings — the scene is not called done.
