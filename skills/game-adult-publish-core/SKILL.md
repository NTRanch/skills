---
name: game-adult-publish-core
description: "Shared core for publishing an adult (18+) estate game: the interactive field sheet, the six duties every venue imposes, the agent/Owner split, and the release record shape. Use first when asked to publish, release, ship, or check release readiness for an adult game on any channel; the per-venue skills (game-adult-publish-steam, game-adult-publish-itch, game-adult-publish-erolabs, game-adult-publish-nutaku) build on this core."
metadata:
  domain: publishing
  content_label: adult
---

# Adult Game Publish — Core

## Purpose

Every adult-game release, on every venue, carries the same duties and
the same split between what an agent may do and what only the Owner may
do. This skill is that shared core for the studio's adult catalogue.
Venue mechanics live in the per-venue skills. The studio's route order
of record (decision D4) is: Steam first, EroLabs for Android, Nutaku in
phase two; itch.io is the studio's standing channel outside that route.

## The field sheet (interactive fields)

| Field | Meaning | Filled by |
| --- | --- | --- |
| `title` | Store-facing title | Owner |
| `artefact` | The exact build (path, byte size, SHA-256, commit) | Agent measures |
| `cast_documentation` | The studio's record that every depicted character is an adult (18+) | Owner maintains; agent checks it is current |
| `disclosure_set` | Complete, truthful account of all adult content in the build — including content not reachable in play | Owner approves |
| `descriptor_set` | Store descriptors, ratings answers, capsule/cover art compliance state | Owner approves |
| `territory_set` | Territories the title will and will not be sold in, per regional law | Owner |
| `price` | Price or free-to-play shape, per venue | Owner |
| `channels` | The venue set for this release | Owner |

A field with no value is a named gap in the release record, never a
guess.

## The six duties (common to every venue)

Drawn from the studio's platform-requirements document (PUBLICATION.md,
compiled from the venues' official documentation):

1. **A documented adult cast.** Venues ban depictions of minors —
   including minor-presenting or merely suggested minors — in a sexual
   context, with account-level penalties. The studio's cast
   documentation is the evidence base on every route and must be kept
   current.
2. **Complete, truthful content disclosure.** Surveys and agreements
   require disclosing all adult content in the build, even content not
   reachable in play, plus generative-AI use where a venue asks (split
   pre-generated vs live-generated where the venue distinguishes them).
3. **Descriptors and labeling before marketing.** Store art is reviewed
   too; adult pages sit behind venue age/opt-in controls; explicit
   imagery rules for covers and capsules are venue-specific and checked
   in the venue skill.
4. **Payment-processor content limits apply everywhere.** Card-network
   and bank standards reach adult content on every venue, including
   self-serve ones; the strictest published list a venue adopts is the
   practical floor for the whole release.
5. **Identity, tax, and banking readiness precede revenue.** Every
   venue folds verified legal identity, a tax interview or agreement
   equivalent, and matching bank details into onboarding or payout.
   None of it can be improvised at launch.
6. **Regional law is the developer's problem.** Configure territories
   per venue; withhold the title where its sale would be unlawful.

## Verification discipline

1. **Verify from the artefact, never from config.** Read the produced
   build back; record commit, byte size, SHA-256.
2. **An artefact without provenance is not evidence.**
3. **Venue terms move.** Fees, shares, and policy steps are rechecked
   against the venue's own current documentation at each release; the
   requirements document's figures are a dated snapshot, not a promise.

## The agent / Owner split

Agents prepare and verify. The Owner decides, pays, signs, and submits.

| Step class | Agent | Owner |
| --- | --- | --- |
| Build, artefact read-back, page/listing drafts, checklists | yes | |
| Any fee or paid listing | never | **OWNER ACT** |
| Account creation, identity verification, tax interview | never | **OWNER ACT** |
| Signing a distribution or partnership agreement | never | **OWNER ACT** |
| Uploads and submissions on the studio's accounts | prepares | **OWNER ACT** |
| Payout setup and changes | never | **OWNER ACT** |

A step marked **OWNER ACT** is executed by the Owner personally. An
agent reaching one stops, records it as the open gate, and reports.

## Release record shape

Per venue: release commit SHA; artefact path, byte size, SHA-256; the
disclosure and descriptor sets as submitted; territory set; checks run
with counts; the Owner gates still open, named one by one. A venue with
no completed publish run is reported ready-unpublished, never published.

## Operating rules

1. No spend by agents, ever.
2. No account identifiers, tax details, or credential material in any
   skill text or release record.
3. Partnership-gated terms are stated as partnership-gated. A figure a
   venue does not publish is never filled in from third-party claims.
