# The playhouse: the build's fixture

A small made-up product, one slice planned: a subscriber renews their
season ticket and pays by card, and the office can give the money
back. The build's own tests begin from it (`build/test_planned.py`,
`build/test_build.py`). The places, the reference build, the held-out
tests and the stand-in that the build in steps was tried on were taken
out with it on 2026-12-26 (`DECISIONS.md`, 161); git keeps them.

| What | Where | Made how |
|---|---|---|
| The plan's documents, the fixture's own copy, laid out as the project a build would find (`planning/` and the `.gitignore` the stack asks for) | `plan/` | taken once from the made-up plan planning's cases share, by `take_plan.py`, and frozen apart from it. Its stack's table of checks written again by hand, 2026-12-12, for decision 108 (a row each for the eight kinds added, the numbers read one by one, each row what the reference build's settings and `check.sh` run, or `not picked:` with why), and the stack, readiness and plan drawn again by their own commands. Its security reading's row changed by hand, 2026-12-13, to leave an assert in the tests' files out (`--per-file-ignores "tests/*:S101"`: a test asserts by its nature, and every one was a finding at the slice's end), and the three drawn again the same way. Its row of test timeouts and order changed by hand the same day to `not picked:` (`mends/stack-test-timeouts.md`): it said `a test 5 seconds` held by `the runner's own`, and unittest has no limit on a test's time, so neither the reference's `check.sh` nor its settings held it; the three drawn again the same way |
| How that copy was taken | `take_plan.py` | kept as the record; not run again. Running it after planning's cases have moved gives another plan, and that is a change to the fixture |
| That the copy passes planning's own checks | `test_plan.py` | every stage's command is asked what is left to do in it, and none says anything; each mockup holds its screen's exact words; each quoted fact is on its page; run on every push |
| What was put into the plan | `mends/` | joined from two menders working apart; `stack-test-timeouts.md`, the row of test timeouts and order, put in by hand after (above) |

## What the fixture's copy of the plan says that planning's does not

Planning's made-up plan was made to try planning's stages on: 220 of
its 229 answers are a stock line, and nobody had built from it. A
first test writer, handed its criteria and screens alone, reached 2 of
its 6 criteria and listed 18 things it does not say and 12 places it
contradicts itself (`held-out/FIRST-READING.md`). Two menders then
worked apart on that list; they agreed on every large choice, and the
mend in `mends/` is the second's with two things of the first's (the
season written as its last day; test card numbers that copy no real
provider's). `take_plan.py` applies it and every stage's own command
draws the result.

| Where | What the mend says |
|---|---|
| A936, A937 | a subscriber, and each person of the office, is known by a link of their own with a code in it. No page signs anyone in; a code not known is answered as not found |
| A938 | the product starts from two files of named columns loaded by one command, run while the product is stopped; what each column holds; what a refused load does |
| A939 | the card number is typed on the provider's own card form, never on a page of the product; no page loads a script |
| A940 | what her link shows in each state her season ticket can be in |
| A941 | a refusal at once, no reply (10 seconds), and what Look again does; nothing is sent again after 24 hours, which is why "you will not be charged twice" holds |
| A942 | the product learns of a change by the provider's event, believes only the payment's id in it, and asks the provider before changing anything |
| A943 | the office's list, its words for each state of a payment, and a refund: offered only beside a paid one |
| A944 | a season ticket's season is its last day; today is the machine's date; how a day and an amount are written |
| A931, A932, A934 | written again: a reference an attempt; the record of a failed request is a line of the log; no payment is ever without a renewal |
| the screens | every heading and exact word as a `Says`; the card field gone; two states added (a refund not confirmed, her renewal refunded); names in the mockups are the criteria's |
| the provider's pages | the card form, the event's form, the reply to a refund, a refusal at once beside one that comes later, and a test mode with card numbers; ten facts quoted from them in the research |
