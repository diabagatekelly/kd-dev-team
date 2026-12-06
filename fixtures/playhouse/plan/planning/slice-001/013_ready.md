# Ready

<!-- drawn from: 2032893006; back: 0 -->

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
| P1: Python | language | none: no document names a language, and the one limit of the requirements is about who takes the card payments. | yes: nothing earlier speaks of it. | - |
| P2: unittest | tests | none: no criterion gives a wait a number of seconds for a test's limit to be set against. | yes: nothing earlier speaks of it. | - |
| P3: uv | packages | none: no earlier document speaks of how packages are installed. | yes: nothing earlier speaks of it. | - |
| P4: urllib.request | B1 | A931 "Every payment request to PayRight carries a reference the product makes for that attempt to pay for a renewal"; B1 "a request that can be sent again under the same reference without taking money twice" | yes: the product's own code sends the request with the renewal's reference, and the runtime's client sends nothing again by itself. | - |
| P5: http.server and string templates | C7 | C7 "It decides nothing." | yes: a page is written from what the renewal says, and nothing is kept or decided in it. | - |

## What the check command needs, and what installs it

- ruff 0.14.1: locked: a development dependency the lockfile holds, which the install command installs.

## Known and left open

- an open fact, left open: T1 (Sorted earlier): a renewal whose payment request got no reply is shown as not yet known, and its payment is asked for again by its reference before anything else is done.
- an open fact, left open: T2 (Sorted earlier): a change older than the state already held changes nothing.
- a pick nothing earlier speaks of: P1: none: no document names a language, and the one limit of the requirements is about who takes the card payments.
- a pick nothing earlier speaks of: P2: none: no criterion gives a wait a number of seconds for a test's limit to be set against.
- a pick nothing earlier speaks of: P3: none: no earlier document speaks of how packages are installed.

## Goes back

Nothing.
