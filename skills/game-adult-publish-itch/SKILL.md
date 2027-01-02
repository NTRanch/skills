---
name: game-adult-publish-itch
description: "Publish an adult (18+) estate game to itch.io, the studio's standing channel: project page, mandatory adult classification, butler uploads, open revenue sharing, and the two payout modes. Use when asked to publish, release, upload, or check itch.io readiness for an adult game. Read game-adult-publish-core first for the field sheet, the six duties, and the agent/Owner split."
metadata:
  domain: publishing
  content_label: adult
---

# Adult Game Publish — itch.io

## Purpose

itch.io is the studio's existing channel: the account is owned and
active, and this is the lowest-friction route to a live adult title —
no pre-publication approval, pages go live when the creator publishes.
It sits outside the D4 route order (Steam → EroLabs → Nutaku) as the
standing channel. The studio connector of record covers account
verification and the write routes; this skill carries the publishing
route itself.

## Fixed facts (verified from itch.io's own documentation)

- **Cost:** publishing costs nothing. Revenue sharing is open: the
  seller sets itch.io's share from 0% to 100%; the default is 10%.
  Processor fees are separate (docs state, for most transactions,
  US$0.30 + 2.9% for both PayPal and Stripe). Source:
  itch.io/docs/creators/faq, itch.io/docs/creators/payments.
- **Adult content is permitted, with hard lines** (itch.io's own text):
  fictional, illustrated, and rendered content is generally fine
  assuming it is legal. Prohibited: sexualized images or videos of
  real-life humans; AI-generated imagery designed to resemble
  photographic content of real people; content glorifying sexual
  violence; and depictions of minors, minor-presenting, or suggested
  minors in a sexual context — violations are permanent, with no
  appeal, and funds on a violating account are not eligible for payout.
  Source: itch.io/docs/creators/faq.
- **Paid content also answers to the payment processors.** itch.io
  publishes the card networks' prohibited-theme list for works sold on
  the platform (non-consensual themes real or implied, underage or
  "barely legal" themes, incest or pseudo-incest, bestiality,
  rape/coercion/force themes, sex-trafficking implications, revenge
  porn / voyeur / hidden cam, fetish content involving bodily waste or
  extreme harm). Works containing those themes cannot be sold through
  itch.io. Source: itch.io/docs/creators/faq.
- **Labeling is mandatory:** adult projects must be marked via
  Metadata » Classification on the project edit page; adult content
  shows only to accounts that enabled it; **explicit images may not be
  the cover image**. Failure to classify can remove the account's pages
  from discovery indexing or permanently disable payments. Source:
  itch.io/docs/creators/quality-guidelines.
- **No pre-publication approval.** Discoverability is governed by the
  quality guidelines: compliant pages are eligible for indexing in
  browse/search/recommendations; moderators or automated systems may
  de-index non-compliant pages (the page stays reachable by direct
  URL). One exception: a brand-new account selling its first project
  sits in a review queue before indexing (generally a few business
  days; the page is published and functional via profile/URL
  meanwhile). Established sellers are indexed immediately. Sources:
  itch.io/docs/creators/quality-guidelines,
  itch.io/docs/creators/getting-indexed.
- **Files ship exactly as uploaded** — no DRM, no modifications. New
  accounts carry soft limits (project pages, per-page file
  counts/sizes) that itch.io raises on request. Source:
  itch.io/docs/creators/faq.
- **Payouts:** two modes. *Direct to you* — each sale settles to the
  seller's PayPal/Stripe; the seller is merchant of record and handles
  VAT. *Collected by itch.io* — itch.io is merchant of record, remits
  VAT, pays via PayPal or Payoneer on request; eligibility needs a
  completed tax interview in **Validated** state, a US$5.00 minimum
  balance, revenue available 7 days after purchase, and staff review of
  every payout (minimum 7 days, typically 10–14). Collected mode is
  USD-only. The tax interview carries a one-time US$3.00 tax-identity
  fee, and without a valid tax ID the default withholding rate is
  30%, treaty relief aside; revenue availability can extend to 30
  days in some cases, and at most 3 payouts may be in progress at
  once. Source: itch.io/docs/creators/payments.

Recheck against the live docs at each release.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `project_page` | page copy, screenshots (no explicit cover image), classification + content flags |
| `files_channels` | uploaded files and their platform channels (windows/linux/macos/android builds) |
| `revenue_share` | the itch.io share chosen for this title (default 10%) |
| `payout_mode` | direct-to-you or collected-by-itch.io |
| `indexing_state` | indexed / de-indexed / restricted, read back after publish |

Billable steps: none to publish. The **tax interview** (before any
payout, either mode's identity step with the relevant party) is an
**OWNER ACT**. First-project creation on the account is a browser act
on the Owner's session per the studio connector; build uploads run
through butler on primo under the account the Owner has configured.

## Workflow

1. **Page draft (agent):** project page copy and images from the core
   field sheet; classification set to adult with truthful content
   flags; cover image checked non-explicit; the disclosure set checked
   against both itch.io's prohibitions and the processors' list —
   a title carrying a prohibited theme is not sold here, named plainly.
2. **Upload (agent, Owner's configured account):** build files via
   butler to their channels; verify each file's size and hash against
   the release artefact of record.
3. **Publish (Owner):** flipping the page public and setting price /
   revenue share are account acts — **OWNER ACT**.
4. **Read-back (agent):** confirm the page state, classification,
   file list, and indexing state; record them. De-indexing is a
   finding to report, not a defect to argue with.

## Output contract

Per `game-adult-publish-core`: page URL, classification and flags as
set, file/channel list with hashes, revenue share and payout mode as
set by the Owner, indexing state, the Owner gates still open, named.
