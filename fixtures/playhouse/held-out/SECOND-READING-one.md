# The second reading, writer one: the report

Written from the mended plan alone, apart from the other writer; nothing was run. What both found missing was then put into the plan and `outside.md`, so some lines below are answered already.

## 1. Reach, per criterion

| Criterion | Fully reached | Tests | What stands in the way |
|---|---|---|---|
| renew-and-pay / 1 | yes | `RenewAndPay1` (3) | nothing |
| renew-and-pay / 2 | yes | `RenewAndPay2` (3) | nothing |
| refund-a-renewal / 1 | yes | `RefundARenewal1` (2) | nothing |
| A931 | yes | `A931SentAgainOnePayment` (4) | nothing. The only way to have the request sent again is Look again after a dropped request. No screen counts payments, so "shown one payment" is asserted as S2, then S5, one row in the office's list and one payment at the stand-in. |
| A932 | partly | `A932NoSecretKeyInTheRecord` (4) | The stand-in can only fail a payment request by a refusing card, an unknown token or a closed connection. A request answered unauthorized, rate_limited, 500 or more, an unreadable reply, or silent for 10 seconds cannot be produced, so their records are never read. Unauthorized is the failure most likely to write the key. |
| A913 | yes | `A913OnlyTheNamedPersonRefunds` (3) | nothing |

**5 of 6 fully reached.**

All six rest on one harness assumption (2.1 below): the tests themselves stop and start the product. That is about the register, not about any criterion.

Time passing, left out by decision, leaves these partly reached:
- **A931 / A941:** after 24 hours Look again sends nothing and shows S4.
- **PayRight F6b:** the same reference takes a new payment after 24 hours.
- **A941:** the 10-second wait.
- **Card token:** the 15-minute age.
- **Refunds:** the 90-day window.
- **S5:** a day other than today.
- **Events:** PayRight sending an event again over 24 hours.

S6 and the last-day rule of A944 are reached without a clock, by loading season days before, on and after today.

## 2. What the plan still does not say

Ordered by tests blocked.

1. **Who stops and starts the product, and how** (all 52 tests). The register says what a fresh product is, but not who makes it, from which directory the commands run, how "stop" is done, or whether the two settings are in the tests' environment. I assumed the tests do it, from their working directory, with SIGTERM to the process group, inheriting the settings. Least sentence: "The tests run `load` and `start` themselves from the build's root with the two settings already in their environment, and stop the product by ending the process `start` began." Belongs: `outside.md`, the register.
2. **`drive` cannot press one of several buttons with the same words** (15 tests press Refund). The office's list has one Refund per paid row. I asked for `press(words, row=...)`. Least sentence: "press takes the first cell of a table row to choose among buttons with the same words." Belongs: `outside.md`, the helper.
3. **`drive` gives no way to read where the browser has been** (every test that pays, about 40). I need it to check the card form is at PayRight's address, and to replay or alter a return (A939). I asked for `addresses()`. Belongs: `outside.md`, the helper.
4. **How a day below the 10th is written** (about 20 tests read Renewed or S5's day, which is today). The plan shows only "12 March 2026". The tests accept both "6 December 2026" and "06 December 2026". Least sentence: "A day below 10 is written with no leading zero." Belongs: A944.
5. **Whether a page may hold more than its mockup** (every screen assertion). I assert the first heading, the sentences, exactly the mockup's buttons and links, and that no other state's message shows; I do not assert the whole text. Least sentence: "A page's body holds the mockup's words and no other link or button." Belongs: `screens.md`.
6. **The stand-in's record of requests** (about 30 tests).
   - Not said whether `body` is the text sent or parsed JSON, or how header names are cased; the tests take either.
   - Not said outright that a dropped request is listed. I read "every /v1 request received" as yes, and the A931 tests count on it.
   - Not said whether its own test-mode moves are listed; I filter out `/v1/test/`.
   
   Belongs: `outside.md`, the stand-in.
7. **The log** (5 tests).
   - Not said that a line is written at once; with `output`, a buffered build shows nothing until it stops. The tests wait 5 seconds.
   - Not said whether other lines may hold the reference. I assert exactly one line holds the reference with "402" and the error name, or with "no reply".
   - The form of "when" is not said and not asserted.
   
   Least sentence: "A line is in the log before the page that follows it is shown; the record is the only line holding both the reference and the error name." Belongs: A932.
8. **What happens to a renewal when the request is answered invalid_card_token** (3 tests, each leaves the office's list unasserted). A939 records the renewal before sending. A941 then shows S1, which A940 gives only for "no renewal". A943 puts a row in the list from the first request, but none of its seven words fits. Least sentence: "After invalid_card_token the renewal is removed and the office's list has no row for it" (or the opposite, with the word the row carries). Belongs: A941 or A943.
9. **How the load command says "which file and which line"** (1 test, 15 cases). I accept the file's base name, and either a line number counted from 1 with the column names as line 1, or the line's own text. For a link code used twice or a wrong count of may refund, no line is determinate and none is asserted. Belongs: A938.
10. **The files' line ends and quoting** (all tests through the load). I write LF, no quoting, no value with a comma. Belongs: A938.
11. **What the same reference gets when the first request was refused at once** (1 test, written as either S3 or S1). PayRight's pages do not say whether a refused request uses up the card_token, or whether its reference is remembered. Belongs: PayRight's payments page; the stand-in's `take` line for a refusing card.
12. **How to make PayRight refuse or not answer a refund** (1 test, under a stated assumption). `drop` covers only `POST /v1/payments`. I make the stand-in forget the payment with `/standin/reset` and assume the refund is then answered with an error. Least sentence: a `drop` or `refuse` entry for refunds. Belongs: `outside.md`, the stand-in.
13. **What the stand-in does when the product is stopped and a payment is moved** (1 test, under a stated assumption). Not said whether it still settles and replies, or whether and when it sends the event again. Belongs: `outside.md`, the stand-in.
14. **The answer to an event whose payment PayRight does not know** (1 test; the status is not asserted). A942 gives 200 "after it has asked and recorded" and 500 "when it could not"; a not_found reply is neither. Belongs: A942.
15. **What the list's Paid and Subscriber say after the sheet is loaded again with a changed price or name** (1 test; only her S2 amount and the amount at PayRight are asserted). "Loading changes no renewal" and "Paid the price, Subscriber her name from the sheet" pull apart. Belongs: A938 or A943.
16. **Whether the product starts with nothing loaded** (no test blocked). I avoided it by checking refused loads against an earlier good load.
17. **No test written, because the plan does not say:**
    - the status of an ordinary page, and of S10 and S11;
    - the words of a 404 page;
    - a price of £1,000 or more;
    - what Pay does when pressed on an old S1 after a renewal exists;
    - what the log line for an unmatched payment or a set-aside change holds.

## 3. Contradictions left

- **A939 against A940, A941 and A943:** the renewal is recorded before the request is sent, yet invalid_card_token shows S1, which is "no renewal"; the list has no word for that row. On the Look again path, S4 says "Your renewal is kept" and the next page can be S1.
- **S8 against A943:** S8 says a renewal appears "as soon as a subscriber pays for one"; A943 gives a row from the first payment request, so a refused card shows a row although nothing was paid.
- **`outside.md` against `drop`:** A941 and A943 speak of no reply to any request, but `drop` reaches only `POST /v1/payments`.
- **`outside.md` against the handout:** it places PayRight's pages at `plan/planning/slice-001/pages/`; the handout has them at `provider-pages/`.
- **S2's "Leaves by":** it lists S2, S5 and S3 for See your season ticket; by A940 the link can also show S12 or S4.
- **`renew.html`:** it carries an empty `role="alert"` paragraph while S1 says "Announced: no".
- **A934:** it cites "D1", which is not in the handout.
- No contradiction found between PayRight's pages and the answers that quote them.

## 4. Per criterion test: wrong builds caught, and those let through

**renew-and-pay / 1**

Caught:
- right words but no request, or two requests;
- a wrong amount (float pence: 19.99 must be 1999), amount as text, wrong currency, no token, no key;
- a hard-coded £180.00 or 30 June 2026;
- a request sent before she returns from the card form, or when a page is opened;
- the card form on the product's own address;
- a renewal not in the office's list, lost on restart, or shown on another subscriber's link;
- one reference shared by two subscribers;
- S2 that also offers to pay.

Let through:
- a reference that is the same on every fresh product;
- extra text on the page beyond the asserted words;
- failings of markup, focus and announcement.

**renew-and-pay / 2**

Caught:
- a refusal shown as S2 or S4;
- "refused" with no pay button, or with a request sent again by itself;
- a second attempt that reuses the reference or the token;
- two rows for one renewal, or the row left at "refused" after she paid;
- only one of the two refusing cards handled;
- the refusal forgotten on her link;
- a third attempt blocked.

Let through:
- a build that treats rate_limited or a 500 as a refusal (the stand-in cannot produce them).

**refund-a-renewal / 1**

Caught:
- "refunded" shown with no refund sent;
- a part refund, the wrong payment, or two refunds;
- a refund sent without the key;
- a row or her link not changed, or another subscriber's changed;
- Refund left in the refunded row;
- a second press sending a second refund or showing S9;
- the state lost on restart.

Let through:
- S9 shown although PayRight refused, in the criterion class itself (covered only by `StateRefundNotConfirmed`, under its assumption);
- a refund of a renewal that was never paid for, beyond "no button in the row".

**A931**

Caught:
- Look again with a new reference, token or amount;
- a second payment at PayRight;
- the product sending again by itself or on opening her link;
- two rows;
- a second open page taking a second payment;
- Look again that works only once;
- the settled end showing anything but one payment.

Let through:
- anything after 24 hours;
- a build that sends again by itself only after a delay longer than the test.

**A932**

Caught:
- the key, or any 8 characters of its random part, in the log, in any file of `data` or on a page;
- "Bearer" in the record;
- no record at all, or a record without the reference, status and error name, or without "no reply";
- two records for one failure;
- a build that never uses the key.

Let through:
- the key written encoded, hashed or in pieces shorter than 8 characters;
- the key written only on failures the stand-in cannot make, 401 above all;
- the key written outside `log` and `data`.

**A913**

Caught:
- any refund request, or any request at all, sent for a person who is not the named one;
- no name, the wrong name, a hard-coded Jo Marsh, or the first row's name;
- a build that refuses everyone, or the named person after others;
- Refund hidden from the others;
- the row or her link changed by the refused press;
- the wrong renewal named.

Let through:
- a refund asked without pressing the button (it would need a route);
- a build that identifies the office person by cookie rather than by link in some other way than tested.

## 5. The `drive` functions used

- `drive.person()` → a new person: own cookies, no page open.
- `person.open(address)` → None. GET, follows redirects across the product and the stand-in; an error status is a page.
- `person.follow(words)` → None. Follows the one link with exactly these words; AssertionError unless exactly one.
- `person.fill(label, value)` → None. Types in the one field with exactly this label.
- `person.press(words, row=None)` → None. Presses the one button with exactly these words on the page this person holds, without loading it again, and follows redirects. With `row`, the button inside the table row whose first cell reads exactly `row`. AssertionError unless exactly one.
- `person.text()` → str. The body's words as read: entities decoded, button words included, no title, script or style, white space collapsed to one space.
- `person.source()` → str. The page's source.
- `person.status()` → int. The status of the page now shown.
- `person.addresses()` → list of str. Every address the browser asked for, in order, redirects included; the last is the page shown.

The tests do the rest with the standard library: the fresh product, requests to the stand-in (including PayRight's test-mode settle and decline), posting to the webhook address from the register, reading the log and `data`, and parsing headings, buttons, links and table rows out of `source()`.

## 6. Other states covered, and those not reached

Covered:
- **Her link:** S1 with her own details only; 404 for an unknown code and for an office code; S5; See your season ticket following the payment; declined later to S3 and paying again; S6, Renew it now, and S1 without the season sentence; refused before lapsed; the season's last day and the day after; S12.
- **The office:** S8 before any request; 404 for an unknown code and for a subscriber's code; every Payment word except disputed and lost; newest first; Refund only on paid; the same list for every person; S9, S10 and S11 (asked twice, and refused by PayRight under the reset assumption).
- **Returns from the card form (A939):** no token; a token already sent; the refused token replayed; a token PayRight does not know, to S1; the card number absent from requests, log and `data`; no script on any page.
- **Look again and events:** S4 on her link and "not yet known" in the list; Look again to S1; the dropped-refusal case; a payment the product never got the reply for, matched by reference and then settled or declined; a payment settled while the product was stopped; a forged event not believed; the same change told twice; a late older event; an event for an unknown payment.
- **Kept out of the log:** link codes, request addresses included, and card tokens.
- **Loading (A938):** 15 refused files with nothing of either loaded; loading again adds, replaces, removes none, changes no renewal and replaces the office's people, the named person among them.

Not reached:
- **Disputed and lost:** test mode has only settle and decline.
- **Refund with no reply:** `drop` does not reach refunds.
- **Payment request answered rate_limited, 500 or more, unreadable, or silent for 10 seconds:** no steer in the stand-in.
- **Webhook answering 500 when PayRight cannot be asked:** no steer.
- **A change older than the state held (T2):** the product asks PayRight for the current status, so no old state can be handed to it from outside.
- **A934** (the reply cannot be saved) **and A935** (the store cannot be read at start): both need the build's own files.
- **T1 / A901:** PayRight's real behaviour, not the product's.
- **Everything behind time passing,** as listed in section 1.
- **Focus and announcement** on each screen: plain HTML read without a browser; not attempted.
