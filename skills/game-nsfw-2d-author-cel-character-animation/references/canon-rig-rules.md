# Canon rig rules — the NSFW rig record block

Companion to `game-nsfw-2d-author-cel-character-animation`. One block
per character rig, written in the rig's record before scene use:

1. **Character + home title** (or "estate-original").
2. **§3 determination of record** — location, verdict, date; the
   adult-status basis.
3. **Anchor** — keeper/intake portrait path + SHA-256; which canon
   model(s) the rig derives from.
4. **Register** — the adult proportion register used, with the head
   count; the proportions census result from the review loop.
5. **Spec hash** — the design spec's SHA-256 as gated; scenes cite
   this hash.

## Derivation discipline

- Face construction values (eye geometry, lash, face keys) are read
  from the anchor at bust scale, not invented at rig scale.
- Hair locks are traced from the anchor's silhouette: same clump
  count and tip pattern before any animation consideration.
- Signature elements (marks, accessories, costume identifiers) are
  spec entries with their own draw branches — never painted onto a
  finished frame.
- Any deliberate departure from the anchor is an Owner canon ruling,
  recorded in this block; silent departures fail the anchor check.
