---
name: game-adult-publish-steam
description: "Publish an adult (18+) estate game to Steam: Steamworks onboarding, the Steam Direct fee, the Content Survey (general, mature, generative-AI), SteamPipe builds, and the review clocks. Use when asked to publish, release, ship, or check Steam readiness for an adult game. Read game-adult-publish-core first for the field sheet, the six duties, and the agent/Owner split."
metadata:
  domain: publishing
  content_label: adult
---

# Adult Game Publish — Steam

## Purpose

Steam is the studio's PC launch target (route decision D4, position 1).
Adult content is distributable on Steam when it is labeled and
age-gated; this skill carries the route from partner onboarding to
release, with the adult-specific gates named.

## Fixed facts (verified from Valve's own documentation)

- **Steam Direct fee: US$100 per product**, not refundable, recoupable
  in the payment after the product reaches US$1,000 adjusted gross
  revenue. Paid by the Owner — **OWNER ACT**. Sources:
  partner.steamgames.com/doc/gettingstarted/appfee,
  partner.steamgames.com/steamdirect.
- Onboarding, in order: sign the NDA and Steam Distribution Agreement;
  legal identification matching bank and tax documents; bank details;
  tax interview (third-party verification may take up to 30 days) —
  all **OWNER ACT**. Source: doc/gettingstarted/onboarding.
- **Content Survey is mandatory before review**, in three sections:
  General Content (generates regional ratings), Mature Content
  (disclose **all** adult content in the build, even content not
  accessible in play), and Generative AI Content (pre-generated vs
  live-generated; Valve does not ship live-generated Adult Only Sexual
  Content at this time). Some answers cannot be edited after approval
  without Steam Support — disclosures must be right the first time.
  Source: doc/gettingstarted/contentsurvey.
- Standing content rules prohibit, among other items: nude or sexually
  explicit images of real people; adult content not appropriately
  labeled and age-gated; content exploiting children in any way; and
  content violating payment-processor / card-network standards.
  Source: doc/gettingstarted/onboarding.
- Review: store presence and build are each reviewed (typically 3–5
  business days each; allow at least 7). For Adult Only titles, both
  the store page and the build must be complete and submitted before
  either is reviewed, and adult reviews can take longer. Clocks: a
  **21-day waiting period** between paying the app fee and release, and
  the store page must be public as Coming Soon for **at least two
  weeks** before launch. Source: doc/store/review_process,
  partner.steamgames.com/steamdirect.
- Builds upload via **SteamPipe** (depots per OS/language; a dedicated
  build account with Edit App Metadata + Publish permissions is
  recommended). All features listed on the store page must be
  implemented in the submitted build, and the product must launch on
  every OS the page claims. Source: doc/sdk/uploading,
  doc/store/review_process.
- Revenue share tiers (published): 30% up to US$10M adjusted gross per
  title, 25% between $10M and $50M, 20% above. Payouts monthly by the
  30th of the following month, EFT only, US$100 minimum. The signed
  Distribution Agreement's terms bind over any summary. Sources:
  doc/finance/payments_salesreporting/faq and Valve's published tier
  announcement (as compiled in the studio requirements document).

Recheck every fact against the live docs at each release.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `partner_state` | onboarding stage reached (paperwork, fee, bank/tax, identity) |
| `survey_general` / `survey_mature` / `survey_ai` | the three Content Survey sections, as submitted |
| `depot_map` | OS/language depots and branch plan (public + private beta) |
| `store_page_state` | draft / in review / Coming Soon (with its start date) / released |

Billable steps: the Steam Direct fee per product — **OWNER ACT**.
Agreement signing, tax interview, and identity steps — **OWNER ACT**.

## Workflow

1. **Onboarding (Owner):** partner account from the Owner's Steam
   account; paperwork, fee, bank/tax, identity — **OWNER ACT** steps,
   in Valve's order. The agent prepares a checklist and tracks state;
   tax verification can take up to 30 days, so this starts first.
2. **Store page + survey (agent drafts, Owner submits):** draft the
   store page and all three survey sections from the core field sheet's
   disclosure set. The mature-content disclosure covers the whole
   build, reachable or not. The Owner reviews and submits —
   **OWNER ACT**.
3. **Build (agent):** upload via SteamPipe; confirm every store-listed
   feature is in the build and every claimed OS has a depot.
4. **Review + clocks (Owner submits):** store page review, then build
   review; for Adult Only titles both are submitted complete together.
   Respect the 21-day fee clock and the two-week Coming Soon clock;
   neither can be compressed after the fact.
5. **Release (Owner):** launch is the Owner's act on the Owner's
   account — **OWNER ACT**. Post-release updates do not require
   re-review.

## Output contract

Per `game-adult-publish-core`: partner state, survey sets as submitted,
depot map, review verdicts and clock dates, the Owner gates still open,
named one by one.
