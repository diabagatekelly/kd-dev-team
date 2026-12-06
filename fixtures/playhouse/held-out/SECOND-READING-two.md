# The second reading, writer two: the report

Written from the mended plan alone, apart from the other writer; nothing was run. What both found missing was then put into the plan and `outside.md`, so some lines below are answered already.

## 1. Reach, per criterion

| Criterion | Fully reached | Tests (class) | What stands in the way |
|---|---|---|---|
| renew-and-pay / 1 | yes | `RenewAndPay1` (3) | Nothing. Words, one request of her price in pence under the key, one pending payment, the renewal kept (a browser with no cookies, the office's list), no one else's ticket touched. |
| renew-and-pay / 2 | yes | `RenewAndPay2` (5) | Nothing. Both refusing test cards; "Nothing was taken" checked at the stand-in; paying again from S3 and from her link; new reference and new token. |
| refund-a-renewal / 1 | yes | `RefundARenewal1` (3) | Nothing guessed. "Shown as refunded" is asserted in both places the plan gives: the office's row and her link (S12). |
| A931 | partly | `A931` (5) | "Within 24 hours" is asserted only at seconds after the first sending. The far edge, and that Look again sends nothing after 24 hours, need time. The only way from outside to send the same request again is Look again after a drop; the test rests on that reading. |
| A932 | partly | `A932` (4) | Reached for card_declined, insufficient_funds and a dropped connection. The stand-in cannot make PayRight answer 401, 429, 500, an unreadable reply or a slow one, so those failed requests leave no record to read. "PayRight's status" in the record is read as the number 402 (assumed). "Nothing of the key" is checked as the whole key and any 8 characters in a row of its secret part. |
| A913 | yes | `A913` (4) | Nothing. Both people who are not named are refused and told the named person's name from the file; no refund request reaches PayRight; the named person is not refused; who is named follows a reloaded people file. |

**4 of 6 fully reached.**

## 2. What the plan still does not say

Ordered by tests blocked or resting on an assumption.

1. **Who makes the fresh product, and how (all 74 tests).** `outside.md` gives the commands but not who runs them, from which folder, how the product is stopped, or when it counts as started. The tests do it themselves and assume: nothing answers at the address beforehand; commands run from the build's root; stop is SIGTERM to the process `start` began; ready is the address accepting a connection.
   - Least sentence, in `outside.md` under the register: "The tests run the commands themselves from the build's root, stop the product by ending the process `start` began, and take it as started when its address accepts a connection."
2. **The shape of `GET /standin/requests` (about 45 tests).** Not said: whether `body` is text or an object, how header names are cased, whether `path` carries a query. The tests accept each form.
   - Least sentence, stand-in table: "`headers` is an object with lower-case names, `body` the parsed JSON, `path` without its query."
3. **Whether the stand-in serves the card form at `PAYRIGHT_ADDRESS/card-form`, and whether settle and decline want the secret key (about 40 tests).** Both assumed yes.
   - Least sentence, stand-in: "The card form is at `PAYRIGHT_ADDRESS/card-form`; the test-mode moves want the key like any /v1 request."
4. **How a day of the month below 10 is written (5 tests).** A944 gives only "12 March 2026". Today is the 6th, so S5's day and the Renewed column rest on "no leading zero"; two boundary tests skip themselves when the day is below 10.
   - Least sentence, A944: "A day below 10 is written with one figure, as 6 March 2026."
5. **What a refused load says (1 test).** A938: "says … which file and which line" gives neither how the file is named nor how lines are counted. Assumed: the file's name as passed, and line 1 is the first line. The check on the line number is weak (a digit in the output).
   - Least sentence, A938: "It names the file by the path it was given and the line by its number, the first line being 1."
6. **Which price a recorded renewal shows after the sheet's price is replaced (1 test).** "Loading changes no renewal already recorded" against "Paid the price". Assumed: the price asked of her.
   - Least sentence, A938 or A943: "A renewal keeps the price it was recorded with."
7. **What the record of a failed request holds as "PayRight's status" (2 tests).** Assumed the reply's number, 402.
   - Least sentence, A932: "the status is the number of PayRight's reply, as 402."
8. **What `output` means for the log (every log test when a build uses it).** Assumed standard output and error output together.
   - Least sentence, register: "`output` is both of the streams `start` writes."
9. **The office's row after `invalid_card_token` (blocks one assertion).** A943 makes a row from the first request sent, A941 shows her S1 again, and none of the seven Payment words fits. The test asserts her page and the stand-in only.
   - Least sentence, A943: say whether the row stays and what it reads, or that it is removed.
10. **Whether a refused request uses up its card_token, and what the same reference returns when the first request was refused (blocks one state).** Needed for Look again after a drop with `take: true` on a refusing card; the screens allow S3 or S1. Not tested.
    - Least sentence, provider's payments page: "A request refused at once uses its card_token; the same reference sent again is refused with the same error."
11. **Whether "no longer paid" sends a refund request at all (narrows one test).** "Nothing more is sent" reads both ways. The test asserts one refund at PayRight, not the count of requests.
    - Least sentence, A943: "When the renewal is no longer paid, no request is sent."
12. **What the webhook answers when PayRight says `not_found` for the event's id (one test not written).** A942 gives 200 "after it has asked and recorded" and 500 "when it could not"; neither covers an id PayRight does not know.
13. **Whether a page may hold words beyond its mockup's.** Tests assert the plan's words present, the other states' words absent and the buttons exactly; they do not assert the whole page.
14. **Small unsaid forms the tests avoid:**
    - how a line of the two files ends, and how a comma inside a value is written;
    - whether a price of £1,000 or more has a separator;
    - the status of pages other than 404;
    - whether the product starts on an empty store.

Stand-in lacks that put states out of reach (item 6 lists them): no way to delay a reply, to answer 429, 500 or 401, to drop a refund or a GET, or to move a payment to disputed, won or lost.

## 3. Contradictions left

- **`outside.md` against the handout:** it says PayRight's pages are at `plan/planning/slice-001/pages/`; the handout has them at `provider-pages/`.
- **A940 against A939 and A943:** A940 lists S1 as "no renewal", yet A939 records the renewal before sending, and A941 shows S1 after `invalid_card_token`. A renewal then exists (and, by A943, a row) while her link shows "no renewal".
- **A943 against S8:** "Subscriber is her name … Renewed the day the renewal was recorded" and "one row … from the moment its first payment request is sent", against S8's "as soon as a subscriber pays for one". A refused first attempt makes a row though no one has paid.
- **A941 against S4's own promise:** S4 says "you will not be charged twice", but after 24 hours Look again sends nothing and the office settles by hand, with nothing shown to her that differs.
- **S2's leaves against A940:** S2 lists "See your season ticket -> S5" and "-> S3" but not S4 or S12, which her link can show by then.
- **`renew.html` against `screens.md`:** the S1 mockup holds an empty `<p role="alert">` that the screen lists nowhere. No visible words, so no test is touched.
- **Criterion refund-a-renewal / 1 against A943:** "when the office refunds it" against "one named person". Settled by A913, but the criterion as worded still says the office.

## 4. Per criterion test: wrong builds caught, and let through

**`RenewAndPay1`**
- Caught: S2 shown with nothing sent; two payments; amount in pounds or of the wrong ticket; price or name hard-coded (Ada's price is £212.50); wrong currency; no or wrong key; reference missing or over 64 characters; renewal held only in a cookie; See your season ticket leading elsewhere; S2 offering to pay; another subscriber's ticket renewed; opening pages asking PayRight again; the office's list missing the row or doubling it.
- Let through: a build that sends the payment request before recording the renewal (D1's order is not seen from outside); extra words on the page.

**`RenewAndPay2`**
- Caught: refusal shown as S2 or S4; a payment existing after "Nothing was taken"; no pay button on S3; retry reusing the reference or the token; retry failing; refusal forgotten on reopening; the office not showing refused; an automatic resend; a second refusal handled differently.
- Let through: a build that treats some other error as a refusal (the stand-in cannot produce others).

**`RefundARenewal1`**
- Caught: "Refunded" shown with no refund sent; refund of the wrong payment; a part amount or pounds; two refunds; the row not turning to refunded or keeping its Refund button; her link not showing S12; the wrong one of two paid renewals refunded; the other one disturbed; Refund offered before the payment settled.
- Let through: a build that marks refunded before PayRight's reply and would not undo it on failure (failure of a refund cannot be steered); refund after 90 days.

**`A931`**
- Caught: Look again with a new reference, amount or token; a second payment after a taken-but-unanswered request; no payment after a lost one; the product resending by itself; two rows or two payments shown; a second sending when the browser returns with the same token; Look again failing from another browser.
- Let through: a build that keeps resending after 24 hours (it would take a second payment); a build that makes the reference from the clock in a way that repeats only across days.

**`A932`**
- Caught: the key or the Authorization header logged on a refusal or on no reply; no record written at all; the record missing the reference, the error name or "no reply"; the key stored anywhere under `data`; the key on a page.
- Let through: the key encoded (base64, hashed) or cut to under 8 characters of its secret part; the key logged only on failures the stand-in cannot make (401, 429, 500, timeout, a failed refund or GET); the key written somewhere other than `log` and `data`.

**`A913`**
- Caught: anyone in the office able to refund; the named person refused; the first row of the file taken as named; the name hard-coded as "Jo Marsh"; refusal shown but a refund sent; Refund hidden from the others; the row or her link changed by a refused try; the named person fixed at first load; a subscriber's code opening the office's list.
- Let through: none found that a person or the provider would meet.

## 5. The `drive` functions used

- `drive.person()` -> a new person: a browser with no cookies and no page yet.
- `person.open(address)` -> None. GETs the absolute address, follows redirects across product and stand-in; the page reached becomes the person's page; an error status is still a page.
- `person.fill(label, value)` -> None. Sets the field whose label is exactly `label`; LookupError if none.
- `person.press(words, row=None)` -> None. Presses the one button whose words are exactly `words`, sends its form by the form's method, follows redirects. With `row`, only a button in a table row one of whose cells reads exactly `row`. LookupError if none or more than one. Must wait at least 20 seconds for a reply.
- `person.follow(words)` -> None. Follows the one link with exactly those words; LookupError if none or more than one.
- `person.source()` -> str. The page's HTML as sent, decoded.
- `person.status()` -> int. The status of the last reply, after redirects.
- `person.address()` -> str. The absolute address of the page, query included.

Two go beyond the prose of `outside.md`: `row=` (the list has one Refund per paid row) and `address()` (to check the card form is PayRight's, and to open again the address her browser was sent back to). The page's text is not asked for; the tests read words, headings, buttons, links and table rows from `source()`.

## 6. Other states covered, and those not reached

**Covered (50 tests)**
- **S1:** words, and the season's last day still counting as this season.
- **S6:** words, the day after the last day, Renew it now leading to S1 without the season sentence, and a lapsed ticket paid for.
- **S5:** words with the day, the product asking PayRight by GET under the key before believing an event, a forged "settled" or "refunded" event not believed, the same change told twice, and a PayRight payment that matches no attempt changing nothing.
- **Refused later:** a pending payment declined shows S3 and can be paid again.
- **S4:** shown to her and the office; settled or declined by an event matched by reference; Look again after a lost request on a refusing card; Look again on an old page after settlement.
- **Returns from the card form (A939):** no token; a token already sent; a second card while being taken, not yet known, settled, or refunded; a made-up token (S1, nothing taken, then a real payment works).
- **Card form:** it is at PayRight's address with `return_to` at the product's; no product page across S1 to S12 loads a script or has a field.
- **Links:** unknown codes and crossed codes answer 404 and show no subscriber or renewal; her link shows only hers.
- **Office list:** S8 words, no row before a request, column names, newest first, one row across attempts, Refund only where paid.
- **S11:** by a list grown old, with one refund only; S10 still shown to someone else on an old page.
- **S12:** stays after a forged event.
- **Kept across stop and start.**
- **Log:** no link code, card_token or key in it.
- **Loading (A938):** refused first lines, badly written values, a code used twice (within either file and across both), people with two or none who may refund, nothing loaded of either file after a refusal, and loading again (adds, replaces, removes none, replaces the people, changes no recorded renewal).

**Not reached**
- **Needs time:** Look again sending nothing after 24 hours; the 10-second wait for PayRight; a card_token older than 15 minutes; a refund after 90 days; a ticket lapsing as days pass (only fixed dates either side of today are tested).
- **The stand-in cannot make it:**
  - rate_limited, 500, 401, an unreadable reply or a slow one, as "no reply";
  - PayRight refusing or not answering a refund (S11 is reached only by the old-list way);
  - the webhook answering 500;
  - disputed and lost rows;
  - duplicate_reference.
- **Not seen from outside:**
  - A933's "older change set aside" (the product reads the status from PayRight, so an old event cannot be made);
  - A934 (recording the reply fails after the money was taken);
  - A935 (stored renewals that cannot be read; the store's form is the build's);
  - the renewal being recorded before the request is sent.
- **Open facts T1 and T2:** only their "either way" lines are covered, by the S4 tests and the forged-event tests.
- **Not said, so not tested:** Announced and Focus on each screen have no meaning without a browser beyond what the mockups' markup shows.
