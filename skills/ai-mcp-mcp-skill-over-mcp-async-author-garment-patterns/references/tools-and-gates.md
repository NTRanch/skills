# Tools and gates of record

- Crate: `crates/torogao-garment` (torogao), module `src/pattern.rs`.
- Types: `GarmentPatternSpec { name, class, pieces }`, `PatternPanel`,
  `GarmentPiece` with `PieceDecision` (`Bind` | `Simulate`) and seam
  group; `freeze_sha256` over the canonical serialisation.
- `GarmentClass::AfterHours` — present in this crate only.
- `sew_pair(front, back, depth_mm)` — welded mesh, 130 shared vertices /
  768 indices for the standard pair.
- `bend_at_joint` + `bend_check` — stretch and displacement readings;
  hinge falsifier must separate by >0.2 stretch.
- Landing gate: crate lib suite green; absolute-mm reads hand-verified;
  degenerate panel refused as `GTM-PATTERN`.
