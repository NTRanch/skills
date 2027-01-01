# Skill Card: game-re-port-mechanism-core

## Description: Port a prior lane's clean-room mechanism crate into the owning engine's own tree, generate its recovered-value layer from proof-retained JSON (hashes cited, census totals asserted), and prove the port by twin-run hash identity against the original lane's demo sha256 — the hash of record is the oracle, never regenerated from the port's output.

This skill is ready for use within the Owner's estate. Its grade is PROVISIONAL — evals authored, not yet graded (calibration loop pending, estate-wide).

## Owner — the Owner

### License/Terms of Use: No licence recorded — treated as unrestricted use within the estate under the Owner's no-licence standard (an estate posture, not a legal determination).

## Use Case: Turn a title's mechanism-only clean-room build of record into a full build inside torogao / lumen / ardor / meister; layer recovered payload values onto an existing mechanism model without re-deriving them.

## Requirements / Dependencies:

- The mechanism crate of record, identified in the title's record with its demo sha256 (without it, the provenance gate cannot run and the port says so)
- The proof-retained recovery JSON artefacts with sha256 cited in the closure census (recovery method: SK-0689, `ai-mcp-mcp-skill-over-mcp-async-expand-scoped-monobehaviours`)
- The owning engine tree and a named branch under the landing discipline of the day; Rust toolchain of record for that tree
- scripts/: none — the generator is authored per port from the pattern in the SKILL.md
- references/ground-truth.md in this skill

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Updating the expected demo hash to match a drifted port, destroying the provenance gate

**Mitigation:** The hash of record is the oracle by rule; a mismatch stops the port for a trace diff; graded by the hash-is-the-oracle eval

**Risk:** Verifying a stale binary (cargo test does not refresh the release binary)

**Mitigation:** The gate requires cargo build --release before the twin run; graded by the stale-binary-demo eval

**Risk:** Claiming a landing for a port whose branch is held

**Mitigation:** Landing status is reported exactly from branch/commit state; the proving port's own HELD status (branch `pax/succubus-successor-20261220` @ `d2cf0ef8`, execution-risk flag, as of 2026-12-20) is stated in the skill and graded by the held-is-not-landed eval. (Status update 2026-12-20, later that night: the hold was cleared under the Owner's standing authority and the port landed on torogao main as `512a7526`, read back from origin; the eval's discipline — held is not landed — stands unchanged.)

## Reference(s):

- [references/ground-truth.md](references/ground-truth.md)
- RECORD #250 §6 (the crate of record and its demo hash)
- Closure census of record: hatch `~/workspace/pixel-art-re-20261220/succubus-successor-delilahs-juicy-journey/CLOSURE.md` §2/§4a

## Skill Output:

**Output Type(s):** The mechanism core as a module in the owning engine tree, a generated value layer (source hashes cited, totals asserted), the crate's test suite passing in-tree, and a twin-run demo-hash provenance result — plus an exact landing status (landed with commit, or held with branch/commit named)

**Output Format:** Engine-tree code and generated data files; hashes and counts cited with their evidence

## Evaluation Summary:

NOT YET RUN — no graded evals exist for this skill; grade PROVISIONAL. Direct run evidence is recorded in references/ground-truth.md and BENCHMARK.md.

## Signature Status: UNSIGNED — no signature is attached. Estate skill signing waits for the estate root ceremony; this card records status only and asserts no signature.
