# Design: slice 1

## Importance
1. A renewal and the money taken for it: a defect takes money twice, or takes it and loses the renewal.
2. Who may give money back: a defect gives the playhouse's money away.
3. What the subscriber and the office are shown: a defect misleads, and can be put right.
4. The edges to the card payment provider and to what is stored: a defect there is seen, and either can be swapped.

## C1: Renewal
Side: strategic
Does: Records a subscriber's renewal of her season ticket before its payment is asked for, asks for that payment once under a reference of its own, and moves the season ticket when the payment is known. When the payment was taken and its reply cannot be recorded, the renewal stays not yet known, and its payment is asked for again by its reference. It sends her to the provider's card form and takes her back with the card's token, counts a request as not answered after 10 seconds, and sends one again only when she asks and within 24 hours. It knows this season from the season ticket's last day and the machine's date.
Home of: renew-and-pay / 1, renew-and-pay / 2, A931, A934, A939, A941, A944, T1
Holds: a renewal payment: pending, settled, declined; a season ticket: this-season, renewed, lapsed
Sees: her-details
Uses: B1, B2

## C2: Refund
Side: strategic
Does: Gives a renewal's money back when the one who may refund asks, refuses anyone else, and shows the subscriber as refunded.
Home of: refund-a-renewal / 1, A913, A943
Holds: a renewal payment: refunded
Sees: her-details
Uses: C1, B1, B2

## C3: Payment news
Side: strategic
Does: Takes each change of a payment as it is told, applies it once, and sets aside one older than the state already held, recording that it did.
Home of: A933, A942, T2
Holds: a renewal payment: disputed
Uses: C1, B2

## C4: Card payments
Side: tactical
Does: The only part that knows PayRight: it sends payment and refund requests with the secret key, receives its events and asks PayRight for the payment each one names, and turns replies and refusals into the product's own outcomes. A request with no reply comes back as not yet known.
Home of: A932
Sees: credentials
Implements: B1
Isolates: PayRight
Leans on: payright F1 "To take a payment, send POST /v1/payments"; payright F6 "Sending the same reference again within 24 hours returns the first payment and does not take a second one."; T1; T2

## C5: Renewal records
Side: tactical
Does: Keeps renewals, their payments and season tickets through a restart. Loads the office's sheet of season tickets and its list of the office's people by one command, run while the product is stopped, refusing both files when either is not as named. At start it refuses records it cannot read, says which, and changes nothing.
Home of: A935, A938
Sees: her-details
Implements: B2

## C6: Start-up
Side: wiring
Does: Reads the settings once, makes each part and hands it what it uses.
Uses: C1, C2, C3, C4, C5, C7

## C7: Subscriber and office pages
Side: tactical
Does: Knows the subscriber, and each person of the office, by the link they opened, and never by anything they type. Shows the subscriber her season ticket, by where it stands, her renewal and the state of its payment as the renewal says them, and passes on her asking to renew; shows the office each renewal with its payment, and who may refund, and passes on a refund asked for. It decides nothing.
Home of: A936, A937, A940
Sees: her-details
Uses: C1, C2

## B1: Taking a payment and giving it back
Owned by: C1
Crosses: an amount, a reference of the product's own, and back one of taken and being settled, refused, not yet known; for a refund, given back or refused with why.
Needs: a request that can be sent again under the same reference without taking money twice.
Technology: forced: the slice exists to take a card payment through the provider the problem fixes.

## B2: Keeping renewals
Owned by: C1
Crosses: a renewal, its payment's state and its season ticket's state, as plain values.
Needs: what is kept survives a restart, and a change is refused when the state it read has moved.
Technology: not forced: records held in memory, with the same refusal of a moved state, satisfy every test of this slice but the restart, which a file under a temporary folder satisfies.

## D1: The renewal is recorded before its payment is asked for
Kind: chosen
Says: A renewal is recorded as waiting for its payment, then the payment is asked for under the renewal's reference.
Instead of: asking for the payment first, which leaves money taken and nothing recorded if the product stops between the two.
Because: stopped between the two steps, a renewal with no payment is left, which is asked for again by its reference; never a payment with no renewal.
Costs: a renewal can be seen waiting for a payment that was never asked for, and must be shown as such.
Architectural: yes: it orders the two steps every renewal takes.
Significant: yes: going back means changing what a stop half way leaves, and everything that reads it.
Non-obvious: yes: taking the money first is the usual order.

## D2: A change to a renewal payment names the state it read
Kind: chosen
Says: Each change of a renewal payment says which state it read, and is refused when the state has moved since.
Instead of: a lock held while the provider is asked, which a stop would leave held.
Because: nothing is held, so nothing is left behind by a stop.
Costs: a refused change is read again and asked again.
Architectural: yes: every part that changes a payment follows it.
Significant: yes: later slices that change a payment follow it.
Non-obvious: yes: a lock is the usual answer.
Keeps apart: a refund by the office and a change of the same payment told by the provider's event.
Two at once: both read settled; the first writes, the second is refused on the moved state, reads again and finds what the first left.
Crash: after the read and before the write nothing was changed, and the next reading is true.
Crash: after the write nothing is held, and the change stands.
Stopped while waiting: nothing waits on another; a stop between the read and the write changes nothing.
Leftover: there is no marker to leave, remove or change.
Reused name: nothing names an owner.

## At once
D2 keeps a refund and a change told by an event apart.

## Tests
Real: renewal records under a temporary folder, and the renewal, the refund and the payment news behind their real entries.
Faked: PayRight at its wire (its replies, its refusals, a request with no reply, its events), and the clock.

## Kept for later slices
The state of each season ticket and of each renewal payment, and the provider's payment id with the product's own reference: slice 2 reads which tickets are not renewed.

## No home
- renewal-payment.lost: a dispute lost is outside this slice; the state is kept as it is told and nothing here acts on it.
