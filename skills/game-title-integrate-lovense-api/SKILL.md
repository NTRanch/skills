---
name: game-title-integrate-lovense-api
description: >-
  The Lovense API contract for Strobe (the HYPNOSYNC mod / the original
  Strobe product): the published API families and which one Strobe uses,
  the Game Mode LAN transport behind the plugin's Lovense bridge, pattern
  design, toy discovery, ports-as-config, and the full contract tables in
  references/API-REFERENCE.md. Use when building, reviewing, or debugging
  any Lovense integration for Strobe, or for any question about what the
  Lovense APIs can and cannot do. Do not use for Strobe session design or tuning (game-title-develop-strobe) or for any non-Lovense haptics surface — this skill is the Lovense API contract for Strobe only.
compatibility: Requires the distilled contract in references/API-REFERENCE.md in this skill (the S1 research home on primo is not extant — see the provenance note in the body) and, for live work, Lovense Remote with Game Mode LAN enabled on the user's network.
metadata:
  domain: game-development
  content_label: adult, privileged-ops
---
# Lovense API for Strobe

Use when building, reviewing, or debugging any Lovense integration for
Strobe (the HYPNOSYNC mod / the original Strobe product) — the real
transport behind the plugin's Lovense bridge, pattern design, toy
discovery, or any question about what the Lovense APIs can and cannot do.

Full contract tables, payload examples, and error codes live in
`references/API-REFERENCE.md` (distilled from the official docs via
Azoth's S1 research report, primo `~/strobe-research/s1-lovense-api.md`,
accessed 2026-10-18, plus the platform-API page read 2026-10-19).
Read the reference before writing transport code.

> **Provenance note (grill, 2026-12-30):** the S1 research home
> (primo `~/strobe-research/`) and the C2 bridge home
> (primo `~/strobe-stage2/plugin/`) cited below were verified NOT
> EXTANT on primo at grill time, with no successor located; the
> loss is recorded here, not repointed. The distilled contract in
> `references/API-REFERENCE.md` stands in-tree as the evidence of
> record for this skill's API claims.

## The surfaces — pick the right one

Lovense publishes several unrelated API families. Strobe uses exactly one.

1. **Standard API — Game Mode (local). STROBE'S PRIMARY ROUTE.**
   The user enables Discover → Game Mode → "Enable LAN" in Lovense
   Remote and types the shown local IP into the game. The game POSTs
   commands directly to the Remote app on the LAN. No Lovense server in
   the path; the docs state no developer token for this route (they also
   never explicitly say "no token" — treat tokenlessness as observed,
   not guaranteed). Ports are user-facing configuration, NEVER
   hard-coded defaults you trust: HTTP 20010 / HTTPS 30010 are current,
   but Lovense has moved them before (34567 era) and staff have said
   they will move again. Ports are config (C2's bridge config already
   carries them).
2. **Standard API — LAN route via QR + callback.** A developer server
   gets a QR code from Lovense (`POST api.lovense-api.com/api/lan/getQrCode`,
   needs the developer token); the user scans it in Remote; Remote then
   POSTs its real connection info (domain, httpPort/httpsPort/wsPort,
   toys, utoken) to your Callback URL, after which commands go direct
   over the LAN (PC Remote: domain `127-0-0-1.lovense.club`, httpsPort
   30010). This is how you DISCOVER ports instead of assuming them.
   NOT adopted for Strobe yet — adopting it means developer-token
   custody + a callback listener; that decision is Pax's, with the Owner.
3. **Standard API — server route. REJECTED for Strobe.** Commands relay
   through `api.lovense-api.com/api/lan/v2/command` with the developer
   token + user uid. Extra internet round trip (latency), token custody,
   and Position/PatternV2 are not even documented on this route.
   Recorded as rejected in the Strobe brief; do not re-propose without
   new evidence.
4. **App Gallery platform API (`/docs/remote/...`). NOT STROBE'S
   SURFACE.** This family — including the App Info page
   (`appGallery.getAppInfoManager()`) — is a client-side JavaScript API
   for web apps hosted INSIDE Lovense Remote's App Gallery. Strobe is a
   BepInEx plugin in a Unity game; nothing in this family applies. It is
   recorded here so nobody re-investigates it: App Info / AppBaseInfo,
   Toy / Toy Info / Command / Feedback Mode, Device (Accelerometer,
   Screen Orientation, Shake, Vibrate), File System / Save Image, and
   Open API (User Authorization, Client API, Server API) are all
   App-Gallery-environment APIs, not HTTP endpoints a game can call.

## The command protocol (all Standard API routes share it)

- `POST https://127-0-0-1.lovense.club:30010/command` — the PC
  Remote endpoint of record; on any other Remote setup, POST to
  `https://<domain>:<httpsPort>/command` using the domain and
  httpsPort the Remote app itself reports (or http port),
  `application/json`. Header `X-platform`: your app name — it is
  DISPLAYED on the Lovense Remote screen. Strobe sends `Strobe`.
- Commands: `GetToys`, `GetToyName`, `Function`, `Pattern` (apiVer 2),
  `PatternV2`, `Preset`, `Position`. See the reference for parameters.
- `Function` action ranges: Vibrate 0–20, Rotate 0–20, Pump 0–3,
  Thrusting 0–20, Fingering 0–20, Suction 0–20, Depth 0–3,
  Stroke 0–100, Oscillate 0–20, All 0–20. `action:"Stop"` halts output.
  Actions combine: `"Vibrate:2,Rotate:3"`.
- `timeSec`: 0 means INDEFINITE. Strobe never sends indefinite output —
  every command carries a bounded timeSec AND is supervised by the
  bridge (below). Loop fields must be >1 when present; Pattern strength
  lists cap at 50 values, interval >100 ms.
- Local error codes: 500 server not started, 400 invalid command,
  401 toy not found, 402 toy not connected, 403 unsupported command,
  404 invalid parameter, 506 restart Lovense Connect. Map every one to
  a bridge state/outcome; never surface raw codes to the player.

## Strobe's binding constraints (not negotiable in implementation)

These come from the Strobe brief (W4) and the C2 gate. The C2 bridge
(`~/strobe-stage2/plugin/`, LovenseBridge state machine, 38 tests) is
the reference implementation; the real transport plugs into it.

- **Local transport only** (route 1; route 2 only if Pax adopts it).
  No cloud relay, no developer token inside the plugin.
- **Master toggle defaults OFF.** Nothing connects, scans, or outputs
  until the player turns it on. Toggle state is re-checked on arm and
  on every output call.
- **Ceiling 0–20, clamped IN THE BRIDGE** on every output value,
  including per-value inside Pattern strength lists. Config alone is
  not a clamp.
- **Stop is first-class and synchronous:** Pause, MenuEnter, FocusLost,
  ChartEnd, and the panic key each zero output immediately (bridge
  zeroes under its lock before the transport stop is awaited). Panic
  latches a PanicStopped state from ANY state; recovery needs a fresh
  connect + explicit arm. Reconnect NEVER resumes output.
- **Connection loss / heartbeat timeout → safe zero**, then
  Disconnected. No retry storm: bounded backoff, player-visible state.
- **the Owner's developer credentials are his.** The API key/token is never
  requested in chat, never logged, never written into plugin config or
  this skill. If a future route needs it, the Owner enters it locally.
- **Real transport stays behind Pax's gate.** Until Pax opens it, the
  transport is the mock; tests run against the mock only. Testing
  against a real device is live work and needs the Owner's explicit go.
- **Photosensitivity pairing:** toy patterns are designed alongside the
  strobe-reduction toggle's semantics — reduced mode reduces BOTH
  visual strobe and pattern intensity steps. (Design rule; enforce in
  pattern authoring, not the transport.)

## Workflow

1. Read `references/API-REFERENCE.md`; check the gaps register there
   before asserting anything about terms, rate limits, or the Unity
   plugin (all unverified as of 2026-10-18).
2. Design patterns against the reference ranges; author them as data
   (name, rule/strength or action list, bounded timeSec), never as
   ad-hoc strings in code paths.
3. Implement behind the bridge interface; extend the mock first, write
   the adversarial tests (clamp beyond ceiling, stop mid-pattern,
   disconnect mid-pattern, panic during connect), then the transport.
4. Report exactly what ran: build/test counts, which routes were
   exercised, and against mock or real hardware — never blur the two.

## Sources
- Official docs: developer.lovense.com — Standard API page (fetched in
  full by S1, 2026-10-18); platform-API App Info page (read
  2026-10-19). S1 report: primo `~/strobe-research/s1-lovense-api.md`.
- Third-party protocol write-ups (buttplug.io) and forum posts exist;
  they are NOT sources of fact for this skill — where they disagreed
  with the docs (e.g. X-platform optional vs required), the docs won
  and the disagreement is noted in the reference.

## Guardrails

- Preconditions: the API family is picked from the surfaces section before any transport code is written, and ports are read as configuration, never assumed.
- Forbidden: the server route (rejected for Strobe — token custody plus latency); the App Gallery platform API as Strobe's surface; hard-coding the current ports (20010 / 30010) as trusted defaults; proposing the QR + callback LAN route without new evidence and a token-custody decision.
- Stop conditions: the transport cannot discover the Remote app's real ports, or a command family is undocumented on the chosen route — the integration stops rather than guessing payloads.
- Owner escalation: adopting the QR + callback route (developer-token custody plus a callback listener) is a decision for Pax with the Owner; developer-token custody is never an agent act.

## Outputs

- Artefacts and homes: Lovense bridge transport code against the Game Mode LAN route, pattern designs within the documented bounds, and error-code mappings from references/API-REFERENCE.md.
- Verification: the bridge's test suite passes against the contract tables (payload shapes, ports-as-config, error codes) in references/API-REFERENCE.md.
- Failure output: an undocumented or failing command is recorded with its error code against the contract table — never papered over with an invented payload.
