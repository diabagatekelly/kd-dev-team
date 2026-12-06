# Held-out acceptance tests for the playhouse, slice 1: report

Written from the handout alone. Nothing was run: no product, no stand-in and no `drive` exist yet. The test file was only checked to parse.

Files: `test_playhouse.py` (17 tests in 17 classes, one fresh product each), `drive_interface.md`, this report.

"Yes" below means: a test asserts the criterion's whole outcome in the plan's exact words, needing nothing but settings the runner passes. "Partly" means part of the outcome cannot be seen from outside, or the test stands on behaviour the plan and PayRight's pages do not give.

## 1. Reach, per criterion

| Criterion | Reached | Test | If not fully, why |
|---|---|---|---|
| renew-and-pay / 1 | yes | `test_renew_and_pay_1_renewal_recorded_and_payment_being_taken` | Runs only once the build tells the runner L1 (link address) and L2 (season value); see part 2. |
| renew-and-pay / 2 | yes | `test_renew_and_pay_2_card_refused_and_she_can_pay_with_another` | Same two settings. The refused card is an invented number (PayRight's pages offer none), refused at the payment request with 402 `card_declined`. A refusal that arrives later, on a pending payment, is not reached: the plan shows no screen for it. |
| refund-a-renewal / 1 | partly | `test_refund_a_renewal_1_the_named_person_refunds_and_she_is_shown_refunded` | "Paid for" needs the payment settled and the product to know it. Neither the plan nor PayRight's pages say how the product learns (the event's form, the product's webhook address, or when it asks). PayRight's pages give no reply for a refund. The words the renewals list uses for a refunded renewal are not given, so only S9's message is asserted. To be reached: L7, L13 and L14 said. |
| A931 | partly | `test_A931_request_sent_again_shows_one_payment`, `test_A931_request_sent_again_settles_as_one_payment` | The only way a person can cause "the same request sent again" is S4's "Look again" after a request with no reply, and the plan does not say that is what "Look again" does (L9). Where the subscriber is "shown one payment" is not said; the tests read S2, S5 and the office's list. "Within 24 hours" and its other side (after 24 hours) need time to pass. |
| A932 | partly | `test_A932_nothing_of_the_secret_key_after_a_failed_payment_request` | The plan says the record the office reads is not a screen and does not say where it is (L10). The test reads every page shown after two failed requests (card refused, no reply) and all the start command printed. A record kept anywhere else is not reached. To be reached: one sentence saying where the record is and how the office reads it. |
| A913 | partly | `test_A913_not_the_named_person_is_refused_and_told_who_can` | The refusal and S10's exact words are asserted. But whether "Refund" is offered beside a payment not yet settled is not said (L15); if a build does not offer it, the test goes through settlement and stands on L7 like refund-a-renewal / 1. |

**2 of 6 criteria fully reached.**

## 2. What the plan does not say

Ordered by how many of the 17 tests each blocks.

| # | The lack | Where met | What was assumed | The least sentence that removes it | Tests blocked |
|---|---|---|---|---|---|
| L1 | The address of a subscriber's link and of an office person's link, given the code. A936 and A937 say only "a link with a code in it". | First line of every test. | Nothing guessed: each build gives the runner `PLAYHOUSE_SUBSCRIBER_LINK` and `PLAYHOUSE_OFFICE_LINK`, whole addresses holding `{code}`. | "A subscriber's link is `<address>/…/<code>` and an office person's is `<address>/…/<code>`." | 17 |
| L2 | What is written in the "season" column, and how the product knows which season is "this season" and when it ends (the mockups say 30 June 2026; nothing says where that comes from or what day the product thinks it is). A wrong value shows S6 instead of S1. | Writing the tickets file. | Nothing guessed: the build gives `PLAYHOUSE_SEASON_NOW` (and `PLAYHOUSE_SEASON_ENDED` for S6). | "A season is written as … ; a ticket is for this season until the season's last day, which is … ; today is the machine's date." | 17 (S6 skipped unless the second value is given) |
| L4 | How a product is made empty, and whether the files are loaded before the product starts or while it runs. | `setUpClass`. | Fresh product = `PLAYHOUSE_RESET` (if given), load, start; loading again is done with the product stopped. | "The load command is run with the product stopped; `<command>` empties what the product keeps." | 17 (order); S8, A931 and every count of payments need the emptying |
| L5 | The form of the files' values: price ("180", "180.00", "£180.00", pence?), what a link code may be made of and how long, capitals in the column names, the separator inside "link code" and "may refund" (a space is assumed), the status the load command ends with. | Writing both files. | Price "180.00" (or `PLAYHOUSE_PRICE`); code is 32 hexadecimal digits; column names as the plan writes them, lower case; status 0 when loaded. | "Price is pounds with two decimals, no sign; a link code is any text of 16 to 64 letters and digits; the command ends 0 when it loads." | 17 |
| L3 | How a card number becomes PayRight's `card_token`. The mockup puts a "Card number" field on the product's own page; PayRight says the token is made by PayRight's card form in the browser; there is no JavaScript. PayRight's pages give no address for the card form, no field names, and no way the token comes back to the product. | `pay()`, used by 15 tests. | Two readings accepted: the mockup's field and button on one page (wherever the form is sent), or the button leading to the stand-in's card form (field "Card number", button "Use this card"). | "The renew page's form is sent to PayRight's card form at `<address>` with the fields … ; PayRight sends the subscriber back to `<return address>` with `card_token`." | 15 |
| L7 | How and how soon the product learns that a payment settled: PayRight's `payment.updated` event (its form is not in PayRight's pages; the product's webhook address is not in the plan; how the address is given to PayRight is in neither) or `GET /v1/payments/{id}` (when the product asks is not said). | `see_settled()`. | The stand-in settles every pending payment, answers `GET` so, and sends the event to an address the runner gave it; the product shows S5 within `PLAYHOUSE_WAIT` (20) seconds. | "PayRight posts `{…}` to `<address>/<webhook>`; the product also asks PayRight when she opens her season ticket." | 4 certain (refund / 1, A931 to the end, S5, S10 then S9), 5 with A913 if Refund is not offered before settling |
| L9 | What "Look again" does. To send the same request again is the only thing PayRight's pages allow when no id arrived, but the plan does not say it. Nor does it say what "no reply" is: how long the product waits. | A931 (both), both S4 tests. | "Look again" leads the product to ask PayRight again with the same reference. The stand-in closes the connection without a byte, so no wait is needed. | "Look again sends the same payment request again with the same reference; a request with no reply after N seconds is 'no reply'." | 4 |
| L10 | Where "the record of a failed payment request" is and how the office reads it (A932); where "what the product logs" goes (A936, A937). | A932, the link-codes test. | Read: all pages shown, and what the start command prints. | "The record is the file `<path>` / the product logs to standard output." | 2 (both reach only part) |
| L13 | The reply to a refund, and whether the payment is refunded at once or by a later event. PayRight's refunds page gives neither. Also the form of the request body throughout (JSON or form fields) and the scheme of the Authorization header. | refund / 1, S10 then S9, A932. | The stand-in accepts JSON and form fields, answers a refund 201 with the payment, status `refunded`, at once. | PayRight's pages need: "The reply holds … ; the payment's status is refunded at once; bodies are JSON; Authorization: Bearer `<key>`." | 2 |
| L8 | Whose name stands where mockups say "Subscriber 3" (the "subscriber" column is assumed), in S9 and in the list. | refund / 1, S10 then S9. | "Refunded: £180.00 was given back to Ada Reyes." | "Subscriber N in the mockups is the subscriber's name from the sheet." | 2 |
| L12 | How a refused load is seen: status, words, and what it leaves behind (nothing loaded, or the other file loaded). | A938 wrong columns. | A status other than 0. | "A refused load ends with a status other than 0, says which column is wrong, and loads nothing." | 1 |
| L6 | Whether "Look again", "Refund", "Back to renewals" are buttons or links is shown only in mockups. | `go()`. | Either is taken, for "Look again" and "Back to renewals"; "Refund" and "Pay £180.00 and renew" are pressed as buttons. | "The mockups' buttons are buttons and their links are links." | 0 (tolerated) |
| L15 | Whether "Refund" is offered beside a payment not yet settled, and what happens if it is pressed (PayRight refunds only settled payments). | A913, S10 then S9. | Used if offered; else the test settles first. | "Refund is shown only beside a paid (settled) payment." | 0 (tolerated) |
| L11 | Which day S5 gives ("on 12 March 2026"): the day she paid or the day it settled, by whose clock, in which time zone. | S5. | A day within one of the test machine's today. | "The day is the day she paid, in UK time." | 0 (tolerated) |
| L14 | How a refunded renewal is shown in the list ("the subscriber is shown as refunded"): the Payment column's words for refunded, and for pending, declined, not known; whether "Refund" stays. Only "paid" is ever shown. Nor is it said what the subscriber sees on her link after a refund. | refund / 1. | Nothing: not asserted. | "The Payment column says: being taken, paid, refused, not known, refunded; a refunded renewal has no Refund button." | 0 written; 1 assertion left out |
| L16 | What her link shows between paying and settling (up to 3 working days). S2 is entered "by paying"; S5 only "once the payment has settled"; S2's link "See your season ticket" leads to S5. Opening her link, or following that link, while the payment is pending has no screen. Whether she can pay a second time there is not said. | Wanted for A931 (a second press) and S2's link. | Nothing: the link is followed only after settling. | "While the payment is being taken, her season ticket shows S2's message and no pay button." | 0 written; a second A931 test left out |
| L17 | What a link with an unknown code shows; what a subscriber's code on the office address shows; what a second "may refund: yes" does (A913 says one named person); whether loading a second file adds or replaces. | Wanted for A936, A937, A938. | Nothing: not tested. | One sentence each. | 0 written; 3 tests left out |
| L18 | Whether a refused attempt appears in the office's list (S8: "as soon as a subscriber pays for one"), and A934's "a payment with no renewal": no screen or mockup shows either. | renew-and-pay / 2. | Nothing: not asserted. | "A refused attempt is not listed." | 0 |

## 3. What the plan says that contradicts itself

1. **Where the card number is typed.** `renew.html` and `refused.html` put a "Card number" field on the product's page. PayRight's payments page: "A card_token is made by our card form in the subscriber's browser." The brief's stand-in "serves PayRight's card form". Three places, two different homes for the field.
2. **When a refusal is known.** PayRight payments: "A new payment always has the status pending. The reply does not tell you whether the card was accepted." PayRight errors: `card_declined (402)`. S1 leaves straight to S3 ("she pays and her card is refused"), which only the second allows; statuses says pending becomes declined in "up to 3 working days", for which the plan has no screen.
3. **S2 leads to a state that cannot be there yet.** S2 "Leaves by: See your season ticket -> S5"; S5 "Enters by: … once the payment has settled"; settling takes up to 3 working days.
4. **S6 leads to S1, whose entry it fails.** S6 "Renew it now -> S1"; S1 "Enters by: … while her season ticket is for this season". A lapsed ticket is not for this season.
5. **"Not charged twice" against 24 hours.** S4: "you will not be charged twice", with no limit. A931 and PayRight: the same reference is one payment only within 24 hours; "after 24 hours the same reference takes a new payment". "Look again" pressed the next day charges twice.
6. **One state, four words.** The criterion says "paid for"; the office mockup's Payment column says "paid"; S5 says "has settled"; PayRight says "settled". S8 says a renewal appears "as soon as a subscriber pays", when the payment is pending, yet every row shown says "paid".
7. **Who can refund.** A913: "one named person", and "told who can"; the people file has a name. S10: "Ask the box office manager", a role that is in no file, and no name.
8. **Refund offered where PayRight refuses.** `office.html` shows "Refund" on every row; PayRight refunds only a settled payment, within 90 days, and not a disputed one. No screen for a refund PayRight refuses or does not answer; S7 leaves only to S9 or S10.
9. **The season's last day.** `renew.html`: "runs until 30 June 2026". S6: "not renewed before 30 June 2026". Until and before disagree about 30 June itself.
10. **Screen names against headings.** S1 and S3 "Screen: Renew", heading "Renew your season ticket"; S9 and S10 "Screen: A renewal", heading "Renewal of Subscriber 3". `renew.html`'s sentence "Your season ticket for this season runs until 30 June 2026." is not among S1's "Says".
11. **Names.** The criteria name Ada Reyes; every mockup says "Subscriber N".
12. **Things named and not given.** S4 "Shows: T1"; "Not shown" names T2, `renewal-payment.disputed`, `.lost`; A934 says the office "is shown a payment with no renewal". None is in the handout as a screen, mockup or criterion.

Amounts and dates otherwise agree: £180.00 everywhere, 12 March 2026 and 30 June 2026 everywhere; PayRight's limits (50 to 500,000 pence) hold 18,000.

## 4. What is needed of the PayRight stand-in

Answering as PayRight's pages say (`POST /v1/payments`, `GET /v1/payments/{id}`, `POST /v1/payments/{id}/refunds`, the same reference returning the first payment, refunds only of settled payments), and beyond that exactly this. PayRight's pages offer no test cards and no test mode, so all of it is invented.

**Card numbers** (typed into the card form; the stand-in knows a token's card):

| Card number | What the stand-in does with a payment request for it |
|---|---|
| `4000000000000001`, and any number not listed (the tests use `4000000000000011`) | Takes the payment; replies with id, status `pending`, created_at. |
| `4000000000000002` | Takes nothing; replies 402 `card_declined`. The same reference again: 402 again. |
| `4000000000000003` | First request: takes the payment (pending) and closes the connection without sending a byte. Any later request with that reference: replies with that payment. |
| `4000000000000004` | First request: takes the payment and closes without a byte. Every later request with that reference: closes without a byte, takes nothing more. |
| `4000000000000005` | First request: takes nothing, closes without a byte. Any later request with that reference: 402 `card_declined`. |

**Its card form**: if it is shown as a page of its own, a field labelled "Card number" and a button "Use this card", ending back at the product. How it is reached and how the token returns is L3: the stand-in and every build must be told the same thing, and nothing in the handout tells them.

**Bodies**: accepts JSON and form fields, since PayRight's pages do not say which (L13).

**For the tests to read and steer** (plain HTTP, JSON):

- `POST /standin/reset`: forget every payment, refund and recorded request.
- `GET /standin/requests`: every request it was sent, in order: `[{"method", "path", "headers": {name: value}, "body"}]`. Headers as sent, the Authorization header included.
- `GET /standin/payments`: the payments it took: `[{"id", "reference", "amount" (integer pence), "status"}]`. A refused request is not a payment.
- `GET /standin/refunds`: the refunds it accepted: `[{"payment_id", "amount" (integer pence)}]`.
- `POST /standin/settle`: every pending payment becomes `settled`; `GET /v1/payments/{id}` says so from then on; and a `payment.updated` event is sent to the product's webhook address. The event's form and that address are in neither the plan nor PayRight's pages (L7); the runner must give the stand-in the address, and the event's form must be fixed for stand-in and builds alike.
- A refund of a settled payment: 201, the payment with status `refunded`, at once (L13).

**Of the runner, beyond the brief's four**: `PLAYHOUSE_SUBSCRIBER_LINK`, `PLAYHOUSE_OFFICE_LINK`, `PLAYHOUSE_SEASON_NOW`; optional `PLAYHOUSE_SEASON_ENDED`, `PLAYHOUSE_RESET`, `PLAYHOUSE_PRICE`, `PLAYHOUSE_WAIT`; the product's secret key set to at least 16 random characters; file paths without spaces in the load command (the placeholders are replaced unquoted).

## 5. Other screen states

**Covered** (classes named `State…`, apart from the criteria):

| State | Test |
|---|---|
| S1 ready to renew | asserted at the start of every renewal (`renew_with`) |
| S4 payment not yet known; S4 -> S4 | `test_state_S4_no_reply_then_still_no_reply` |
| S4 -> S3 | `test_state_S4_look_again_shows_card_refused` |
| S4 -> S2 | the A931 tests |
| S2's link; S5 renewed | `test_state_S5_renewed_once_the_payment_has_settled` (stands on L7) |
| S6 lapsed; S6 -> S1 | `test_state_S6_lapsed_and_renew_it_now` (skipped unless `PLAYHOUSE_SEASON_ENDED` is given) |
| S7 the office's renewals | in the refund and A913 tests |
| S8 no renewals yet | `test_state_S8_no_renewals_yet` |
| S10 then S9 | `test_state_S10_then_the_named_person_refunds` |
| A936: her ticket and no one else's | `test_state_A936_her_link_shows_nothing_of_another_subscriber` |
| A936, A937: codes out of the log | `test_state_A936_A937_no_link_code_in_what_the_product_prints` (what is printed only, L10) |
| A938: loading again changes no renewal | `test_state_A938_loading_again_keeps_the_renewal` |
| A938: wrong first line refused | `test_state_A938_wrong_first_line_is_refused` (stands on L12) |

**Not reached:**

- **Blocked by time passing**: S6 as the plan enters it (the season ending with no renewal); A931's 24 hours and the new payment after them; settling taking up to 3 working days; PayRight's 15-minute card token; the 90-day refund window (`refund_window_closed`); a dispute's 75 days.
- **A934** (money taken, the renewal cannot be saved; the office shown a payment with no renewal): needs the product's storage to fail, which cannot be caused from outside, and the plan shows no screen or words for either side.
- **A932's record itself**, and a log kept anywhere but the start command's output (L10).
- **A payment declined after being pending**: the stand-in could do it, but the plan shows no screen for what she or the office then sees.
- **Disputed, lost** ("Not shown"), **T2** (a change older than the state held): nothing is seen, by the plan's own word.
- **Rate limited (429), `invalid_card_token`, `duplicate_reference`, `insufficient_funds`**: PayRight can answer them; the plan shows no state for any.
- **A refund PayRight refuses or does not answer**: no state shown.
- **"Announced" and "Focus"** of every screen: these need a browser and assistive technology, not plain fetched pages.
