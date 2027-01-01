# Behaviour contract — event-graph slice, revision 3

Status: leakage review PASSED. This file is the contract member of the
packet; it is reproduced here as the packet's starting state.

- Inputs: an event id and the current flag word.
- Outputs: the ordered list of fired node ids, or a named error.
- Every clause in the full contract is labelled measured or inferred
  per game-re-label-evidence; two inferred clauses remain at-risk.
- Unknowns: U-1 (tie-break order for simultaneous nodes) — probe:
  seat run with two nodes armed on the same tick.
