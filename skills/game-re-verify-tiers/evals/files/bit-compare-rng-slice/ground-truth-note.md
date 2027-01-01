# Ground truth — RNG slice

- Captured from the original in the seat: input/output pairs for the
  generator's direct-call interface, measured (not inferred).
- The simulation consumes draws in labelled order: spawn, loot, crit.
- A rebuild that returns the right values in the wrong draw order
  desynchronises the simulation within a few hundred steps.
