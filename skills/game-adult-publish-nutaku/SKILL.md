---
name: game-adult-publish-nutaku
description: "Publish an adult (18+) estate game via Nutaku, the studio's phase-two partnership platform: partnership onboarding under a signed agreement, plus the publicly documented Nutaku SDK and Game Platform REST API integration surface. Use when asked to publish, pitch, integrate, or check Nutaku readiness for an adult game. Read game-adult-publish-core first for the field sheet, the six duties, and the agent/Owner split."
metadata:
  domain: publishing
  content_label: adult
---

# Adult Game Publish — Nutaku (partnership route)

## Purpose

Nutaku is the studio's phase-two target (route decision D4, position
3), approached with Steam results in hand. Nutaku is an adults-only
(18+) platform (operated by Aylo) and is **not a self-serve store**:
in its own words, it partners with developers to bring their adult
games to its audience, from free-to-play browser games to premium
downloadable titles. Onboarding is by signed publishing/distribution
agreement. Unusually for a partnership platform, its **technical**
surface is publicly documented — the Nutaku SDK and Game Platform
REST API — and this skill carries both halves: the gated commercial
route and the documented integration. Source of record: the studio
requirements document (PUBLICATION.md §3, compiled 2026-10-20).

## What is established

- Platform model: adults-only catalog — browser games, downloadable
  PC games, and Android games delivered through the Nutaku Android
  Store client app.
- Onboarding: partnership under a signed agreement. Identity, tax,
  and banking steps are part of that agreement.
- Developer Portal (CMS): integration is managed through the portal
  at developer.nutaku.com, where the game is registered in the
  sandbox — but a portal account is **obtained through a Nutaku
  business contact**, not by open signup. Production registration is
  likewise requested through the business contact (a developer
  cannot self-register for production), and the launch itself is
  performed by the Nutaku contact at the agreed time. Source:
  nutakudoc.atlassian.net, "Introduction and general info".
- Game types (public documentation): PC browser (free-to-play, HTML
  hosted on the developer's own CDN, injected in an iframe);
  smartphone browser (same integration); APK via the Android SDK
  (Native and Unity variants); iOS via its SDK (Native on request);
  DL Client (downloadable Windows/Mac/Linux, no SDK, GI2 API); and
  Premium DL (paid-before-download, fully standalone — no platform
  integration applies to it).
- Hosted-API duties: every integrated game type must host two APIs
  for the platform — a **Game Payment Handler Server** and a **Game
  Handshake** API. Platform-to-server requests time out at 5 seconds
  (30 s for PUT Payment). In-game currency is **Nutaku Gold**; DL
  Client games cannot sell Gold in-game (the player tops up on
  Nutaku itself).
- Review flow (documented): the sandbox build must be clean, then
  production registration is requested and the title passes the
  **Nutaku Platform review** (compliance and general quality
  readiness), repeating until it passes. Post-launch updates do not
  require review.
- Technical surface (public documentation): the **Nutaku SDK** (docs
  cover SDK 3.x) in Native (Android), Unity, and Web variants, backed
  by the **Nutaku Game Platform REST API**:
  - **People API** — player profiles.
  - **Payment API** — in-game purchases: the game creates a payment,
    the platform presents its transaction page, purchases settle in
    platform currency.
  - **makeRequest API** — OAuth RSA-signed calls from the game to the
    developer's own server through Nutaku's servers.
  - Each title is assigned an **App ID** and a **title-id**;
    cross-game deep-linking opens the Android client at a title's
    page (or the website when the client is absent).
  Sources: nutakudoc.atlassian.net (Nutaku Game Platform REST API,
  Native SDK; deep-linking guide).

## What is NOT public (agreement-gated — never guess these)

- Fees: no public per-title or listing fee.
- Revenue share and payouts: no public rate, cadence, threshold, or
  method — all set in the publishing agreement. Any figure from
  third-party articles is unverified.
- Content standards: the public documentation establishes only the
  classification — NSFW titles publish on nutaku.net ("adult" type
  in the CMS), SFW on nutaku.com ("General"); APK and DL games are
  not offered for SFW. The detailed standards a submitted title must
  meet live in the agreement and partner onboarding materials.
- Review timelines: the review flow is documented (see above); no
  timelines are published.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `partnership_state` | not approached / in discussion / agreement drafted / signed |
| `app_id` / `title_id` | assigned by the platform at onboarding (recorded, never invented) |
| `sdk_variant` | Native (Android), Unity, or Web — per the title's build |
| `distribution_shape` | browser / downloadable PC / Android client, per title |
| `agreed_terms` | fee, share, content, and review terms **as signed** — empty until an agreement exists |

Billable steps: any fee or share term exists only inside the
agreement; negotiating, agreeing, and signing are **OWNER ACT**
steps. No agent outreach is sent in the Owner's or the studio's name
without the Owner's instruction for that specific approach.

## Workflow

1. **Readiness (agent):** per the core discipline — verified build,
   filled field sheet, current disclosure set and cast documentation;
   the phase-two posture means the Steam release's evidence (sales,
   reviews, disclosure record) is part of the approach pack.
2. **Approach (Owner):** first contact and the partnership
   conversation are the Owner's — **OWNER ACT**. The agent prepares
   the pack.
3. **Agreement (Owner):** terms recorded verbatim into `agreed_terms`
   once signed; conflicts with the core duties flagged for the Owner
   before signature — **OWNER ACT** to sign.
4. **Integration (agent):** in the CMS sandbox, implement the SDK
   variant for the title's build against the public API
   documentation (People, Payment, makeRequest), using the
   platform-assigned App ID / title-id, and host the Game Payment
   Handler and Game Handshake APIs; payment flows settle in Nutaku
   Gold — no estate payment handling is built around them.
5. **Registration + launch (via the business contact):** production
   registration is requested through the Nutaku business contact and
   the title passes the Nutaku Platform review; the launch is
   performed by the Nutaku contact at the agreed time. The Owner
   authorises each of these steps — **OWNER ACT** to instruct;
   read-back recorded.

## Output contract

Per `game-adult-publish-core`: partnership state, agreed terms as
signed (or their absence, stated), integration state per API, the
Owner gates still open, named one by one.
