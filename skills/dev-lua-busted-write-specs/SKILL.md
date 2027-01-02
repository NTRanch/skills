---
name: dev-lua-busted-write-specs
description: "Author and run busted specs for this side's estate Lua codebases, in the quartermaster shape: a .busted config with ROOT tests and the _spec pattern, describe/it/assert specs split into validation and adversarial halves, a shared spec_helper, the verified lua5.1 busted CLI route on primo, and the luacheck chapter grounded on afterhours' real config. Use when asked to write, extend, or run Lua specs in an NTRanch repo that carries a busted suite."
compatibility: "Requires the lua5.1 busted CLI at ~/.luarocks/bin/busted on primo (busted 2.3.0-1) and luacheck 1.2.0 at ~/.luarocks/bin/luacheck on primo; neither is on PATH."
content_label: nsfw
metadata:
  domain: software-development
  language: lua
  content_label: adult
---

# Lua Specs — busted (NTRanch side)

## Purpose

This side authors Lua codebases and tests them with busted. The
worked example of record is quartermaster on primo —
~/.GH/NTRanch/quartermaster — an estate-authored Lua codebase
(ten modules under its src directory) with a busted suite under
its tests directory.
This skill teaches authoring and running specs in that shape, plus
the luacheck pass grounded on afterhours' real config. It teaches
no other Lua test framework — none is in evidence on this side —
and no game-engine content beyond what the named artefacts show.

## The quartermaster shape (verified firsthand)

- **Config:** the .busted file at the repo root:

  ```lua
  return {
      default = {
          ROOT = { "tests" },
          pattern = "_spec",
      },
  }
  ```

  ROOT names the spec directory; the pattern means only files
  whose names carry `_spec` are specs.
- **Spec files:** one file per area in the tests directory, named
  for the area with the _spec suffix — quartermaster carries
  quartermaster_spec.lua, ceremony_spec.lua, drill_spec.lua,
  ledger_spec.lua, save_spec.lua, and adversarial_spec.lua.
- **Shared helpers are not specs:** spec_helper.lua, in the same
  tests directory, holds the utilities every spec loads (required
  as tests.spec_helper); the _spec pattern is what keeps it out
  of the run.
- **Requires are repo-relative:** specs open by requiring the code
  under test as src.main and the helper as tests.spec_helper —
  the suite runs from the repo root, and module paths are written
  from there.

## Authoring a spec

The form, from the suite of record:

```lua
-- Validation: boot, navigation, and the public API contract.
local Main = require("src.main")
local H = require("tests.spec_helper")

describe("quartermaster boot and navigation", function()
    it("reports version 1.0.0", function()
        assert.are.equal("1.0.0", Main.VERSION)
    end)

    it("cannot enter a locked level", function()
        local state = Main.new_game(7, {})
        H.click(Main, state, "enter")
        assert.is_false(H.click(Main, state, "level3"))
    end)
end)
```

- One `describe` block per behaviour area, named for the behaviour,
  not the file.
- One `it` per claim, written as a sentence the code then proves.
- Assertions are the luassert forms the suite uses:
  `assert.are.equal(expected, actual)`, `assert.is_true`,
  `assert.is_false`, `assert.is_not_nil`. Expected value first.
- Drive the code through its public surface and the shared helper
  (the helper's click-by-button-id is the model: render, find,
  press) rather than reaching into internals a spec has no contract
  with.

## The adversarial half is a named requirement

Every spec set on this side carries both halves, as
quartermaster's suite does:

- **Validation** specs (the per-area spec files, headed with a
  Validation comment) prove the contract on well-formed use.
- **The adversarial spec** (adversarial_spec.lua, headed with the
  comment "Adversarial: hostile input at every public boundary")
  attacks
  the same public surface. Its techniques, from the file itself:
  garbage input tables (wrong types, extreme magnitudes, junk keys)
  fed in a loop under `pcall`, asserting the step never crashes;
  a hostile save string at boot, asserting the state falls back to
  sane defaults; input spam, asserting it cannot skip a gate or
  inflate the ledger.

A new area with only validation specs is half a spec set. Write
the adversarial cases against the same boundaries the validation
half exercises: every input the public API accepts gets a hostile
form, and every hostile form asserts a defined outcome — a clean
refusal or a sane fallback, never merely "did not crash" where the
codebase defines what should happen.

## Running the suite

The verified route on primo, this authoring run:

```
cd ~/.GH/NTRanch/quartermaster
~/.luarocks/bin/busted
```

- The binary is the lua5.1 luarocks tree's busted 2.3.0-1: its
  launcher execs /usr/bin/lua5.1 (Lua 5.1.5). It is **not on
  PATH** — call it by its full path. Do not confuse it with the
  system lua command, which is Lua 5.5.1 and is not the spec
  runtime.
- Run from the repo root: the .busted file there supplies ROOT and
  pattern, and the specs' repo-relative requires resolve from
  there. No arguments are needed for a full run.
- Verified result this run: `42 successes / 0 failures / 0 errors
  / 0 pending`. That summary line is the result of record for a
  run — quote its numbers exactly, and name failures by the spec
  and `it` text busted prints.
- Stale-route warning: quartermaster's justfile names a different
  busted path under a primo workspace tools tree that does not
  exist on primo today. The route above is the one verified to
  run; treat the justfile line as stale until the repo corrects it.

## The luacheck chapter (afterhours' config)

The lint pass of record is luacheck 1.2.0, also in the lua5.1
luarocks tree at ~/.luarocks/bin/luacheck (not on PATH). Its
config in afterhours — ~/.GH/NTRanch/afterhours/.luacheckrc —
reads, verbatim:

```lua
std = "lua51+love"
globals = { "love" }
max_line_length = 100
```

- `std = "lua51+love"` — the code is checked against the Lua 5.1
  standard library plus the engine's standard globals.
- `globals = { "love" }` — the one engine global the codebase uses
  is declared, so uses of it are checked, not flagged undefined.
- `max_line_length = 100` — the line-length rule the codebase holds
  itself to.

Run it from the repo root so the .luacheckrc there is picked up:

```
cd ~/.GH/NTRanch/afterhours
~/.luarocks/bin/luacheck .
```

Verified this run: 3 warnings / 0 errors across 12 files. Read the
result honestly: **errors fail the pass; warnings are findings** —
each names its file, line, and column (an assigned value mutated
but never accessed, in the verified run) and is fixed or
consciously accepted, never silently ignored. A codebase with no
.luacheckrc gets luacheck's defaults, which will flag declared
engine globals as undefined; the cure is a config in the
afterhours shape, not a pile of per-line suppressions.

Note the boundary in afterhours itself: its selftest.lua, in its
tests directory, is a plain-Lua harness run directly under the
system lua, not a busted suite. Codebases differ; this skill's busted shape is for
quartermaster-shaped repos, and an existing plain harness is not
converted on sight.

## Scope fences

- Busted and luacheck only: no other Lua test framework is taught,
  because none is in evidence on this side.
- Specs exercise the codebase's public surface; engine internals
  and engine teaching are out of scope — the artefacts name one
  engine global in a lint config and two entry files —
  ~/.GH/NTRanch/afterhours/conf.lua and
  ~/.GH/NTRanch/afterhours/main.lua — and that is all this skill
  says about the engine.
- A suite result is the summary line of an actual run. A spec file
  that was written but not run has no result.
