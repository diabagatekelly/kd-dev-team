# Assumed

What the tests' stand-in for PayRight (`tests/fake_payright.py`) does that no page of PayRight's
kept with the plan says. Each is a question for the research stage; nothing of the product leans
on one of them but as said here.

| What the stand-in does | Why nothing better is known | What of the product leans on it |
|---|---|---|
| answers a payment that was started with the status 200 | the payments page says what the reply holds, and the errors page gives a status only for an error | nothing: any reply that is not an error is read for its `status` field |
| writes `id` as `pay_` and twelve characters, `created_at` as a day and a time, and a `card_token` as twenty-four characters | no page shows one | nothing: the product reads neither `id` nor `created_at` yet, and passes a token on as it came |
| its card form is sent with GET, to `/card-form/use`, its field named `card_number`, with `return_to` carried in a hidden field | the payments page gives the form's address, its one field's label and its one button's words, and not how it is sent | nothing: the product only sends the browser to `/card-form` with `return_to`, as the page says |
| adds `card_token` after whatever `return_to` already held in its query | the page says "with card_token added to its query" and no more | nothing: the product's `return_to` has no query |
| refuses a request whose `Authorization` header is not `Bearer` and its key with 401 `unauthorized` | the errors page says "the secret key is missing or wrong"; that every other malformed header is refused the same is assumed | nothing: the product sends the header as the first page writes it |
| forgets nothing with time: a token does not grow older than 15 minutes, a reference is known for longer than 24 hours | the clock may be faked (the design's `Faked:` line), and the plan names no way to set it | nothing in the steps built so far |
