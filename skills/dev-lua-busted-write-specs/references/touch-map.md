# Touch map — dev-lua-busted-write-specs

A spec-authoring and lint guidance skill for this side's estate Lua
codebases. It invokes the lua5.1 luarocks tree's busted and luacheck
binaries; it starts no server and holds no state of its own.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - ~/.luarocks/bin/busted — busted 2.3.0-1, a lua5.1 launcher (verified on primo this run; not on PATH)
  - ~/.luarocks/bin/luacheck — luacheck 1.2.0 on PUC Lua 5.1 (verified on primo this run; not on PATH)
  - /usr/bin/lua5.1 — Lua 5.1.5, the interpreter the busted launcher execs
paths_read:
  - ~/.GH/NTRanch/quartermaster/.busted — ROOT tests + pattern _spec, read verbatim this run
  - ~/.GH/NTRanch/quartermaster/tests/ — the spec files, spec_helper.lua, and adversarial_spec.lua the shape is grounded on
  - ~/.GH/NTRanch/quartermaster/src/ — the estate Lua codebase under spec (ten modules)
  - ~/.GH/NTRanch/quartermaster/justfile — read this run; its recorded busted path is stale (named as such in the skill)
  - ~/.GH/NTRanch/afterhours/.luacheckrc — std lua51+love, globals love, max_line_length 100, read verbatim this run
  - ~/.GH/NTRanch/afterhours/conf.lua and ~/.GH/NTRanch/afterhours/main.lua — entry files, named only
  - ~/.GH/NTRanch/afterhours/tests/selftest.lua — the plain-Lua harness the skill names as a boundary case
paths_written:
  - undetermined: spec files and run records, written per task in the repo under work; the skill itself writes nothing
processes_services:
  - none (no unit, process or port)
sibling_skills:
  - none (no sibling skill is named in the bundle)
external_services:
  - none (no external service is called)

provenance:
  generated_from: firsthand verification on primo during authoring (the quartermaster suite run end to end, 42 successes; the afterhours luacheck run, 3 warnings / 0 errors in 12 files; both binaries' versions and launcher read)
  sources: SKILL.md
  date: 2027-01-01
  verification: authored 2027-01-01 (skills-gap follow-ons, worker B1)
