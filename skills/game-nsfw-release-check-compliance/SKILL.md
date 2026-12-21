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
license: Apache-2.0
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

Clean-room adaptation, written 2026-12-17 for the assistant's instruction set 7. The
privacy chapters of one collection were read for how to record a scoping
answer. The adult-specific questions are project work, from official pages
found on 2026-12-17. No source text, code or file was copied, and no
source code was run.

- https://github.com/magnus919/agent-skills (MIT, copyright Magnus
  Hedemark, read at commit 61f5575)

Each source skill was audited first with the skill-content audit: CLEAN,
every file used was read. Pass record: `references/CENSUS.md`. Where the
project's rules differ from the sources, the project's rules win:

- Every answer needs an official source checked within 90 days, and a
  claim of compliance is refused.
- The subject is our own. The source does not cover adult publishing.
