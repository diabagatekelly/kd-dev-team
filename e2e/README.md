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
