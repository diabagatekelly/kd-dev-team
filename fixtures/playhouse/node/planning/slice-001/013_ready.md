# Ready

<!-- drawn from: 3831901444; back: 0 -->

Drawn by script from every stage's drawing and the readiness. Nothing here is written by hand: what does not hold is changed at its own stage, and drawn again.

## The stages

| Stage | As it stands |
|---|---|
| questions | drawn |
| answers | drawn |
| open facts | drawn, 0 waiting |
| design | drawn, 0 waiting, 0 back |
| screens | drawn, 0 waiting, 0 back |
| stack | drawn, 0 waiting, 0 back |

## Each criterion, its home and where it is shown

| Criterion | Home | Shown by |
|---|---|---|
| renew-and-pay / 1 | C1 | S2 |
| renew-and-pay / 2 | C1 | S3 |
| refund-a-renewal / 1 | C2 | S7, S8, S9, S12 |
| A931 | C1 | S2 |
| A932 | C4 | not shown: the secret key is what never appears; no state shows it. The record the office reads is the product's log, not a screen of this slice. |
| A913 | C2 | S10 |

## Each pick, and the earlier words it is held against

| Pick | For | Nearest | Holds | Installs |
|---|---|---|---|---|
| P1: Node.js | language | none: no document names a language, and the one limit of the requirements is about who takes the card payments. | yes: nothing earlier speaks of it. | - |
| P2: node:test | tests | none: no criterion gives a wait a number of seconds for a test's limit to be set against. | yes: nothing earlier speaks of it. | - |
| P3: npm | packages | none: no earlier document speaks of how packages are installed. | yes: nothing earlier speaks of it. | - |
| P4: fetch | B1 | A931 "Every payment request to PayRight carries a reference the product makes for that attempt to pay for a renewal"; B1 "a request that can be sent again under the same reference without taking money twice" | yes: the product's own code sends the request with the renewal's reference, and the runtime's fetch sends nothing again by itself. | - |
| P5: node:http and template strings | C7 | C7 "It decides nothing." | yes: a page is written from what the renewal says, and nothing is kept or decided in it. | - |
| P6: fetch | integration | none: no earlier document speaks of how a test reaches the product. | yes: nothing earlier speaks of it. | - |
| P7: cheerio | parser | none: no earlier document speaks of how a test reads a page. | yes: nothing earlier speaks of it. | yes: cheerio is plain JavaScript, with nothing built for a system: `npm ci` installs it from the lockfile on Linux and macOS alike. |
| P8: @playwright/test | journeys | none: no earlier document speaks of a browser driven by the tests. | yes: nothing earlier speaks of it. | yes: the package is plain JavaScript and `npm ci` installs it from the lockfile; its browser is installed apart, by the `browser` command, for Linux and macOS each. |
| P9: eslint | checks | none: no earlier document speaks of the code's shape held by a tool. | yes: nothing earlier speaks of it. | yes: eslint is plain JavaScript, with nothing built for a system: `npm ci` installs it from the lockfile on Linux and macOS alike. |

## Each row the build is handed, walked as its test would be written

| Row | Given | Told | Does |
|---|---|---|---|
| renew-and-pay / 1 | S1, where she presses "Pay £180.00 and renew"; C1 holds her season ticket for this season. | S2 "Your renewal is recorded. Your payment of £180.00 is being taken." | nothing: the words ask nothing more of her. |
| renew-and-pay / 2 | S1, where she presses "Pay £180.00 and renew", and PayRight's reply refuses the card. | S3 "Your card was refused. Nothing was taken. You can pay with another card." | S3 "Pay £180.00 and renew" |
| refund-a-renewal / 1 | a renewal paid for from S1, which C1 keeps and S7 lists. | S9 "Refunded: £180.00 was given back to Ada Reyes." | nothing: the words ask nothing more of the office. |
| A931 | a renewal whose payment request was sent from S1, which C1 keeps with its reference. | S2 "Your payment of £180.00 is being taken." | nothing: the words ask nothing more of her. |
| A932 | a payment request that failed, which C4 records. | not shown: A932 "The record of a failed payment request is one line in the product's log" | nothing: the words ask nothing of a person. |
| A913 | a renewal paid for from S1, and someone in the office who is not the named person, at S7. | S10 "Only Jo Marsh can refund a renewal." | nothing: the words name who can, and ask nothing more of the one who asked. |
| A933 | a change of a renewal payment PayRight tells, which C3 receives. | not shown: C3 "applies it once, and sets aside one older than the state already held, recording that it did" | nothing: the words ask nothing of a person. |
| A934 | a renewal recorded at S1, whose payment's reply C1 cannot record. | not shown: C1 "When the payment was taken and its reply cannot be recorded, the renewal stays not yet known" | nothing: the words ask nothing of a person. |
| A935 | stored renewals that C5 cannot read, there when the product starts. | not shown: C5 "At start it refuses records it cannot read, says which, and changes nothing" | nothing: the words ask nothing of a person. |
| A936 | a season ticket loaded from the office's sheet by C5, with its link code. | not shown: C7 "Knows the subscriber, and each person of the office, by the link they opened" | nothing: the words ask nothing of her. |
| A937 | a person of the office in the office's file, with the link code of their row. | not shown: C7 "shows the office each renewal with its payment, and who may refund" | nothing: the words ask nothing of them. |
| A938 | the office's sheet of season tickets, a file of comma-separated values, loaded by C5's one command. | not shown: C5 "Loads the office's sheet of season tickets and its list of the office's people by one command" | nothing: the words ask nothing of a person. |
| A939 | a season ticket for this season, at S1. | not shown: C1 "It sends her to the provider's card form and takes her back with the card's token" | S1 "Pay £180.00 and renew" |
| A940 | a season ticket loaded by C5, in each of the states the answer lists. | not shown: C7 "Shows the subscriber her season ticket, by where it stands" | nothing: the words ask nothing of her. |
| A941 | a payment request C4 sends to PayRight. | not shown: C1 "counts a request as not answered after 10 seconds, and sends one again only when she asks" | nothing: the words ask nothing of a person. |
| A942 | a payment.updated event PayRight posts to the product's address. | not shown: C4 "receives its events and asks PayRight for the payment each one names" | nothing: the words ask nothing of a person. |
| A943 | renewals recorded at S1, which C2 lists. | S11 "The renewals show where the payment stands." | S11 "Back to renewals" |
| A944 | a season ticket loaded by C5, with the last day of its season. | not shown: C1 "It knows this season from the season ticket's last day and the machine's date" | nothing: the words ask nothing of a person. |

## What the check command needs, and what installs it

- eslint 9.17.0: locked: a development dependency the lockfile holds, which the install command installs.

## Known and left open

- an open fact, left open: T1 (Sorted earlier): a renewal whose payment request got no reply is shown as not yet known, and its payment is asked for again by its reference before anything else is done.
- an open fact, left open: T2 (Sorted earlier): a change older than the state already held changes nothing.
- a version no page says: P1 (Node.js 22.12.0)
- a version no page says: P3 (npm 10.9.0)
- a version no page says: P7 (cheerio 1.0.0)
- a version no page says: P8 (@playwright/test 1.57.0)
- a version no page says: P9 (eslint 9.17.0)
- a pick nothing earlier speaks of: P1: none: no document names a language, and the one limit of the requirements is about who takes the card payments.
- a pick nothing earlier speaks of: P2: none: no criterion gives a wait a number of seconds for a test's limit to be set against.
- a pick nothing earlier speaks of: P3: none: no earlier document speaks of how packages are installed.
- a pick nothing earlier speaks of: P6: none: no earlier document speaks of how a test reaches the product.
- a pick nothing earlier speaks of: P7: none: no earlier document speaks of how a test reads a page.
- a pick nothing earlier speaks of: P8: none: no earlier document speaks of a browser driven by the tests.
- a pick nothing earlier speaks of: P9: none: no earlier document speaks of the code's shape held by a tool.

## Goes back

Nothing.
