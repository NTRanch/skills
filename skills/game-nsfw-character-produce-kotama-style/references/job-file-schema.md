# kotama-job/1 — per-character job file schema

The dual-usability surface of the Kotama-style register stage
(`game-nsfw-character-produce-kotama-style`). One job file per piece. A driver executes
it mechanically; a human runs it by hand from the same fields.
Field-strict: an unknown field is an authoring error — name it,
fix the file, never ignore it.

Canonical form: JSON, UTF-8. The job file's freeze is the SHA-256
of its canonical byte form (object keys sorted, no insignificant
whitespace, standard string escapes — the boudoir FORMATS.md
canonical form), computed over the file exactly as run and recorded
in the staging record.

## Fields

| Field | Type | Law |
|---|---|---|
| `format` | string | Exactly `kotama-job/1`. |
| `id` | string | `<character>-<shot-id>`, unique per program. |
| `version` | integer ≥ 1 | Job-file revision; bump on any edit after a run. |
| `provenance` | object | `{origin_lane, record, date}`, all non-empty. `origin_lane` is `kotama-style-pipeline-20261201` for this pipeline's jobs. |
| `subject` | object | `{character, keeper}` — see below. |
| `subject.keeper` | object | `{path, sha256}` — the keeper portrait pin. Path from the cast reference index; sha256 verified before any generation (mismatch = refuse by name, `KEEPER-PIN`). |
| `style_spec` | object | `{path, sha256}` — the bound STYLE-SPEC pin. Must equal the skill's bound pin (mismatch = stale job, refuse by name, `SPEC-PIN`, until re-pinned). |
| `shot` | object | `{class, framing, pose_family, outfit, canvas}`. `class` ∈ `portrait` \| `full-body` \| `expression` \| `scene`. `canvas` is `{width, height}` in px at generation size. `outfit` names the character's own governed wardrobe item — never a source-work costume. |
| `should` | array | The SHOULD-be-seen statement: items `{axis, claim}`, `axis` ∈ `identity` \| `register` \| `shot`. At least one item per axis; full-body jobs must include a `shot` item enumerating the limb inventory. Each item is gated PASS/FAIL individually. |
| `gates` | array | Gate names from: `identity-census`, `register-census`, `limb-census`, `structural`, `media-qa`. `limb-census` is mandatory when `shot.class` is `full-body`; `media-qa` only when the piece ships as video/audio (else record NOT APPLICABLE in the verdict, do not list it). |
| `budget` | object | `{max_attempts_per_round, max_rounds}` — positive integers. Exhaustion stops the run with misses reported; it never silently extends. |
| `delivery` | object | `{staging_dir, pack_name}` — verdict packs land under `staging_dir/pack_name` in the layout the skill's Delivery section states. |

## Hand-run reading

Read top to bottom: verify the two pins (keeper, style spec) by
hashing the files they name; read `should` aloud — that is what
you will judge; generate per the skill's route within `budget`;
gate per `gates`; deliver per `delivery`. If any step cannot be
done as written, stop and record why in the staging record — the
file is the contract on both surfaces.

## Refusals (named, fail-closed)

- `KEEPER-PIN` — keeper file missing or sha256 mismatch.
- `SPEC-PIN` — style-spec file missing, unbound (skill still in
  SLOT state), or sha256 mismatch with the bound pin.
- `JOB-FIELD` — unknown field, missing required field, or a field
  violating its law above (the refusal names the field).
- `BUDGET` — attempt budget exhausted (carries the miss causes).
