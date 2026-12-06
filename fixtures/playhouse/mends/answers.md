## A931: A payment request sent again
Kind: chosen
Says: Every payment request to PayRight carries a reference the product makes for that attempt to pay for a renewal, so that a request sent again takes no second payment. A new attempt after a refusal carries a new reference.
Rests on: payright F6: "Sending the same reference again within 24 hours returns the first payment and does not take a second one."; payright F4b: "A declined payment is final. To try again, take a new payment with a new reference."
Settles: L.call-external-02.payment-reference
Under: renew-and-pay
Criterion: Given a renewal whose payment request was sent, when the same request is sent again within 24 hours, then the subscriber is shown one payment for it.

## A932: The secret key
Kind: chosen
Says: The secret key is read once from the settings of where the product runs, and no record, message or screen holds it. The record of a failed payment request is one line in the product's log: when, the request's reference, and the number of PayRight's reply with its error name, as 402 card_declined, or "no reply". The line is written before the page that follows is shown. The log and what the product stores are all it writes; where each is kept is the build's.
Rests on: good practice for a credential; payright F8: "card_declined (402): the card's bank refused the payment."
Settles: L.secrets-03.secret-key
Under: renew-and-pay
Criterion: Given a payment request that failed, when the office reads the record of it, then nothing of the secret key appears in it.

## A934: The payment's reply cannot be saved after the money was taken
Kind: chosen
Says: The renewal is recorded before its payment is asked for (D1), so there is never a payment with no renewal. When the payment was taken and recording its reply fails, the renewal stays as it was recorded: not yet known. The subscriber is shown S4, the office's list says not yet known, and Look again sends the same request again and records what comes back (A941).
Rests on: money taken with nothing recorded is the worst this slice can do.
Settles: L.durable-write-05.renewal-payment

## A936: How a subscriber is known
Kind: chosen
Says: A subscriber is known by a link of her own. The renewal email the playhouse sends her carries a link with a code in it that cannot be guessed, and opening it shows her season ticket and no one else's. The code is the link code of her row in the sheet. A link whose code is no subscriber's, an office person's code among them, is answered as not found (status 404) with a page that shows nothing of any subscriber; its words are the build's. No page signs anyone in and there is no password. The code is kept out of what the product logs, the address of a request included.
Rests on: this is the first slice built, and nothing before it signs anyone in.
Settles: T.her-details.renewal-screen, L.stored-data-05.season-ticket-id

## A937: How the office is known
Kind: chosen
Says: Each person in the office has a link of their own, with a code in it that cannot be guessed, and opening it shows the office's renewals. The code is the link code of their row in the file of the office's people. The named person who may refund is the one whose row says may refund yes, and is known by their link. A link whose code is no office person's, a subscriber's code among them, is answered as not found (status 404) with a page that shows no renewal; its words are the build's. The code is kept out of what the product logs, the address of a request included.
Rests on: this is the first slice built, and nothing before it signs anyone in.
Settles: T.her-details.refund-screen, L.stored-data-05.renewal-to-refund

## A938: What the product starts from
Kind: chosen
Says: The product starts from the office's sheet of season tickets, saved as a file of comma-separated values and loaded by one command before anyone renews. Its first line names its columns, in this order: subscriber, email, seat, season, price, link code. A second file names the office's people, its columns in this order: name, link code, may refund (yes or no). Both files are UTF-8, and each first line is written exactly so: lower case, a comma and no space between the names, one space inside "link code" and "may refund". Season is the last day of the season the ticket is for, written year-month-day, as 2026-06-30. Price is pounds and pence with two decimals and no sign, as 180.00. A link code is 16 to 64 letters and digits, and no two rows of the two files share one. Exactly one person has may refund yes. The command takes both files, is run while the product is stopped, and ends with status 0 when both are loaded. It refuses a file whose first line is not these columns, a row with a value not written as said here, a link code used twice, and a people file in which the number who may refund is not one: it then ends with a status other than 0, says on its error output which file, by the path it was given, and which line, the first line being 1, it refused, and loads nothing of either file. Loading again adds the season tickets whose link code is new, replaces the details of those whose link code is held, removes none, and replaces the office's people with the file's. Loading changes no renewal already recorded: a renewal keeps the name and the price it was recorded with. No page of this slice adds or changes a season ticket.
Rests on: the office keeps season tickets in a spreadsheet today, and the slice adds no page that makes one.
Settles: L.startup-read-02.season-ticket

## A939: Where the card number is typed
Kind: chosen
Says: The card number is never typed on a page of the product, and no page of the product loads a script. Pay £180.00 and renew is a button on the product's page. Pressing it takes her browser to PayRight's card form, a page at PayRight's address, with the address of the product she is to come back to. She types her card number there and presses Use this card, and PayRight sends her browser back with a card_token. The product then records her renewal as waiting for its payment, sends the payment request with that token, and shows her S2, S3, S4 or S1 as A941 says. A return with no card_token, with one the product has already sent, or for a renewal whose payment is being taken, not yet known, settled or refunded, sends nothing and shows what her link shows (A940). The card_token is kept out of the log.
Rests on: payright F7: "A card_token is made by our card form in the subscriber's browser and can be used once, within 15 minutes."; payright F12: "Our card form is a page at https://api.payright.example/card-form."; a page with no script cannot make a token itself.
Settles: L.misuse-01.renewal-request, L.user-action-02.renewal-screen, F.browser.others-code

## A940: What her link shows
Kind: chosen
Says: A season ticket has at most one renewal. Her link shows her season ticket as it stands, the first of these that is true. Its renewal's payment is refunded: S12. Settled, disputed or lost: S5. Being taken: S2. Not yet known: S4. Refused, at once or later: S3. No renewal and the season not ended: S1. No renewal and the season ended: S6. See your season ticket, on S2, is her link. Only S1 and S3 offer to pay.
Rests on: a subscriber has one address, and comes back to it days later.
Settles: L.user-action-12.renewal-screen, S.renewal-payment.pending.reopened, S.renewal-payment.settled.reopened, S.renewal-payment.declined.reopened, S.renewal-payment.refunded.reopened

## A941: A refusal, no reply, and Look again
Kind: chosen
Says: The product waits 10 seconds for PayRight's reply to any request, and never sends a request again by itself. A payment request answered card_declined or insufficient_funds is a refusal: nothing was taken, that attempt is over, and she is shown S3. Paying again is a new attempt, with a new card_token and a new reference. A request answered invalid_card_token took nothing: the renewal recorded for it is removed, the office's list has no row for it, and she is shown S1 again. Anything else is no reply: the connection refused or closed, 10 seconds gone, rate_limited, a status of 500 or more, any other error, a reply that cannot be read. The payment is then not yet known and she is shown S4. Look again is a button. It sends the same request again, with the same reference, amount and card_token, and shows her S2, S3, S4, S5 or S1 by what comes back. The product sends a request again only within 24 hours of first sending it. After that Look again sends nothing and shows S4, until PayRight tells of a payment under that reference (A942) or the office settles it with PayRight by hand. That is why S4 can say she will not be charged twice.
Rests on: payright F6: "Sending the same reference again within 24 hours returns the first payment and does not take a second one."; payright F6b: "After 24 hours the same reference takes a new payment."; payright F14: "The reference is looked at before the card_token."; T1.
Settles: L.call-external-01.payment-request, L.call-external-03.payright, L.call-external-05.payment-request, L.call-external-06.payment-error-code, L.time-01.payment-reference

## A942: How the product learns that a payment changed
Kind: chosen
Says: PayRight tells the product of a change by posting a payment.updated event to the product's webhook address. The path of that address is the build's, and the whole address is set in the playhouse's PayRight account. The product takes from an event only the payment's id. It asks PayRight for that payment with GET /v1/payments/{id}, under its secret key, and applies the status of that reply as A933 says. A payment whose id the product does not hold is matched, by the reference in the reply, to an attempt that is not yet known; one that matches nothing is recorded in the log and changes nothing. The product answers the event with status 200 only after it has asked and recorded, and with status 500 when it could not, so that PayRight sends it again. When PayRight answers that it knows no such payment, nothing changes and the event is answered with status 200. It asks PayRight about a payment at no other time: not by the clock, and not when a page is opened. When the payment is settled the season ticket is renewed.
Rests on: payright F5: "We tell you by sending a payment.updated event to your webhook address."; payright F16: "Events are not signed: anyone who knows your webhook address can post to it"
Settles: L.receive-external-data-05.webhook-address, L.receive-external-data-06.payment-updated-event, T.her-details.webhook-address

## A943: The office's list, and a refund
Kind: chosen
Says: The office's list has one row for each renewal, from the moment its first payment request is sent, the newest first. Subscriber is her name from the sheet, Renewed the day the renewal was recorded, Paid the price. Payment says where the renewal's latest attempt stands: being taken, paid, refused, not yet known, refunded, disputed or lost. "Paid for" in the criteria, "paid" here and settled at PayRight are one state. Refund is a button, shown only in a row that says paid, and shown to every person of the office. When the named person presses it the product asks PayRight to refund the whole amount. When the reply says the refund was made, the row says refunded, the named person is shown S9, the season ticket is no longer renewed and her link shows S12; renewing it again is not in this slice. When PayRight refuses or gives no reply, or the renewal is no longer paid, nothing more is sent, the named person is shown S11, and the row changes only when PayRight tells of a change (A942). When anyone else presses it nothing is sent to PayRight and they are shown S10, with the named person's name from the file of the office's people.
Rests on: payright F10: "A settled payment can be refunded in full or in part within 90 days of settling."; payright F17: "When the whole amount has been refunded, the payment's status is refunded as soon as the reply is sent."
Settles: L.misuse-01.refund-request, L.lifecycle-02.refund-a-renewal-1, C.states.season-ticket.renewed, S.renewal-payment.pending.refund-a-renewal-1, S.renewal-payment.settled.refund-a-renewal-1, S.renewal-payment.refunded.refund-a-renewal-1

## A944: Seasons and days
Kind: chosen
Says: The season column of a season ticket holds the last day of its season. Today is the date of the machine the product runs on, in that machine's own time zone. A season ticket is for this season up to and including its season's last day. From the next day it has lapsed, unless a renewal is recorded for it. A lapsed season ticket can still be renewed: Renew it now, on S6, leads to S1 without the sentence about how long this season runs. A day is written as 12 March 2026, and a day below 10 with one figure, as 6 March 2026. The day S5 gives is the day her payment request was first sent. An amount is the sheet's price, written as £180.00.
Rests on: the product runs on one machine in the office; A938.
Settles: L.time-07.season-ticket, L.time-08.created-at, L.time-12.created-at, C.states.season-ticket.lapsed

