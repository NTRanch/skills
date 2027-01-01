# Skill Card: dev-lua-busted-write-specs

## Description: Author and run busted specs for this side's estate Lua codebases, in the quartermaster shape: a .busted config with ROOT tests and the _spec pattern, describe/it/assert specs split into validation and adversarial halves, a shared spec_helper, the verified lua5.1 busted CLI route on primo, and the luacheck chapter grounded on afterhours' real config.

This skill is ready for use within the Owner's estate.

## Owner — the Owner

### License/Terms of Use: Apache-2.0

## Use Case: Write or extend a busted spec set for an estate Lua codebase — validation and adversarial halves in the quartermaster shape — run it by the verified route, and close with the luacheck pass.

## Requirements / Dependencies:

- busted 2.3.0-1 at ~/.luarocks/bin/busted on primo (lua5.1 launcher; not on PATH)
- luacheck 1.2.0 at ~/.luarocks/bin/luacheck on primo (not on PATH)
- references/ in this skill (estate artefacts the facts rest on)

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** A spec set ships with only the validation half, leaving hostile input untested

**Mitigation:** The skill names the adversarial half as a requirement, modelled on quartermaster's adversarial_spec.lua techniques.

**Risk:** The suite is run under the wrong Lua or a stale recorded path and the failure is misread

**Mitigation:** The skill pins the verified full-path lua5.1 busted route, distinguishes it from the system Lua 5.5.1, and names the quartermaster justfile route as stale.

**Risk:** luacheck warnings are treated as failures, or errors waved through as warnings

**Mitigation:** The skill states the verified split — errors fail the pass, warnings are named findings — with afterhours' real result as the worked example.

## Reference(s):

- references/ in this skill
