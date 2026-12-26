# Tools and gates of record

- Server: ardor (NTRanch), `src/production.rs`, group 24; store documents
  at `productions/<id>.json` via `load_production` / `save_production` /
  `list_productions` (atomic write-temp-then-rename).
- Tools: `production_create`, `production_branch_submit`,
  `production_review`, `production_resume`. Census 174 tools / 23 groups
  -> 178 tools / 24 groups, derived from the live contract table.
- Refusals: `writer_conflict`, `comparison_evidence_required`,
  `branch_unknown`, `branch_not_proposed`, `production_exists`,
  `production_not_found`.
- Landing gate: 8 production tests green — four-branch end-to-end,
  concurrent-write refusal landing nothing, evidence-less submission and
  review refusals, resume reproducing the saved graph exactly from a
  freshly opened store; full package gate green under the broker.
