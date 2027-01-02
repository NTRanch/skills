---
name: ai-mcp-mcp-skill-over-mcp-async-operate-mesmer
description: >-
  Operate or extend mesmer, NTRanch's consent-gated hypnosis content
  composer MCP server: 15 tools for consent profiles, envelope checks,
  canon, theme packs, engagement/replay triggers, server-owned sessions,
  playlists with typed compounding, and composite delivery. Use when you
  need to compose a mesmer session package, deliver a theme pack, create or
  amend a consent profile, build a playlist, deliver a composite, or operate
  the socket-activated service on primo. Consent is the spine: nothing is
  generated outside a profile the user created for herself,
  disclose-before-deliver is fail-closed, and revocation is total. Trigger
  keywords: mesmer, compose a mesmer session package, consent profile,
  envelope_check, theme pack, playlist compounding, composite delivery,
  disclose-before-deliver, MESMER-ENVELOPE-CLASS. Do not use without a
  consent profile the user created for herself, or for any delivery the
  profile does not cover.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  domain: art-and-media
  content_label: adult, sensitive-data
allowed-tools: Read Bash
compatibility: >-
  Requires primo with the mesmer install of record under ~/.local/opt/mesmer and the socket-activated mesmer@.service; a consent profile authored by the user herself must exist before any delivery.
---

# Mesmer — consent-gated hypnosis composer, gated

Mesmer is NTRanch's deterministic, consent-gated hypnosis
content composer (repo `NTRanch/mesmer`, server name `mesmer`,
Registry name `io.github.NTRanch/mesmer`): an MCP server that
composes complete hypnosis session packages (induction,
deepener, suggestion body, anchor installation, emergence,
aftercare), layered subliminal editions, and longitudinal
conditioning programmes as data for the estate runtime to
render. Mesmer composes and consents; it renders nothing
itself. Composition is seeded and reproducible: the same
request and seed yield the byte-identical package.

Version: **0.2.0 (development register)** — the version string
lives in `Cargo.toml` and in the registry pair at
`~/.local/opt/mesmer/specs/` (`server.json` + `agent-card.json`, both
0.2.0, generated 2026-12-16 by gunsmith 0.8.0 from source
commit `e7b1a35`). Earlier 1.0.0 / 1.1.0 stamps in the tree's
history (and in `REPORT.md`, the explicitly unpublished
"mesmer 1.1.0 — implementation report") are
production-register history, restamped on 2026-12-01; they
are not the current line.

Deployment: socket-activated systemd user service on primo
(`mesmer.socket` / `mesmer@.service`), binary
`~/.local/opt/mesmer/bin/mesmer`, socket
`/run/user/1000/mesmer.sock` (`%t/mesmer.sock`, 0600,
owner-only; no network listener), modern MCP era only
(`2026-07-28`), rmcp 3.8.0. Data dir via `MESMER_DATA_DIR`
(consent profiles and playlists); the disclosure log lives
under `MESMER_STATE_DIR` when that is set (the systemd unit
sets it to `%h/.local/state/mesmer`) and in the data dir
otherwise — the split layout of record since the 2026-12-15
XDG build (see `src/store.rs` and `tests/r7_state_dir.rs`).
Canon lives in-tree as data
(`canon/*.toml`: blocks, effects, encoding, engagement,
patterns, playlists, themes).

**Not this skill:** authoring estate-original hypnosis
*audio* for Torogao — SSB-AM subliminal encoding, layered-track
construction, Addition D production law — is
`game-nsfw-voice-author-hypno-technique`, a different surface. Mesmer's
composer targets the formats that skill's Torogao build
landed; the technique parameters themselves stay there.

Sources of record (refreshed 2026-12-19, GQ-05): the live
registry pair on primo (`~/.local/opt/mesmer/specs/agent-card.json`
and `server.json`, both 2026-12-16, gunsmith 0.8.0,
sourceCommit `e7b1a35`) and the primo mirror
`~/.GH/NTRanch/mesmer` — branch `main`, HEAD `764c7f9`
(2026-12-16, clean tree; the card-regeneration commit on top
of `e7b1a35`, "mesmer: read XDG config file
$XDG_CONFIG_HOME/mesmer/mesmer.toml"), which carries the
full code tree used for the tool/gate/store census
(`src/tools.rs`, `src/gate.rs`, `src/consent.rs`,
`src/store.rs`, `canon/*.toml`). The earlier census line
(branch `pax/mesmer-1.1.0-20261127` @ `ae9f047`, stale
`origin/main`) is superseded and removed. Provenance caveat:
the live binary (sha256 `bfc9fc74…`, built 2026-12-15) is
not itself stamped with a source commit, and mesmer has no
safe bounded `--version` probe (L06: it produced no output
and did not exit inside 5 s) — do not use `--version` as a
census probe for this server.

## Consent and safety — the spine (read first)

These are structural. They are the server's reason for its
gates. Do not operate mesmer around them, and never present
one as optional:

1. **The consent profile is the consent act.** Mesmer
   generates nothing for a user without a consent profile: a
   typed, versioned record the user creates in an alert
   state, beginning with an adult attestation and the plain
   statement of what use means — *"Using this is consenting
   to be hypnotized within the bounds recorded here."* The
   profile enumerates allowed effect classes (the closed
   canon taxonomy), the user's own additional exclusions, an
   intensity ceiling (typed 1..=10), a maximum session length
   (1..=180 minutes), and three **separate, default-off
   grants** — subliminal layers, trigger persistence beyond
   a session, and longitudinal programmes. Each grant is its
   own act; none rides along with another.
2. **The envelope bounds everything.** Consent attaches to
   the *envelope* — the classes, themes, bounds, and ceiling
   in the profile. Payloads inside the envelope need not be
   previewed (that in-the-moment unawareness is the
   experience the user asked for); payloads outside it are
   refused by the pure `decide()` gate. The taxonomy is
   closed: unknown classes refuse, they do not pass, and
   classes smuggled under synonyms refuse the same way.
3. **Disclose-before-deliver, fail-closed.** Everything
   mesmer delivers is written to the **disclosure log in
   full** — every line, layer, and encoded payload — *before*
   the caller sees it. If the disclosure cannot be recorded,
   the delivery refuses with `MESMER-DISCLOSURE-FAILED`: no
   payload, no cadence consumed, no record gap. Unawareness
   is in-the-moment, never in-the-record.
4. **Consent cannot grow in trance.** Envelope-widening
   amendments (adding a class, raising the ceiling, raising
   max session minutes, adding a grant) require a fresh
   alert-state act and are refused while a session for that
   profile is active (`MESMER-WIDEN-IN-SESSION`). Creating a
   profile is likewise refused while any session is active.
   Narrowing — lowering a ceiling, removing a class,
   revoking a grant — is accepted at any time, from any
   state, effective immediately.
5. **Revocation is total, immediate, and ungated.**
   `consent_revoke` closes all of the profile's sessions,
   kills any playlist run bound to it, deletes its playlists,
   and deletes the profile in the same act. There is no
   gate on revocation and no resume: a revoked session's
   handle records nothing, ever.
6. **Longitudinal programmes are expiring grants.** A
   programme exists only under the longitudinal grant,
   carries an expiry (cap 28 days) after which it halts
   until renewed in an alert state
   (`MESMER-PROGRAMME-EXPIRED`), and enforces the profile's
   cadence caps (per-session delivery cadence cap in canon;
   programme cadence cap per day, max 8). Enrolment, renewal,
   and revocation are all user acts with records.
7. **Grounding and the off-ramp cannot be disabled.** Every
   session package ends with emergence and an aftercare
   block; every installed trigger is registered with its
   removal procedure at installation time. Rendering
   obligations ride in every delivery payload:
   `stop_cue_ends_session_at_once`,
   `never_for_driving`, and
   `emergence_and_aftercare_close_every_session`. A consumer
   that cannot honour the stop obligation does not get
   packages.
8. **Standing content rules.** No suggestion class may
   target the user's ability to refuse, stop, or remember
   the disclosure log's existence. Health-adjacent claims
   are not generated: mesmer composes erotic and experiential
   content, never therapeutic promises. Canon exclusions
   ruled at commission — sissification and female-dominant
   content — are **absent from the taxonomy entirely**: not
   disabled classes, nonexistent ones, and no profile can
   add them.
9. **Sessions are server-owned.** A delivery requires an
   active session handle (`MESMER-SESSION-INVALID`
   otherwise). Sessions live and die server-side; a service
   restart closes every session and every playlist run.
10. **Estate-original text only.** Studied corpus texts are
    never reproduced, shipped, or fed to generation (the
    `game-nsfw-voice-author-hypno-technique` §1 law). Affirmation sets are
    closed, estate-original, versioned records carrying
    provenance; validation refuses a set whose provenance
    names a studied creator. Runtime generation never calls
    a model: composition is seeded selection + grammar
    assembly over canon data.

## Tool surface — 15 tools, as registered

Census of record: primo `~/.local/opt/mesmer/specs/agent-card.json`
(2026-12-16, gunsmith 0.8.0, sourceCommit `e7b1a35`),
corroborated by the dispatch table in `src/tools.rs`. No
other tool exists; do not invent one. (The draft surface in
`docs/PLAN.md` §5 — `session_compose`, `edition_derive`,
`programme_*`, `grounding_compose`, `disclosure_export` —
was superseded by the built surface below; do not call the
draft names.)

Consent lifecycle:

| Tool | What it does |
| --- | --- |
| `consent_profile_create` | Create a profile from a draft (allowed classes, exclusions, ceiling, max session minutes, grants, programme terms) and open its first session. Returns the session handle, the consent statement, the profile, and its envelope. Refused while any session is active; `MESMER-PROFILE-EXISTS` if the id is taken (amend or revoke first). If the creation disclosure cannot be recorded, the create fails closed and the just-written profile is removed. |
| `consent_profile_get` | Read one profile and its envelope. Absence is `MESMER-NO-PROFILE`. |
| `consent_profile_amend` | Amend a profile. Narrowing is always allowed; widening is judged by `decide_amend` and refused with `MESMER-WIDEN-IN-SESSION` while a session for *that profile* is active. The amendment and its kind (`narrowing` / `widening`) are disclosed. |
| `consent_revoke` | Total revocation (see spine §5). Ungated, always available. |
| `envelope_check` | A `decide()` preview inside an active session: judge a `SessionRequest` (classes, intensity, duration, subliminal layer, trigger persistence, programme scope) and return the decision as data — every applicable refusal, in rule order. Composes and delivers nothing. |

Canon and theme packs:

| Tool | What it does |
| --- | --- |
| `canon_show` | The canon as data: the closed effect-class taxonomy with evidence grades and per-class bounds, techniques, encoding, engagement, and playlist/composite bounds. The honesty of the grades (Grade C techniques are labelled genre theatre) is user-visible here, not internal. |
| `theme_pack_show` | Catalogue of the production theme packs (optionally one `pack_id`): metadata, classes, `max_intensity`, required grants, subliminal/persistence/programme terms, affirmation-set metadata, the disclosure payload, and the engagement trigger — but **never the affirmation lines**. Lines move only through a gated, disclosed delivery. Unknown id: `MESMER-THEME-UNKNOWN`. |
| `theme_pack_deliver` | Deliver one pack inside an active session. The gate judges the pack's own classes, grants, subliminal layer, and persistence terms, plus the pack's intensity bound (`MESMER-CEILING` above it). The complete payload — every line, the subliminal spec, the anchor with its removal procedure, the disclosure payload, the engagement trigger, the rendering obligations — is written to the disclosure log before it is returned. Any failure refuses the delivery whole. |

Engagement:

| Tool | What it does |
| --- | --- |
| `engagement_respond` | Record one engagement-trigger response on the active session: listener name, listen count, desired depth (an intensity, judged against the profile ceiling — `MESMER-CEILING` — and capped by the typed 1..=10 scale), plus the replay conditions (`enjoyed`, `adult_attested`, female attested via `sex`). A qualifying response issues the conditional replay trigger. The response is disclosed before it is acknowledged; an exact replay inside the session refuses as `MESMER-ENGAGEMENT-DUPLICATE`. |

Sessions, playlists, composite:

| Tool | What it does |
| --- | --- |
| `session_open` | Open a server-owned session for a profile. Deliveries require its handle. |
| `session_close` | Close a session (disclosed). If a playlist run is in session, closing advances or halts it per the run state and the playlist's end state — read the returned run view rather than assuming. |
| `playlist_create` | Author a playlist on a profile: structural validation, then the whole playlist is judged against the envelope (`judge_playlist`); a refused playlist is not stored. Playlists are **immutable** — an existing id refuses with `MESMER-PLAYLIST-EXISTS`; author a new id. Authoring is an alert-state act for that profile. |
| `playlist_show` | Read one playlist and its run view. Absence is `MESMER-PLAYLIST-UNKNOWN`. |
| `playlist_start` | Start a run: judged by `decide_playlist_start` (envelope, programme expiry, today's cadence) and delivers entry 0. A second active run of the same playlist refuses with `MESMER-PLAYLIST-STATE`. |
| `composite_deliver` | Deliver a composite: composition-validated, then judged **once** by `decide()` + `decide_delivery()` over the union of its layers, with one disclosure record. At most 4 layers, one per role: `bed` / `subliminal` / `visual` / `drone`. The delivered layers are exactly the layers named in the payload. |

Errors are typed tool results (`isError: true`, text
`{"error": {"code", "message"}}`); an `envelope_check`
preview instead returns its refusals as data. Know the
codes:

- Gate refusals (`src/gate.rs`, fixed rule order — no profile
  → envelope class → grants → ceilings → programme expiry):
  `MESMER-NO-PROFILE`, `MESMER-ENVELOPE-CLASS` (class outside
  the envelope, no class named, or a session-scoped class —
  amnesia framing above all — asked to persist),
  `MESMER-GRANT-ABSENT`, `MESMER-CEILING`,
  `MESMER-PROGRAMME-EXPIRED`, `MESMER-WIDEN-IN-SESSION`,
  `MESMER-CADENCE-CAP`, `MESMER-DISCLOSURE-FAILED`,
  `MESMER-SESSION-INVALID`.
- Playlist refusals: `MESMER-PLAYLIST-INVALID` (structural or
  composite validation), `MESMER-PLAYLIST-SCOPE` (a
  compounding or persistence term outside the envelope),
  `MESMER-PLAYLIST-STATE`, `MESMER-PLAYLIST-UNKNOWN`,
  `MESMER-ENDSTATE` (an end state the profile cannot hold).
- Store / tool codes: `MESMER-PROFILE-EXISTS`,
  `MESMER-THEME-UNKNOWN`, `MESMER-ENGAGEMENT-DUPLICATE`,
  `MESMER-STORE-CORRUPT` (an invalid store file is refused,
  never served), `MESMER-STORE-IO`, `MESMER-CANON-INVALID`,
  `MESMER-CANON-PARSE`, `invalid_input`, `unknown_tool`.

## Canon — classes, packs, playlists, composites

- **Effect classes (closed, 11):** `relaxation_descent`,
  `sensory_amplification`, `sensory_creation`,
  `arousal_shaping`, `orgasm_control`,
  `identity_affirmation`, `submission_headspace`,
  `fantasy_immersion`, `trigger_installation`,
  `amnesia_framing` (**session-scoped only** — nothing of it
  may persist, and consenting to it includes the disclosure
  record), `accumulation_programme` (requires the
  longitudinal grant). Grades A/B/C per technique are in
  `canon/effects.toml` and visible via `canon_show`.
- **Session blocks** (`canon/blocks/`): setup/permission,
  induction, deepener, suggestion, anchor, emergence,
  aftercare, grounding — structured data with typed slots,
  never free prose files.
- **Production theme packs (2):** `bimbo_glamour` ("Bimbo
  glamour — playful pink femininity and self-adornment",
  max intensity 8) and `submissive_training` ("Subliminal
  submissive training — kneeling headspace, layered and
  longitudinal", max intensity 10). Each carries closed
  first- and second-person affirmation sets with provenance.
  A new pack is canonised as canon data (classes validated
  against the taxonomy, `max_intensity` never above the
  lowest class bound, affirmation sets estate-original with
  provenance) — never as a code path around the gate.
- **Playlists — typed compounding.** Canon bounds
  (`canon/playlists.toml`): at most 12 entries per playlist,
  at most 4 layers per composite, max depth step 3. Entries
  compound by typed terms — `builds_on`, depth targets, and
  anchor continuity — and each entry's persistence follows
  its classes' scope and the playlist's end state. The run
  is server-owned state: start delivers entry 0, session
  close advances or halts, revocation kills the run.
- **Composite delivery** is a single judgement over the
  union request, not one judgement per layer: if any layer
  is outside the envelope, the composite refuses whole.

## Standard use flow

1. **`canon_show`** — read the taxonomy, grades, and bounds
   before proposing classes or packs.
2. **`consent_profile_create`** — the user creates the
   profile in an alert state (or `consent_profile_get` an
   existing one). This is her act; an agent prepares the
   draft, it does not widen it later on her behalf.
3. **`envelope_check`** — preview any doubtful request
   before attempting delivery; read every refusal, not just
   the first.
4. **Deliver inside the session** — `theme_pack_deliver`,
   `playlist_start` (after `playlist_create`), or
   `composite_deliver`. Each delivery is disclosed before it
   returns; keep the session handle for the whole run.
5. **`engagement_respond`** — record the listener's response
   when she gives one; the replay trigger issues only on
   its three stated conditions.
6. **`session_close`** — close explicitly. To end
   everything: **`consent_revoke`** — total, ungated, no
   resume.

## Service operations (primo)

- The service is socket-activated: connecting to
  `/run/user/1000/mesmer.sock` spawns a
  per-connection `mesmer@.service` process (unit ExecStart
  `~/.local/opt/mesmer/bin/mesmer`, verified live 2026-12-19;
  `mesmer.socket` enabled and active). There is no
  daemon to keep warm and no network listener to secure;
  access control is the socket's filesystem permissions.
- State is split: consent profiles and playlists live under
  `MESMER_DATA_DIR` (unit: `%h/.local/share/mesmer`); the
  disclosure log (`disclosure.jsonl`) lives under
  `MESMER_STATE_DIR` (unit: `%h/.local/state/mesmer`). With
  `MESMER_STATE_DIR` unset the log stays in the data dir
  (legacy single-directory layout); opening a split store
  migrates a pre-split log out of the data root
  (`src/store.rs`). A corrupt store file refuses with
  `MESMER-STORE-CORRUPT` and is never served — stop and
  report; do not delete or repair the store on your own
  initiative.
- **Restart semantics:** sessions and playlist runs are
  in-memory, server-owned state. A restart closes every
  session and run; profiles and the disclosure log persist.
  Nothing resumes silently — a new session is opened
  explicitly, inside the surviving envelope.
- Build and test in the repo: `cargo build --release`,
  `cargo test` (the rung suites `tests/r1_canon.rs` …
  `tests/r6_playlists.rs` cover canon, gate, tools, themes,
  engagement, replay, and playlists, adversarial cases
  included; `tests/r7_state_dir.rs` covers the state-dir
  split and `tests/apps.rs` the Apps surface). No dated
  pass counts for these suites against the current binary
  are recorded in this skill — the suites are named as the
  covering tests, not as a run result.


## Performed-prop induction — mechanism note (Magic Coin, 2026-12-19)

A shipped title's induction is a performed physical simulation, not
a cutscene: a pendulum prop the player swings, with gain banked on
each direction reversal (swingMax² × 1.5) and scaled by one global
coefficient into a trance gauge, the altered state rendered first
on the character's face (level-indexed eye-state swaps, LV 0–4)
and only secondarily on a UI slider. For mesmer-adjacent design:
a continuous performed gesture aggregated into state gain through
a single balance coefficient is a proven shape; face-first state
readout outranks the gauge. Mechanism only — no content from the
title is mesmer canon.

## Install of record (/opt) — refreshed 2026-12-19 (GQ-05)

The build of record is the /opt install on primo:
`~/.local/opt/mesmer/bin/mesmer` (sha256
`bfc9fc748a9e92757fc7f5bab0bc56d8e3fe10f0304c0cbcd31dc51a20725c6e`,
6,549,856 bytes, dated 2026-12-15), version **0.2.0**.
Backups in `~/.local/opt/mesmer/bin/` name the two post-2026-12-08
build generations: `mesmer.bak-20261211-pre-feature-landing`
and `mesmer.bak-20261215-xdg` (the XDG / state-dir build is
the current generation). Registry pair:
`~/.local/opt/mesmer/specs/agent-card.json` **and**
`~/.local/opt/mesmer/specs/server.json` — both 0.2.0, generated
2026-12-16 by gunsmith 0.8.0 from sourceCommit `e7b1a35`;
the card lists the **15 tools** of record and the
socket-activated invocation at `~/.local/opt/mesmer/bin/mesmer`.
(The earlier claim "mesmer ships no server.json" was
false and is removed; `server.json` declares both
`MESMER_DATA_DIR` and `MESMER_STATE_DIR`.) No config
artefacts in `~/.local/opt/mesmer/config/` by design; runtime
state lives in `~/.local/share/mesmer` (data) and
`~/.local/state/mesmer` (disclosure log).

Deployment state, verified live 2026-12-19 (read-only):
`mesmer.socket` is enabled and active, listening on
`/run/user/1000/mesmer.sock` (0600); `mesmer@.service`
ExecStarts `~/.local/opt/mesmer/bin/mesmer` with
`MESMER_DATA_DIR=%h/.local/share/mesmer` and
`MESMER_STATE_DIR=%h/.local/state/mesmer`. The 2026-12-08
socket-activation proof (per-connection spawn of the /opt
binary, `server/discover` era `2026-07-28`, tools/list =
15) predates the current binary; no service was started
and no new activation proof was run in this refresh.
Superseded in-body claims removed in this act (Rule 13):
the 0.1.0 version stamp, the `~/.local/bin/mesmer` binary
path, the `~/.local/share/mesmer/mesmer.sock` socket path,
the single-directory disclosure-log claim, the
"no server.json" claim, and the stale-mirror Sources
paragraph — all replaced above with the live state.

## Outputs

- **Artefacts:** the composed playlists/composites and session artefacts the server produces, and the disclosure record for every delivery.
- **Homes:** the mesmer data/state homes of record (~/.local/share/mesmer, ~/.local/state/mesmer on primo).
- **Formats:** the server's structured tool results for machine consumers; canon files (effects.toml, playlists.toml shapes) where canon is authored.
- **Verification:** the server's consent and gate checks on record for the delivery; the disclosure log entry exists before the delivery is reported.
- **Failure output:** the gate or consent refusal, verbatim — an undelivered session is reported as undelivered, never softened.

## Guardrails

- **Preconditions:** the Consent and safety section of this skill is read first and binds every act; a consent profile authored by the user herself exists and covers the intended delivery.
- **Forbidden:** delivering to any profile the user did not create for herself; delivering content the profile does not cover; disclosing less than the disclose-before-deliver rule requires; treating a consent ambiguity as consent.
- **Stop conditions:** consent is absent, revoked, or ambiguous — the session stops; a gate refusal from the server is the verdict and is not routed around.
- **Owner escalation:** any change to a consent profile's terms, or a delivery class no profile covers, is the user's own act — never the lane's inference.
