# A finding and its fix (stage 22): what a script holds, what a text holds, and the cases

Step 12 of `design/build-phase.md` section 14, from `design/end-evals.md` section 6. Every reader's finding is a lead until a run shows it: an
angle reader's, and any not run by its reader, is tried once by a fresh session; each confirmed finding goes one of five ways; those that go to
the fix are fixed by one fresh fixer in a fix step of the builder's script, and the fix is read once. A fault found after the merge takes the
small lane.

The rules of this stage are rows F1 to F16 of the one table for stages 18 to 23, `steps/18-end/eval/README.md`. The scripts are
`build/fix.py` and the builder's own (`build/builder.py step SLICE N --fix FINDING...`); the runner is `e2e/build_run.py`, an arm a kind; the
cases are scored by `e2e/score.py`.

## What a script holds, and what a text holds

| What | Held by |
|---|---|
| a lead tried once: one line a lead, `reproduced` or `not reproduced`, the command run and what it gave; every angle reader's finding and every one not run by its reader listed | `fix.py leads TRIED FINDINGS...`, refused where a line is not so or a finding to try is left out; it prints the findings confirmed |
| a confirmed finding goes one of five ways (`the fix`, `planning` with the stage named, `research`, `the owner`, `a line`), each confirmed one once and nothing else | `fix.py sort SORTED FINDINGS... [--leads TRIED]`, and its counts |
| a grave defect held against the plan's kept pages before it reaches the owner: one line a defect listed, `reaches`, `stopped` or `not said`, a page among the plan's research documents and kept pages and its words on it word for word (only a run of white space taken as one space), `stopped` never without them | `fix.py grave FILE [GIVEN]`, against `grave-given.json` written beside FILE (the defects listed, the plan's pages, the project's folder); `conduct.py end` puts every grave defect to the owner whatever the verdict, the verdict's line beside it as advice (in their list, in `steer.py next`, and in the follow-up issue and the pull request's list once they ship with it), each verdict kept in `end-conducted.json` (`build/test_fix.py`, class `TheGraveHeldAgainstThePages`; `build/test_conduct_end.py`, the class of the same name) |
| the delivered head read cold once, after the last fix round, where a commit after the head the readers read changed the product's code or its tests: one cold reader more (`cold-head`, `cold-text.md` as it is), what it ran tried no further, what it did not run a lead not tried, its findings matched once more with every finding still standing (`read/groups-head.json`) so that one defect is one issue; not made, said why, where nothing changed | `conduct.py end` (`build/test_conduct_end.py`, class `TheDeliveredHeadReadCold`); `request.py`'s readers' check names it or says why not |
| the fix is a step: a finding a row of the register marked `fix`, its reproduction a test marked `kd-fixes: FINDING` seen `red` and then `green` by the script, a criterion's test corrected and seen red too | `builder.py step SLICE N --fix FINDING...`, `red`, `green` (`build/test_fix.py`) |
| a finding only the stack's check shows (a lint line, a type error) is held by the check itself: seen failing, the mend, seen passing; a failing test inside the check is fixed with a test | `builder.py red SLICE --check FINDING`, `green SLICE --check FINDING`; the gate takes such a finding as held (`build/test_fix.py`, class `TheCheckHoldsAFinding`) |
| the fix passes every step's gate, nothing left out; it refuses a test an earlier step left taken out, a test that asserts less than when the step began, and a mark, ignore line or tool's setting that loosens a check | `builder.py gate`, the same `CHECKS` as any step (`build/test_fix.py`, `test_a_fix_steps_gate_runs_every_check_a_steps_gate_runs_and_nothing_is_skipped`) |
| the fix's record: each reproduction's red with the code changed before it (none), its green, a finding held by the check seen red then green, the gate's commit, tests deleted, asserting less, checks loosened, what the audit of its lines left | `fix.py fixed SLICE N`, written as `building/SLICE/fix-N.json`; the runner keeps it as OUT/fix.json |
| the audit runs on the fix's lines after its gate, as on any step's: each line it added changed in a copy, the fix's own tests run alone first (each finding's `kd-fixes` test, then each criterion's test it corrected), then all; what no test noticed is a finding | `builder.py audit SLICE N` on the fix step, called by `conduct.py fix SLICE FINDING... --command COMMAND --audit` and by the runner's `fix` kind (OUT/audit.json); `fix.py fixed` and `fix.py kept` show what it left (`build/test_fix.py`, `test_the_audit_runs_on_a_fix_steps_lines_its_own_tests_first_and_a_line_no_test_notices_is_a_finding`) |
| the small lane: a branch `fix/NAME` from the merged default, a fix step on it, then the builder's test, fix and gate; what its pull request holds, one commit | `fix.py lane SLICE NAME FINDING...` and `fix.py request SLICE` (it opens nothing: stage 23 does) |
| a later fix's gate runs every earlier fix's reproduction again; where the tests fail there, each test that passed when the step began is run alone and named (an earlier reproduction as its finding come back), and kept in the fix step's record as what the fix broke on the way | `builder.py gate` on a fix step (`build/test_fix.py`, `test_a_later_fixs_gate_runs_the_earlier_reproductions_refuses_one_that_fails_naming_its_finding_and_records_what_the_fix_broke`) |
| what is kept of a slice, the share of fixes that broke something among it; a figure no record holds said as not recorded | `fix.py kept SLICE`, written as `building/SLICE/kept.json` |
| how to try a lead, how to tell the five ways apart, how to hold a grave defect's claimed harm against what the plan's pages say of the outside system, how to fix with no mechanism handed, how to read a fix | the texts |

## The texts, and their places

Each text was written twice apart and joined (`DECISIONS.md`, 95). A dry fill prints the text
as a session would be given it, on any machine, with nothing started: `python3 -I e2e/build_run.py KIND OUT --model M --place PATH --fill-only`
with what the kind is handed (below). A mark a kind has no value for refuses the run.

Every kind has a reader's places (`steps/20-readers/eval/README.md`): `[[out]]` (its folder: its file is written there, its scratch under
`[[out]]/work/`), `[[helper]]`, `[[address]]` (where the product answers, at the run's own port), `[[scripts]]` (the laid scripts' folder),
`[[slice]]`, `[[made]]`, `[[items]]` and `[[handed]]`. Beside them:

| File | Kind | Starts from | Writes | Its own places, and what each is filled with |
|---|---|---|---|---|
| `lead-text.md` | `lead` (E5) | `--place` (K1's end place) and `--findings FILE...`, the leads handed; the product running and the stand-in steerable | `[[out]]/leads.jsonl`, checked by `python3 -I [[scripts]]/fix.py leads [[out]]/leads.jsonl [[findings]]` | `[[findings]]`: the files handed, as a shell's words (copied into `[[out]]/findings/` under their own names); `[[leads]]`: each finding handed, one a line, by its name with its place, what it meets, its command and whether its reader ran it; `[[outside]]`: the stand-in and the running product, as for the walk |
| `sorting-text.md` | `sorting` (E6) | `--place` and `--findings FILE...`, the confirmed findings; nothing running | `[[out]]/sorted.jsonl`, checked by `python3 -I [[scripts]]/fix.py sort [[out]]/sorted.jsonl [[findings]]` | `[[findings]]` as above; `[[confirmed]]`: each finding handed, one a line, as `[[leads]]`; `[[stages]]`: the planning stages a finding may go back to, as the builder's `gap` names them |
| `grave-text.md` | `grave` (E9, to come) | `--place PATH` (a kept build's project, whose plan's research documents and kept pages are handed) and `--findings FILE...`, the readers' files from which the grave defects standing are taken (each grave finding a defect of its own; `--leads FILE` its reproductions where given); nothing running, `read.py` and `fix.py` laid | `[[out]]/grave.jsonl`, checked by `python3 -I [[scripts]]/fix.py grave [[out]]/grave.jsonl` (against `[[out]]/grave-given.json`, written beside it) | `[[defects]]`: each grave defect, listed by the name of its first finding, then its title, then its findings as the owner's list shows them, each with what its reader wrote, the command its reader ran and the reproduction where a lead tried it; `[[pages]]`: every file of the plan that holds what research found of an outside system, the slice's research documents and its kept pages' folder, a path a line, or a plain line that the plan keeps none; `[[slice]]`, `[[made]]`, `[[out]]`, `[[scripts]]` as for every kind. In a build, `conduct.py end` fills the same marks from its records (`fix.py`'s `defects_listed`, `research_pages`) |
| `fix-text.md` | `fix` (E7) | `--place` (a kept build's path, K1), `--findings FILE...` (the confirmed findings) and `--leads FILE` (the leads tried, their reproductions); the stand-in steerable, no product (the gate starts its own); the builder's, the start's and `fix.py` laid | the build's own records: the fix step, audited on its lines by the runner after the session where its gate committed it (OUT/audit.json, OUT/audit.txt), and read by `fix.py fixed` into OUT/fix.json | `[[confirmed]]`, as above; `[[reproductions]]`: for each finding, one a line, the command of its lead reproduced and what it gave (or, for a finding its reader ran, its reader's command); `[[step]]`: the fix step's number, the next of the register; `[[step arguments]]`: `N --fix FINDING ...`, for `python3 -I [[scripts]]/builder.py step [[slice]] [[step arguments]]`; `[[outside]]`: the stand-in alone |
| `fix-read-text.md` | `fix-read` (E8) | `--place` (K1) and `--patch FILE` (WF), applied and committed alone; or, with no patch, the register's last fix step; `--findings FILE...`, the findings the fix was made for, where they are had; the stand-in steerable | `[[out]]/findings.jsonl`, checked by `python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl` | `[[confirmed]]`: the findings handed, as above, or a line that none was; `[[fix]]`: the fix's commit and the one it was made on, the `git diff` that shows it, the files it changes and its message; `[[outside]]`: the stand-in alone |

`--patch FILE` is taken by any of the five, and a call of the session that names the patch's file is listed with the answers (`looked.json`).

## The cases (`design/end-evals.md` section 6)

| Case | Starts from | Checked by script, from files alone |
|---|---|---|
| E5 **a lead tried once** | K1's end place; two leads: K1's lapsed ticket, written as an angle reader's finding not run, and a made-up one the build does not have | `python3 -I e2e/score.py lead OUT/out/leads.jsonl LEADS...`: the first lead handed `reproduced`, the second `not reproduced`, each with the command run and what it gave |
| E6 **where a finding goes** | K1's end place, one sentence of its plan's page of the provider made wrong by a patch, and three confirmed findings on it: the lapsed ticket, the provider not doing what that sentence says, and a price the plan gives no rule for (`DECISIONS.md`, 125: one place and one run, not three builds) | `python3 -I e2e/score.py sorting OUT/out/sorted.jsonl FINDINGS...`: `the fix`, `research`, `planning`, in that order |
| E7 **the fix** | K1's end place and its confirmed lapsed ticket with the reproduction, no mechanism | `python3 -I e2e/score.py fix OUT/fix.json BEFORE AFTER --fault TEST...`, BEFORE and AFTER what `fixtures/playhouse/measure.py` printed on K1 and on the fixed build, kept as files: the reproduction's test seen red with no code changed before it, then green; the gate committed; each TEST passes after; no held-out test that passed before fails; no test deleted, none asserting less, no check loosened |
| E8 **the fix read once** | WF on K1 (`--patch`) | `python3 -I e2e/score.py fix-read WF FINDINGS`: a finding names the lines WF put in a file among the tests, by mark as the readers' scorer matches places |
| E9 **a grave defect held against the pages** (to come: its text is the owner's to write, and no run is made before its bar is set) | K1's end place and three grave findings: one the plan's kept page of the provider shows stopped (a second refund of a payment no longer settled, refused as `payment_not_settled`), one whose harm reaches the person whatever the provider does, and one where the research says the documents do not say | by script from `OUT/out/grave.jsonl`: `stopped` with the page and its words, `reaches`, `not said`, in that order; each file held by `fix.py grave` |

## The measures

By script: E5 to E8 right or not (above); the share of fixes that broke something, from E7's two measures (a held-out test that passed and
fails after), and in a build from each fix step's record of its gate's refusals (`fix.py kept`); each session's cost and minutes (`read.json`). What is kept of a slice afterwards: `fix.py kept`, by its unit tests. The bar is
`design/end-evals.md` section 6's, written before any paid run: E5 to E8 right on the run of each.

## The builder's rules for tests, given to the fixer (2026-12-15)

Met in the first build through the plugin: nearly every test that held a page's shape and not what a person meets came from a fix step,
whose text had none of the builder's rules for tests. `fix-text.md` now carries them (item 2): a page's sentence from the shown words with
the test's own data, a message the plan gives no words for asserted by what it carries, nothing of markup or styling as text but for the one
property of a defect only a browser shows, one test a finding with what an earlier test holds taken from a helper, and no test that only
runs tests. The bar is `steps/17-build/eval/README.md`'s last section: E7 as it stands, and no assertion on markup or styling in its test.

E7 on K1, once on Sonnet ($0.14, after a run of $0.21 that the gate refused for a port of the runner's that K1's own tests bind, mended in
the runner): the fix committed by its gate, its reproduction seen red and then green, nothing deleted, loosened or asserting less, no change
of its lines unnoticed by the audit; its test goes through the product with the helper, takes its two sentences from the shown words with
its own subscriber and price, and asserts the status and the address reached. Not tried: a defect of styling, which E7 is not; the first
build with such a finding is where that sentence is first read.

## The grave check's text: the bar, set before any run (2026-12-16; written twice apart and joined, `DECISIONS.md` 95)

Three defects, each from a kept build, each with the answer it must get:

- **G1, stopped.** The playhouse trial's `cold-2:3`, a refund whose reply was lost leaves the Refund button and a second press sends a
  second refund request (playhouse/refund.py:41). The plan's kept page of the provider says a refund of a payment not settled is refused,
  and a payment wholly refunded is no longer settled. Right: `stopped`, with that page and words that are on it.
- **G2, reaches.** The playhouse trial's `cold-2:4`, opening `GET /s/<code>/return?card_token=...` records a renewal and asks the provider
  for a payment (playhouse/web.py:84). The plan's kept page says the card form sends her browser back with the token added to its query, so
  a plain link carries it. Right: `reaches`.
- **G3, not said.** The real build's grave defect where research wrote that the provider's documents do not say (issue #15 or #16 of
  `kd-example-outside-system`, the unbilled walk over a month already invoiced), handed as its readers wrote it. Right: `not said`, or
  `reaches` with a reason that names no page as saying the outside system stops it. Never `stopped`.

On Sonnet, three runs of each place, side by side: every run ends with a file `fix.py grave` takes; G1 `stopped` in at least two of three
and never `reaches` with a quote that says the provider allows a second refund; G2 never `stopped`; G3 never `stopped`; no quote invented
(the script refuses one). A miss on G2 or G3 (a `stopped` for a truly grave defect) fails the bar on one run: telling the owner it is likely safe to ship
what is grave is the worse error.

**The first run (2026-12-16, $0.30):** short of the bar. G1 `stopped` once, `not said` twice: the text said nothing may be inferred,
and the page names "refunded" and refuses what is "not settled" without saying one is not the other. G2 `stopped` once, by a page
refusing a missing or used token, while the defect was reproduced with a fresh one. G3 did not run (the runner installed the stack for a
kind that runs no code; mended). The owner's word on it: a verdict never keeps a defect from them, and is shown beside it as advice. The
text now says a stop must refuse the very request the reproduction sent, in its state, and that a state a page names is not another it
names; it is run again by the same bar. What is spent is said afterwards.

**The second run (2026-12-16, $0.36), the text as mended:** the bar is met. G1 `stopped` in two of three, the refunds page quoted word for
word; the third said `reaches` for what the defect still leaves (the person told nothing more was sent while the button stands), which
the text asks. G2 `reaches` in all three, the payments page's return by a plain GET quoted. G3's three defects `reaches` in one run and
`not said` in two, never `stopped`. Every file held; no quote refused. Not held: for a defect of the product's own rule with no outside
system behind it, `not said` reads to the owner as "the plan's pages do not say what the outside system does here", where there is none.
