---
name: ai-mcp-mcp-skill-over-mcp-async-coordinate-character-production
description: >-
  Coordinate a character production in ardor as a four-branch graph (head, body, hair, garments): parallel specialist proposals, one writer at a time enforced by the server, per-branch submission with matched comparison evidence attached, approval only through the review tool, and resume from the saved graph. Use when a character is being produced across specialists, when a concurrent write is refused, or when a production must be picked up exactly where it stopped. Trigger keywords: ardor production_create, production_branch_submit, production_review, production_resume, writer_conflict, comparison_evidence_required, group 24.
---

# Coordinate a character production (ardor, group 24)

Registered skill **SK-0725**. The graph of record lives server-side in
ardor (`src/production.rs`, group 24, extending the group-23 shotplan
spine): productions are documents the server holds, not states callers
remember. Tools (ardor's unprefixed contract convention):
`production_create`, `production_branch_submit`, `production_review`,
`production_resume`. Census after landing: 178 tools in 24 groups.

## The graph

Four specialist branches — `head`, `body`, `hair`, `garments` — propose
in parallel. The discipline is in three rules the server enforces, not
in anyone's good behaviour:

1. **One writer at a time.** While a branch stands Proposed, its writer
   holds the pen. A second writer's write is refused `writer_conflict`,
   naming both the holding and the refused writer, and the refused write
   lands nothing.
2. **No evidence, no submission.** A branch submission must attach
   matched comparison evidence; without it the refusal is
   `comparison_evidence_required`.
3. **Submission never approves.** Only `production_review`, acting on a
   Proposed branch with its evidence, can approve. The production is
   Approved when all four branches are Approved; the writer hold releases
   when no branch stands Proposed.

## Procedure

1. `production_create` — the four branches exist, all unproposed.
2. Specialists work in parallel and `production_branch_submit` each
   branch with its matched comparison attached. Expect `writer_conflict`
   if two writers collide; the refused writer waits or coordinates —
   the refusal is the coordination mechanism, not an error to retry
   around.
3. `production_review` per branch, evidence in hand. Review is the only
   approval act; a reviewer who has not seen the comparison has nothing
   to approve with.
4. Interruption is normal: `production_resume` returns the persisted
   graph exactly as saved (documents live at `productions/<id>.json`
   via the store's atomic write). Resume, read the graph, continue from
   its state — never from memory of it.
5. Close when all four branches stand Approved. The graph itself is the
   record of how the character was produced.

## Refusals by name

`writer_conflict`, `comparison_evidence_required`, `branch_unknown`,
`branch_not_proposed`, `production_exists`, `production_not_found` —
each names its cause. A refusal is final for that payload: fix the named
cause and resubmit honestly.

## Limits, stated plainly

The review tool records approvals as data with evidence references
attached — it is the tool-level gate, not an eye verdict. Visual judgment
remains the user's.
