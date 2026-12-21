---
name: game-title-strobe-publish
description: >-
  Prepare Strobe for publication per its PUBLICATION.md: the D4
  route Steam first, then EroLabs (Android), then Nutaku phase
  two, plus the staged itch.io upload as the studio's existing
  channel. Use when preparing a Strobe store page, build,
  disclosure, or upload checklist for any of these platforms, or
  when checking what a platform requires. Preparation and
  checklists only: actual submissions, uploads, fee payments,
  and account/tax acts are user acts and this skill must never
  present them as agent-executable. Distinct from
  game-title-develop-strobe (building the game) and other titles'
  publish skills, which do not transfer.
  Trigger keywords: strobe publish, strobe steam, PUBLICATION.md,
  strobe itch upload, butler strobe, erolabs, nutaku, D4 route.
---

# Strobe — publication preparation

Source : `PUBLICATION.md` in `NTRanch/Strobe`
(requirements compiled 2026-10-20 from each platform's official
docs; figures there are cited, portal-gated items are marked as
such — re-verify against the cited sources before acting, terms
change). Progress : `TRACKER.md` Publication row.

**Boundary, stated plainly: this skill prepares. It does not
submit.** Actual submissions, uploads (including `butler push`),
fee payments, Steamworks/partner onboarding, tax interviews,
and signing any agreement are **user acts**. An earlier itch
upload authorization (2026-11-06, staged and hash-verified) was
scoped to that act and is consumed — it does not generalize to
any new upload.

## Route (studio decision D4, 2026-10-19)

1. **Steam** — PC launch, first.
2. **EroLabs** — the Android route, when a mobile build exists
   (Google Play prohibits adult content).
3. **Nutaku** — phase two, approached with Steam results in hand.

itch.io is documented in PUBLICATION.md as the studio's existing
channel; it is **not** part of the ruled D4 route.

## Steam checklist (preparation)

- Prerequisites (user): Steamworks partner account, NDA +
  Steam Distribution Agreement signed, legal identity matching
  bank/tax documents, tax interview (verification up to 30 days).
- Fee (user pays): Steam Direct **$100 per product**,
  recoupable after $1,000 Adjusted Gross Revenue.
- Clocks: **21-day wait** after paying the fee before release;
  store page public as Coming Soon for **≥2 weeks**; store page
  and build each reviewed (typically 3–5 business days; Adult
  Only can take longer, and **both must be complete before
  either is reviewed**).
- Content Survey — three mandatory sections (General, Mature,
  Generative AI). Disclose **all** adult content in the build,
  even unreachable content. AI disclosure splits pre-generated
  vs live-generated; **live-generated Adult Only Sexual Content
  is not shippable on Steam**. Some answers lock after approval —
  disclosures must be right the first time.
- Build via SteamPipe; every feature listed on the store page
  must be implemented in the submitted build; in-game
  transactions must use Steam Wallet.
- Revenue share : 30% to $10M, 25% $10M–$50M, 20%
  above; payouts monthly by the 30th, $100 minimum.

## EroLabs and Nutaku (partnership routes)

Both are **partnership-gated, not self-serve**: no public fee
schedule, content criteria, review timeline, or revenue share —
all set in the signed agreement. Do not quote third-party
figures as terms. Preparation work is limited to: a build that
exists (Android for EroLabs; Steam results in hand for Nutaku),
the common-requirements pack below, and a contact package.
Nutaku titles integrate the Nutaku SDK (People / Payment /
makeRequest APIs) per its public technical docs — integration
is build work under `game-title-develop-strobe`, not a publish act.

## itch.io (existing channel, staged-upload pattern)

- Account: NTRanch / "Nice Thoughts Ranch", owned and active.
- The staged pattern : demo zips built from the gated
  build, **byte-identical and hash-verified** against it, staged
  on the workstation; the push itself (`butler login` + push + verify) is
  the user's act.
- Page law: mark the project Adult via Metadata »
  Classification (failure can de-index all account pages or
  disable payments); **no explicit cover image**; files ship
  exactly as uploaded (no DRM). Paid-NSFW discovery/indexing is
  unavailable under the project's standing planning assumption
  until itch announces resumption — never flip pricing to
  No Payments for indexing.
- Payouts need a completed, Validated tax interview (user);
  Collected-by-itch mode: $5 minimum, revenue available after
  7 days, staff-reviewed payouts typically 10–14 days.

## Common to every target (from PUBLICATION.md)

1. Documented adult (18+) cast — `CHARACTERS.md` is the evidence
   base; keep it current.
2. Complete, truthful content disclosure, including AI use.
3. Store art reviewed too: gameplay screenshots only on Steam,
   no explicit covers anywhere.
4. Payment-processor limits are the practical floor everywhere:
   no non-consensual, incest/pseudo-incest, bestiality,
   rape/coercion, trafficking, voyeur/hidden-cam, or
   underage/"barely legal" themes; nothing sexualizing real
   people.
5. Identity, tax, and banking readiness precede revenue on
   every route — none can be improvised at launch.
6. Regional law is the developer's problem: withhold the title
   from territories where its sale would be unlawful.

## Pre-flight gate for any route

Gated build (see `game-title-develop-strobe`: suite green, golden hash
reproduced) → packages byte-identical to that build, hashes
recorded → disclosures drafted from the actual build → store
assets checked against the labeling rules → **stop: user
performs the submission/upload/payment act.**
