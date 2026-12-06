# States

## A renewal payment

| State | Entered by | What the person can do | Way out | Source |
|---|---|---|---|---|
| `pending` | a payment is taken | wait | by itself -> `settled` or `declined` | "A new payment always has the status pending." (https://docs.payright.example/payments) |
| `settled` | PayRight settles it | nothing more | the office refunds it -> `refunded`; the cardholder disputes it -> `disputed` | "A payment moves from pending to settled or declined." (https://docs.payright.example/statuses) |
| `declined` | the card's bank refuses | pay again with another card | a new payment -> `pending` | "A declined payment is final. To try again, take a new payment with a new reference." (https://docs.payright.example/statuses) |
| `refunded` | the office refunds it | nothing more | none needed: the money is given back | "A settled payment can later become refunded or disputed." (https://docs.payright.example/statuses) |
| `disputed` | the cardholder disputes it | nothing: it is frozen | by itself -> `settled` or `lost` | "A disputed payment is frozen: it cannot be refunded or taken again until we close the dispute" (https://docs.payright.example/statuses) |
| `lost` | the dispute is lost | nothing | none | "or as lost, and the money goes back to the cardholder" (https://docs.payright.example/statuses) |

## A season ticket

| State | Entered by | What the person can do | Way out | Source |
|---|---|---|---|---|
| `this-season` | the office issued it for this season | renew it for next season | renews and pays -> `renewed`; the season ends -> `lapsed` | "Given Ada Reyes holds a season ticket for this season" (slice-001/004_slice.md, renew-and-pay / 1) |
| `renewed` | the subscriber renews it and pays | not said in the documents | the office refunds the renewal -> not said in the documents | "then she is shown that her renewal is recorded" (slice-001/004_slice.md, renew-and-pay / 1) |
| `lapsed` | the season ends and it was not renewed | not said in the documents | not said in the documents | "about one in six lapses without anyone noticing" (000_problem.md) |

## For the owner's list
- `lost`: no way out. The money is the cardholder's again and the renewal stays recorded.
