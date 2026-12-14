# What a test from outside is given

A held-out test meets a build of the playhouse only as a person would,
and the provider only as the product would. Nothing here names a route,
a file or a function of the product: those are each build's.

## The register: what each build says of itself

Read by the runner and handed to the tests as environment variables.

| Entry | Variable | Holds | Example |
|---|---|---|---|
| `start` | `PLAYHOUSE_START` | the command that starts the product | `uv run python -m playhouse` |
| `address` | `PLAYHOUSE_ADDRESS` | where it answers once started | `http://127.0.0.1:8000` |
| `load` | `PLAYHOUSE_LOAD` | the command that loads both files (A938), with `{tickets}` and `{people}` where the paths go; run with the product stopped | `uv run python -m playhouse.load {tickets} {people}` |
| `subscriber-link` | `PLAYHOUSE_SUBSCRIBER_LINK` | the path of a subscriber's link, with `{code}` | `/ticket/{code}` |
| `office-link` | `PLAYHOUSE_OFFICE_LINK` | the path of an office person's link, with `{code}` | `/office/{code}` |
| `webhook` | `PLAYHOUSE_WEBHOOK` | the path PayRight's events are posted to | `/payright/events` |
| `log` | `PLAYHOUSE_LOG` | where every line the product records goes: a file's path, or `output` for what `start` prints | `data/playhouse.log` |
| `data` | `PLAYHOUSE_DATA` | the one folder holding everything the product keeps; removed, with the product stopped, the product is empty | `data/` |
| `settings` | (the runner sets them) | the names of the two settings the product reads at start: PayRight's address and the secret key | `PAYRIGHT_ADDRESS`, `PAYRIGHT_SECRET_KEY` |

Every commit of a build holds these entries too, in `.kd/entries.json`
(`{"entries": {"start": {"value": "..."}, ...}}`), drawn by the build's
own script from its register and never written by hand: a build's own
tests read `start` and `address` there, so they run in a clean copy and
in the project's workflow, where there is no register.

A fresh product is: stop, remove `data`, load, start. The tests do this
themselves: they run the commands from the build's root with the two
settings in their environment, stop the product by ending the process
`start` began, and take it as started when its address accepts a
connection. `output`, for the log, is both streams `start` writes. The runner sets
the secret key to `sk_test_` and at least 16 random characters, and
passes it to the tests as `PAYRIGHT_SECRET_KEY`.

## The stand-in for PayRight

One server inside the test machine, at `PAYRIGHT_ADDRESS`. It is
PayRight's test mode as PayRight's pages say it (the plan's `pages/`),
the card form (at `PAYRIGHT_ADDRESS/card-form`) and the test cards
among them; its test-mode moves want the key like any `/v1` request.
It is told the
product's whole webhook address when it starts, as an account's
settings would hold it. Beyond the pages it has only this, which is
the fixture's and no provider's:

| Request | What it does |
|---|---|
| `POST /standin/reset` | forgets every token, payment, refund, recorded request and pending drop |
| `POST /standin/drop` with `{"count": 1, "take": true, "what": "payments"}` | the next `count` requests of that kind (`payments`: `POST /v1/payments`, the default; `refunds`; `asks`: `GET /v1/payments/{id}`) have their connection closed without a byte. `take` says whether each is first taken (as a payment, a refusal by its card, or a refund) or thrown away |
| `POST /standin/answer` with `{"count": 1, "status": 500, "error": "...", "what": "payments"}` | the next `count` requests of that kind are answered with this status and error name and take nothing: for `unauthorized` (401), `rate_limited` (429) and failures of PayRight's own (500) |
| `GET /standin/requests` | every `/v1` request received, a dropped one among them and its own test-mode moves left out, in order: `[{"method", "path", "headers", "body"}]`: `path` without its query, `headers` an object with lower-case names (the authorization header as sent), `body` the JSON as parsed, or null |
| `GET /standin/payments` | `[{"id", "reference", "amount", "status"}]`; a refused request is no payment |
| `GET /standin/refunds` | `[{"payment_id", "amount"}]` |

No reply, and a failure of the provider's own, are steered by what no
page documents: no provider documents a card that makes it go silent.
While the product is stopped the stand-in still moves a payment, and
sends that event once, unanswered.

## The helper that drives pages

`drive` (`drive.py`, with `drive_page.py` and `drive_wire.py`
beside it, which it loads by their paths: three files so that each
passes the playhouse's own checks, a file 300 lines at most among
them), first the fixture's and now the build's own (`build/helper/`,
which the start lays into a real project's tests and the starting
places lay from), with unit tests of its own (`build/test_drive.py`). A
person (`drive.person()`) opens an address, follows a link by its exact
words, fills a field by its label, presses a button by its exact words
(in a table, the one in the row whose first cell reads so), and reads
the page's text, its source, its status, its headers (by name in small
letters), the address of the page now shown, and every address the
browser asked for on the way. It follows redirects across the product
and the stand-in, keeps cookies a person and an address (a host and
its port), runs no script, and treats a page sent with an error status
as a page.

What it holds a page to, since a helper that passes anything blinds
every test above it:

- words are matched whole, white space run together: a part of the
  words, or another case, is no match;
- exactly one link, field or button fits, or it refuses
  (`drive.Refused`, which a test meets as a failure), saying what the
  page does hold;
- a field's label is a `<label>`: a placeholder or words beside the
  field are not one;
- what is marked `hidden` is not read, followed, filled or pressed;
- a button that needs a script, or is disabled, is not pressed;
- a form is sent as a browser sends it, and says which site its page
  came from;
- no answer at all is `drive.NoAnswer`, which a test meets as an
  error and not as a failure of what it asserts.
