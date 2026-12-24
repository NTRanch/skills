# Canon and determination — the NSFW avatar gate sheet

Companion to `game-nsfw-image-generate-anime-avatars`.

## Before the first generation for a character, record:

1. Character name and home title (or "estate-original").
2. The §3 determination of record: where it lives, what it establishes,
   and the adult-status basis it rests on. For estate-original
   characters: the canon record line establishing the character as an
   adult at creation.
3. The identity anchor: keeper portrait path + SHA-256 (or the intake
   record that holds it).
4. Which canonical model(s) the set derives from.

No record → no generation. The record is one short block in the
character's own record file, written before the batch, not after.

## Register discipline

- Adult avatars use the adult proportion registers (seinen / adult
  anime, 6.5–7.5 heads) from the cel proportion tables.
- Moe/chibi registers are minor-coded in this lane regardless of the
  character's established age when the output is NSFW: refused for
  NSFW avatar work. (The same registers are ordinary SFW families in
  the sibling skill; the lane and the content class decide, not the
  drawing alone.)

## Handoff to scene work

A gated character sheet from this skill is the identity input for
`game-nsfw-animation-produce-anime-scenes` and for the 2D cel rig
discipline in `game-nsfw-2d-author-cel-character-animation`. Sheets are
consumed by hash: a scene that cites a sheet cites its record block
above, so a re-approved anchor visibly invalidates downstream work.
