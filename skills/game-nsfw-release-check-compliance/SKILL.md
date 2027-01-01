---
name: game-nsfw-release-check-compliance
description: >-
  Check the legal side of publishing an adult game, comic, film or site
  before release: age checks by US state and in the UK, performer records,
  take-down of real people's images, buyer data about sex life, AI labels,
  card and store rules. Ships a dated question list and a checker. Use
  before a title goes on sale, when putting samples on our own site, or when
  a store or payment company asks. Not for picking a store's content
  settings or for judging whether an image is explicit.
compatibility: Requires python3 with the skill's own checker — scripts/check_scope.py and its test suite in the skill tree; official sources are read live at check time, as the rules move.
license: Apache-2.0
metadata:
  author: NTRanch
  category: security-crypto
  domain: research-and-evaluation
  content_label: adult, sensitive-data
  phi_handling: none
---

# Adult Release Compliance

Adult work can be refused, fined or cut off from payment for reasons that have
nothing to do with the work. Most come down to four questions: who can open it,
is anyone in it real, what do we know about the buyer, and who takes the money.
This prepares a talk with counsel. It is not legal advice.

## Two lines that are never a compliance question

Everyone shown is plainly an adult, and nobody real is shown without their
written consent. If either is in doubt the title stops. No record fixes it.

## Clear a title

1. **Describe the release** in one sentence: the title, where it is sold, what our
   own site shows.
2. **Copy `templates/scope.json`** and answer every question in
   `references/instruments.json` with `applies`, `does-not-apply` or `unknown`.
3. **Open the official page** for each and read it today. These rules move fast.
4. **Write the deciding fact**, an owner and a next step.
5. **Check the record**, and keep it with the release:

   ```
   python3 scripts/check_scope.py scope.json
   ```

## The four questions

**Who can open it?** About 27 US states ask adult sites to check age, mostly from
one third adult material and in at least one state from a quarter. The UK asks it
of anyone who publishes adult material there. A "yes, I am 18" button does not
count. The simplest answer for our own pages is to show no explicit samples and
link to a store that checks.

**Is anyone in it real?** Filmed or photographed performers need age records under
18 U.S.C. 2257 and a notice on the work. Purely drawn or computer-made people are
outside it, says the Justice Department's guide. A real face or body used as a
source can bring the question back. Write down where each reference came from.

**What do we know about the buyer?** A buyer list for an adult title says something
about a person's sex life. EU law gives that extra protection, and California lists
it as sensitive. The safest list is the one we never keep. Delete it after the payout.

**Who takes the money?** Use a payment company that has agreed in writing to adult
goods. Hiding what is sold ends in a closed account and held money.

## If someone reports an image

A site with user uploads must take down a reported intimate image within 48 hours,
AI-made ones included, with known copies. Even without uploads, name one address
for reports, and act the same day.

## Keep the buyer private

Use a neutral name on receipts and in mail. Put no title in an address or an
analytics event. Never ask for an identity document ourselves; a specialist checks
age and tells us only yes or no.

## Validation note

`python3 tests/test_check_scope.py` covers 7 ordinary cases, such as an
honest unknown and a source that has aged out, and 9 bad ones, such as a
blog quoted as the law, an official name placed in front of another site,
and a claim of compliance.

## Provenance

Clean-room adaptation, written 2026-12-17 for Pax's instruction set 7. The
privacy chapters of one collection were read for how to record a scoping
answer. The adult-specific questions are estate work, from official pages
found on 2026-12-17. No source text, code or file was copied, and no
source code was run.

- https://github.com/magnus919/agent-skills (MIT, copyright Magnus
  Hedemark, read at commit 61f5575)

Each source skill was audited first with the skill-content audit: CLEAN,
every file used was read. Lane record: `references/CENSUS.md`. Where the
estate's rules differ from the sources, the estate's rules win:

- Every answer needs an official source checked within 90 days, and a
  claim of compliance is refused.
- The subject is our own. The source does not cover adult publishing.

## Guardrails

- Preconditions: the release is described in one sentence (title, sales route, own-site samples) and every depicted participant's adult status and consent position is established — doubt on either stops the title outright.
- Forbidden: treating this check as legal advice; claiming compliance from a blog or secondary source; keeping a buyer list beyond payout; hiding what is sold from the payment company; asking for identity documents directly instead of through a specialist checker.
- Stop conditions: adult status or real-person consent is in doubt, or a question in the instrument set answers unknown with no owner — the release does not proceed on that route.
- Owner escalation: the talk with counsel, any route change after a store or payment refusal, and the final release decision are the Owner's acts.

## Outputs

- Artefacts and homes: the completed scope record (templates/scope.json answered against references/instruments.json, each question with its deciding fact, owner, and next step), kept with the release.
- Verification: scripts/check_scope.py passes on the completed scope record and the checker's own test suite passes — the script pin is sha256 d1a1b35207c2b95fb388e72693173b1e8c191fb97426e1f1a53cc3c0282b270f, verified at grill time.
- Failure output: a failed or incomplete record is kept with its failing questions named — the title is not described as checked.
