# Study notes — save format slice (specifier's working notes)

Seat study of the title's save container, from the extraction tree.

- Container: one header record, then a sequence of typed blocks;
  each block carries a 4-byte type tag, a length, and a payload.
- Observed block types in the captured saves: player state, inventory,
  event flags, play clock. Order of blocks varies between saves;
  readers in the original tolerate unknown tags by skipping them.
- The play clock is stored as a tick count, not wall time.
- Two captured saves end mid-block (truncated writes) and the
  original still loads them, defaulting the missing tail.
- Source addresses, traces and seat-run logs are the specifier's
  evidence and belong in the evidence ledger, not in the contract.
