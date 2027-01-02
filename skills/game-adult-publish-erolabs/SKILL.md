---
name: game-adult-publish-erolabs
description: "Publish an adult (18+) estate game via EroLabs, the studio's Android route: a partnership-gated platform with no public self-serve portal, fee schedule, or content rules. Use when asked to publish, pitch, or check EroLabs readiness for an adult game with a mobile build. Read game-adult-publish-core first for the field sheet, the six duties, and the agent/Owner split."
metadata:
  domain: publishing
  content_label: adult
---

# Adult Game Publish — EroLabs (partnership route)

## Purpose

EroLabs is the studio's Android route (route decision D4, position 2),
entered when a mobile build exists — mainstream Android stores prohibit
adult content, so this title class cannot use them. EroLabs is an
adults-only platform distributing through its own website and platform
app. **There is no self-serve route:** third-party titles are carried
under partnership / business-development arrangements. This skill
carries what is publicly established, names plainly what is not
public, and shapes the partnership approach. Source of record: the
studio requirements document (PUBLICATION.md §2, compiled from
EroLabs' official site, 2026-10-20).

## What is established

- Platform model: adults-only catalog of explicit titles, 18+ gate,
  distributed via EroLabs' own website and platform app (direct
  distribution outside Google Play).
- Titles ship as Android builds through the platform; some titles also
  ship browser-playable versions.
- Onboarding is curated, by agreement. There is no public developer
  portal comparable to Steam Direct.

## What is NOT public (partnership-gated — never guess these)

- Account prerequisites beyond the partnership itself: no public
  identity, tax, or banking requirements are published.
- Fees: no public per-title or listing fee schedule.
- Content rules: the prohibited categories and review criteria are set
  in the partnership agreement, not published.
- Technical requirements: any SDK integration (account, payment) is
  specified in the partnership documentation.
- Review process and timelines: none published.
- Revenue share and payouts: EroLabs publishes no figure. Third-party
  business-development pages claim developer-favourable splits — treat
  any such number as **unverified** until it appears in a signed
  agreement.

A skill or report that states a figure for any of the above from
outside a signed agreement is defective; the correct text is
"partnership-gated".

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `partnership_state` | not approached / in discussion / agreement drafted / signed |
| `android_build` | the mobile build artefact (path, byte size, SHA-256) |
| `agreed_terms` | fee, share, content, and technical terms **as signed** — empty until an agreement exists |
| `platform_requirements` | SDK or platform-app requirements as delivered in the partnership documentation |

Billable steps: any fee or share term exists only inside the
agreement; negotiating, agreeing, and signing are **OWNER ACT**
steps. No agent outreach is sent in the Owner's or the studio's name
without the Owner's instruction for that specific approach.

## Workflow

1. **Readiness (agent):** the Android build exists and is verified per
   the core discipline; the core field sheet is filled; the disclosure
   set and cast documentation are current — the partnership will ask,
   in its own form, the questions the six duties name.
2. **Approach (Owner):** first contact and any business-development
   conversation are the Owner's — **OWNER ACT**. The agent prepares
   the pitch pack (title sheet, build evidence, disclosure summary).
3. **Agreement (Owner):** terms arrive in the agreement; the agent
   records them verbatim into `agreed_terms` once signed and flags any
   term that conflicts with the core duties (content limits, territory,
   disclosure) for the Owner before signature — **OWNER ACT** to sign.
4. **Integration + launch (agent prepares, Owner submits):** build
   integration per the partnership documentation, submission through
   the channel the agreement names, launch read-back recorded.

## Output contract

Per `game-adult-publish-core`: partnership state, agreed terms as
signed (or their absence, stated), build evidence, the Owner gates
still open, named one by one.
