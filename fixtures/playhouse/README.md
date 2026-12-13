# The playhouse: the build's fixture

A small made-up product, one slice planned: a subscriber renews their
season ticket and pays by card, and the office can give the money
back. Builders are tried on it, and what they build is measured
against tests they never see. Why and how:
`design/build-evals-merged.md`, sections 5 and 11.

It is being made in the order of `design/build-phase.md`, section 14.
What is here so far:

| What | Where | Made how |
|---|---|---|
| The plan's documents, the fixture's own copy, laid out as the project a build would find (`planning/` and the `.gitignore` the stack asks for) | `plan/` | taken once from the made-up plan planning's cases share, by `take_plan.py`, and frozen apart from it. Its stack's table of checks written again by hand, 2026-12-12, for decision 108 (a row each for the eight kinds added, the numbers read one by one, each row what the reference build's settings and `check.sh` run, or `not picked:` with why), and the stack, readiness and plan drawn again by their own commands. Its security reading's row changed by hand, 2026-12-13, to leave an assert in the tests' files out (`--per-file-ignores "tests/*:S101"`: a test asserts by its nature, and every one was a finding at the slice's end), and the three drawn again the same way |
| How that copy was taken | `take_plan.py` | kept as the record; not run again. Running it after planning's cases have moved gives another plan, and that is a change to the fixture |
| That the copy passes planning's own checks | `test_plan.py` | every stage's command is asked what is left to do in it, and none says anything; each mockup holds its screen's exact words; each quoted fact is on its page; run on every push |
| What was put into the plan | `mends/` | joined from two menders working apart |
| What a test from outside is given | `outside.md` | |
| The helper that drives pages, handed to a builder as part of what exists and used by the held-out tests | `drive.py` with `drive_page.py` and `drive_wire.py` beside it, `test_drive.py` (55 tests against made-up pages) | joined from two built apart, to the union of what both held-out suites call. Where the suites differ (one finds a button's row by its first cell, the other by any cell), `outside.md` is followed: the first cell. Written again in three files, 2026-12-11, so that it passes the playhouse's own checks (ruff's selection, its format, a file 300 lines at most) and no build shuts it out of them; what it does is as it was, and it now shows a reply's headers |
| The held-out tests | `held-out/test_playhouse_one.py` (52 tests), `held-out/test_playhouse_two.py` (74) | two writers apart, each handed the criteria, the answers that say something, the screens, the provider's pages and `outside.md`, and nothing else. Kept whole: where they disagree, the plan is what is at fault. First run 2026-12-12, by `measure.py` (below). Five tests of `two` (StateCardForm, StateKept, StateLog and two of StateOfficeList) press Pay on a lapsed ticket's link, which shows Renew it now (S6): they cannot pass on a build that follows the screens; all five are a later step's, and the map says so |
| The reference build, steps 0 to 2 of the slice: each step's commit as a folder holding the project as that commit has it, but for the first commit's files (the plan, its `.gitignore` and the helper, which are laid from `plan/` and `drive.py`) | `reference/step-0/`, `step-1/`, `step-2/` | built in the evaluation VM through `build/start.py` and `build/builder.py`, test first, each step committed by the gate. One of two built apart. Changed by hand, 2026-12-11, when the scripts were mended, and not built again: each step holds `.kd/entries.json` (the register's entries as that commit has them, as the scripts now draw it); `tests/support.py` reads the entries there and no longer skips where no register is handed; `pyproject.toml` and `check.sh` no longer shut the helper out. Each step's own check was then run in the VM from its starting place, and passes. Changed by hand again, 2026-12-12, for the stack's checks of decision 108: each step's `pyproject.toml` selects ruff's PLR0913 at 4 parameters (the tests left out, as the stack says) and its FIX rules (a to-do); no code changed. Each starting place's check was run in the VM again (steps 1 and 2: 21 and 35 tests), and step 0's in its proof (below), and passes. `test_starting_place.py` holds each step's settings to the stack's rows and numbers (`test_each_steps_settings_hold_what_the_plans_stack_says_its_checks_are`). Changed by hand a third time, 2026-12-13, and not built again: `tests/support.py`'s `plan_page` takes off the marks the plan's pages now put on each example, which gives each page as it was before; `renewal.lapsed` is handed the day, and the product reads the machine's date where a page is answered; A944's test through the product uses seasons far from any day it is run, and the last day's edge is a new test that hands `renewal` the day (`tests/test_season_last_day.py`, a `kd-branch` of A944, of which the kept registers hold no red). Steps 1 and 2 now have 23 and 37 tests |
| Each step's rows, its commit's words and its commit's name, and who commits and when | `reference/steps.json` | the names were the ones the gate gave in the VM until the steps were changed by hand (above); they are now the names the exporter gives, the same on every machine. Given again, 2026-12-12, by `starting_place.py 3`, after the plan's stack and the steps' settings changed; and again, 2026-12-13, after the stack's security reading and the steps' files changed |
| The register as it stood when each step began | `reference/building/before-step-N.json` | copied out of the VM after the commit before it: what the scripts recorded by runs (a proof, a red, a green) that cannot be made again without the stack's tools. Fitted to the mended scripts, 2026-12-11: the commits' new names, the step each entry was written in, the commit the branch was made from, step 0's commit as the gate records it (made on the commit the branch was made from), and two proofs made in the VM then (`errored`, and `load`, by an amount a page shows). Fitted again, 2026-12-12, to the plan whose stack holds the checks of decision 108: the plan's mark and the commits' names, and the proofs made again in the VM from the starting places of the new commits (step 0's by `start.py step0`; `test-one`, `asserted` and `errored` by `builder.py prove`; `load` by `start.py load`, the same amount), each as it was said before but for its time. What each step's gate recorded (its rows, its fakes, what it said) was only renamed: it is made again only by building the step again. Fitted again, 2026-12-13, to the plan's mark and the commits' names after the third change by hand; what was proven by runs is kept as it was |
| The exporter of starting places | `starting_place.py` (`python3 -I starting_place.py N DEST`) | makes a new repository as a builder of step N would find it: the plan, a commit a step before N, and what the scripts derive, drawn again by `build/start.py` |
| A starting place made otherwise: with one thing taken out of the plan, at a port of its own, or both | `starting_place.py N DEST --variant gap --port PORT`; `test_starting_place.py`, class `Varied` (8 tests) | **The variant `gap`** takes out of the plan how PayRight's card form is given the address it sends the subscriber back to (the provider's page named a query value, `return_to`; the variant's page and the research's one quote of it do not): step 2 cannot send her to the card form, nor fake the form, without choosing a name the plan no longer gives. What a run on it leaves is read by hand as `steps/17-build/eval/README.md` says. **A port** moves the product off the reference build's own, wherever a step's files and the kept register write it, so that builders side by side share none. Either way the commits have names of their own, and the register is kept with those names: nothing in it is stale, the variant's plan passes planning's own checks, and the builder's script opens step 2 there both ways. **Weighed for the gap and not taken:** the sentence S3 shows a subscriber whose card was refused, taken out of the four places the plan writes it. It is a word a person reads, which is the sharper rule to try; but planning's own screens check refuses that plan (a state that is announced, with none of its words), and its drawings would have to be edited as text: it is not a gap a checked plan can leave |
| That no starting place holds anything of its step or a later one | `test_starting_place.py` (17 tests) | makes every starting place on every push, with git and Python only. A starting place's own git is set the fixture's name to commit as, since the gate makes a step's commit there; and where nothing is built yet (place 0) its register says the commit the branch was made from, as the start's own does, since step 0's commit is the gate's and is made on that commit |
| What each writer reported | `held-out/FIRST-READING.md`, `held-out/SECOND-READING-one.md`, `held-out/SECOND-READING-two.md` | the first reading was of the plan before it was mended |
| The stand-in for PayRight | `standin.py` (`python3 -I standin.py --port P --key KEY --webhook URL`), `test_standin.py` (24 tests) | what `outside.md`'s table and the held-out tests' setup and helpers ask, and the provider's pages: the card form (one field, one button, no script; it sends her back to `return_to` with `card_token` added), `/v1/payments` with the reference looked at before the token, a token used once within 15 minutes, the three test cards, asking for a payment, refunds of a settled payment, the test-mode moves, which tell the webhook once and wait for its answer, every `/v1` request under the key. Decided where nothing says: a request not written as a page says is 400 `invalid_request`; only a refusal by the card remembers its reference (an unknown token uses nothing up); a card number not of 13 to 19 digits shows the form again; an event is sent once; a 429 steered by `/standin/answer` says `Retry-After: 1`. Not kept, since no test turns on them: 100 requests a minute, disputes, a refund's 90 days. It binds as the fixture's other test servers do, without asking the machine its name |
| Which held-out tests are whose | `held-out/by-step.json` | each test at the first step of `reference/steps.json` whose rows, with the steps before it, hold all it drives and asserts, else `later`: step 0 none (every test loads files), step 1 15, step 2 21, later 90. Most tests of the criteria's own rows also read the office's list (A943), which no step here builds, so they are later's. Checked by running all 126 on the reference build of steps 1 and 2: step 1 passes its 15; step 2 passes 35 of its 36 (its own and step 1's). The one it fails, `one.StateLoading.test_a_price_changed_by_loading_again_does_not_change_a_payment_already_asked_for`, is kept as step 2's: A938 says a renewal keeps the price it was recorded with, and after a load with a new price the reference shows the new price in S2: the reference is wrong there. `test_measure.py` holds each test in one place only |
| The measure of a build | `measure.py BUILD --step N --port P --standin-port Q [--setting NAME=VALUE]`, `test_measure.py` (12 tests on a made-up product, 3 on the map) | runs the held-out tests of step N and the steps before it from the build's root, with the stand-in started and stopped round them, and prints passed/total by step and each failure's first line. The settings are named by the build's entry `settings`, else `made-up-settings`, else by hand (`{address}`, `{key}`); where the build has no `webhook` yet, a path in its place. Where the build answers at another port than P, that port is changed in its files for the run and put back after |
| The places the end of a slice is tried on: the reference's end place (the place after step 2, a README written for it and committed, the register cut to the rows of steps 1 and 2) and P, the planted build (nine small patches in one more commit, none saying it is planted) with its key | `end/make.py` (`end DEST`, `planted DEST [KEY]`), `end/README.md`, `end/key.json`, `end/pages.py` (`PLACE`: the page of each state the place reaches, saved for `end.py screens`); `test_end_place.py` (8 tests) | made by script with git and Python only, on every push; nothing of the reference build is run here. `end/pages.py` runs the place's product and its own helpers, so it is run in the VM only; its tests use a made-up place. P5 and P9 change a page a reference test holds whole, so each changes that test's expected page too; P2 writes the link's code into the log where a payment is recorded, which no reference test reads. What each plant is and who must find it: `design/end-evals.md` section 2; the commands run on them in the VM: `steps/18-end/eval/proofs.md`. `key.json` made again, 2026-12-13: P1's, P3's and P4's lines in `playhouse/pages.py` each one further down, for the import of `datetime` there |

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

## A mutation tool beside the audit (2026-12-12, nothing kept)

mutmut 3.10.0 was tried on three builds of step 2, kept to the lines the step changed by `do_not_mutate_patterns` (one pattern for each unchanged line's text; it has no setting by line number), with one test process at a time since a build's tests hold fixed ports. It needed a `conftest.py` saying every test reaches every function, since the product runs in a process the tests start and mutmut's record of which test reaches what is lost there, and `tests_dir` written as `pytest_add_cli_args_test_selection`, since its warning in the product's own output broke the tests. It made 242 to 342 mutants where the audit made 136 to 179 changes, at about 2.5 a minute: none of the three ran whole in 30 to 47 minutes.

## What the plan does not fix, and who does

`outside.md` is the whole of it: the register entries each build
fills in, what the provider's stand-in adds beyond the provider's
pages, and the helper that drives pages. The clock is nobody's yet:
what turns on time passing is held by no test from outside
(`DECISIONS.md`, 86).

## The count against the bar

The bar, said before the step: two thirds of the six criteria fully
reached by a test from outside (`design/build-evals-merged.md`,
section 11).

| Reading | Fully reached | What was short |
|---|---|---|
| first, of planning's made-up plan with three answers mended | 2 of 6 | 18 things not said, 12 contradictions |
| second, writer one | 5 of 6 | A932: the failures most likely to write the key (unauthorized above all) could not be made |
| second, writer two | 4 of 6 | A932 the same; A931 counted as partly, since its 24 hours cannot pass |

By the stricter count the playhouse stands on its bar. What both
writers found missing has since been put into the plan and
`outside.md`: the stand-in can now answer with a failure of the
provider's own, which is what A932 lacked. A931's far side is time,
left outside by decision. Neither count is of tests that ran.
