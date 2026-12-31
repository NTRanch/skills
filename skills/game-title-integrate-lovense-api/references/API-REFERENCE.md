# Lovense API — reference (for the game-title-integrate-lovense-api skill)

Distilled from official documentation. Primary source: the Standard API
page, fetched in full 2026-10-18 for Azoth's S1 report (primo
`~/strobe-research/s1-lovense-api.md`). Platform-API App Info page read
2026-10-19. Anything marked UNVERIFIED was not established from the docs.

## Routes at a glance

| Route | Path | Token | Notes |
|---|---|---|---|
| Game Mode (local) | game → Remote app on LAN | none stated | S1: "If you are developing an offline game or application, we recommend this solution." User enables LAN in Remote, types local IP into the game. |
| Standard API, LAN | QR bootstrap via Lovense server, then direct LAN | developer token for bootstrap | Remote POSTs connection info to your Callback URL; then "the Lovense server is no longer required." QR expires after 4 h. |
| Standard API, server | game → api.lovense-api.com → Remote app | developer token + uid | Rejected for Strobe (latency, custody). Position + PatternV2 not documented here. |

Minimum Remote versions for commands: iOS 5.1.4+, Android 5.1.1+,
PC 1.5.8+.

## Discovery / connection info (LAN route callback body)

```json
{"uid":"xxx","appVersion":"4.0.3",
 "toys":{"xxxx":{"nickName":"","name":"max","id":"xxxx","status":1}},
 "wssPort":"34568","httpPort":"34567","wsPort":"34567",
 "appType":"remote","domain":"192-168-1-44.lovense.club",
 "utoken":"xxxxxx","httpsPort":"34568","version":"101","platform":"android"}
```

- PC Remote: domain `127-0-0-1.lovense.club`, httpsPort `30010`.
- Game Mode ports (current docs/demo): HTTPS 30010, HTTP 20010.
  PORTS MOVE: official forum (not docs) records 20010 → 34567 → 20010
  and a planned move to 40010–40019 / 50010–50019; forum advice is to
  read ports from the v2 API or cycle x0010–x0019. Treat all port
  numbers as configuration, never constants.
- `utoken` is the developer's own per-user verification secret
  (e.g. md5(uid + salt)); docs frame it as the control-theft guard.

## Local command endpoint

`POST https://127-0-0-1.lovense.club:30010/command` — the PC Remote
endpoint of record; on any other Remote setup the form is
`https://<domain>:<httpsPort>/command` with the domain and httpsPort
from the Remote app's own callback payload above (http port likewise),
`application/json`, JSON response. Header `X-platform` (app name,
displayed on the Remote screen) is marked REQUIRED on most commands in
the docs. (Third-party write-ups call it optional in practice; follow
the docs — always send it.)

### Commands

| Command | Key params | Notes |
|---|---|---|
| GetToys | — | `data.toys` is a JSON STRING: map id → {id, status, version, name, battery, nickName, shortFunctionNames, fullFunctionNames}; plus `platform`, `appType`. |
| GetToyName | — | `{"code":200,"data":["Domi","Nora"],"type":"OK"}` |
| Function | `action`, `timeSec` (required); `loopRunningSec`, `loopPauseSec`, `toy`, `stopPrevious` (default 1), `apiVer:1` | timeSec 0 = indefinite, else >1. Loop values >1. `toy` string; array allowed from Remote 7.71.0. |
| Position | `value` "0"–"100", `toy`, `apiVer:1` | Solace Pro stroker, real-time. Keeps moving ~300 ms after a command; ~1–2 s to reach speed. |
| Pattern | `rule` `"V:1;F:<features>;S:<ms>#"`, `strength` (semicolon list, ≤50), `timeSec`, `toy`, `apiVer:2` | Interval S >100 ms. Features: v r p t f s d o; empty F = all functions respond. Docs advise sending predefined patterns at once "to avoid network pressure". |
| PatternV2 | `type` Setup/Play/InitPlay/Stop/SyncTime; `actions:[{ts,pos}]` (ts strictly increasing, ≤7,200,000 ms; pos 0–100); `startTime` 0–7,200,000; `offsetTime` 0–15,000; `timeMs` >100; `apiVer:1` | All toys from Remote 7.71.0; Solace Pro only ≤7.70.0. InitPlay needs 7.76.0, queues commands. SyncTime offset = T2 − T1. |
| Preset | `name` pulse/wave/fireworks/earthquake, `timeSec`, `toy`, `apiVer:1` | The four built-in presets. |

### Function action ranges

Vibrate 0–20 · Rotate 0–20 · Pump 0–3 · Thrusting 0–20 ·
Fingering 0–20 · Suction 0–20 · Depth 0–3 · Stroke 0–100 ·
Oscillate 0–20 · All 0–20. `Stop` stops output. Combinations:
`"Vibrate:2,Rotate:3,Pump:3"`. Stroke must pair with Thrusting,
min/max at least 20 apart.

### Examples (from the docs)

```json
{"command":"Function","action":"Vibrate:16","timeSec":20,"loopRunningSec":9,"loopPauseSec":4,"toy":"ff922f7fd345","apiVer":1}
{"command":"Function","action":"Stop","timeSec":0,"apiVer":1}
{"command":"Pattern","rule":"V:1;F:v;S:1000#","strength":"20;20;5;20;10","timeSec":9,"toy":"ff922f7fd345","apiVer":2}
{"command":"Preset","name":"pulse","timeSec":9,"toy":"ff922f7fd345","apiVer":1}
```

### Local error codes

500 HTTP server not started/disabled · 400 Invalid Command ·
401 Toy Not Found · 402 Toy Not Connected · 403 Toy Doesn't Support
This Command · 404 Invalid Parameter · 506 Server Error — restart
Lovense Connect.

## Cloud / server API (documented for completeness — REJECTED for Strobe)

- QR bootstrap: `POST https://api.lovense-api.com/api/lan/getQrCode`
  with `token` (developer dashboard token), `uid`, `uname`, `utoken`,
  `v: 2`. Returns `data.qr` (image URL) + `data.code` (PC Remote uses
  the code for the server route).
- Server commands: `POST https://api.lovense-api.com/api/lan/v2/command`
  with `token` + `uid` (comma-separated uids broadcast; `toy` then
  ignored) + the same command fields. Documented commands: Function,
  Pattern (apiVer 2), Preset. Success: `{"result":true,"code":200,"message":"Success"}`.
- Server error codes: 200 success · 400 invalid command · 404 invalid
  parameter · 501 invalid token · 502 no permission · 503 invalid
  user ID · 507 Lovense app offline.
- Dashboard holds the Callback URL and issues the developer token.

## App Gallery platform API (read 2026-10-19 — NOT Strobe's surface)

Docs root: developer.lovense.com/docs/remote/. These are client-side
JavaScript APIs for web apps running inside Lovense Remote's App
Gallery (a global `appGallery` object). The App Info page's entire
technical content is: obtain the manager via
`appGallery.getAppInfoManager()` (page last updated 2024-07-02). It
defines NO HTTP endpoint, NO auth, NO app-registration fields.

Family map (from the docs sidebar): App Info, AppBaseInfo; Toy, Toy
Info, Command, Feedback Mode; Device, Accelerometer, Screen
Orientation, Shake, Vibrate; File System, Save Image; Basic API (Life
Cycle); Open API (User Authorization, Client API, Server API); Error
Code. Sibling pages beyond App Info were NOT individually read; the
family's environment (in-Remote web apps) is what disqualifies it for
Strobe, not its details.

## Gaps register (from S1 — do not assert past these)

- Developer terms of use / licence: NOT LOCATED (/terms and
  lovense.com/developer-terms 404; no terms text on the fetched pages).
  Must be closed before shipping any integration.
- Rate limits: NOT STATED anywhere in the fetched docs.
- Server-route latency: NOT STATED (structure implies an extra internet
  round trip; that is inference, not a documented number).
- Unity plugin: homepage lists game-engine plugins for Unreal and
  Unity; the guessed Unity plugin URL 404'd — details and licence
  UNVERIFIED.
- Game Mode token requirement: NOT STATED either way.
