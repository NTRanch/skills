---
name: ai-mcp-mcp-skill-over-mcp-async-groom-strand-hair
description: >-
  Author strand hair for torogao foundry characters as frozen groom spec data: guide strands with root, direction, and length, per-lock curl parameters and tint, a deterministic mesh-to-groom derivation over foundry head meshes, and a canonical byte render whose twin runs must be identical. Use when a groom must be derived from a head mesh, authored lock by lock, frozen by hash, or checked against the construction envelope. Trigger keywords: torogao-author groom, GroomSpec, GroomLock, derive_groom, render_groom, freeze_sha256.
---

# Groom strand hair as frozen spec (torogao-author)

Registered skill **SK-0723** (NSFW mirror, own text). The system of
record is `crates/torogao-author/src/groom.rs`, extending torogao-author's
character records. A groom is a `GroomSpec { character, locks }` — frozen
spec data with a hash — never a pile of viewport edits.

## The spec

Each `GroomLock` carries its guide strands (`root`, `direction`,
`length_m`), `CurlParams { radius_m, turns, phase_rad }`, and a per-lock
`tint_rgb`. `freeze_sha256()` binds the canonical serialisation through
the crate's existing hash helper: the hash is the groom's identity.

`render_groom(spec)` produces the canonical byte render of the strand
polylines (8 segments per strand, helix from the lock's curl) at fixed
precision. Determinism is the gate: two renders of one spec are
byte-identical, and re-deriving a groom from the same mesh reproduces the
same freeze hash.

Bounds: 4,096 locks and 256 guides per lock are the caps; non-finite
guides, out-of-range tints, and undersized scalp bands refuse by name.

## Procedure

1. **Derive or author.** `derive_groom(character, head_positions,
   DeriveParams)` reads a foundry head mesh: scalp band by height,
   canonical (height, x, z) sort, contiguous lock grouping, outward-and-
   down growth directions, a deterministic curl/tint ladder. It is a pure
   function of the mesh — no RNG state — so the same head always yields
   the same groom. Or author locks directly against the same types.
2. **Freeze.** Record `freeze_sha256()` with the spec. Any edit is a new
   hash and a new groom, named as such.
3. **Render twice.** Twin `render_groom` outputs must be byte-identical
   before the groom is used anywhere.
4. **Read the envelope.** Against the Class A construction envelope of
   record: the derived groom on the synthetic gate head reads 150 locks
   (inside the 100–820 shell envelope) and 7,200 rendered segments
   (inside the 5,951–14,975 hair-triangle envelope), with total guide
   length reported as the hair-mass reading. Outside the envelope, stop
   and re-derive with different parameters — do not hand-trim into band.

## Limits, stated plainly

The render is the canonical polyline byte form used for the determinism
gate, not a viewport render, and no eye verdict is claimed from it.
Strand physics (chains, rigid bodies) is a separate programme item, not
part of this system.
