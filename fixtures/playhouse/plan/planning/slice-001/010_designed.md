# Designed

<!-- drawn from: 3712549566; waiting: 0; back: 0 -->

Drawn by script from the design, the answers and the open facts. Nothing here is written by hand: change the design and draw again.

## Strategic

### C1: Renewal
Records a subscriber's renewal of her season ticket before its payment is asked for, asks for that payment once under a reference of its own, and moves the season ticket when the payment is known. When the payment was taken and its reply cannot be recorded, the renewal stays not yet known, and its payment is asked for again by its reference. It sends her to the provider's card form and takes her back with the card's token, counts a request as not answered after 10 seconds, and sends one again only when she asks and within 24 hours. It knows this season from the season ticket's last day and the machine's date.

- **renew-and-pay / 1**: Given Ada Reyes holds a season ticket for this season, when she renews it and pays by card, then she is shown that her renewal is recorded and that her payment is being taken.
- **renew-and-pay / 2**: Given her card is refused, when she pays, then she is told the card was refused and can pay with another.
- **A931**: Given a renewal whose payment request was sent, when the same request is sent again within 24 hours, then the subscriber is shown one payment for it.
- A934, chosen: The renewal is recorded before its payment is asked for (D1), so there is never a payment with no renewal. When the payment was taken and recording its reply fails, the renewal stays as it was recorded: not yet known. The subscriber is shown S4, the office's list says not yet known, and Look again sends the same request again and records what comes back (A941).
- A939, chosen: The card number is never typed on a page of the product, and no page of the product loads a script. Pay £180.00 and renew is a button on the product's page. Pressing it takes her browser to PayRight's card form, a page at PayRight's address, with the address of the product she is to come back to. She types her card number there and presses Use this card, and PayRight sends her browser back with a card_token. The product then records her renewal as waiting for its payment, sends the payment request with that token, and shows her S2, S3, S4 or S1 as A941 says. A return with no card_token, with one the product has already sent, or for a renewal whose payment is being taken, not yet known, settled or refunded, sends nothing and shows what her link shows (A940). The card_token is kept out of the log.
- A941, chosen: The product waits 10 seconds for PayRight's reply to any request, and never sends a request again by itself. A payment request answered card_declined or insufficient_funds is a refusal: nothing was taken, that attempt is over, and she is shown S3. Paying again is a new attempt, with a new card_token and a new reference. A request answered invalid_card_token took nothing: the renewal recorded for it is removed, the office's list has no row for it, and she is shown S1 again. Anything else is no reply: the connection refused or closed, 10 seconds gone, rate_limited, a status of 500 or more, any other error, a reply that cannot be read. The payment is then not yet known and she is shown S4. Look again is a button. It sends the same request again, with the same reference, amount and card_token, and shows her S2, S3, S4, S5 or S1 by what comes back. The product sends a request again only within 24 hours of first sending it. After that Look again sends nothing and shows S4, until PayRight tells of a payment under that reference (A942) or the office settles it with PayRight by hand. That is why S4 can say she will not be charged twice.
- A944, chosen: The season column of a season ticket holds the last day of its season. Today is the date of the machine the product runs on, in that machine's own time zone. A season ticket is for this season up to and including its season's last day. From the next day it has lapsed, unless a renewal is recorded for it. A lapsed season ticket can still be renewed: Renew it now, on S6, leads to S1 without the sentence about how long this season runs. A day is written as 12 March 2026, and a day below 10 with one figure, as 6 March 2026. The day S5 gives is the day her payment request was first sent. An amount is the sheet's price, written as £180.00.
- T1, an open fact (high): No page read says what has happened when a request to take a payment gets no reply (payright O1). Either way: a renewal whose payment request got no reply is shown as not yet known, and its payment is asked for again by its reference before anything else is done.
- renewal-payment.pending, a state of A renewal payment
- renewal-payment.settled, a state of A renewal payment
- renewal-payment.declined, a state of A renewal payment
- season-ticket.this-season, a state of A season ticket
- season-ticket.renewed, a state of A season ticket
- season-ticket.lapsed, a state of A season ticket
- Sees: her-details
- Uses: B1, B2

### C2: Refund
Gives a renewal's money back when the one who may refund asks, refuses anyone else, and shows the subscriber as refunded.

- **refund-a-renewal / 1**: Given a renewal that was paid for, when the office refunds it, then the subscriber is shown as refunded.
- **A913**: Given someone in the office who is not the named person, when they ask to refund a renewal, then it is refused and they are told who can.
- A943, chosen: The office's list has one row for each renewal, from the moment its first payment request is sent, the newest first. Subscriber is her name from the sheet, Renewed the day the renewal was recorded, Paid the price. Payment says where the renewal's latest attempt stands: being taken, paid, refused, not yet known, refunded, disputed or lost. "Paid for" in the criteria, "paid" here and settled at PayRight are one state. Refund is a button, shown only in a row that says paid, and shown to every person of the office. When the named person presses it the product asks PayRight to refund the whole amount. When the reply says the refund was made, the row says refunded, the named person is shown S9, the season ticket is no longer renewed and her link shows S12; renewing it again is not in this slice. When PayRight refuses or gives no reply, or the renewal is no longer paid, nothing more is sent, the named person is shown S11, and the row changes only when PayRight tells of a change (A942). When anyone else presses it nothing is sent to PayRight and they are shown S10, with the named person's name from the file of the office's people.
- renewal-payment.refunded, a state of A renewal payment
- Sees: her-details
- Uses: C1, B1, B2

### C3: Payment news
Takes each change of a payment as it is told, applies it once, and sets aside one older than the state already held, recording that it did.

- A933, chosen: A change of a renewal payment is applied once: the same change told again changes nothing, and one older than the state already held is set aside and recorded as set aside. A change is older where the state already held is reached from the change's own by the ways out of the table of a payment's states in `006_research/states.md`, and the change's own is not reached again from the state held: pending after settled or declined, settled after refunded or lost, disputed after lost. A dispute closed, settled after disputed, is not older.
- A942, chosen: PayRight tells the product of a change by posting a payment.updated event to the product's webhook address. The path of that address is the build's, and the whole address is set in the playhouse's PayRight account. The product takes from an event only the payment's id. It asks PayRight for that payment with GET /v1/payments/{id}, under its secret key, and applies the status of that reply as A933 says. A payment whose id the product does not hold is matched, by the reference in the reply, to an attempt that is not yet known; one that matches nothing is recorded in the log and changes nothing. The product answers the event with status 200 only after it has asked and recorded, and with status 500 when it could not, so that PayRight sends it again. When PayRight answers that it knows no such payment, nothing changes and the event is answered with status 200. It asks PayRight about a payment at no other time: not by the clock, and not when a page is opened. When the payment is settled the season ticket is renewed.
- T2, an open fact (high): No page read says whether two events for one payment can arrive out of order. Either way: a change older than the state already held changes nothing.
- renewal-payment.disputed, a state of A renewal payment
- Uses: C1, B2

## Tactical

### C4: Card payments
The only part that knows PayRight: it sends payment and refund requests with the secret key, receives its events and asks PayRight for the payment each one names, and turns replies and refusals into the product's own outcomes. A request with no reply comes back as not yet known.

- **A932**: Given a payment request that failed, when the office reads the record of it, then nothing of the secret key appears in it.
- Sees: credentials
- Implements: B1
- Isolates: PayRight
- Leans on: payright F1 "To take a payment, send POST /v1/payments"; payright F6 "Sending the same reference again within 24 hours returns the first payment and does not take a second one."; T1; T2

### C5: Renewal records
Keeps renewals, their payments and season tickets through a restart. Loads the office's sheet of season tickets and its list of the office's people by one command, run while the product is stopped, refusing both files when either is not as named. At start it refuses records it cannot read, says which, and changes nothing.

- A935, chosen: The product does not start on stored renewals it cannot read: it says which could not be read and changes nothing.
- A938, chosen: The product starts from the office's sheet of season tickets, saved as a file of comma-separated values and loaded by one command before anyone renews. Its first line names its columns, in this order: subscriber, email, seat, season, price, link code. A second file names the office's people, its columns in this order: name, link code, may refund (yes or no). Both files are UTF-8, and each first line is written exactly so: lower case, a comma and no space between the names, one space inside "link code" and "may refund". Season is the last day of the season the ticket is for, written year-month-day, as 2026-06-30. Price is pounds and pence with two decimals and no sign, as 180.00. A link code is 16 to 64 letters and digits, and no two rows of the two files share one. Exactly one person has may refund yes. The command takes both files, is run while the product is stopped, and ends with status 0 when both are loaded. It refuses a file whose first line is not these columns, a row with a value not written as said here, a link code used twice, and a people file in which the number who may refund is not one: it then ends with a status other than 0, says on its error output which file, by the path it was given, and which line, the first line being 1, it refused, and loads nothing of either file. Loading again adds the season tickets whose link code is new, replaces the details of those whose link code is held, removes none, and replaces the office's people with the file's. Loading changes no renewal already recorded: a renewal keeps the name and the price it was recorded with. No page of this slice adds or changes a season ticket.
- Sees: her-details
- Implements: B2

### C7: Subscriber and office pages
Knows the subscriber, and each person of the office, by the link they opened, and never by anything they type. Shows the subscriber her season ticket, by where it stands, her renewal and the state of its payment as the renewal says them, and passes on her asking to renew; shows the office each renewal with its payment, and who may refund, and passes on a refund asked for. It decides nothing.

- A936, chosen: A subscriber is known by a link of her own. The renewal email the playhouse sends her carries a link with a code in it that cannot be guessed, and opening it shows her season ticket and no one else's. The code is the link code of her row in the sheet. A link whose code is no subscriber's, an office person's code among them, is answered as not found (status 404) with a page that shows nothing of any subscriber; its words are the build's. No page signs anyone in and there is no password. The code is kept out of what the product logs, the address of a request included.
- A937, chosen: Each person in the office has a link of their own, with a code in it that cannot be guessed, and opening it shows the office's renewals. The code is the link code of their row in the file of the office's people. The named person who may refund is the one whose row says may refund yes, and is known by their link. A link whose code is no office person's, a subscriber's code among them, is answered as not found (status 404) with a page that shows no renewal; its words are the build's. The code is kept out of what the product logs, the address of a request included.
- A940, chosen: A season ticket has at most one renewal. Her link shows her season ticket as it stands, the first of these that is true. Its renewal's payment is refunded: S12. Settled, disputed or lost: S5. Being taken: S2. Not yet known: S4. Refused, at once or later: S3. No renewal and the season not ended: S1. No renewal and the season ended: S6. See your season ticket, on S2, is her link. Only S1 and S3 offer to pay.
- Sees: her-details
- Uses: C1, C2

## Wiring

### C6: Start-up
Reads the settings once, makes each part and hands it what it uses.

- Uses: C1, C2, C3, C4, C5, C7

## Boundaries

- B1: Taking a payment and giving it back. Owned by C1. Crosses: an amount, a reference of the product's own, and back one of taken and being settled, refused, not yet known; for a refund, given back or refused with why. Needs: a request that can be sent again under the same reference without taking money twice. Technology: forced: the slice exists to take a card payment through the provider the problem fixes.
- B2: Keeping renewals. Owned by C1. Crosses: a renewal, its payment's state and its season ticket's state, as plain values. Needs: what is kept survives a restart, and a change is refused when the state it read has moved. Technology: not forced: records held in memory, with the same refusal of a moved state, satisfy every test of this slice but the restart, which a file under a temporary folder satisfies.

## Decisions that earn a record

### D1: The renewal is recorded before its payment is asked for
A renewal is recorded as waiting for its payment, then the payment is asked for under the renewal's reference.
Instead of: asking for the payment first, which leaves money taken and nothing recorded if the product stops between the two.
Because: stopped between the two steps, a renewal with no payment is left, which is asked for again by its reference; never a payment with no renewal.
Costs: a renewal can be seen waiting for a payment that was never asked for, and must be shown as such.

### D2: A change to a renewal payment names the state it read
Each change of a renewal payment says which state it read, and is refused when the state has moved since.
Instead of: a lock held while the provider is asked, which a stop would leave held.
Because: nothing is held, so nothing is left behind by a stop.
Costs: a refused change is read again and asked again.

## Other decisions


## Kept apart, and what each order of events leaves

### D2: a refund by the office and a change of the same payment told by the provider's event.
- Two at once: both read settled; the first writes, the second is refused on the moved state, reads again and finds what the first left.
- Crash: after the read and before the write nothing was changed, and the next reading is true.
- Crash: after the write nothing is held, and the change stands.
- Stopped while waiting: nothing waits on another; a stop between the read and the write changes nothing.
- Leftover: there is no marker to leave, remove or change.
- Reused name: nothing names an owner.

## For the owner, by harm

Nothing.

## Leaned on and not known

Nothing.

## With no home in this slice

- renewal-payment.lost: a dispute lost is outside this slice; the state is kept as it is told and nothing here acts on it.

## Goes back

Nothing.

## At once

D2 keeps a refund and a change told by an event apart.

## Tests

Real: renewal records under a temporary folder, and the renewal, the refund and the payment news behind their real entries.
Faked: PayRight at its wire (its replies, its refusals, a request with no reply, its events), and the clock.

## Kept for later slices

The state of each season ticket and of each renewal payment, and the provider's payment id with the product's own reference: slice 2 reads which tickets are not renewed.
