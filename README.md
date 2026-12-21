# Nice Thoughts Ranch — Agent Skills

Agent Skills from Nice Thoughts Ranch (NTRanch), an independent studio
building adult games and the tooling to make them. Everything here is
18+ subject matter: these are the working disciplines behind our engines,
character and animation pipelines, voice work, and publishing, published in
the open in the [Agent Skills](https://agentskills.io) format.

Each skill lives in `skills/<skill-name>/` with a `SKILL.md` at its root —
frontmatter (`name`, `description`) followed by the procedure itself — plus
a `references/` directory where the skill carries supporting material. The
skills can be browsed and installed through [skills.sh](https://skills.sh)
or copied directly into an agent's skills directory.

## What's here

- **Engine tooling** — operating and extending torogao, our game engine,
  and ardor, our game and app maker: scene building, format work, springs
  and softbody, puppet and mesh pipelines.
- **Character and animation grammar** — the frame-exact grammar family:
  face states, pose cadence, held compositions, micro-loops, full-cadence
  scenes, and the verdict discipline that judges them.
- **Adult production** — kink-system mechanics, NSFW content generation,
  voice and vocalisation, hypnosis-technique authoring, and the correction
  loops that keep shipped material honest.
- **Corpus study** — how we census, study, and rebuild from shipped adult
  titles: intake, extraction, and clean-room reconstruction.
- **Publishing** — release checks, store presentation, and the studio's
  own title pipelines.

## Using a skill

Copy the skill's directory into your agent's skills folder (for example
`~/.claude/skills/`), or install it through your agent's skill tooling. The
`description` in each `SKILL.md` states when the skill applies; the body is
the procedure.

Some skills document the studio's own tools (torogao, ardor, ache, neemu,
and others). Those tools are published in their own repositories under
this studio's account; the skills describe their installed surfaces and
contracts.

## Use as a plugin

The repository is also a plugin marketplace. Agents with a plugin system
can add it once and install the whole collection as a single plugin:

- **Claude Code** — `claude plugin marketplace add NTRanch/skills`, then
  `claude plugin install ntranch-skills@ntranch`
- **Codex and ChatGPT** — `codex plugin marketplace add NTRanch/skills`
  (repo marketplace at `.agents/plugins/marketplace.json`)
- **Cursor** — add the repository as a plugin marketplace
  (`.cursor-plugin/marketplace.json`)
- **GitHub Copilot CLI** — `copilot plugin marketplace add NTRanch/skills`
- **Gemini CLI** — `gemini extensions install https://github.com/NTRanch/skills`

Agents without a plugin system — Windsurf, OpenCode, Cline, Goose, and the
other agents listed on [skills.sh](https://skills.sh) — read the same
`skills/` directory directly: install with `npx skills add NTRanch/skills`
or copy any skill folder into the agent's skills directory.

## Licence

Apache License 2.0 — see [LICENSE](LICENSE). A few skills carry their own
`LICENSE` file inside their directory, inherited from the upstream work
they were adapted from; that file governs the skill it sits in.
