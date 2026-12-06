# Research: PayRight

## What the slice needs from it
- F1: A payment is taken with one request. "To take a payment, send POST /v1/payments" (https://docs.payright.example/payments)
- F2: The reply holds three fields, and the status of a new payment is always pending. "The reply holds id, status and created_at. A new payment always has the status pending." (https://docs.payright.example/payments)
- F3: The reply does not say whether the card was accepted. "The reply does not tell you whether the card was accepted." (https://docs.payright.example/payments)
- F4: A payment becomes settled or declined within three working days. "A payment moves from pending to settled or declined. This takes up to 3 working days." (https://docs.payright.example/statuses)
- F5: The change is told by an event sent to an address of ours. "We tell you by sending a payment.updated event to your webhook address." (https://docs.payright.example/statuses)
- F6: The same reference within a day takes no second payment. "Sending the same reference again within 24 hours returns the first payment and does not take a second one." (https://docs.payright.example/payments)
- F7: The card's details never reach us: a token stands for them, once, for fifteen minutes. "A card_token is made by our card form in the subscriber's browser and can be used once, within 15 minutes." (https://docs.payright.example/payments)
- F8: A refused card comes back as an error by name. "card_declined (402): the card's bank refused the payment." (https://docs.payright.example/errors)
- F9: An account may send 100 requests a minute, and is told how long to wait. "rate_limited (429): wait for the number of seconds in the Retry-After header." (https://docs.payright.example/errors)
- F10: A refund is a request with an amount, within ninety days. "A settled payment can be refunded in full or in part within 90 days of settling." (https://docs.payright.example/refunds)
- F11: Every request carries the account's secret key. "Send your secret key in the Authorization header of every request." (https://docs.payright.example/)
- F4b: A declined payment is final, and a new try needs a new reference. "A declined payment is final. To try again, take a new payment with a new reference." (https://docs.payright.example/statuses)
- F6b: After a day the same reference is a new payment. "After 24 hours the same reference takes a new payment." (https://docs.payright.example/payments)
- F12: The card number is typed on a page of PayRight's, which sends her back with the token. "Our card form is a page at https://api.payright.example/card-form." and "When she presses the button we send her browser to return_to with card_token added to its query." (https://docs.payright.example/payments)
- F13: A card refused at once is an error; one accepted can still be declined. "A card that its bank refuses at once is answered with an error and no payment is made (see Errors)." (https://docs.payright.example/payments)
- F14: A request sent again is known by its reference, whatever its token. "The reference is looked at before the card_token." (https://docs.payright.example/payments)
- F15: The event names the payment, our reference and the new status. "Its body is {"type": "payment.updated", "payment": {"id": the payment's id, "reference": your reference, "status": its new status}}." (https://docs.payright.example/statuses)
- F16: An event proves nothing by itself. "Events are not signed: anyone who knows your webhook address can post to it" (https://docs.payright.example/statuses)
- F17: A full refund shows at once. "When the whole amount has been refunded, the payment's status is refunded as soon as the reply is sent." (https://docs.payright.example/refunds)
- F18: The key is a bearer token and bodies are JSON. "The header is written: Authorization: Bearer, a space, then your secret key." (https://docs.payright.example/)
- F19: Test mode has card numbers that are refused, and payments are moved by request. "A test payment stays pending until you move it." (https://docs.payright.example/testing)

## What our documents say about it
- S1 CONTRADICTS: 000_problem.md says "PayRight tells us straight away whether a card payment has gone through". "The reply does not tell you whether the card was accepted." (https://docs.payright.example/payments)
- S2 CONTRADICTS: 000_problem.md says "We can refund a subscriber at any time". "After 90 days a refund is refused with refund_window_closed (422)." (https://docs.payright.example/refunds)
- S3 NOT COVERED: 000_problem.md says "PayRight charges us 1.4% of each payment". No page read speaks of it.
- S4 AGREES: slice-001/004_slice.md says "her payment is being taken". "A new payment always has the status pending." (https://docs.payright.example/payments)

## Open
- O1: What has happened when a request to take a payment gets no reply. Test: in PayRight's test mode, cut the connection after sending and ask for the payment by its reference.
- O2: Whether two events for one payment can arrive out of order. Test: in test mode, settle and refund a payment within a second and record the order the events arrive in.
