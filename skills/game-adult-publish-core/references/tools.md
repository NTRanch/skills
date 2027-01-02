# References — sources, paths, companions

## Source of record

- The studio's platform-requirements document `PUBLICATION.md`
  (compiled 2026-10-20 from each venue's official documentation, source
  URLs inline; original in the Strobe repo on primo
  `~/.GH/NTRanch/Strobe/PUBLICATION.md`). Every venue figure in this
  family traces to it or to a same-session fetch of the venue's own
  documentation; re-verify at each release.
- Studio route decision D4 (2026-10-19): Steam → EroLabs → Nutaku;
  itch.io is the standing channel outside the route.

## Companion skills

- `game-adult-publish-steam`, `game-adult-publish-itch`,
  `game-adult-publish-erolabs`, `game-adult-publish-nutaku` (this
  family).
- `game-title-strobe-publish` — the title-specific playbook for Strobe;
  this family is the per-venue generalisation and does not replace a
  title's own evidence.
- `ai-mcp-mcp-skill-over-mcp-async-operate-itchpack` — itch.io package
  handling to the seam (never past it).

## Paths and routes

- Release work happens on primo via hatch `~/workspace/bin/primo-ssh`;
  mirrors at primo `~/.GH/NTRanch/<repo>`.
- Enrolment: gunsmith `skill-ingest` (gated build on primo), read-back
  in primo `~/.local/share/gunsmith/skill-records.json`.
- Gates: skillscan and skillcompat (primo `~/.local/bin/`).
