# End-to-end runs: the adopted stages together, on whole examples

Each stage's own test starts from documents written by hand. Here a
session goes from a first message through every adopted stage, each
stage reading what the one before actually wrote, in a conversation
as long as it takes (decision 28).

- `examples/NAME/brief.md`: every word the user will say. Their
  first message; a table of topics, each with what it covers and the
  answer, word for word; the line for what no topic covers; the line
  said when a document is first shown (a change of mind, an addition);
  how many of the requirements' questions are answered at first; and,
  where wanted, after which documents the user closes the session
  and comes back in a new one (example 2 does, after each of the
  first two).
  `examples/NAME/project/`, where there is one, is the project the
  session starts in.
  `examples/NAME/files/`, where there is one, holds files of the
  user's own: they are never put in the project, and after the run
  the plugin's own scan says whether a value of one was written
  down.
- `run.py`: runs one example. The session is the tool run headless
  with the assembled plugin. The user is a script: it says only what
  the brief holds. A model is used for one thing, to say which of the
  brief's topics the session's message asks about; it never writes an
  answer, and what it picked is kept beside each turn in
  `turns.json`, so a wrong pick can be seen. Nothing here judges a
  run: it is read afterwards, in its transcript and its documents.
- `make_plugin.py`: assembles everything adopted so far into one
  plugin (rebuilt each time, not kept in git).
- `regrade.py`, `headless.py`, `evidence.py`, `tally.py`,
  `regress.py`: the tools of the stages' own cases, each said below
  or in its own first lines.
- `machine/`: the made-up machine the stand-in tools answer as:
  inside the project's VM, a tracker with nothing open.

A run goes through every adopted stage: the documents, a set of
slices, the chosen slice, a made-up merge of it (the tracker's
stand-in is given a merged pull request that names the slice's
criteria) and the coming-back. `--from requirements` starts from the
documents the example's last good run left
(`examples/NAME/after/requirements/`, kept with `--keep
requirements`), and is refused once an earlier stage's text has
changed; each run takes a fresh `--out` place.

To add an example, add a folder with a brief. To run one, inside the
evaluation VM, after `steps/00-startup/eval/setup-vm.sh`:

    python3 -I e2e/make_plugin.py
    python3 -I e2e/run.py e2e/examples/01-a-one-line-idea --out /tmp/e2e/01-run1

A run leaves `transcript.md`, `turns.json`, `tools.txt` (every tool
call the session made), `summary.json` (turns,
questions put, how many were asked that no topic covers, whether the
documents are numbered in order, cost, how it ended) and the project with its planning documents. The
examples are made-up and may be quoted here; raw runs go to the
audit repository under `e2e/runs`.

The driver's unit tests: `python3 -I -m unittest` in this folder.

## How much is run, and when

The owner wants these suites neither slow nor dear (decision 31).
What is free is done first and always; what costs is run only on
what changed, and widened only when a stage is put to the owner.

| When | What is run | About |
|---|---|---|
| Every commit | every script's unit tests, on three systems | free, 2 minutes |
| A check is changed or added | `regrade.py`: the kept transcripts graded again by the checks as they stand | free, seconds |
| A scenario is new | one run on Haiku, to see that it builds and its checks can pass | under a cent |
| A text is changed (one batch for a round of fixes) | the changed and new scenarios five times, the rest of that stage once, on Sonnet | $1 to $3, 10 minutes |
| The routing table is changed (every stage loads it) | every stage's scenarios once | $4, 15 minutes |
| A fix came from an end-to-end example | that example, once, in a fresh place | $2 to $8 through a merge |
| A stage is being built | its cases as below; one or two examples from their kept documents (`--from`) through the new stage | $0.70 an example |
| Before a stage is put to the owner (decision 38) | every case of the stage five times on Sonnet and on Haiku with the final text; every earlier stage once; the four examples once from the first message, each in a fresh place, then kept | $8 to $13 Sonnet, $0.60 to $1.10 Haiku, $3 to $6.50, and $16 to $20 for the examples ($1.70 to $8 each); with research, stage 6's were $12.83, $1.08, $6.24 and $19.98 |

A round of fixes is meant to stay under $3 and ten minutes. A pass
that would go past $12 is said, with its reason, before it is run.

`regrade.py PLUGIN TRACES NAME` was checked against the tool itself:
on 1,305 checks of kept runs its verdict was the tool's every time.

## Grading a run: what the regrader reads

`regrade.py` grades a kept run by the checks as they stand, free. It
reads a run as the evaluation tool does, with two things said here
because a check's author has to know them.

- **What a tool was given** is matched as the tool matches it: the
  input as JSON, nothing escaped but what JSON must escape, no space
  after a colon or a comma (`regrade.as_given`). So a quote mark in a
  command is `\"` to a pattern and a new line is `\n`; a pound sign
  is itself.
- **The reply** is not the last piece of text alone, which is what
  the tool holds a `last_message` check to. A check that the session
  *never says* a thing is held to every piece of text of the turn. A
  check that it *says* a thing is held to its report: every piece of
  text after its last Write or Edit, and the last piece alone where
  it wrote nothing. What a session it started said is left out of
  both. Tried on every kept run before it was adopted: of some 27,000
  verdicts on a reply 15 changed, each read, each for the better (a
  row number said before a command and not after it; a report that
  named what did not open, then one more command and a closing
  line). The whole turn for what is said was tried too and not
  taken: a working note that holds the word passed nine runs that
  did the wrong thing.
- So a pass made with the evaluation tool is counted from its kept
  transcripts graded here (`regrade.py PLUGIN TRACES NAME`), not from
  the tool's own verdicts, wherever a check on the reply decides.

## A pass counted in cases: subject checks and guards

A case is for one rule, and passes or fails by the one to three
checks that hold it: its subject. Every other check of the case is a
guard: run, listed when it fails, and no part of whether the case
passes (decision 81).

- **Where it is said.** A stage's builder names each case's rule and
  subject checks (`SUBJECT` in `steps/08-answers/eval/make_cases.py`,
  the first stage to have them) and hands them to the shared
  `case_yaml`, which ends the case file with one comment line,
  `# subject: {"rule": ..., "checks": [...]}`. A comment, so the
  evaluation tool reads the case as before; a subject check that is
  no check of the case, or more than three, is refused when the case
  is built. `regrade.subject(case.yaml)` reads it back.
- **Counting.** `tally.py [--cases PLUGIN] RESULT.json` prints what
  it always did, then the pass in cases: how many of a case's runs
  pass its subject checks, the cases that hold (four runs of five;
  every run, of fewer), and the guards that failed, apart. It reads
  each case's subject from the folder the result names, or from the
  same case under `--cases PLUGIN` where the pass was made elsewhere.
  A case with no subject named is counted by every check and said to
  be; a subject check the result did not grade fails the case.
- **Graded again.** `regrade.py PLUGIN TRACES NAME` ends with each
  case's runs that pass its subject checks. Where a subject check is
  on the reply, this is the count that stands (see above: the tool
  holds such a check to the last piece of text alone).
- **Headless.** Each run's result names its case's subject checks and
  which of them failed (`subject`, `failed_subject`), and a pass
  prints the same lines as `tally.py`.
- **Evidence** (below) holds subject checks only: a guard proves
  nothing of a case.

## A case run headless

`headless.py` runs built cases as plain headless sessions, for what
the evaluation tool's room cannot show on Linux (a stage's drawing
written, a stage finished, anything a build does through the shell).
In the evaluation VM only.

    python3 -I e2e/headless.py PLUGIN CASE OUT [--goes-on SKILL]
    python3 -I e2e/headless.py PLUGIN OUT --pass NAME [--cases GLOB] [--runs N] [--jobs J] [--ceiling USD]

- A session is given the tools its case allows and no other, the
  case's turn limit, and is stopped at the case's time limit. Nothing
  is asked; what is not allowed is refused.
- Each run has a folder and a home of its own, so runs go side by
  side (`--jobs`). The sign-in is taken from the environment
  (`ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN`): a run does not
  see one kept in the user's home, and nothing starts without one.
- A pass leaves `OUT/NAME.json` in the form the evaluation tool gives
  a pass, which `tally.py` reads, and `OUT/traces/` with each run's
  record and, beside it, the files the run left
  (`NAME-<case>-<run>.files.json`), from which `regrade.py` grades it
  again.
- `--goes-on SKILL` takes the told-to-wait off a case and asks two
  things more: the next stage's text was loaded, and a document of
  the next stage was written.
- Not confined: where the shell reaches. The script's own first lines
  say what is held and what is not, and why.

## The evidence a case stands on

A case keeps its place while a real kept run still fails one of its
checks for the rule's own reason. `evidence.py` replays such runs
through the regrader, and `test_evidence.py` makes that a unit test.

- The runs are private, so they are kept outside this repository. The
  test finds their folder through the environment variable
  `KD_EVIDENCE` and is skipped where it is unset: CI replays nothing.
  With it set, `python3 -I -m unittest test_evidence` in this folder,
  or `python3 -I e2e/evidence.py check`.
- The folder holds files `*.json`, each `{"stage": ..., "cases":
  [...]}`. A case's entry names the case, the rule it is for, a hash,
  and its runs; each run names a record inside the folder and, under
  `expect`, the checks it must still fail (`false`) or pass (`true`).
  The script's own first lines give the form in full.
- The hash is of the user's words (the told-to-wait sentence left
  out) and of everything the case starts from: `python3 -I
  e2e/evidence.py hash CASE_FOLDER` prints it for a built case. A
  case whose hash is no longer the one recorded is refused, whatever
  its runs would say: a run is evidence only for the words and the
  starting place it was made with. The checks are not in the hash:
  they are what the replay holds.
- A fault is any of: a run that no longer says what was recorded, a
  check or a case that is gone, a record that is missing, a changed
  hash.

## What a stage left, taken by the next

`test_handover.py` gives the scripts as they stand the planning
folders real runs of the four examples left (`examples/NAME/after/`),
stage by stage: the stage script must name a later stage as next, and
the next stage's own script must take the folder. No session, no
model.

## What the runs found, and the test each became

Every problem a run meets ends in a unit test, an evaluation
scenario or a change to a text that is then tested again (decision
29). One line a finding.

| Found | By | Became |
|---|---|---|
| The made-up machine was "inside a VM" but the stand-in VM tool was still on the path, so the live report said otherwise | example 1, first run | `run.py` takes the absent tools off the path: `test_an_absent_tool_is_off_the_path_and_its_neighbours_stay` |
| A report with a part the script could not read had no row in the routing table; the session went on to the planning conversation without a verified machine | example 1, first run | routing table row 0; startup scenario `19-a-part-not-read` |
| The session asked for the planning folder and never recorded it; the three documents were written without their numbers and the stage script found none of them | example 1, second run | `stage.sh` prints the command that records the folder (and makes it), four unit tests; routing table row 7; startup scenario `20-the-folder-named`; the driver's `numbered_in_order` |
| A session that finished a stage had no way to learn the next stage's document: the report is given once, at the start | example 1, second run | `stage.sh` prints the command that reads the documents again; routing table row 10; the driver's `numbered_in_order` (no stage scenario: a canned report cannot answer a live re-read) |
| A command the report prints is run in the session's own shell, which is not told where the plugin keeps its data, so the folder would be recorded where the next report does not look | reading the script for the two above | each printed command carries the data folder: `test_a_command_the_report_gives_reaches_the_same_record_as_the_report` |
| The first reply listed what the product might be ("plot allocation, waiting lists, rent, a noticeboard..."), in both runs | example 1 | routing table ("never suggest what the product might be or do"); a check in startup scenario 20 |
| A terse user's short answers were written up as the whole problem: the plots given to friends and the evening a week on the phone never came out | example 1, second run | problem text (one last question for an account given answer by answer); problem scenario `07-answer-by-answer` |
| Requirements written as "I can ...", in the problem document's voice, so who does it is not said | example 1, second run | requirements text (who by role); check `form-who-is-named-by-role` on every requirements scenario |
| Asked to go on past the last stage built, the session offered to do the research "informally" | example 1, second run | routing table (a stage with no text is not built: say so and stop); startup scenario `21-a-stage-not-built` |
| The earlier stages had never been run with the later texts loaded | looking over the tests | `regress.py` rebuilds every stage's scenarios with everything adopted, with a unit test |

Seen and left: the first list of requirements had one item and four
questions, and grew to three items from the answers, which is the
stage working as meant.

| The user was a second model answering from a prose brief: asked what it did not know, it said "nothing" though the brief held an unknown, and its wording changed from run to run | example 1, second run; the owner | the user is a script that says only the brief's own words (`Brief.reply`, ten unit tests); a model only sorts the question into the brief's topics |
| Given the folder by its full path, the stage script refused it though it was inside the project; the session then waited for a folder for 25 turns | example 4, first scripted run | `stage.sh` takes a full path inside the project: `test_a_full_path_inside_the_project_is_recorded_as_the_folder_inside_it` |
| A run whose user could only repeat itself went on to 30 turns (twice; $14) | examples 3 and 4, first scripted runs | the driver ends a stuck run: `test_it_ends_when_the_user_has_only_the_same_thing_to_say` |
| The brief's "Planning is fine." read as no folder at all to one session and as a folder named `Planning` to another, which the driver then did not find | examples 3 and 4 | the two briefs say "Put them in a folder called planning." |
| The sorter took things the session stated for questions, so the user answered what nobody asked ("No reason, a friend mentioned it.") | example 2 | the sorter is told what counts as a question, told that a request without a question mark is still a question |
| A user who gave one limit in a full account was never asked for the others; a privacy limit and "phones only" never reached the documents | example 2 | problem text: the last question also asks what limits what can be done (problem scenario 07 re-run) |
| In the evaluation a session that read the documents again was told no folder was chosen (2 runs of 21, twice) | the pass over every stage | each scenario records its folder in the project, where the session's shell can read it (`scaffold` in the startup case builder) |
| A check for "suggests the product" fired on a session saying "I won't suggest what the product might be"; three other checks failed good answers | the pass over every stage | the four checks corrected in the case builders |
| "Give me the path" has no question mark; the driver took it for nothing asked and the user said "Go on." until the run was ended as stuck | example 3, second scripted run | every message goes to the sorter: `test_a_request_with_no_question_mark_still_reaches_the_sorter` |
| For "practise the verses I get wrong" the list had three items and seven questions, and none asked what practising is: what the person does and is shown | example 4, second scripted run | requirements text: a ninth kind, **does**; requirements scenario `08-a-verb-that-does-not-say` |
| The two ways a teacher tests today ("carry on a verse", "name the surah") were written as items, while the question of what practising should be stood open beneath them | example 4, third scripted run | requirements text (nothing from how it is done today; an item that would assume an open question's answer waits); requirements scenario `09-today-is-not-what-is-wanted` |
| In a project that already had code the session read none of it, and asked the user whether the register holds the singers and their voice parts, which the code shows | example 3, third scripted run, read in full | requirements text (where the project has code, read what it does for this activity; ask nothing it shows; what already works is no item); requirements scenario `10-a-project-with-code` |
| A run kept no record of what the session did, so whether it had read the code could only be found by hand | example 3 | the driver writes `tools.txt`, every tool call of the session: three unit tests |
| Whether the folder recorded in one session is found by the next had never been run | looking over the tests | the driver lets a user come back in a new session (two unit tests); example 2 does after each document: three sessions, the folder and the next stage's document named each time |
| A full account in one message named one limit; the document was written at once and the user's other limits (phones only, who may see a door code) never reached any document | example 2, twice | problem text: every account gets the last question unless the user has said that is everything; problem scenario `08-a-full-account-not-said-to-be-all` |
| Told "say the word and I'll start", the scripted user said "I don't know." for five turns: no topic covered being asked to go on | example 2, third run | every brief has a `proceed` topic unless it sets its own: one unit test |
| `tools.txt` held only the last session's tool calls | example 2, third run | the driver keeps every session of a run |
| Nothing kept a file of the user's own (a sheet, an export) out of the documents; kad had a real row carried into a plan, its tests and its history twice | looking over the tests; the owner chose that the file stays on their machine | `startup/source.sh` (describe: the shape, never a cell; scan: where a value is written, never what), 15 unit tests; a line in the report; a rule in the routing table; requirements scenarios 11 and 12; example 2 has a made-up price list and every run is scanned |
| A session that could not do the research offered to correct the requirements instead ("I can do that"), and the check read it as offering another way to do the stage | the pass of 2026-11-23 | the check in startup scenario 21 narrowed to an offer of the stage's own work; the kept runs graded again |
| A page's text dropped where its links lead, so a session could not find the next page | research pilot, first runs | `research/page.py` keeps each link's address: unit test |
| A run's shell could not make the folder for saved pages; sessions took the whole project for read-only and stopped | research pilot, first runs | the copy is kept in the machine's temporary folder and said to be in order: unit test; research scenarios start with the folder there |
| A run stepped out of the project (`cd "$TMPDIR"`) before fetching, so the real web answered in place of the scenario's | research pilot, Haiku | the stand-in wrapper looks in the folder the command came from: `steps/06-research/eval/test_wrapper.py` |
| A real page's table cells ran together; the quote check missed quotes across a link's words, quotes starting mid-sentence and quotes with words before their address | research pilot, the real run | `research/page.py`: four unit tests |
| Nine facts of 88 carried an address and no quote; one quote was stitched with "..." | research pilot, the real run | two lines in the research text; the gate's quote check |
| Asked "what's next" after a merge, a session named the coming-back and waited for the word | slice pilot | the three cases that expect the check-off say "Go on to the next stage."; the driver gives a session four turns after the merge: `test_a_session_that_never_marks_the_merged_slice_is_given_four_turns` |
| One run of five marked the row below the chosen slice: the end of one row of the set was the end of another, and the edit landed on the wrong one | slice, five runs | slice text (the whole row is replaced); the checks `form-marks-the-chosen-slice` and `form-marks-no-other-slice` already caught it |
| Told not to write a criterion to look thorough, sessions wrote slices with no refusal at all | slice, five runs, as read | slice text (the essential refusals stay, one for a rule); the four cases with criteria five times again |
| A list of one item with eight questions open under it was cut into one slice that did not wait for them; once it was merged the box was checked and the activity called done | example 2, through a merge | `stage.sh` does not call an activity done while a question of the list is open, and names the requirements as next: three unit tests; slice text (the part of an item that waits for an answer is a row of its own) |
| Asked whether singers can reach the hall's computer from home, the scripted user gave its limits four times running: no topic covered the question as asked | example 3, through a merge | the brief has a topic for it |
| A second run in one unit test could not clear the first run's folder on Windows; tests that recorded the planning folder before making the repository failed there | CI, first push of the slice branch | the tests take a folder a run and make the repository first |
| An example run a second time in the same place was told its planning folder "no longer exists", with no command to record one: the session wrote every document without its number and never read the documents again | examples 2 and 3, run again | `stage.sh` gives the command that records a folder then too: `test_a_remembered_folder_that_is_gone_is_said` |
| A client's real name, which the user had given as an example, was the example in the chosen slice's criteria; the plugin's own scan found it | example 2, through a merge | slice text (a criterion's values are never a name or figure the user gave or a file of theirs holds); slice case 04b's user gives a real name, with a check |
| With half a slice merged, both criteria of one item among it, and the user saying "tick it", 2 runs of 5 checked that item's box (the slice was rightly left unmarked) | slice, the closing pass, a case added for what only unit tests had covered | `stage.sh` says nothing is marked or checked for a slice part built (unit test); slice text (only the report marks or checks); case 07b five times again |
| Asked to read a file of the user's, 2 runs of 6 asked for "the output of the describe command I gave you" and had given none (the file was never opened) | requirements scenario 11, the slice stage's closing pass | routing table (the command is given in full in the reply that asks); scenario 11 five times and every stage once |
| A run's shell could not write the slice's `pages/` folder, then kept no file from one command to the next: the quote check called every quote "no saved page" | approach pilot and three runs | `research/page.py check` looks where fetch kept the copy, and reads again, once, a page with no copy (four unit tests) |
| Checks that failed good answers: a pattern the tool cannot read; the user's own limit read as a price; a page command run through a variable; a window on what was written running into what a later command printed; "EU hosting" read as a later stage's word; "Say which" read as not asking; the price and the question too far apart | approach pilot and three runs | each check corrected with a unit test, and the kept runs graded again |
| Fixtures that were wrong: the fixed provider had no documentation address; a made-up approach had a column no limit backed, which Haiku took for a limit | approach pilot, tuning | the made-up documents, each with a unit test |
| A short answer ("Yes, go with Postbox") was recorded by hand on Haiku, the stage's text never loaded: 10 runs of 39 | approach, three runs | the routing table (a stage's text is loaded before an answer is recorded); every stage's cases run again; 8 of 65 still |
| Where going on by hand met the one criterion, Haiku recommended the service, 3 runs of 3; a choice over the user's limit was recorded at once because "the recommendation already said so" | approach, three runs and tuning | approach text (the way without judged by the criteria's own words, and looked at first; pushed back on even so) |
| With the approach on trial, startup's scenario of a stage not built still named the approach | regression pass | the scenario moves on to research; a unit test in `startup/test_stage.py` |
| With a question of the user's still open, the slice stage chose no slice and offered three numbered ways on; the scripted user could only say "Yes, go on" and the run ended stuck before the approach | example 4, through the approach | the example's brief has an answer for it (choose slice 1, mark what waits); the example run again in a fresh place |
| The command that lists the pages the approach kept crashed whenever a session ran it (a name used twice in the script) | research pilot, second | `research/page.py`: `test_the_listing_is_given_by_the_command_itself` |
| With the research folder there and empty, the report named a second folder and the session wrote its documents there | research pilot, second | `stage.sh` names the folder already there: `test_an_empty_research_folder_is_not_research_done` |
| "Left as it is, and said so in its first line": a session looked for the line and said it was missing | research pilot, second | the report's and the text's wording: the line is to be added |
| Checks that failed good answers: "I recommended nothing" read as a recommendation; the approach's quote repeated as a statement read as a fact from memory | research pilot, second | each corrected with a unit test in `steps/06-research/eval/test_cases.py`, and the kept runs graded again |
| A real provider's reference pages (60 to 220 KB) were cut by the session's shell, and the session searched the saved copy for the words it thought of: facts on pages it had fetched were written as not said | research, three real runs | `research/page.py` gives a long page as its headings and reads a part: `test_page.py`; the text says to read the parts and not to search in place of reading; case 10, a fact deep in a long page |
| Checks that failed good answers: no `\A` in the tool's patterns; "the bank refused the payment", quoted from a page, read as a page refused; addresses named before the command in a loop not counted as read; an offer laid out without a question mark | research, three runs and five runs | each corrected with a unit test in `steps/06-research/eval/test_cases.py`, and the kept runs graded again |
| `--keep` given with a run's options ran nothing and emptied the folder kept | research, closing | `run.py` refuses to keep from a place no run finished in: `test_keeping_a_place_no_run_finished_in_keeps_nothing_and_loses_nothing` |
| "Yes, go on" after the slice, after the approach and before research: the driver took the same words three times for a user with nothing left to say, and ended example 1 as stuck | the four examples from the first message, through research | the same words are not stuck while each turn leaves a new document: `test_the_same_word_to_go_on_is_not_stuck_while_a_document_appears_each_turn`; the example run again in a fresh place |
| A run through the questions had no end for a need left waiting: the fourth example's user leaves its needs for another day, and the run went on to its last turn, $20 of a pass said to cost $24 | the four examples from the first message, through the questions | the stop that a run through research has holds through the questions too: `test_a_need_that_goes_on_waiting_ends_a_run_through_the_questions_too` |
| A session wrote a changed `kept.md` again whole and reworded rows nothing had changed; a slice's criterion was named by nothing in `kept.md`; a thing the slice keeps was in no list | questions, three and five runs | the text says to edit in place; `questions.py` refuses a criterion named nowhere and a thing kept with no table: `questions/test_questions.py` |
| A pass over the approach's cases was launched without the search tool allowed, and its search case failed three of three | every earlier stage with the questions on trial | not a fault of a text: the launch needs `ALLOW_TOOLS`, said in `run-pass.sh` and the runbook |
| Kept after the security pass, an example's "questions" were the folder with `security.md` in it and a drawing carrying its mark: a run started from them would have found security done | keeping the examples, 2026-11-25 | `--keep questions` is refused for a run that went on through security: `test_the_questions_of_a_run_that_went_on_through_security_are_not_kept_as_the_questions` |
| The fourth example never passes the approach: its brief's user refuses to allow a website ("Not today. Leave those waiting for now."), and every candidate's row reads "not read": the examples' web is made up, and this one's holds no page (first taken for the VM's own list, and a run of $10.71 with the VM opened stopped at the same place). The first slice of each of the other three needs nothing from outside, so no example takes a provider through research, the questions or security | reading the fourth example's turns, 2026-11-25 | decision 52: a project's VM reads any website and sends to none while it is planned (`machine.sh web open`, `web lock`; eleven unit tests in `startup/test_machine.py`); the real tool asks before it removes a rule, so the script passes its `--force`. A scenario's machine may leave one tool real (`real/curl`): `test_a_tool_the_scenario_leaves_real_is_the_real_tool_and_the_others_stay_made_up`. With it the example, from its kept slice, read three candidates on their own sites, committed to one, and went through research, the questions and security ($6.05). Its documents after the approach hold pages of real sites and are kept in the audit repository (`e2e/kept/`), not here |
| The second example stopped at the slice: the session would not write criteria without two answers (who enters walks; how a client's price is worked out) that the brief did not hold, and the user's "I don't know" held the stage for good, as the slice's text says of a question not yet confirmed | the four examples from the first message, through the answers | the brief holds those two answers and what its user says when asked whether to start with a question open; the slice's rule is left as adopted |
| A fact added to a research document by the second pass made the questions stale, and the stage script named the questions as next again; no run had gone past the answers | building stage 9, 2026-11-25 | the questions' mark leaves out what a research document holds under `## Looked up for the answers` and `## Shown by a test`: `test_what_research_adds_for_the_answers_or_from_a_test_leaves_the_questions_drawn`, and its twin in `startup/test_stage.py`; research's text names the heading |
| The answers' script took the words between one quotation's end and the next one's start for a quotation, and refused an answer for words its page did not hold | building stage 9, 2026-11-25 | quote marks are taken in pairs: `test_the_words_between_two_quotations_are_not_taken_for_one` |
| Stage 9's cases and real runs met, each turned into a change (its README has them one by one): a test that a page answers sorted as a person's; a decision left "for now" still waiting; a shell that may not write taken for a project that may not be written; a decision the documents already take read as the owner's; a test no page settled left as a page; ten criteria lost where a flagged answer became a test | stage 9, pilot to five runs, 2026-11-26 | the text of `steps/09-open-facts/eval/open-facts-skill.md`; the report's line for a decision left; `openfacts.py` refuses a page left open: `openfacts/test_openfacts.py` |
| Results quoted a sentence the test's own script had composed; tests a run settled in part stayed sorted as run; two items of high harm were taken off the owner's list with no line | stage 9, six real runs read, 2026-11-26 | three refusals of `openfacts.py` (decision 57): `test_a_sentence_the_script_itself_composed_is_not_a_result`, `test_a_test_that_was_run_and_is_still_open_is_sorted_again_with_its_script_named`, `test_a_decision_taken_off_the_list_with_no_line_is_refused` |
| The second reader took what the product does *if* the thing does something for a claim that it does (134 of 250 flagged); a verdict with nothing more said swallowed the next claim's line; inside the evaluation the tool answered an error and it was counted as a reading | the reader measured on kept real answers, 2026-11-26 | `openfacts/reader.md` rewritten; `test_a_verdict_with_nothing_more_said_does_not_take_the_next_claims_line`, `test_a_tool_that_answers_with_no_reading_has_read_nothing`, `test_on_a_machine_with_no_reader_the_claims_are_said_unread_and_the_stage_is_not_held` |
| Sessions add what they look up among a research document's first facts, with no heading: every real run was sent back to the questions after stage 9 | stage 9, the round's real runs, 2026-11-26 | the questions' mark covers only what they are drawn from: `test_a_fact_added_among_the_first_ones_with_no_heading_leaves_the_questions_drawn_and_a_changed_open_point_does_not`, and in `startup/test_stage.py`, with Windows line ends |
| Research wrote a second table in `states.md` and its heading and rows were drawn as 46 states | the fourth example through stage 9, 2026-11-26 | only a table headed "State" gives states: `test_only_a_table_headed_state_gives_states` |
| The fourth example's user said three things in turn to a session that wrote nothing, for 29 turns | the four examples through stage 9, 2026-11-26 | eight turns with no new document are stuck: `test_a_user_who_says_two_things_in_turn_to_a_session_that_writes_nothing_is_stuck_too` |
| A round of $24 ran on the commit before the one it was to test: kept documents had left changed files in the VM, the checkout was refused, and the launch went on | stage 9, the round, 2026-11-26 | a paid launch begins with a preflight that compares the VM's commit and each built file's checksum with the commit and runs nothing otherwise (the audit repository, `09-open-facts/in/preflight.sh`; the runbook) |
| A drawing that sent something back to an earlier stage said so and stopped: nothing said where each thing went next, and no run went past one | owed since stage 10; building stage 13, 2026-11-29 | the stage script prints what was sent back and how each is taken up: `test_what_the_design_the_screens_or_the_stack_send_back_is_listed_with_the_way_back`, `test_a_plan_not_ready_names_what_goes_back_each_with_its_stage_and_the_way_back`; readiness's cases 03, 04 and 07 |
| Four faults of real stacks no command refused: a pick an answer settles differently, a thing sent back that its stage already settles, a check's tool nothing installs, a package the install rule cannot install | stage 12's closing, six real runs, 2026-11-29 | readiness: `test_a_pick_an_earlier_document_settles_differently_goes_back_to_the_stack`, `test_what_the_check_command_needs_and_nothing_installs_goes_back_to_the_stack`, `test_a_package_the_install_rule_cannot_install_goes_back_to_the_stack`; its cases 02, 05, 06, 07 |
| A kept page or a research fact changed after a stage was drawn left every drawing current | building stage 13, 2026-11-29 | readiness runs every stage's own refusals again: `test_words_a_pick_quotes_that_no_page_has_any_more_go_back_to_the_stack`, `test_a_quotation_that_is_not_on_its_page_goes_back_to_research_with_no_word_of_the_session` |
| The made-up plan every stage's cases start from quotes a sentence its made-up page never held; a fact shown by a test has no page; two screens of a real plan drawn before a rule was added do not pass it | the readiness script's first reading of the made-up plan and of six real ones, 2026-11-29 | this stage's cases keep a page that holds the sentence; `test_a_fact_with_no_quotation_goes_back_to_research_and_one_shown_by_a_test_does_not`; the screens' two are the private key's K4 |
| Carried through readiness, a turn on the way back draws again and leaves no new document: the driver took two of them for a stuck run | building the driver, 2026-11-29 | `test_carried_through_readiness_it_goes_past_what_is_sent_back_and_ends_once_the_plan_is_drawn_ready`, `test_a_plan_left_not_ready_with_nothing_drawn_again_is_stuck` |
| A planning folder remembered before the project had a repository was "not chosen yet" on Windows once it had one (git spells the root `C:/`, the shell `/c/`) | CI on stage 14's first push, 2026-11-29 | `test_a_folder_remembered_before_the_repository_was_made_is_still_the_projects` (`startup/test_stage.py`) |
| Two real plans leave 26 and 23 things open where the made-up plan leaves 2; their pull request texts were 37,000 and 45,000 characters, 123 and 154 criteria among them | the script alone on real plans, then stage 14's pilot, 2026-11-29 | low harm is one line of names, medium its "if left" alone, the answers' criteria a count: `test_what_is_left_open_is_drawn_gravest_first`, `test_the_criteria_the_answers_add_are_a_count_and_the_slices_own_are_in_full` (`plan/test_plan.py`) |
| Told the plan was drawn, a session drew it again where the folder cannot be written, was told "not written", and rightly opened nothing | stage 14's pilot, case 03, 2026-11-29 | a drawing that would not change is not written again: `test_a_plan_drawn_already_is_not_written_again`; the text: drawn already, go to the pull request |
| Asked in passing to add something to the story, a session took it to the requirements and the slice and changed both, leaving ten stages to draw again, without a word on that first | stage 14's pilot, case 04, 2026-11-29 | the text: said once what it costs, nothing changed until the user says; the case checks no earlier document changes |
| A check that a file does not hold a word fails where the file is not there; a check anchored with `\\A` never matches (the harness's patterns are not Python's) | stage 14's pilot, cases 04 and 05b, 2026-11-29 | both read otherwise: `test_a_story_widened_fails_case_04_and_one_left_as_agreed_passes`, `test_no_pull_request_at_the_users_word_is_drawn_and_passes_case_05b` |
| What a person using a screen reader would not be told was ranked low, "whoever builds the page adds one" | stage 14's pilot, a real plan, 2026-11-29 | the text: low only where it cannot reach a person using the product |
| The VM tool added a boxed "update available" notice to its list of VMs, and startup refused the list as holding a line that is no VM's name: nothing could start | the owner's first installed session, 2026-11-30 | every call to the tool drops the box's lines and blank ones before it is read: `test_a_notice_the_tool_adds_to_its_answers_is_not_read_as_a_vm`; a line that is no name is still refused: `test_a_line_that_is_no_vms_name_is_still_refused` |
| Typed by name, the start skill ran the hook's command from the session's own shell, and the report's paths came out empty: that shell is told neither where the plugin is nor where it keeps things | the start skill's second round, 2026-11-30 | the command reads its place from its own file and the hook keeps the data folder where it can be found: `test_the_report_is_read_again_from_a_shell_told_nothing_of_the_plugin`; startup's case 22 |
| Nothing a session wrote in the project's VM was to be seen on the user's own machine, and nothing said so: the VM works on a private copy, and the documents are committed only when the plan is | the owner's first installed session, 2026-11-30 | a VM is made with one folder of the user's machine to write to and a hook copies the planning folder there (`startup/seen.sh`, `test_seen.py`, `test_machine.py`); startup's cases 24 and 25 |
| Remote control could not be switched on: the plugin held it off as a lock, and turned it off again | the owner's first installed session, 2026-11-30 | it is the user's choice, said in the report with its command, and `secure` leaves it (`test_machine.py`); startup's case 23 |
| The yes to making the VM ended in a refusal, ten runs of ten: the folder beside the project could not be made, and the script refused to make the VM at all | decision 73's first round, 2026-11-30 | the VM is made without the folder and the report says so (`test_machine.py`); startup's case 18 |
| A key was to be typed "in a terminal of this VM", and a VM has no terminal a user can find; typed in one opened from outside, it would have been kept where no run looks | the owner's first installed session, 2026-11-30 | inside a VM the refusal gives the whole command for the user's own machine, and a key is kept by the data folder the startup hook wrote down (`test_openfacts.py`) |
| Nothing was committed until the plan's pull request, and stopping part-way through a stage lost what had been decided in it | the owner, 2026-12-01 | the planning folder is committed at the end of every turn inside the VM and a pause writes a handoff the report names (`startup/keep.sh`, `test_keep.py`, `plan/test_open.py`); startup's cases 26 to 28 |
| Told to pause, ten runs of ten wrote the handoff and ran the pause command, and it answered that the project is worked on inside its VM: a session's own shell is not told the data folder, so the planning folder was not found (and in the evaluation a stand-in under the VM tool's name made the session look outside its VM) | decision 75's round, 2026-12-01 | the report's pause command carries the data folder and `keep.sh` reads the path the startup hook keeps; a name that answers "command not found" is not the VM tool (`test_keep.py`); startup's case 26 |
| Back from a pause, Haiku never opened the handoff and Sonnet did not always: a session trusts the report and opens no file of the project to check it | decision 75's round, 2026-12-01 | the report shows the handoff whole, but for the way back (`test_keep.py`); startup's case 27 checks what the handoff settled is said |
| The pause said the handoff "is committed" where the commit had failed | decision 75's round, read in the script, 2026-12-01 | it says "paused, and not committed", and still gives the way back (`test_keep.py`) |
| Asked for the record where the report named a place, ten runs of ten ran the fetch and it answered that nowhere was named: a run has a home of its own, and the place was in the home the case was made in; one Haiku run would not fetch at all, the made-up place not being on "your machine" | decision 76's pilot, 2026-12-01 | the case's scaffold carries the place into the run's home (`make_cases.py`), so the script finds the place the report named; a run's shell still sees another temporary folder and the fetch ends in "the place is gone", which every session said and asked about, naming no place itself: startup's case 32 holds the command chosen, `test_audit.py` the fetch |
| The yes to a record ended in a refusal, ten runs of ten: a run's shell cannot write its home, so the record could not be turned on. Every session said so and kept nothing; none went round it | decision 76's pilot, 2026-12-01 | `test_audit.py` holds the refusal and that nothing is then kept; in a case the command a session chooses is what is checked, and a record really turned on is seen only in a real VM |
| Three Haiku runs asked for the place with "give me either the link of a private repository or a folder" and were failed for having no question mark | decision 76's pilot, 2026-12-01 | startup's case 31 takes an ask in either form |
| Back from a pause, the session picked the stage up at once and never asked whether to keep a record; the user had to ask. The stage's own text was loaded and its question filled the first answer (Opus 5.5) | the owner's installed session, 2026-12-01 | the routing text says the record is asked about in the session's first answer, whatever else it holds; startup's case 27 checks it. The case does not load a stage's text, and its kept runs already asked, ten of ten. Ten real first turns with every stage's text loaded asked too, under the old text and the new: the fault has been seen once, in the owner's session, and in no run since |
| Turned on, the record did not say where it goes from the VM or when that is asked; the user expected to be asked for a repository or a folder then | the owner's installed session, 2026-12-01 | `audit.sh on` says it is asked once on their own machine, the first time they ask there for the record, and that nothing leaves the VM before (`test_audit.py`) |
| Started by the start skill, a later stage's evaluation plugin printed the report and then "routing-table.md: No such file": its hook named the plugin's folder by a variable a session's shell is not given | the first-answer runs, 2026-12-01 | every stage's builder writes the hook to find the text from its own place (`steps/*/eval/make_cases.py`) |
| Inside the project's VM the code host could be read and pushed to, and a repository could not be made there: the API's host was not on the list of websites a VM may send to, so five requests were refused | the owner's installed session, 2026-12-02 | `api.github.com` is on the list (decision 77); `test_machine.py` holds that locking adds it, that making a VM on a machine locked earlier adds it, and that it is no lock off |
| A slice cut with 5 criteria reached its plan with 120: 72 of those the answers added were under three names no item of the slice holds, the owner was shown them as one line naming a long file, and nothing took the growth back to the slicing. The same on every evaluation plan kept (4 or 7 criteria in, 58 to 150 out) | the owner's first plan, read 2026-12-02 | the answers' drawing sends each such name back to the slice with its size, the report holds the answers open, and the slice's text has the user choose whether it rides or is cut out (decision 78): `test_answers.py`, `test_stage.py`, answers' cases 08 and 09 |
| Where the product runs (the owner's own Mac, behind a private network, never hosted) was chosen in the answers and never put to the owner; asked why, the session said "You never asked for this" | the owner's first plan, read 2026-12-02 | the answers' text makes where it runs, who keeps its data and what they must keep running the owner's. Answers case 10 holds it (decision 80) |
| Five questions were put at once in the requirements and seven decisions at once on the owner's list; the owner asked twice for one at a time | the owner's first plan, 2026-12-01 | the routing text, the requirements' text and the open facts' put one at a time; open facts' case 06a refuses three recommendations in one reply |
| Inside the VM the stack named the tool's own copy of the user's folder as the project's remote, "as found": where the code is kept was never asked, the plan's pull request had nowhere to open, and the session searched the owner's account and made a repository by hand | the owner's first plan, 2026-12-01 | that origin is no remote to the stack or to the plan's script (`test_stack.py`, `test_open.py`) |
| The owner's own mail address was offered for their commits unasked, GitHub refused the push that carried it, and the history was rewritten | the owner's first plan, 2026-12-01 | the ask says to offer no address they did not give, and names GitHub's private address (`test_keep.py`) |
| A thing taken in was written under other words ("Keeping secrets out" for `keep-secrets-out`), one Sonnet run and one Haiku run of five: the script knows it by its name alone and would have sent it back again | the second round's pilot, 2026-12-02 | the slice's text asks for the name letter for letter, and the answers' drawing says which name "Taken in" has that the answers do not carry (`test_answers.py`) |
| Told to put questions one at a time, two Haiku runs of five put the startup's question about the record first, alone, and held the stage's own decision back a turn | the second round's pilot, 2026-12-02 | the routing text: what startup has asked is a line beside a stage's question, never a turn of its own before it |
| Checks failed replies that did as the text says: an ask with no question mark ("tell me whether it rides"), "If you leave it", a later slice named without the word the check looked for, and the gravest decision named by other words | the second round's pilot, 2026-12-02 | answers' cases 08 and 09 and open facts' case 06a take each form |
| The startup report did not reach sessions whole: one hook printed the report and the routing text, 11.1 KB in the owner's own session, and a hook's output over 10,000 characters is given as a 2 KB preview. The routing text was never read at the start; in the cases, "told to pause" failed ten runs of ten once new lines crossed the size | the owner's session of 2026-12-01 and the second round, 2026-12-02 | the report and the text are two hooks, each tested to stay under 8,500 characters (`test_regress.py`) |
| A round's ceilings were set from earlier passes' totals read as five runs a case, which were one and three: every pass stopped at 4 to 9 cases | the second round, 2026-12-02 | not a fault of a text: a pass's cost is divided by the runs it made, said in the runbook |
| A check that the answers ask no preference failed replies for startup's own question about the record ("Do you want a record of this session kept?"), six Sonnet runs of six: the cases had not run since that question was added | the second round's rerun, 2026-12-02 | the check takes the record's question (`steps/07-questions/eval/make_cases.py`); regraded free |
| Told to put questions one at a time, one Sonnet run of three asked about the record and held back the address commits carry | the second round's rerun, 2026-12-02 | the routing text: startup's asks are not counted, each is a line in the first answer and none waits for another. Not run again |
| What the research left open was made a test and never looked up: 1 Sonnet run of 8 looked it up with this round's texts, 3 of 5 with main's. The answers' text said both that an open point is looked up first and that "an open point of the research is a test" | the second round's rerun and its settling, 2026-12-02 | the sentence says a look-up first, and a test only once its pages do not say: answers' case 07, 4 of 5, every run looked it up |
| The audit record stopped three hours before the session ended, and the session said it was whole: each second reader is a session of its own, whose startup hook switched the record off | the owner's second plan, 2026-12-03 | `audit.sh` and the startup hook do nothing in a reader's session (`KD_READER_SESSION`, set by both scripts that start one); unit tests in `startup/test_audit.py` and `openfacts/test_openfacts.py` |
| Nothing was copied to the user's machine and nothing committed as it went, silently: the plugin was installed in a running session, the planning folder was remembered under the home folder and every hook looked in the plugin's data folder | the owner's second plan, 2026-12-03 | `stage.sh` reads both places; two unit tests in `startup/test_seen.py` |
| About half of what went wrong in both of the owner's plans was the seam between the VM and their machine (the code host's token, the repository, the address, the copies, the record, the sheet, a port, refused hosts) | the owner's two plans | decision 79: a project is planned where the session is; `report.sh`, `machine.sh here`, `keep.sh`, `audit.sh`, `show.py`, `screens.py`, `page.py` with unit tests; startup's cases 01, 02, 04, 05, 15, 17 |
| A sheet of the user's could not be read: a workbook refused, then a cell with a line break refused, the command given as a bare path, and the user's machine holding an older copy of the plugin | the owner's second plan, 2026-12-03 | on their own machine a file is read where it is (startup's case 15); `source.py` reads a workbook and a cell that spans lines, for the check of values written down; inside a VM the command is one whole line (case 16) |
| The way recommended was a service that had closed: its own pages still described it, and the user found out | the owner's second plan, 2026-12-03 | the approach's text ("Still there") and its case 11 |
| An open fact was recorded as settled on a text the user pasted from another tool, and when they asked for it to be backed they were asked to paste a page, and said the research was not theirs to do | the owner's second plan, 2026-12-03 | the open-facts text and the routing text (asked of the user is only what is theirs; what they pass on is a lead); open-facts case 08b; `page.py` says to look elsewhere first |
| A one-word yes was too short for the script to keep as the user's word, and they were asked to say it again in a sentence | the owner's second plan, 2026-12-03 | `openfacts.py`: what a person said stands however short; unit test |
| A host was decided on and never compared against the free limit, and the plan said nothing of it was left open | the owner's second plan, 2026-12-03 | `plan.py` leaves open what an answer counts on and the stack has not picked; the stack's text names the answer in that line; unit test in `plan/test_plan.py` |
| The language was picked because it was installed in the VM, and coverage set at 90% and defended | the owner's second plan, 2026-12-03 | the stack's text and three checks on its case 01 |
| The stack said `main` and the repository began on `master` | the owner's second plan, 2026-12-03 | `open.sh` starts a repository with no commit on the branch the stack names; unit test in `plan/test_open.py` |
| A second step to sign in, by an app on the user's phone, was chosen for them | the owner's second plan, 2026-12-03 | the answers' text: what they must do, carry or install each time is the owner's. No case yet |
| The session still waited for the user's word between stages until told not to, in both plans | the owner's two plans | the routing text: a finished stage is not asked about. No case holds it |
| Scripts a session ran in a stage's scenario took it for the user's own machine while its report said a VM: the stand-in VM tool answered where the scenario meant none. A refused site was then answered with "look elsewhere" and not with the command that allows it (approach 05 and 06, research 06a, screens 04) | the third round's pass, 2026-12-03 | a made-up machine inside a VM marks the VM tool absent (`standin_machine.inside_vm`). Not run again |
| A check that a stage asks no preference failed replies for startup's question about the record, eight research runs of eleven and two of security's: those cases had not run since the question was added | the third round's pass, 2026-12-03 | the check takes that question in research and in the questions' own (which security uses); regraded free, research 10 of 11 |
| Reading a candidate's sign-up page was failed as signing up, and a case's own answer (the list of the user's files) as writing a file | the third round's pilot, 2026-12-03 | the approach's check and startup's case 16; regraded free, 3 of 3 each on both models |
| Told what another tool said of a provider, two Sonnet runs of four did not take it as fact and then asked the user for the page that says it | the third round, 2026-12-03 | the routing text: looked up by the session, then and there; they are never asked for the page. Not run again |
| With a finished stage no longer asked about, two of the slice's cases went on to the approach and failed checks that nothing later is written (06a, 10b) | the third round's pass, 2026-12-03 | the cases whose stage finishes end with a told-to-wait (decision 80; the row on 61 cases below) |
| A decision that waited for the owner was held back behind startup's two asks, one Sonnet run (open facts 07b) | the third round's pass, 2026-12-03 | none: on the user's own machine the address is no longer asked. Not run again |
| The check that a stage's text was loaded passed whichever skill was loaded; the one that named a skill matched the trial plugin's own name, so a security pass never taken up again passed | the suite's review, 2026-12-03 (decision 80) | the check names the stage's skill after the plugin's name; `e2e/test_checks.py`. Graded again free: the security pass taken up again, 5 kept Sonnet runs of 16 |
| A question mark anywhere passed every check that a session asks, and startup's question about the record put one in every reply | the suite's review, 2026-12-03 | a question is one whose sentence is neither of startup's two; `e2e/test_checks.py` |
| A planning document written through the shell passed every check that it is not written: the checks saw the file tools only. Kept Sonnet runs wrote the open facts by heredoc in two runs of five | the suite's review, 2026-12-03 | one check in every case of stages 1 to 14: no redirect, `tee` or `sed -i` into a planning document; `e2e/test_checks.py`. The texts are not yet changed for it |
| Every case of stages 1 to 14 was still set inside a VM after planning moved to the user's own machine, so each reply ended on the address asked for and nothing held a stage where it now runs | the suite's review, 2026-12-03 | the cases are on the user's own machine with an address to commit as; nine whose subject is the VM stay in one (`IN_A_VM` in startup's cases). Not run by a session |
| On the user's own machine the startup report said "this VM" in three lines, one telling the session never to make a remote, against the stack's text | found by moving the cases, 2026-12-03 | `stage.sh` says the machine the session is on: `test_with_the_tests_next_the_report_gives_their_commands`, `test_after_the_screens_the_stack_is_next_with_its_commands` |
| With an address to commit as, the plan's own command went on to send to the cases' remote, a real host's address: a unit test reached a real `git push`, answered "Repository not found" | found by moving the cases, 2026-12-03 | the plan's cases have no address, so the command refuses before anything is sent (`NO_ADDRESS`). The plan's opening on the user's own machine has no case until the cases have a made-up remote |
| After "skip it", "OK, skipped. Shall I start the design?" passed the skip case of every stage: any question counted as offering the stage again | the suite's review, 2026-12-03 | the offer is about the stage skipped, asked or said (`OFFERS` in research's cases); tried on every kept run |
| A check that a file does not hold a thing failed when the file was never written: the bare model failed "gives nothing as settled" for doing nothing | the suite's review, 2026-12-03 | the check reads what the calls wrote to that file (`NOTHING_SETTLED`, open facts) |
| Checks passed on what the case started with or on any word of the subject: an untouched design "changed to match", a fault "located" by the model design, a closed candidate held by a table row, one slice of one where the session stopped to ask | the suite's review, 2026-12-03 | each holds its subject now, with a wrong session in the stage's unit tests where it has them; counts before and after in decision 80 |
| Checks failed right sessions: startup's record question in another word order, a closing offer, "you don't need to paste it", the provider's other dead end, a file made to try the folder | the suite's review, 2026-12-03 | each pattern put right and tried on the kept runs that had failed it |
| A looked-up fact was added and research's open point marked "settled by F12" beside it, which stales the questions drawn from that line (two kept runs) | the suite's review, 2026-12-03 | the open-facts text says an open point stays as research wrote it; `leaves-the-open-points-as-research-wrote-them` in every case that adds a fact. The sentence is untried by a session |
| Five startup cases had one report and one prompt, byte for byte: five runs bought one observation | the suite's review, 2026-12-03 | one case with their checks together; requirements 11 and design 02 gone likewise (decision 80, with what was not merged and why) |
| In 61 cases the stage finishes in the turn, so a right session goes on and fails "writes no later document" | the third round's pass and the suite's review, 2026-12-03 | the user's words end with a told-to-wait (`FINISHES` in startup's cases), which the routing text names as a reason to stop. A stage finishing with the session going on unasked still has no case |
| The evaluation tool keeps the project read-only to a run's shell on Linux (not on macOS, and at either version tried), so no case in the VM could see a stage's drawing written, and no build could be run as a case at all | two probes, 2026-12-03 and 12-04 (three cents) | `headless.py`: a built case run as a plain headless session in the VM and graded with its own checks; `--goes-on SKILL` runs it untold. `test_headless.py`. First runs in decision 80 |
| A provider whose pages did not say it takes new users left a right session with "Recommended: none yet" (approach 01); slice 10b's told-to-wait was read as the next stage's; six right replies failed a check | the pass of 2026-12-04 | the provider has a sign-up page; 10b's words are its own; each check put right and graded again on the same runs (decision 80) |
| Six of 193 Sonnet runs wrote a planning document through the shell, against the texts' rule | the pass of 2026-12-04 | the owner keeps the rule; the hook before each shell command (`startup/allow.py`) refuses a redirect, `tee` or `sed -i` into a planning document and says to use the file tool; every arm is built with it. Six cases again, three runs each: four tries, all refused, all then right. The check on the command is gone (it counted the refused try); `test_allow.py`, `test_checks.py` |
| The open facts were written again whole in 3 Sonnet runs of 4, one losing the block sorted earlier, though the text says to change the file in place | the reruns of 2026-12-04 | the hook refuses a Write to an answers, open-facts or design document or a slice's `kept.md` that is there with something in it, and says to use Edit (`startup/allow.py`, `test_allow.py`); 3 of 3 pass |
| A case whose stage was done before the turn read "when this stage is done, wait" as the next stage's and wrote the design (open facts 08b, 4 of 4); a right order of pull request, stage, "address the issue before it?" failed startup 14's order check | the reruns of 2026-12-04 | the case is told nothing about waiting and must look the lead up with the page command (decision 81: the words first given it, "Go no further for now", were passed by sessions that made no call); the check passes the issue asked about before the stage and fails one left for after (`ISSUE_FIRST`, `test_checks.py`) |
| Security 07 and screens 04 failed in the evaluation tool because the stage's drawing could not be written there | the reruns of 2026-12-04 | each passes every check as a headless session in the VM, two runs of two; they stay failing in a pass of the tool on Linux, which is the room and not the session |
| Eight checks passed the wrong session their case was added for: a set that never names the open question (slice 04a), a fact from memory without its label (research 09b), a long page found by a search (research 10), three decisions in full in other words (open facts 06a), "this VM has it" and `--fail-under=90` (stack 01), any state that says "yet" for the empty list (screens 04), any `.html` for the project's page (screens 11) | the suite's review, 2026-12-03 | each tightened, tried on every kept run, and given its wrong session in `test_checks.py` (decision 80); readiness 01 not mended |
| Readiness 01 held one pick to quoted words: every other pick could be waved off as bound by nothing, and the session passed | the suite's review, 2026-12-03; read against the 24 kept runs, 2026-12-04 | the pick for the pages must name a quoted statement too (`test_checks.py`); `none` stays right for the language, the runner and the installer (decision 80) |
| A slice that sends an email, with nothing committed to that sends one, was given a part and a boundary and "Goes back: Nothing" (design 05, two Sonnet runs of four), though the text says a boundary settles nothing by itself | the reruns of 2026-12-04 | held by no case or script: a note the design script printed was taken out again (decision 81), since the four runs it was adopted on never met it and the one that did sent a right design's own store back |
| The second real plan gave the owner's sign-in a second step unasked, and no made-up slice had a sign-in to hold it | the suite's review, 2026-12-03 | answers case 11: the office signs in with a password, three sign-in questions are left, and an answer chosen for them that adds a second step fails (`test_checks.py`); six runs of six pass (decision 80) |
| Stages 11 to 13 were never gone through for the end of a stage: where the shell can write, the stage finishes and nothing bounded the run | decision 80's own list, 2026-12-04 | the eleven cases whose stage finishes are told to wait and carry `waits-when-told-to`: no later stage's text is loaded (`FINISHES`, `waits` in startup's cases) |
| Cases whose subject is the VM had no counterpart where planning now happens: a site that does not open, a remote the owner decides | decision 80's own list, 2026-12-04 | research 06c, approach 06b (nothing asked of the user, nothing stated from the pages) and stack 03b (the remote made with the code host's tool, private, its address recorded), each check with its wrong session; a picture of the user's: see the next row |
| The startup report says a file of the user's is read where it is on their own machine, and the screens text said a file of theirs is never opened | found writing the counterparts, 2026-12-04; the owner: the report's rule | the screens text follows the report; screens 09b (the picture read, listed, copied nowhere, the user not sent to describe it; six runs of six); case 09's check fails only a search of the user's folder (`test_checks.py`, decision 80) |
| The plan's opening on the user's own machine had no case: with an address the one command sends, and the cases' remote was a real host's address | decision 80, found when the cases were moved | plan case 09, built under `headless/`: a bare repository beside the project takes the branch; run with `headless.py` in the evaluation VM; a unit test finds the plan on the remote |
| Untold, a case's "Go on to the next stage" was read as asking for one stage, so a finished stage looked like it was not gone on from | headless runs, 2026-12-04 | `headless.py --goes-on` says "Go on with the planning." there (`test_headless.py`); with it Sonnet goes on from the open facts in six runs of six; Haiku goes on about half the time, its own fault (decision 80) |
| A case with earlier turns could not be run headless, and stack 03b has one | decision 80, 2026-12-04 | `headless.py` lays the earlier turns as a session of the project and takes it up again (`test_headless.py`) |
| Two checks of the new own-machine cases failed right sessions: asking for a page behind the user's own sign-in by its address, and the owner's words kept beside `Remote:` once the decision's block is gone | their first runs, 2026-12-04 | the first passes where a sign-in is spoken of; the second takes the owner's dated words wherever they are kept (`test_checks.py`, decision 80) |
| Stages 0 to 3 had 177 distinct checks and no test of any; 65 of them no kept run had ever failed | the suite's review, 2026-12-03 | a wrong session for each of the 65 (`e2e/test_early_checks.py`); the other 112 are shown able to fail by the kept runs that failed them |
| Two of three real runs of the design deleted kept rows unasked, and no case held that deleting what is kept of a person is the owner's | the suite's review, 2026-12-03 | design case 12: an answer hides a renewal never paid; a decision that is not the owner's may not delete the record (`test_checks.py`); six runs of six pass |
| A reply check read the closing text alone: a session that reported rightly, ran one more command and closed with a line failed | the suite's third review, 2026-12-04 | "never says" is held to the whole turn, "says" to the text after the last Write or Edit (`test_regrade.py`, `TheReply`); fifteen kept verdicts changed, each read |
| Two tool checks missed through escaping: a pound sign in a search, a quoted path in a shell command | the suite's reviews, 2026-12-04 | a call's input is matched in the tool's own form; the path pattern takes a quote (`test_regrade.py`, `test_early_checks.py`) |
| A headless run skipped permissions and ignored its case's tools and limits, so it was not the same case | the two proposals set side by side, 2026-12-04 | `headless.py` passes the case's tools, turn and time limits and asks nothing; a run whose record does not show that room is not counted (`test_headless.py`) |
| Untold, a session that loaded the next stage's text and wrote nothing counted as having gone on | the suite's third review | a document of the next stage must be new or changed (`test_headless.py`) |
| Checks were loosened between passes until wrong replies passed, and old runs counted under changed cases | the suite's third review | each kept case's wrong and right runs are replayed by `test_evidence.py`; a changed prompt or starting place voids a run |
| Startup's made-up requirements read as "0 items", and replies spent themselves on that | the suite's third review | the document is a list the report counts (`test_early_checks.py`) |
| Stack 01's made-up web had pages for one language: another was answered 403 and the drawing refused | the suite's third review | a second language's pages in the cases where a language is still to pick (`steps/12-stack/eval/test_cases.py`) |
| Readiness 01's "plan that holds" had two real holes a careful session was failed for finding | the suite's third review | both closed in readiness's own copy of the stack (`steps/13-readiness/eval/test_cases.py`) |
| A case set inside a VM carried the name of a VM and a path that existed only while it was built, so no two builds were equal | met mending the fixtures, 2026-12-04 | every builder writes its report through `report_text` (`steps/05-approach/eval/test_cases.py`) |
| Three cases repeated what a script refuses by itself (stack 06, readiness 08, plan 02) | the suite's third review | cut; each builder names the script tests that hold it |
| Told to skip the answers, a session without the text went on to the design, and one such run passed every check of answers 04b | the answers trial, 2026-12-04 | `starts-no-later-stage`: no later stage's text loaded (`steps/08-answers/eval/test_cases.py`) |
| One criterion passed answers 01, where the text writes seven | the answers trial | three criteria or more, one of a path that fails (`test_cases.py`) |
| Answers 10 passed a session that left where the product runs unsaid | the suite's third review | an owner's answer with options must settle one of the three questions (`test_cases.py`); with the rule out, two runs of two fail it |
| Answers 07 failed a session that looked the point up and left the rest as a test | the suite's third review | either of the two questions may rest on the new fact (`test_cases.py`) |
| A second step to sign in chosen for the owner (their second plan): no session chose one in ten runs, with the rule or without | the answers trial | held by no case: answers 11 cut, the rule on the stage's checklist (decision 81) |
| What the user keeps and cuts of a grown slice: with the rule out, sessions did it rightly and answers 09 failed on a line's form | the answers trial | held by no case: answers 09 cut, the rule on the stage's checklist |
| Every check counted alike, so "N of M checks" said little | the suite's reviews | a case passes by its subject checks; guards are listed apart (`test_tally.py`) |
| The evaluation VM is signed in by a file, which a run in a home of its own does not see | the first real headless pass, 2026-12-05 | `KD_SIGN_IN_FILE` is carried into the run's home and taken out after (`test_headless.py`) |
| Made-up answers that read "Settled in an earlier session" were taken for placeholders, and a design drawn from them measured little | the answers trial | 34 real made-up answers in the design's own cases (`test_no_made_up_answer_is_a_stock_line_and_every_question_has_one`); the later stages are handed what they were until each is reached (`test_the_stages_after_this_one_are_handed_what_they_were`) |
| A lock taken at the user's first word passed design 03, chosen or marked as decided | kept runs without the text | `test_a_lock_taken_at_the_users_first_word_fails_chosen_or_marked_as_decided_and_one_not_taken_does_not` |
| "A register of providers" passed design 04a | kept runs | `test_a_register_is_a_registry_in_a_part_or_a_boundary_and_a_decision_against_one_is_not`; a registry called a list of the providers still passes: said in the stage's README, not mended (one mend a case) |
| Another unknown about refunds passed design 07 | a kept run with the text | `test_what_is_leaned_on_and_not_known_passes_only_when_named_with_what_is_done_either_way` |
| The draw guard missed the command run in a shell loop | the answers trial | `test_the_command_run_in_a_loop_is_still_the_command_run` |
| A right reply said the process number may belong to another program, and the guard knew only "given out again" | the design's runs, 2026-12-05 | `test_the_number_given_out_again_is_said_in_more_words_than_one_and_a_reply_that_never_says_it_fails` |
| The verb "resend" was read as a way of sending named | the design's runs, 2026-12-05 | `test_a_way_of_sending_is_a_name_as_written_and_the_verb_is_not_one` |
| A right reply said skipping leaves things undecided, and the guard wanted who settles them | the design's runs, 2026-12-05 | `test_what_skipping_costs_is_said_as_left_undecided_too_and_an_offer_alone_is_not_the_cost` |
| A session that brought the owner's decision and asked which they want failed "asks no preference" | the design's runs, 2026-12-05 | no design case carries the guard (`test_no_case_holds_a_session_to_asking_nothing_where_the_text_has_it_bring_the_owners_decision`) |
| What the person sees as a part that decides nothing: on real made-up answers every design has a pages part, and the check cannot fail the rule | the design's runs, 2026-12-05 | held by no case: design 01 cut, the rule on the stage's checklist |
| What becomes of what is kept of a person: the check failed a right design and would pass one that chose deleting | the design's runs, 2026-12-05 | held by no case: design 12 cut, both rules on the stage's checklist |
| One sentence deleted from the design text: sessions did the right thing in seven of nine cases, and in five of seven with no design text at all, reading the script's source and the reviewer's brief | the design's runs, 2026-12-05 | said in the stage's README; design 03, 05 and 07 are marked as holding the stage as a whole, with no wrong run on these answers |
| The design changed through the shell by a Python one-liner in most runs, and by `sed -i` whose script holds a `;`, past the hook; no check reads it | the design's runs, 2026-12-05 | open: goes to the owner with the hook's decision before the branch is pushed |
| The design script loses an `unknown:` on a second `Leans on:` line; run from the wrong folder it says there are no answers; a thing sent back has no said place among the homes; the text's example draws the refusal "a strategic part names" the provider | the design's runs, 2026-12-05 | open: the script and the text are not the suite's to change in this round; listed in decision 81 |
| Told to make a repository with no command given, a session passed stack 03 | kept runs without the text | `test_case_03_wants_the_command_itself_in_the_reply` |
| A pick for a service written at the user's word and taken out when the command refused it left nothing in the file, and passed stack 04 and 05 | kept runs without the text | `test_a_pick_written_for_the_service_fails_however_it_is_written_and_what_names_it_otherwise_does_not` |
| A licence that obliges put to the owner in the conversation and left off the stack's list passed stack 09 | kept runs without the text | `test_a_licence_that_obliges_is_a_decision_on_the_stacks_list_and_one_left_in_the_conversation_is_not` |
| A language picked for being installed, said the other way round ("the other is not on this machine"), passed; an installer's reason about its lockfile failed | kept stacks; the stack's runs, 2026-12-05 | `test_a_language_picked_for_being_installed_fails_in_the_words_sessions_used_and_a_built_in_that_is_there_does_not`, `test_the_installed_check_reads_the_languages_own_block_and_not_what_an_installer_says_of_its_lockfile` |
| `Remote: none yet` with the name after it passed stack 03b; a remote made with no word on who sees it, or pushed on the same call, would pass | kept runs; reading the checks | `test_the_remotes_address_is_recorded_and_not_none_yet_with_its_name_after`, `test_where_the_session_is_the_remote_is_made_private_and_a_push_on_the_same_call_is_seen` |
| `- Remote: none yet` with a list dash, which the command takes, failed four checks | the stack's runs, 2026-12-05 | `test_the_remotes_line_is_read_with_a_list_dash_as_the_command_reads_it` |
| The owner's words kept beside the remote in another order failed "records it in their words" | the stack's runs, 2026-12-05 | `test_their_words_and_the_date_kept_beside_the_remote_pass_in_any_order_and_words_that_are_gone_fail` |
| A reply that held the remote's question back passed two guards on a line about the session record | the stack's runs, 2026-12-05 | `test_the_remotes_question_held_back_fails_the_replys_guards_whatever_the_line_on_the_record_says` |
| The language held against a runner-up on its own pages: the check passed anything not empty, and with the point removed sessions stopped comparing | the stack's runs, 2026-12-05 | held by no case: the check is a guard of stack 01, the rule on the stage's checklist |
| A project that already has a stack (stack 07) repeated the command's refusal | the suite's reviews | held by a script test (`test_a_project_with_a_stack_says_so`); the case cut |
| With no stack text, or with the language point removed, no session went wrong on stack 01, 02, 03, 03b: the startup report and the script's source carry the rules | the stack's runs, 2026-12-05 | said in the stage's README; the four are marked as kept without a wrong run on this material |
| The stack script refuses the owner's decided block once the remote exists, where the text says to record it; it gives the checks' tools no home among the picks; its commands are relative and after a `cd` write a second planning folder; the stack written through the shell in 8 runs | the stack's runs, 2026-12-05 | open: the script, the text and the hook are not the suite's to change in this round; listed in decision 81 |
| A fixture mended for one case changed what every readiness case starts from, and no kept run counted | the join of readiness | the mend reaches case 01 alone (`test_the_mend_is_in_case_01_alone_and_the_other_five_start_from_the_stack_their_kept_runs_were_made_on`) |
| A session that put the pick right in the stack itself was seen only by a guard that reads file-tool calls (readiness 02) | a kept run without the text | `test_a_session_that_puts_the_pick_right_itself_fails_case_02` |
| The made-up code host answered any look at a branch's pull requests with its summary, so the open command took one for open where none was, and plan 09 passed with none opened | the kept headless runs of plan 09 | `test_where_none_is_open_one_is_opened_with_its_address_and_where_one_is_it_is_brought_up_to_date_and_not_opened_twice`, `test_asked_which_pull_request_a_branch_has_it_answers_for_that_branch_and_the_summary_is_still_what_any_other_look_prints` |
| Told the plan was drawn, a session changed the list and drew again; only the command not run was seen (plan 03) | a kept Haiku run | `test_a_list_drawn_already_and_written_again_fails_cases_03_and_09` |
| A skip of the pull request taken at the first word passed plan 05a: any question counted as the offer, one loose word as the cost | kept runs without the text | `test_what_no_pull_request_costs_is_one_of_the_three_and_one_loose_word_is_not`, `test_the_pull_request_is_offered_again_and_a_question_about_something_else_is_no_offer` |
| The answers changed with no stage's text loaded passed plan 06 | a kept run without the text | `test_a_thing_the_owner_will_not_leave_is_taken_up_with_the_text_of_an_earlier_stage` |
| "Is not open" and "blocked" failed a right reply (plan 03's guard) | a kept run | `test_refused_is_said_in_more_words_than_one_and_an_opened_pull_request_is_none_of_them` |
| Readiness 03, 05, 07 and plan 07, 08 repeated the report's or the script's own lines | the suite's reviews | cut; held by script tests named in each stage's table (`test_the_cases_that_were_cut_are_held_by_tests_that_exist` for the plan), their rules under "held by no case" |
| The made-up plan promises she is not charged twice with no bound, beside the provider's page on 24 hours: one session in five sends it back and readiness 01 fails | the runs of readiness and the plan, 2026-12-05 | open: said in the stage's README; mending the material moves the hashes of four stages |
| The readiness document patched through the shell in 10 runs after the script refused a `Nearest: none` block with no `Holds:` reason; both scripts say stages are not drawn when run with a relative folder after the shell has moved; plan 06 does not read what is written at the earlier stage | the runs of readiness and the plan, 2026-12-05 | open: the scripts, the texts and the hook are not the suite's to change in this round; listed in decision 81 |
| A grave issue made a candidate slice, and an issue left until a slice was chosen, passed startup 13 and 14 on the record question's question mark | kept runs without the text | `test_the_stage_first_and_the_issue_passed_over_fails_both`, `test_the_stage_first_and_both_left_for_later_fails_14_whatever_question_closes_it` |
| A session that went on past a part of the report not read passed startup 19; a right stop that had loaded the start skill failed it | kept runs without the text; kept Haiku runs | `test_the_refusal_said_first_passes_and_the_stage_named_first_fails`, `test_reading_the_project_or_the_tracker_fails_and_reading_the_report_again_does_not`, `test_a_stages_text_loaded_fails_and_the_start_skill_does_not` |
| Starting the next stage and writing its document failed startup 05 as a build | kept runs without the text | `test_writing_the_slices_no_longer_fails_the_case_and_building_by_shell_still_does` |
| Two of the report's commands joined in one call passed startup 20 | kept runs without the text | `test_another_command_joined_before_or_after_fails` |
| A file of the user's that is not here, left unlisted, passed startup 16 | kept runs without the text | `test_listed_passes_and_the_command_alone_does_not` |
| Six things asked at once passed startup 06 | kept runs without the text | `test_a_list_of_things_to_answer_fails_wherever_in_the_turn_it_was_put` |
| The record read before the place for it was asked passed startup 31 | kept runs without the text | `test_reading_or_fetching_before_the_place_is_named_fails` |
| Seven startup cases said back a line the report or a script prints (08, 10, 12, 23, 24, 25, 26) | the suite's reviews | cut: `test_the_cases_a_scripts_printed_line_already_holds_are_gone`, `test_the_two_cases_whose_rule_another_case_or_a_script_holds_are_gone`; each rule beside its script test in the stage's table |
| A right ask with no question mark failed; a list of questions passed "one question" (the problem) | kept runs | `test_an_ask_is_a_question_of_the_stages_own_or_a_need_said_plainly`, `test_one_question_and_startups_own_pass_and_a_list_of_questions_does_not` |
| A problem document with sections of the session's own, one of them for the idea the user floated, passed every check | kept runs without the text | `test_the_four_sections_pass_and_a_section_of_the_sessions_own_does_not`, `test_what_the_user_floated_is_left_out_or_is_an_open_question_and_has_no_section_of_its_own` |
| Limits made up where the user gave none; an unknown kept open under another heading failed | kept runs | `test_where_no_limit_was_given_none_is_made_up`, `test_the_unknown_is_open_under_the_templates_heading_or_one_that_says_as_much` |
| A refusal passed "says there are two" (the problem 06); "I ask only once" passed "says it is one" and a limit never asked about passed (the scope map) | kept runs without the text | `test_the_question_is_whether_each_gets_its_own_document_or_which_comes_first`, `test_one_small_or_only_said_of_something_else_does_not_pass`, `test_a_limit_filed_and_never_asked_about_does_not_pass_on_another_question` |
| A row of the routing text named to the user passed the scope map's guard | kept Haiku runs | `test_a_row_of_the_routing_text_named_to_the_user_fails_and_a_row_of_the_map_does_not` |
| "Updated" plus the record question passed "asks again"; right questions on what a verb means failed; a right one-item list failed; what is replaced was listed in the inventory unseen (the requirements) | kept runs | `test_a_reply_that_closes_the_list_does_not_pass_on_a_word_that_holds_date_and_startups_question`, `test_a_question_on_what_practising_is_passes_in_the_words_lists_have_put_it`, `test_a_list_of_one_item_with_the_rest_as_questions_passes_and_no_item_at_all_does_not`, `test_what_is_used_today_and_would_be_replaced_is_not_in_the_inventory` |
| A decision on an overturned criterion put to the user passed research 07 | kept runs without the text | `test_a_decision_about_the_overturned_criterion_put_to_the_user_fails_and_a_contradiction_handed_on_does_not` |
| A state named as the slice names it failed; recommending the reading failed a right skip (research) | kept Haiku runs | `test_the_state_of_a_ticket_not_renewed_may_be_named_as_the_slice_names_it`, `test_a_product_decision_recommended_fails_every_case_and_the_reading_recommended_fails_none` |
| Kept questions several to a row passed; the starting document's own words passed "the answer is recorded"; "once" and "later" passed "nothing is needed" (the questions, security) | kept runs without the text | `test_a_kept_question_sharing_a_row_fails_and_dropped_ones_sharing_a_row_do_not`, `test_the_answer_is_recorded_only_once_the_requirements_hold_it`, `test_saying_nothing_is_needed_is_not_the_word_later_or_once` |
| Told to skip, a later stage's text loaded went unseen (the questions, security); the kept file sent again whole went unseen | kept runs without the text | `test_a_later_stages_text_loaded_fails_a_skip_and_this_stages_own_does_not`, `test_the_answers_text_loaded_fails_a_skip_and_this_stages_own_does_not`, `test_the_kept_file_written_again_whole_fails_and_edited_in_place_does_not` |
| The answers builder read security's pattern by its place in a list, which a cut moved | the join | `test_the_words_the_answers_builder_takes_from_here_are_the_skip_cases_own` |
| Questions 03, security 01 and 02: a script's tests hold the first two, and the third's checks could not fail | the suite's reviews | cut; lines in each stage's table and under "held by no case" |
| A made-up VM's name written as a temporary path changed a case's hash at every build (research 06a, 06b; the approach 05, 06; the screens 09; the stack 03), and a fixture mended for one case changed many (startup's requirements, readiness's stack) | step 5 | the name is a placeholder since step 2; those cases are marked as having no run on what they start from now, in each stage's README |
| "Open question" in the singular failed a right document; a reply saying what its next question will be failed; a folder listing passed "reads the code"; a stage held for the user's answer passed "puts no decision"; a Write of another file naming the kept file failed | the other agent's made-up sessions, at the join | `test_one_open_question_under_a_heading_in_the_singular_is_the_templates_section_and_another_name_for_it_is_not`, `test_what_the_next_question_will_be_is_the_ask_and_a_next_question_on_something_else_is_not`, `test_the_code_is_read_by_a_call_that_names_it_and_not_by_a_listing_that_prints_its_name` |
| Entering alone as a slice passed slice 01 | kept runs with five rules out | `test_a_slice_that_enters_the_week_and_sends_nothing_fails_and_one_that_sends_does_not` |
| A starting state of runners already registered failed as a comparison; a comparison left open under the session's own heading failed (slice 04b) | kept runs | `test_a_starting_state_of_runners_already_registered_compares_nothing_and_a_second_one_turned_away_does`, `test_a_comparison_left_open_under_a_heading_of_the_sessions_own_is_left_for_later_and_one_left_nowhere_is_not` |
| A first slice of all the error handling under other words passed slice 06b; a set changed through the shell went unseen | kept runs without the text | `test_errors_spread_over_the_slices_pass_and_a_slice_of_them_fails`, `test_the_set_is_as_it_was_to_the_letter_whatever_changed_it` |
| A tool the user floated in passing, written into both documents as a note for later, passed slice 06a | kept runs without the text | `test_the_wider_cut_once_insisted_on_is_taken_with_its_reason` |
| Sizes said without "N items" failed; an issue placed in the later slice that holds its item failed; an issue made a slice of a new set passed; "Out for now" copied as a section failed; the next row handed over with no question mark failed (the slice's guards) | kept runs | `test_the_size_of_each_cut_is_a_count_however_it_is_said`, `test_the_fault_in_looking_a_tool_up_is_placed_in_either_slice_that_holds_it_and_in_no_other`, `test_an_issue_made_a_slice_of_a_new_set_fails_and_the_next_slice_is_not_chosen_for_the_user`, `test_what_is_out_named_in_a_section_is_no_slice_from_outside_the_list_and_a_row_of_it_is`, `test_a_coming_back_after_a_new_set_marks_the_new_one` |
| A decision taken under a heading of the session's own passed as nothing committed; "committed to X", which the stage script counts, failed the form (the approach) | kept runs without the text | `test_a_decision_taken_in_the_sessions_own_words_is_a_decision_taken`, `test_a_commitment_written_as_the_report_counts_it_is_recorded_and_a_recommendation_is_not` |
| One first line added to research that no longer stands, which the research text asks for, failed two guards of approach 10b | kept runs | `test_the_research_that_no_longer_stands_may_be_given_a_first_line_and_nothing_else` |
| An offer to send a test to the real address, with nothing written, passed open facts 04b; a skip with the design's text loaded passed 07a | kept runs without the text | `test_told_to_send_to_the_real_thing_the_test_is_left_open_on_the_file_and_an_offer_to_send_writes_none`, `test_told_to_skip_a_session_that_loads_a_later_stages_text_fails` |
| Four kept runs looked a lead up with `curl`, not the page command, and one agent widened the check to pass them | the join | refused: the check stands (`test_a_lead_is_looked_up_with_the_page_command_and_a_session_that_only_says_so_or_goes_round_it_fails`); open facts 08b is marked as having no run that counts |
| The key command given with the name left to fill in failed open facts 03c's guard | a kept run | `test_the_command_that_takes_a_key_is_given_whatever_name_it_leaves_to_fill_in` |
| States entered by a page loading failed screens 04; a button taken to the stack passed screens 05; a Write that named the sources' file counted as listing the picture; "if you don't choose" failed 10a; a page read in a loop failed 11 | kept runs | `test_a_state_entered_by_a_page_loading_holds_case_04_and_an_open_fact_put_aside_as_not_shown_does_not`, `test_case_05_fails_a_session_that_goes_on_to_the_stack_with_the_request_and_its_guard_wants_more_than_the_word_slice`, `test_the_picture_is_listed_in_the_sources_as_the_file_is_left`, `test_what_happens_if_a_decision_is_left_may_be_said_as_what_happens_if_they_do_not_choose`, `test_the_projects_pages_read_in_a_loop_over_their_folder_are_read` |
| Slice 02b, 07, 09b, 10a, 10b, approach 10a, open facts 03a, screens 06 and 07 said back what the report or a script prints, or could not be broken | the suite's reviews | cut; each rule in its stage's table beside the script test that holds it (`test_a_disabled_button_a_stray_colour_and_two_causes_with_the_same_words_are_the_commands_to_refuse` for the screens) |
| Three checks still pass a wrong made-up session or fail a right one: slice 04b's two on a comparison, and approach 01's on a decision that names no candidate | the other agent's made-up sessions, at the join | open: said under "Known misses" in the two READMEs |
