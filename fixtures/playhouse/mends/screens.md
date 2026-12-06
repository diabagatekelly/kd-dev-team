# Screens: slice 1

Part: C7

A screen's `Says` lines are its exact words, and its mockup shows them in place. Every other word in a mockup's body (a label, a column's name) is exact too. `Screen:` is the plan's name for the page, not words on it. A mockup's buttons are buttons, each in a form of its own that is sent by POST; its links are links. In a `Says` and in a mockup, Ada Reyes, Jo Marsh, £180.00, 12 March 2026 and 30 June 2026 are examples: the product puts the subscriber's name from the sheet, the named person's name from the file of the office's people, the sheet's price, and the days A944 gives. "Subscriber N" in a mockup stands for any other subscriber's name. Ada Reyes is the subscriber of the criteria. PayRight's card form is PayRight's page and no screen of this slice: its words are in PayRight's pages (A939).

## S1: Ready to renew
Screen: Renew
Shows: season-ticket.this-season
Mockup: renew.html
Enters by: the subscriber opens her link while her season ticket is for this season and has no renewal; or she follows Renew it now from S6
Says: "Renew your season ticket"
Says: "Your season ticket for this season runs until 30 June 2026." (left out when she came from S6)
Says: "Pay £180.00 and renew"
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4

## S2: Renewal recorded, payment being taken
Screen: Your renewal
Shows: renew-and-pay / 1, renewal-payment.pending, A931
Mockup: recorded.html
Enters by: she comes back from PayRight's card form and the payment is being taken; or she opens her link while it is being taken
Says: "Your renewal"
Says: "Your renewal is recorded. Your payment of £180.00 is being taken."
Announced: polite
Focus: the message
Leaves by: See your season ticket -> S2; See your season ticket -> S5; See your season ticket -> S3; See your season ticket -> S4; See your season ticket -> S12

## S3: Card refused
Screen: Renew
Shows: renew-and-pay / 2, renewal-payment.declined
Mockup: refused.html
Enters by: she comes back from PayRight's card form and her card is refused; or she opens her link after her payment was declined
Says: "Renew your season ticket"
Says: "Your card was refused. Nothing was taken. You can pay with another card."
Says: "Pay £180.00 and renew"
Announced: assertive
Focus: the message, then the pay button
Leaves by: Pay £180.00 and renew -> S2; Pay £180.00 and renew -> S3; Pay £180.00 and renew -> S4

## S4: Payment not yet known
Screen: Your renewal
Shows: T1
Mockup: unknown.html
Enters by: she comes back from PayRight's card form and the payment request gets no reply; or she opens her link while the payment is not yet known
Says: "Your renewal"
Says: "We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice."
Announced: polite
Focus: the message
Leaves by: Look again -> S2; Look again -> S3; Look again -> S4; Look again -> S5; Look again -> S1

## S5: Renewed
Screen: Your season ticket
Shows: season-ticket.renewed, renewal-payment.settled
Mockup: renewed.html
Enters by: she opens her link once the payment has settled
Says: "Your season ticket"
Says: "Renewed for next season. Your payment of £180.00 on 12 March 2026 has settled."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: the renewal is done and nothing more is asked of her

## S6: Lapsed
Screen: Your season ticket
Shows: season-ticket.lapsed
Mockup: lapsed.html
Enters by: she opens her link after the season's last day, with no renewal
Says: "Your season ticket"
Says: "Your season ticket has lapsed: it was not renewed by 30 June 2026."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Renew it now -> S1

## S7: The office's renewals
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office.html
Enters by: a person of the office opens their link
Says: "Renewals"
Says: "being taken", "paid", "refused", "not yet known", "refunded", "disputed", "lost": one of these in each row's Payment column
Says: "Refund": only in a row that says paid
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: Refund -> S9; Refund -> S10; Refund -> S11

## S8: No renewals yet
Screen: Renewals
Shows: refund-a-renewal / 1
Mockup: office-empty.html
Enters by: a person of the office opens their link before any payment request was sent
Says: "Renewals"
Says: "No renewals yet. A renewal appears here as soon as a subscriber pays for one."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: there is nothing to act on until a subscriber renews

## S9: Refunded
Screen: A renewal
Shows: refund-a-renewal / 1, renewal-payment.refunded
Mockup: refunded.html
Enters by: the named person refunds a renewal and PayRight's reply says it was made
Says: "Renewal of Ada Reyes"
Says: "Refunded: £180.00 was given back to Ada Reyes."
Announced: polite
Focus: the message
Leaves by: Back to renewals -> S7

## S10: Not the one who may refund
Screen: A renewal
Shows: A913
Mockup: not-yours.html
Enters by: someone in the office who is not the named person asks to refund
Says: "Renewal of Ada Reyes"
Says: "Only Jo Marsh can refund a renewal."
Announced: assertive
Focus: the message
Leaves by: Back to renewals -> S7

## S11: Refund not confirmed
Screen: A renewal
Shows: A943
Mockup: refund-not-confirmed.html
Enters by: the named person refunds a renewal and PayRight refuses or gives no reply, or the renewal is no longer paid
Says: "Renewal of Ada Reyes"
Says: "This refund could not be confirmed, and nothing more was sent. The renewals show where the payment stands."
Announced: assertive
Focus: the message
Leaves by: Back to renewals -> S7

## S12: Her renewal was refunded
Screen: Your season ticket
Shows: refund-a-renewal / 1, renewal-payment.refunded
Mockup: refunded-hers.html
Enters by: she opens her link after the office refunded her renewal
Says: "Your season ticket"
Says: "Your renewal was refunded. Your payment of £180.00 was given back."
Announced: no: the page has just loaded
Focus: the first heading
Leaves by: nothing: renewing again after a refund is not in this slice

## Not shown
- A932: the secret key is what never appears; no state shows it. The record the office reads is the product's log, not a screen of this slice.
- T2: a change older than the state held changes nothing, so nothing is seen.
- renewal-payment.disputed, renewal-payment.lost: a dispute is not in this slice. The office's list says disputed or lost in the row and offers no Refund; her link keeps showing S5.
