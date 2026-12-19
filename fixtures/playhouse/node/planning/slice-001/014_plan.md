# Plan: Slice 1: Renew a season ticket and pay for it

<!-- drawn from: 2597593909; left: 7 -->

**a subscriber who holds a season ticket at the playhouse** can renew it for next season and pay by card, and be given the money back by the office, so that a season ticket no longer lapses without anyone noticing.

Nothing is built from this plan before it is merged. Merging it accepts what is left open below, as written; a comment here overturns any line of it, and the plan is changed at the stage whose it is.

## What is built

A subscriber renews their season ticket and pays for it by card; the office can give the money back.

## Left open, by harm (7)

- **high** (L1): an open fact, left open: T1 (Sorted earlier): a renewal whose payment request got no reply is shown as not yet known, and its payment is asked for again by its reference before anything else is done. If left: a subscriber whose payment got no reply sees "not yet known" until the payment is asked for again; if nothing asks, they do not know whether they paid.
- **low** (6): L2, L3, L4, L5, L6, L7: each with what happens if it is left, in `014_owner-list.md`

## Decided by the owner

- answers: A913: Who in the office may refund: one named person (the user, 2026-03-01: "one named person, me")

## Chosen without asking; the owner can overturn any of these

- 14 answers, each with what it rests on: `008_answered.md`
- a decision of the design that earns a record: D1: The renewal is recorded before its payment is asked for
- a decision of the design that earns a record: D2: A change to a renewal payment names the state it read
- a pick of the stack: language: Node.js
- a pick of the stack: tests: node:test
- a pick of the stack: packages: npm
- a pick of the stack: B1: fetch
- a pick of the stack: C7: node:http and template strings
- a pick of the stack: integration: fetch
- a pick of the stack: parser: cheerio
- a pick of the stack: journeys: @playwright/test
- a pick of the stack: checks: eslint

## For the build to know

- a pick nothing earlier speaks of: P1: none: no document names a language, and the one limit of the requirements is about who takes the card payments.
- a pick nothing earlier speaks of: P2: none: no criterion gives a wait a number of seconds for a test's limit to be set against.
- a pick nothing earlier speaks of: P3: none: no earlier document speaks of how packages are installed.
- a pick nothing earlier speaks of: P6: none: no earlier document speaks of how a test reaches the product.
- a pick nothing earlier speaks of: P7: none: no earlier document speaks of how a test reads a page.
- a pick nothing earlier speaks of: P8: none: no earlier document speaks of a browser driven by the tests.
- a pick nothing earlier speaks of: P9: none: no earlier document speaks of the code's shape held by a tool.
Each page was opened 360 across and measured as drawn (what falls off, contrast, text cut, controls too small). Not checked: the ring where the keyboard is, where the eye is when a message appears, how it looks: the user's to see, and the review's after the build.

## Criteria (6)

- **renew-and-pay / 1**: Given Ada Reyes holds a season ticket for this season, when she renews it and pays by card, then she is shown that her renewal is recorded and that her payment is being taken.
- **renew-and-pay / 2**: Given her card is refused, when she pays, then she is told the card was refused and can pay with another.
- **refund-a-renewal / 1**: Given a renewal that was paid for, when the office refunds it, then the subscriber is shown as refunded.
- and 3 from the answers, each under the criterion it belongs to: `008_answered.md`
