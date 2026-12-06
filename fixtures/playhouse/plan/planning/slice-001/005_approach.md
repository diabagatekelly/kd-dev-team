# Approach: slice 1

## Taking a card payment for a renewal, and giving it back
What the slice needs of it: a subscriber pays for the renewal by card (renew-and-pay / 1, renew-and-pay / 2), and the office gives it back (refund-a-renewal / 1).
Held to: card payments stay with PayRight (000_problem.md, Constraints).

| Way | Does what the slice needs | What it ties us to |
|---|---|---|
| PayRight (https://docs.payright.example/) | "To take a payment, send POST /v1/payments" (https://docs.payright.example/payments) | not said on the pages read |

Recommended: PayRight. It gives up nothing the slice needs.
Not settled by this read: how long a payment takes to settle, and how long after it a refund can still be made.
Decision: fixed by a limit: PayRight
Not taken: no other way was looked at: the provider is the user's limit.

## Committed to
- PayRight: https://docs.payright.example/, for taking a card payment for a renewal, and giving it back.
