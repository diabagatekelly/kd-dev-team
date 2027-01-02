# Screened

<!-- drawn from: 2548014193; waiting: 0; back: 0 -->

Drawn by script from the screens, their pages, the design and the design system. Nothing here is written by hand: change the screens and draw again.

## Renew

### S1: Ready to renew
Page: 011_screens/renew.html

- **S1 / shown**: Given the subscriber opens her link while her season ticket is for this season and has no renewal; or she follows Renew it now from S6, then the screen says "Renew your season ticket"; "Your season ticket for this season runs until 30 June 2026."; "Pay £180.00 and renew".
  with each example as its place: "Renew your season ticket"; "Your season ticket for this season runs until {the season's last day}."; "Pay {the sheet's price} and renew".
- **S1 / heard**: nothing is announced: the page has just loaded
- **S1 / focus**: the keyboard is on the first heading
- **S1 / out**: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4
- Shows: season-ticket.this-season

### S3: Card refused
Page: 011_screens/refused.html

- **S3 / shown**: Given she comes back from PayRight's card form and her card is refused; or she opens her link after her payment was declined, then the screen says "Renew your season ticket"; "Your card was refused. Nothing was taken. You can pay with another card."; "Pay £180.00 and renew".
  with each example as its place: "Renew your season ticket"; "Your card was refused. Nothing was taken. You can pay with another card."; "Pay {the sheet's price} and renew".
- **S3 / heard**: it is announced (assertive) without the page loading again.
- **S3 / focus**: the keyboard is on the message, then the pay button
- **S3 / out**: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4
- Shows: renew-and-pay / 2, renewal-payment.declined

## Your renewal

### S2: Renewal recorded, payment being taken
Page: 011_screens/recorded.html

- **S2 / shown**: Given she comes back from PayRight's card form and the payment is being taken; or she opens her link while it is being taken, then the screen says "Your renewal"; "Your renewal is recorded. Your payment of £180.00 is being taken.".
  with each example as its place: "Your renewal"; "Your renewal is recorded. Your payment of {the sheet's price} is being taken.".
- **S2 / heard**: it is announced (polite) without the page loading again.
- **S2 / focus**: the keyboard is on the message
- **S2 / out**: See your season ticket -> S2; See your season ticket -> S5; See your season ticket -> S3; See your season ticket -> S4; See your season ticket -> S12
- Shows: renew-and-pay / 1, renewal-payment.pending, A931

### S4: Payment not yet known
Page: 011_screens/unknown.html

- **S4 / shown**: Given she comes back from PayRight's card form and the payment request gets no reply; or she opens her link while the payment is not yet known, then the screen says "Your renewal"; "We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice.".
- **S4 / heard**: it is announced (polite) without the page loading again.
- **S4 / focus**: the keyboard is on the message
- **S4 / out**: Look again -> S2; Look again -> S3; Look again -> S4; Look again -> S5; Look again -> S1
- Shows: T1

## Your season ticket

### S5: Renewed
Page: 011_screens/renewed.html

- **S5 / shown**: Given she opens her link once the payment has settled, then the screen says "Your season ticket"; "Renewed for next season. Your payment of £180.00 on 12 March 2026 has settled.".
  with each example as its place: "Your season ticket"; "Renewed for next season. Your payment of {the sheet's price} on {the day the payment request was first sent} has settled.".
- **S5 / heard**: nothing is announced: the page has just loaded
- **S5 / focus**: the keyboard is on the first heading
- **S5 / out**: nothing: the renewal is done and nothing more is asked of her
- Shows: season-ticket.renewed, renewal-payment.settled

### S6: Lapsed
Page: 011_screens/lapsed.html

- **S6 / shown**: Given she opens her link after the season's last day, with no renewal, then the screen says "Your season ticket"; "Your season ticket has lapsed: it was not renewed by 30 June 2026.".
  with each example as its place: "Your season ticket"; "Your season ticket has lapsed: it was not renewed by {the season's last day}.".
- **S6 / heard**: nothing is announced: the page has just loaded
- **S6 / focus**: the keyboard is on the first heading
- **S6 / out**: Renew it now -> S1
- Shows: season-ticket.lapsed

### S12: Her renewal was refunded
Page: 011_screens/refunded-hers.html

- **S12 / shown**: Given she opens her link after the office refunded her renewal, then the screen says "Your season ticket"; "Your renewal was refunded. Your payment of £180.00 was given back.".
  with each example as its place: "Your season ticket"; "Your renewal was refunded. Your payment of {the sheet's price} was given back.".
- **S12 / heard**: nothing is announced: the page has just loaded
- **S12 / focus**: the keyboard is on the first heading
- **S12 / out**: nothing: renewing again after a refund is not in this slice
- Shows: refund-a-renewal / 1, renewal-payment.refunded

## Renewals

### S7: The office's renewals
Page: 011_screens/office.html

- **S7 / shown**: Given a person of the office opens their link, then the screen says "Renewals"; "being taken"; "paid"; "refused"; "not yet known"; "refunded"; "disputed"; "lost"; "Refund".
- **S7 / heard**: nothing is announced: the page has just loaded
- **S7 / focus**: the keyboard is on the first heading
- **S7 / out**: Refund -> S9; Refund -> S10; Refund -> S11
- Shows: refund-a-renewal / 1

### S8: No renewals yet
Page: 011_screens/office-empty.html

- **S8 / shown**: Given a person of the office opens their link before any payment request was sent, then the screen says "Renewals"; "No renewals yet. A renewal appears here as soon as a subscriber pays for one.".
- **S8 / heard**: nothing is announced: the page has just loaded
- **S8 / focus**: the keyboard is on the first heading
- **S8 / out**: nothing: there is nothing to act on until a subscriber renews
- Shows: refund-a-renewal / 1

## A renewal

### S9: Refunded
Page: 011_screens/refunded.html

- **S9 / shown**: Given the named person refunds a renewal and PayRight's reply says it was made, then the screen says "Renewal of Ada Reyes"; "Refunded: £180.00 was given back to Ada Reyes.".
  with each example as its place: "Renewal of {the subscriber's name}"; "Refunded: {the sheet's price} was given back to {the subscriber's name}.".
- **S9 / heard**: it is announced (polite) without the page loading again.
- **S9 / focus**: the keyboard is on the message
- **S9 / out**: Back to renewals -> S7
- Shows: refund-a-renewal / 1, renewal-payment.refunded

### S10: Not the one who may refund
Page: 011_screens/not-yours.html

- **S10 / shown**: Given someone in the office who is not the named person asks to refund, then the screen says "Renewal of Ada Reyes"; "Only Jo Marsh can refund a renewal.".
  with each example as its place: "Renewal of {the subscriber's name}"; "Only {the named person's name} can refund a renewal.".
- **S10 / heard**: it is announced (assertive) without the page loading again.
- **S10 / focus**: the keyboard is on the message
- **S10 / out**: Back to renewals -> S7
- Shows: A913

### S11: Refund not confirmed
Page: 011_screens/refund-not-confirmed.html

- **S11 / shown**: Given the named person refunds a renewal and PayRight refuses or gives no reply, or the renewal is no longer paid, then the screen says "Renewal of Ada Reyes"; "This refund could not be confirmed, and nothing more was sent. The renewals show where the payment stands.".
  with each example as its place: "Renewal of {the subscriber's name}"; "This refund could not be confirmed, and nothing more was sent. The renewals show where the payment stands.".
- **S11 / heard**: it is announced (assertive) without the page loading again.
- **S11 / focus**: the keyboard is on the message
- **S11 / out**: Back to renewals -> S7
- Shows: A943

## Examples on the pages

What the pages show that is the product's data and not their own words, as each page marks it (`data-example`): a test puts its own data in its place, and no built file holds the example.

| Example | Stands for | Pages |
|---|---|---|
| 30 June 2026 | the season's last day | lapsed.html, renew.html |
| Ada Reyes | the subscriber's name | not-yours.html, office.html, refund-not-confirmed.html, refunded.html |
| Jo Marsh | the named person's name | not-yours.html |
| Subscriber 1 | another subscriber's name | office.html |
| 12 March 2026 | the day the payment request was first sent | office.html, renewed.html |
| £180.00 | the sheet's price | office.html, recorded.html, refunded-hers.html, refunded.html, refused.html, renew.html, renewed.html |
| Subscriber 2 | another subscriber's name | office.html |
| Subscriber 4 | another subscriber's name | office.html |
| Subscriber 5 | another subscriber's name | office.html |
| Subscriber 6 | another subscriber's name | office.html |
| Subscriber 7 | another subscriber's name | office.html |
| Subscriber 8 | another subscriber's name | office.html |
| Subscriber 9 | another subscriber's name | office.html |
| Subscriber 10 | another subscriber's name | office.html |
| Subscriber 11 | another subscriber's name | office.html |
| Subscriber 12 | another subscriber's name | office.html |
| Subscriber 13 | another subscriber's name | office.html |
| Subscriber 14 | another subscriber's name | office.html |
| Subscriber 15 | another subscriber's name | office.html |
| Subscriber 16 | another subscriber's name | office.html |
| Subscriber 17 | another subscriber's name | office.html |
| Subscriber 18 | another subscriber's name | office.html |
| Subscriber 19 | another subscriber's name | office.html |
| Subscriber 20 | another subscriber's name | office.html |

## For the owner, by harm

Nothing.

## Decided by the owner

Nothing.

## Shown by no state of this slice

- A932: the secret key is what never appears; no state shows it. The record the office reads is the product's log, not a screen of this slice.
- T2: a change older than the state held changes nothing, so nothing is seen.
- renewal-payment.disputed: a dispute is not in this slice. The office's list says disputed or lost in the row and offers no Refund; her link keeps showing S5.
- renewal-payment.lost: a dispute is not in this slice. The office's list says disputed or lost in the row and offers no Refund; her link keeps showing S5.

## Goes back

Nothing.

## Not checked here

Each page was opened 360 across and measured as drawn (what falls off, contrast, text cut, controls too small), and again with the browser's text set twice as large (what falls off, what is cut, what does not grow). Not checked: the ring where the keyboard is, where the eye is when a message appears, how it looks: the user's to see, and the review's after the build.
