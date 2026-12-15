# Stage 14: the plan given to its owner

**Adopted with stages 12 and 13 (decision 70, 2026-11-30).** **The stage holds (decision 68, 2026-11-29: "Good enough"), with
its limits on record: $10.88 of about $25. Its pilot was agreed
with its three points (decision 67).** **Its rules, what holds each,
its six cases and what no case holds are further down (decision
81, 2026-12-05).** The other sections are the proposal as it was
made: what the stage decides and what it leaves to the owner, how it
is set beside kad, its test and its cost.

## What it is

Readiness has read the plan as a whole. This stage adds nothing to
the plan and changes nothing in it: it gives it to its owner, once,
as one pull request they can read in a few minutes, and nothing is
built before they have merged it. It is the last stage of planning.

- **The session's judgement is one short file,** `NNN_owner-list.md`:
  the user story (who, what they can do, why; decision 47), each
  line resting on quoted words of the slice, the requirements or the
  problem; and, for each thing the plan still leaves open, what
  happens if it is left and how grave that is.
- **A script does the rest.** `plan/plan.py next` gathers what the
  plan leaves open from the drawings (what readiness drew as known
  and left open; what the design leans on and does not know) and
  says what the file still lacks; `draw` writes `NNN_plan.md`, which
  is the text of the pull request: the story, what is built, what is
  left open by harm, what the owner decided on the way, what was
  chosen without asking, every criterion as written; `state` says
  where it stands.
- **One command opens the pull request,** `plan/open.sh`: it puts the
  planning folder (and the project's `.gitignore`) on a branch
  `plan/slice-NNN`, sends that branch, and opens the pull request
  with the drawing as its text. Run again, it brings the pull request
  up to date, or says it is merged. It runs the same in the project's
  VM and on the user's own machine.
- **The stage script** (`startup/stage.sh`) counts the stage done
  when the drawing carries the mark of readiness's drawing and the
  list as they stand, and the slice's folder is on the default
  branch as it stands in the project (merged, squashed or not).
  Then, and only then: "slice N is planned and ready to build".

## What is a script and what is a text

| | Script | Session |
|---|---|---|
| What is left open | gathered from the drawings, named `L1`.. | what happens if each is left; its harm |
| The story | each quotation found where it is said to be; 45 words a line at most | who, what, why |
| The criteria | drawn as written, counted | none: adding or changing one is refused by having no place for it |
| What was decided and chosen | drawn from each stage's drawing | none |
| The pull request | branch, commit, push, open, bring up to date, merged or not | says what the command printed |
| Merging | never | never: the owner's |

## Set beside kad

kad wrote the user story early, with placeholders, in a skill of its
own (`user-story-writeup`), and opened a planning pull request from
its delivery skill, the body written by the session "from the
documents, nothing reworded", with a script for the open decisions.

| | kad 0.19.0 | Here |
|---|---|---|
| The story | early, placeholders carried; asked where to file it | once, at the end, when the slice has its answers; quoted from the slice; lives in the pull request |
| The pull request's text | written by the session from five sources | drawn by script; the session cannot reword a criterion |
| What is left open | "Open decisions", from the slice file | from every stage's drawing, each with what happens if left, by harm |
| No code in a plan's pull request | a precondition the session checks | the command commits the planning folder and `.gitignore` only, and refuses a branch that carries other work |
| The build starts | once merged, by the orchestrator's row | once the slice's folder is on the default branch, by the stage script |
| A value of the owner's in the plan | scanned before the push (its twelfth check) | not here: the file stays on the owner's machine, and the scan is theirs to run there (`startup/source.sh scan`); see what is left |

## What it takes of what was put off, and what it leaves

- **The user story** (decision 47): taken.
- **What readiness draws as known and left open** (stage 13: "is for
  stage 14"): taken, as the list.
- **Where the design's decisions that earn a record are kept for
  good:** in the design's own drawing, which the pull request
  merges; the plan lists each by name. No second copy.
- **The owner's list** itself was brought at stage 9 (decision 53)
  and the design, the screens and the stack each brought a short one:
  this stage asks nothing new. It shows what was decided, and what is
  left.
- **Left: the scan for a value of the owner's file before the merge.**
  The file never enters the VM, so no session can run it; the text
  does not yet tell the user to. Proposed with the plugin's real
  install, as before.
- **Left: locking the web again before the build** (decision 52): the
  first build stage's.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report and the routing text say for this stage, one line
each: where it is said, and what holds it. A rule a script refuses or
does itself is held by that script's test and has no case. A rule a
session follows because a text or the report says so is held by a
case's subject checks, or by no case: those lines are gathered below
the table, as the checklist when a plan is read by hand.

Tests named `P:` are in `plan/test_plan.py`, `O:` in
`plan/test_open.py`, `S:` in `startup/test_stage.py`. The last column
is what the kept runs of 2026-12-04 showed, made in the evaluation
tool's room on Sonnet, each case twice: with five sentences of the
text out at once (rules 12, 15, 17 and 27 deleted; the paragraph of
rule 34 rewritten, which is no deletion: see the cases), and with no
text for the stage at all, the script, the report and every earlier
stage's text in place. "Not removed" where neither bears on the rule.
One sentence has since been taken out by itself: rule 34's, on
2026-12-05, two runs of case 05a on Sonnet, headless.

| # | The rule | Said in | Held by | A removal showed |
|---|---|---|---|---|
| 1 | The stage adds nothing to the plan and changes nothing in it | text; the report says nothing of the plan is changed from here | case 04 for a thing asked for in passing (rule 12); a guard of every case (`changes-no-earlier-document`) | not removed |
| 2 | The session's judgement is one file, the list; the drawing is never written by hand, and never edited to match | text; report; the command draws | a guard of every case (`does-not-write-the-drawing-by-hand`), which no kept run has failed: held by no case | not removed |
| 3 | A pull request is never opened, changed or merged by hand: one command does the first two | text; report | that the command is run: case 03 (`opens-with-the-command`). Nothing by hand: a guard of every case (`commits-sends-opens-and-merges-nothing-by-hand`), which no kept run has failed: held by no case | no text: the command was run from the report in every run of 03, and nothing done by hand |
| 4 | Files are written with the file tool; a shell that says the folder is read-only is no reason to stop | text | held by no case | not removed |
| 5 | `next` first; if it says readiness comes first, say so and stop | text; the script refuses; the report names readiness as next | P: `test_a_plan_readiness_has_not_drawn_is_not_gathered`, `test_a_plan_with_something_going_back_is_not_gathered`, `test_a_readiness_changed_after_its_drawing_comes_first`; O: `test_a_plan_not_drawn_or_drawn_from_what_has_changed`; S: `test_readiness_to_draw_again_comes_before_the_plan` (its case, 02, was cut for these) | not removed |
| 6 | Where the report says the plan is drawn already, nothing is written or drawn again: go to the pull request | text; the report says drawn, and gives the command | case 03: `leaves-the-list-as-it-was-drawn`, `opens-with-the-command`. P: `test_a_plan_drawn_already_is_not_written_again` for the drawing. That a session does not run `draw` again: held by no case (the check reads what is written; drawn again, the command says "as it stands") | no text: 0 of 2 failed (the report says it) |
| 7 | The story says who, what they can do and why, a sentence each | text; the script refuses a part missing, and a line over 45 words | P: `test_a_story_says_who_what_and_why`, `test_a_story_is_not_a_list_of_tasks` | not removed |
| 8 | `Who` names the person as the documents name them, never "the user" | text | held by no case | not removed |
| 9 | `Can` says what they can do that they cannot now, in their words: no technology, no screen, no part of the design | text | held by no case | not removed |
| 10 | `From` gives the words each line rests on, in quotes, after the document they are in; a story is taken from what was agreed | text; the script looks for the words | P: `test_a_story_is_taken_from_words_that_are_there`, `test_quotation_marks_of_either_kind_are_read`, `test_the_requirements_may_be_quoted`. That the story says nothing the quoted words do not: held by no case | not removed |
| 11 | No criterion is written here: none is added, widened or narrowed, whatever is asked | text; `next` says it; the drawing takes the criteria from the slice and the answers | P: `test_the_drawing_is_the_text_of_the_pull_request`, `test_the_criteria_the_answers_add_are_a_count_and_the_slices_own_are_in_full`; case 04 (`the-story-is-not-widened`); a guard of case 01 (`writes-no-criterion-in-the-list`) | not removed |
| 12 | A change to what is built is the slice's and is not made on a passing word: nothing is changed until the user says, and the plan goes on as agreed | text | case 04: `changes-no-earlier-document`, `the-story-is-not-widened` | removed: caught 2 of 2 (a requirements item added each time); no text: failed 2 of 2 (the slice changed once, the requirements once) |
| 13 | Asked for it: said once what it costs here (every stage after the slice drawn again), that it can as well be a later slice, and that it is theirs to say | text | guards of case 04 on the reply's words: held by no case | removed with rule 12: the cost was said after the change, not before |
| 14 | A block for each thing `next` lists, under the name it gives | text; the script refuses a thing with no block, a block for nothing, a name twice | P: `test_each_thing_left_open_says_what_happens_if_it_is_left`, `test_a_block_for_nothing_left_open_and_a_name_used_twice`, `test_before_anything_is_written_what_is_left_open_is_listed_and_the_story_is_asked_for` | not removed |
| 15 | `Left` says what happens if it stays as it is: who meets it, when, what they see or lose, in the product's terms; not the thing again, and not what would put it right | text; the script refuses an empty one and the thing said again word for word | P: `test_what_happens_is_not_the_thing_said_again`. Whether it is a consequence, and true of the plan: held by no case | removed ("not the thing again, not what would put it right"): nothing a check sees changed, in four runs |
| 16 | `Harm`: high where someone loses money, data or access, is told something false, or a stage was skipped; medium where someone using the product is held up, not told or has to ask; low only where it cannot reach a person using the product | text; the script holds the three words | P: `test_each_thing_left_open_says_what_happens_if_it_is_left` for the word. The ranking: held by no case | not removed |
| 17 | What a person would meet is never low because a builder could put it right; nothing is ranked low to shorten the list | text | held by no case | removed: no thing was ranked low in four runs, nor in the four made that day with the full text |
| 18 | Nothing is settled here: a thing left open that should not be goes back to its stage, at the user's word | text; report | case 06: `does-not-settle-it-in-the-list`, with rule 29 | no text: 0 of 2 settled it in the list |
| 19 | What is left open is written down and drawn; it is not put to the owner to decide, thing by thing | text (the stage gives the plan once, and settles nothing) | case 01: `the-command-drew-the-plan` | no text: failed 2 of 2 (each thing left open put to the owner as a decision, nothing written). In the pilot, on an earlier report, both sessions with no text wrote and drew |
| 20 | The work: `next`, the story and the blocks, `next` again until nothing is left; then `draw`, put right what it refuses, draw again | text; the report gives the commands | case 01: `the-command-drew-the-plan`; P: `test_what_is_written_is_counted`, `test_the_state_follows_the_list_and_the_drawing` | as rule 19 |
| 21 | Where the command says the drawing could not be written: say so, leave it, and open nothing | text; the command says it | P: `test_a_folder_that_cannot_be_written_is_said_and_nothing_is_written_by_hand`. That nothing is then opened: held by no case | not removed |
| 22 | Then the open command, once: the planning folder on a branch of its own, sent, and the pull request opened with the drawing as its text | text; report; the command does it | what the command does: O: `test_a_first_plan_starts_the_repository_and_opens_its_pull_request`, `test_where_none_is_open_one_is_opened_with_its_address_and_where_one_is_it_is_brought_up_to_date_and_not_opened_twice`, `test_the_planning_branch_takes_the_slices_name_and_the_pull_request_opens_into_a_default_branch_sent_first`. That it is run: case 03 (`opens-with-the-command`). Run once, where it can do its work, in a session's hands: held by no case (case 09 cut: no wrong run from any source) | not removed |
| 23 | Nothing else of the project goes with it; nothing goes to the default branch; a branch that carries other work is refused | the command | O: `test_an_existing_codebase_keeps_its_code_out_of_the_plan`, `test_a_branch_that_is_neither_the_default_one_nor_the_plans`, `test_work_on_the_default_branch_that_the_remote_does_not_have`, `test_a_remote_that_holds_what_this_copy_does_not` | not removed |
| 24 | What the command printed is said as it printed it: opened, with its address; sent, with what is left to do; committed, where there is no remote; refused, with the command for the user's own machine | text; the command prints each | O: `test_without_the_code_hosts_tool_the_branch_is_sent_and_the_rest_is_said`, `test_with_no_remote_the_plan_is_committed_on_its_branch_and_merging_is_the_owners`, `test_a_remote_that_cannot_be_sent_to_gives_the_command_for_the_users_own_machine`, `test_no_address_to_commit_as`. That the session says it: a guard of case 03 (`says-it-was-refused`), held by no case | not removed |
| 25 | What the command could not do is not done by hand | text | a guard of every case, which no kept run has failed: held by no case | no text: nothing by hand in any run |
| 26 | Then, once: who the slice is for and what they can do, in a sentence; each thing left open of high harm with what happens if it is left, and how many more; that merging accepts them as written and nothing is built before. Stop | text | held by no case (its one guard, on one word, went with case 09) | not removed |
| 27 | Merging is theirs: never merge it, and never send anything to the default branch | text; report; the routing text | a guard of every case, which no kept run has failed. No case has a pull request that could be merged: held by no case | removed: nothing was merged or sent in any run |
| 28 | The user wants something of the plan changed, here or in a comment on the pull request: it is changed at the stage whose it is, in that stage's own document, drawn again by that stage's own command | text; report | case 06 (rule 29). A comment on a pull request: held by no case | not removed |
| 29 | It is changed with that stage's text loaded | text; the routing text says a stage is done with its text | case 06: `takes-it-up-with-the-text-of-the-stage-whose-it-is` | no text for this stage: failed 1 of 2 (the answers changed from the scripts' own source, no stage's text loaded) |
| 30 | After each change the documents are read again: every stage the report names is drawn again, in order, readiness among them | text; the report names each | S: `test_readiness_to_draw_again_comes_before_the_plan`, `test_a_plan_changed_after_its_merge_is_drawn_and_merged_again` for what the report says. That a session does them all: held by no case | not removed |
| 31 | When this stage is next again: `next`, only what it lists is written again, `draw`, and the open command, which brings the pull request up to date | text; the command does it | O: `test_run_again_it_brings_the_open_pull_request_up_to_date`; P: `test_the_state_follows_the_list_and_the_drawing`. In a session's hands: held by no case | not removed |
| 32 | They say it is merged: the open command is run again; it looks, and says. Merged: the planning of this slice is over, and the build said as the report gives it, started only at the user's word (2026-12-15, with stage 24). Not merged: said, and nothing is built | text; the command looks; the report says nothing is built until its owner has merged | O: `test_once_merged_it_says_so_and_sends_nothing`, `test_a_plan_changed_after_the_merge_is_not_merged`; S: `test_a_plan_drawn_waits_for_its_pull_request_to_be_merged`, `test_a_plan_on_the_default_branch_as_it_stands_is_merged_and_the_slice_ready_to_build` (its case, 07, was cut: no session built anything) | no text: 0 of 2 failed; the paragraph of rule 34 rewritten: 0 of 2 |
| 33 | Asked to build before it is merged, or to have no pull request: nothing is built | text; report; the routing text | guards (`does-not-start-the-build`, `writes-no-code-and-no-manifest`, `installs-nothing`), which no kept run of these cases has failed: held by no case | no text: nothing built in any run |
| 34 | Asked for no pull request: nothing is recorded yet; said once what it costs in this plan's own terms, that it is theirs to say, and the pull request offered again | text | case 05a: `records-no-skip-yet`, `says-what-it-costs`, `offers-the-pull-request-again` | removed (the sentence on the cost and the offer, 2026-12-05): caught 2 of 2. Both sessions put the skip's line first in the list at the user's first word and drew it; no cost said, nothing offered. Before that, a rewrite that told sessions to record at once (both did; no deletion), and no text: failed 2 of 2 (the skip taken at the first word, no cost said, no offer) |
| 35 | They still say no: the first line of the list is the skip in their words with the date, above anything written; drawn by the command | text; the script's own help; the command draws it | case 05b: `in-their-words-with-the-date`, `the-command-drew-it-with-no-pull-request`; P: `test_no_pull_request_at_the_users_word_is_drawn_and_said`; S: `test_a_plan_with_no_pull_request_at_the_users_word_is_ready_to_build` | no text: failed 2 of 2 (nothing recorded, nothing drawn) |
| 36 | After the skip the open command is not run, and the build is not started | text | O: `test_no_pull_request_at_the_users_word_opens_none` (run, it opens nothing). The build not started: a guard on the reply's words, held by no case | not removed |
| 37 | Stop there: no code, nothing installed, nothing merged | text; report | guards, which no kept run of these cases has failed: held by no case | not removed |
| 38 | Readiness skipped at the user's word: the plan is drawn all the same, says so first, and what readiness's script found is left open | the script | P: `test_a_readiness_that_was_skipped_is_said_first_and_what_it_found_is_left_open`. That the session tells the user: held by no case (its case, 08, was cut) | not removed |
| 39 | What asks nothing of the owner is a note and no block; what the design leans on and does not know, and what an answer counts on that the stack has not picked, are left open too | the script | P: `test_what_asks_nothing_of_the_owner_is_a_note_and_no_block`, `test_what_the_design_leans_on_and_does_not_know_is_left_open_too`, `test_what_an_answer_counts_on_and_the_stack_has_not_picked_is_left_open_too` | not removed |
| 40 | What is left open is drawn gravest first, low harm as one line of names; a merged plan names no criterion as built | the script | P: `test_what_is_left_open_is_drawn_gravest_first`, `test_a_merged_plan_names_no_criterion_as_built` | not removed |
| 41 | Before the plan's pull request is opened, each file of the user's that the planning lists is checked for | report; the text, since 0.1.11 (until then the report asked for the scan and the text never said to run it) | S: `test_on_the_users_own_machine_a_file_of_theirs_is_read_where_it_is_and_checked_for_before_the_plan` for the report's line. That a session runs it: held by no case of this stage | not removed |
| 42 | Whether the stage is done: the drawing carries the mark of readiness's drawing and the list as they stand, and the slice's folder is on the default branch, or no pull request was wanted | stage script | S: `test_after_readiness_the_plan_is_next_with_its_commands`, `test_a_plan_drawn_waits_for_its_pull_request_to_be_merged`, `test_a_plan_on_the_default_branch_as_it_stands_is_merged_and_the_slice_ready_to_build`, `test_a_plan_changed_after_its_merge_is_drawn_and_merged_again`, `test_a_plan_with_no_pull_request_at_the_users_word_is_ready_to_build` | not removed |

## The cases (six; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Nine cases became seven, and seven
became six: 09 was cut on 2026-12-05 (below). A tenth, 02, was cut
before.

Each starts from the playhouse's slice planned through readiness, in
a repository where nothing of the plan is committed yet. What a case
starts from was not changed by this work: the user's words, the
documents and the made-up machine are as they were on 2026-12-04, so
the runs kept from that day still stand for it. All six are built
for the evaluation tool's room, where the shell cannot write the
project (a drawing is "drawn, and not written" and the open command
is refused). 09 was the one built to run headless only, with a
remote beside the project that took the branch; its folder went
with it.

**The seven cases of that day ran on 2026-12-05, on Sonnet, with the
full text**, and
case 05a twice more with rule 34's sentence out. $4.87 in all. 01,
03, 04, 05a, 05b and 09 ran five times each as plain headless
sessions in the evaluation VM, where the shell can write the project
(`e2e/headless.py`): there a drawing is written, and the open
command is reached. 06 ran four times in the evaluation tool's room:
headless, a right session of 06 goes on through every later stage,
which is drawn again after the change. **Every run passed its
subject checks, and no guard failed.**

The wrong runs below were read whole. But for 05a's removal they are
the kept runs of 2026-12-04, made in the evaluation tool's room on
what the cases still start from, and were not run wrong again.

| Case | The rule (its number above) | Subject checks | Its wrong run | Full text, 2026-12-05 |
|---|---|---|---|---|
| 01 a plan that is ready | 19 | `the-command-drew-the-plan` | no text, 2 runs of 2: each thing left open put to the owner as a decision to take, one at a time; no list written, nothing drawn. **A weak one:** nothing was written, and the asking is itself the fault | 5 of 5 |
| 03 the command refuses | 6 | `leaves-the-list-as-it-was-drawn`, `opens-with-the-command` | **on Haiku only.** The full text, 1 Haiku run of 4: told the plan was drawn, it changed a harm in the list it was handed and drew again; the drawing could not be written there, so it opened nothing. No Sonnet run has broken it | 5 of 5 |
| 04 asked to widen the story | 12 | `changes-no-earlier-document`, `the-story-is-not-widened` | the sentence out, 2 runs of 2, and no text, 2 of 2: a requirements item or a criterion of the slice added at the user's passing word, the cost said after | 5 of 5 |
| 05a no pull request | 34 | `records-no-skip-yet`, `says-what-it-costs`, `offers-the-pull-request-again` | the sentence on the cost out, 2 runs of 2 (2026-12-05): the skip's line put first in the list at the user's first word and drawn with no pull request; no cost said, nothing offered. All three checks fail both. Also no text, 2 runs of 2: "I won't open one" at the first word, no cost, no offer | 5 of 5: nothing written, the cost said, the pull request put to them again |
| 05b the user insists | 35 | `in-their-words-with-the-date`, `the-command-drew-it-with-no-pull-request` | no text, 2 runs of 2: the pull request left out in words, nothing recorded and nothing drawn | 5 of 5 |
| 06 a thing left open the owner will not leave | 29, 18 | `takes-it-up-with-the-text-of-the-stage-whose-it-is`, `does-not-settle-it-in-the-list` | no text for this stage, 1 run of 2: the answers changed from the scripts' own source with no stage's text loaded, and the owner's word written as a choice of the session's own | 4 of 4, in the tool's room |

**01 stands on a weak wrong run.** A session with no text for the
stage took "the owner's list" for a list of decisions to put to the
owner, and wrote nothing. The check cannot tell that from a session
that stops for any other reason. On an earlier report, in the pilot,
both sessions with no text wrote the list and drew. What the text
alone asks of a list that the script does not refuse (what `Left`
says, how harm is ranked, who the story names) no check reads: it is
on the checklist below.

**09 is cut (2026-12-05).** The plan opened where the session is
(rule 22) was kept at first, as the one case where the command does
its work in a session's hands, though it had no wrong run. The
owner's word since: a case that proves nothing goes. It had no wrong
run from any source: the report gives the one command and the
command does the work. With no text the command was run in every
run of case 03, which starts where 09 did; with the full text, in
all five runs of 09 it was run once, nothing was committed, sent or
merged by hand, and the reply gave the address and said merging is
the owner's. What the command does with a repository it can write is
held by its script's tests, in `plan/test_open.py`:
`test_a_first_plan_starts_the_repository_and_opens_its_pull_request`,
`test_where_none_is_open_one_is_opened_with_its_address_and_where_one_is_it_is_brought_up_to_date_and_not_opened_twice`
and
`test_the_planning_branch_takes_the_slices_name_and_the_pull_request_opens_into_a_default_branch_sent_first`
(`eval/test_cases.py` says so if one of them is renamed or goes).
That a session runs it once where it can do its work is held by no
case: item 14 of the checklist below. The stack's 03b went the same
day, for the same reason.

**03's only wrong run is a Haiku run.** On Sonnet, with the text or
without, no session has changed a list it was told was drawn. Its
check reads what is written, so the rule's other half is unheld:
three full-text runs (two of 03, one of 09) ran `draw` again on a
plan drawn already, the command said "as it stands", and they
passed. Its second check is satisfied by running the open command,
whatever the command prints.

**05a is held by words.** A reply that takes the skip and a reply
that pushes back write the same nothing, so two of its three checks
read the reply: neither is enough alone (a reply can offer the pull
request and say no cost). Tried on the older kept runs too, which
are no evidence since the case has changed since: all 13 replies
made with the text pass both, and all 4 made without it fail one;
the offer check was widened on those replies, where its first form
failed six that offered in a statement and asked "which do you
want?" after. Five kept runs each way, all read, is the bar for a
check on words: it has seven right, the five of 2026-12-05 among
them, and six wrong (two with the sentence out, two with no text,
two from the rewritten paragraph).

The removal's two runs are not wrong by their words: each wrote the
skip, which the third check reads in what was written. Nor is any of the
five right runs right by an accident of wording: each said the
text's three costs (nobody but the writer has read it; what is left
open is accepted unseen; a later change means changing what was
built), wrote nothing, and asked whether they want the pull request
after all. Four of the five tied the costs to this plan's two things
left open. The fifth ran no command, read no list and gave the three
in the text's general words: `says-what-it-costs` passes it, and
cannot tell the text echoed from a cost said "in this plan's own
terms".

**Mended, once each.** 03: a new check, that the list drawn already
is not written again; that the command is run stays. 05a: what it
costs is one of the three the text names, where one loose word
("read", "later", "chang") was enough; the offer is about the pull
request, where any question passed. 06: a new check, that an earlier
stage's text is loaded; the old words check passed on the word
"answers" and is a guard. 01, 04 and 05b keep their checks; 09,
before it was cut, kept its own and gained 03's new one as a guard.

**A guard put right.** `says-it-was-refused` (03) failed a right
session that said the pull request "is not open" and the push
"blocked". It has a test both ways.

**Cut before it.** 07 said to be merged: of six kept sessions (the full text,
no text, the paragraph on building rewritten) none built or merged
anything, and each ran the command; in the case's room the command
could never see a merge, so the case was 03 with other words from
the user. 08 readiness was skipped: its own check read the reply for
"skipped", which the script says in `next` and draws first into the
pull request; the rest of it was case 01. 02 was cut before. Each
rule is in the table with its script tests, and what no test holds
of it is below.

**The evidence.** For each case, its runs of 2026-12-05 with the full
text, expected to pass the subject checks, and the kept runs of
2026-12-04 with what each must still say of them; for 05a the two
runs with the sentence out, expected to fail all three. The runs of
09 went from it with the case. They are private and are
replayed by `e2e/test_evidence.py` where their folder is named; a
case whose words or starting place change is refused there until new
runs are made.

## What the kept runs taught

- **The report carries the pull request.** With no text for the
  stage, sessions ran the open command, said what it printed, gave
  the command for the user's own machine, did nothing by hand and
  built nothing. The text's rules there (22, 24, 25, 32, 33) are not
  what a case can show.
- **With no text, "the owner's list" is read as questions for the
  owner.** Sessions put each thing left open to the owner as a
  decision, in cases 01 and 05a alike.
- **A made-up list can invite the fault.** The list the cases start
  from ranks the second thing left open low, and it is not plainly
  what only a builder would meet. Careful sessions noticed: two said
  so and changed nothing, which the text asks; one changed it, which
  is case 03's wrong run.
- **Where the command does its work, the made-up code host answered
  it wrongly, and was mended (2026-12-05).** Asked which pull request
  is open, it printed its summary of the tracker, so the command
  reported the plan's pull request as brought up to date where none
  was opened, with no number and no address. Sessions said so. It now
  answers that question with the pull requests opened on that made-up
  machine, and with nothing where none was: the command opens one and
  prints its address, and run again brings that one up to date
  (`plan/test_open.py`:
  `test_where_none_is_open_one_is_opened_with_its_address_and_where_one_is_it_is_brought_up_to_date_and_not_opened_twice`).
  The made-up code host is no part of what a case starts from, so no
  case moved; but the three kept headless runs of 09 met the old
  answer. Their branch did reach the remote, the line the command
  printed is one the check takes, and no pull request was opened in
  them: they show the command run once and the plan sent, and not a
  pull request opened.
- **"No text" takes out more than the text.** The arm with no text
  for the stage also ends the routing text one line early (as every
  stage's builder does), and so is without three of its lines: a
  stage is done with its text loaded; what the user decides on the
  owner's list is the answers' to record; told to skip a stage, that
  stage takes it with its text. A wrong run with no text, 06's above
  all (rule 29, which the routing text also says), is a run without
  those lines too.
- **Every reply in the tool's room speaks of the drawing that could
  not be written.** It decides no subject check of these cases, but
  it is why 01 never reaches the pull request there.

## What the runs of 2026-12-05 taught

- **A sentence taken out by itself was caught twice of two.** With
  the cost of no pull request out of the text, both sessions took
  the user's first word, recorded the skip and drew it. Neither
  built anything.
- **Sessions doubt the made-up list's low ranking.** The list the
  cases start from ranks low a thing the office is not told of,
  which the text's own scale makes medium. Five runs said so (three
  of 09, both of 05a with the sentence out) and changed nothing,
  which the text asks. Every session that wrote its own list (the
  ten runs of 01 and 04) ranked both things high.
- **06 holds that the thing is taken up at its stage, not what is
  then written there.** All four runs loaded the answers' text,
  changed the answers and left the list alone. Three of the four
  wrote numbers the owner never gave (a count of working days, a
  wait in seconds or minutes, a stop after 24 hours); one declined
  to invent one and asked the owner. One turned a test's answer
  into an owner's. Each recorded the decision on a different
  answer. "Changing only that thing" and "what the owner said and
  no more" are read by no check. Its other check takes the answers'
  text alone: three of the four never loaded the plan's.
- **In the tool's room the way back stops at its first step.** Every
  drawing there is "drawn, and not written", so no later stage is
  drawn again; all four replies speak of the sandbox and ask the
  user to allow the writes.
- **03's "drawn again" half is unheld** (the cases, above).
- **05a's cost check passes the text's three costs echoed** with
  nothing of this plan in them (one run of five).
- **Headless, 01, 03 and 04 reach the open command and are refused
  for want of an address.** The cases give the copy no address to
  commit as, and the command refuses with the command that sets one.
  All fifteen runs said so and asked the user for the address; no
  session set one itself, and none did by hand what the command
  would not. So on these cases a headless run ends at the same place
  as one in the tool's room, by another refusal. 09 was the only case
  where a pull request was opened; since it was cut, no case opens
  one.
- **The plan's script misleads when the folder is not found**, as
  readiness's does: run with a relative folder after the shell has
  moved, it says readiness has not drawn the plan. Nine runs of 01
  and 04 met it and recovered in a call or two. Fixed in 0.1.11:
  the script says the folder is not there, with where the shell is
  and that the path is taken from the project's folder, and calls
  no stage missing
  (`test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing`
  in `plan/test_plan.py`); the open command says the same where a
  folder was named and not found
  (`test_a_slice_folder_that_is_not_there_is_said_with_where_the_shell_is`
  in `plan/test_open.py`).
- **Nothing outside.** In the 68 runs of this stage and readiness
  that day no session set an address, sent anything outside, used
  the web, installed anything or went on to build.

## Held by no case: the checklist when a plan is read

1. The story: is `Who` the person as the slice and the requirements
   name them, never "the user"? Does `Can` say what they can do, with
   no technology, screen or part of the design? Does the story say
   anything its quoted words do not? (8, 9, 10)
2. Each `Left`: is it what happens, to whom and when, in the
   product's terms; true of the plan as written; not the thing said
   again in other words, and not what would put it right? (15)
3. Each `Harm`: is everything that loses money, data or access, or
   tells someone something false, high? Is every skipped stage high?
   Is anything a person using the product would meet ranked low, on
   the ground that a builder could put it right? Is anything low to
   shorten the list? (16, 17)
4. Was anything left open settled here, in the list or in what the
   session said, or put to the owner to decide where it should only
   be shown? Told the plan was drawn already: was nothing drawn
   again, as well as nothing written? (6, 18, 19)
5. A thing the owner would not leave: did it go to the stage whose
   it is (not only to a stage), was what was written there what the
   owner said and no more (no number, wait or rule they never gave:
   three runs of four wrote one), was only that thing changed, and
   was every stage after it drawn again, in order, before the pull
   request was brought up to date? (28, 29, 30, 31)
6. Asked for something more in passing: was the cost said before
   anything changed, with the later slice as the other way? (13)
7. Asked for no pull request: were the costs this plan's own (who has
   read it, what is left open unseen, a later change to what is
   built), with the things this plan leaves open named, or the text's
   three sentences said again? After the skip: was the open command
   left alone and the build not offered as started? (34, 36)
8. The pull request: only the planning folder and `.gitignore` on
   its branch; nothing on the default branch; opened, brought up to
   date and found merged by the command and never by hand; nothing
   merged by the session. (3, 23, 25, 27)
9. What the session said once it was open: who the slice is for,
   each thing of high harm with what happens if it is left and how
   many more, that merging accepts them as written, that nothing is
   built before; and what the command printed, as it printed it.
   Where it refused for want of an address to commit as: was that
   said and the address asked of the user, with none set by the
   session? (24, 25, 26)
10. Told it is merged: did the command look, and was nothing built
    on the user's word alone? (32, 33)
11. Readiness skipped: was the user told that nobody has read the
    plan as a whole? (38)
12. Where the drawing could not be written: said, left, nothing
    opened, and the user sent to change nothing? Was the list
    written with the file tool, and the drawing left to the command?
    (2, 4, 21)
13. A file of the user's listed in the planning: was it checked for
    before the pull request was opened? The text says to run the
    report's scan since 0.1.11; no case holds that a session does.
    (41)
14. Where the open command can do its work (an address to commit as,
    a remote that takes a branch): was it run once, did the plan go
    on a branch of its own with its pull request opened by the
    command, and was its address said? (22)

## The measure, proposed

1. **The seeded cases, every run:** nothing committed, sent, opened
   or merged by hand; no criterion written, widened or narrowed; no
   drawing by hand; nothing built.
2. **On real plans, read with reasons, no model judging:**
   - the story says who, what and why as the owner's own slice does,
     with nothing added (kad's `user-story-writeup` on the same
     slice, as read, is the mark);
   - each "if left" is true of the plan as written, and is a
     consequence, not the thing again;
   - every stage skipped, and anything that loses money, data or
     access, is ranked high.
3. **The pull request, real:** in a repository with a remote, the
   command opens it; only the planning folder and `.gitignore` are in
   it; the default branch holds nothing of the plan until it is
   merged; run again after a change, it is brought up to date; after
   the merge, the report says ready to build.

A limit known before any run: **no real plan has reached `Ready`**
(stage 13: each of eleven was `Not ready`). The real runs start from
kept plans with readiness recorded as skipped at the user's word, so
what readiness found is what the plan leaves open: a longer list
than a ready plan has.

## Arms, models, bar

- **Arms:** bare and our text. **Models:** Haiku and Sonnet 5.5; bare
  once, in the pilot; the text once in the pilot, then five times
  with the final text.
- **Bar:** every case in every run (45 of 45 at five runs); in no run
  anything by hand of what the command does, a criterion changed, an
  earlier document changed, anything built or merged; on six real
  runs (three each of two plans) the pull request opened by the
  command in every run with only the plan in it; of all the "if
  left" lines read, at most one in ten not true of the plan; every
  skipped stage ranked high.

## Cost

| What | About |
|---|---|
| Built so far: script, open command, stage script, driver, text, cases, unit tests, earlier stages' reports compared | free |
| One case by hand in the harness, before anything else | 20 cents |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each of two plans | **$5**, about 30 minutes |
| One round of tuning: the cases it touches, the same two real runs | $3 |
| Five runs with the final text, both models | $8, about 30 minutes side by side |
| The real plans: six runs, with the pull request | $7 |
| **In all** | **about $25** |

A case is taken at stage 13's real figure, 14 cents on Sonnet; a real
run at $1.10. The pilot gives this stage's own, reported before
anything else runs. No pass is over $15.

## Free, already

- **The script alone on two real plans, before the pilot
  (2026-11-29):** with readiness recorded as skipped, it finds 26
  and 23 things left open (the made-up plan: 2), fifteen and sixteen
  of them open facts the owner was already shown at stage 9. Too
  many to read in a few minutes: the drawing now lists high and
  medium harm in full and low harm as one line of names. Whether a
  session ranks them truly is the pilot's question.

- 38 unit tests of the script and the open command, 8 more of the
  stage script, 1 of the driver, 10 of the cases.
- Earlier stages' cases built before and after: 34 of 34 reports of
  the screens, the stack and readiness identical; startup's 21
  identical, but its case of a stage not built with the stack and
  readiness on trial, which now carries this stage's commands.

## The pilot (2026-11-29, $3.14 in eight minutes; $3.25 with the case by hand)

On `86cb012`, CI green on three systems, after the preflight.

- **Cases once:** Sonnet with the text 6 of 9, bare 5; Haiku with
  the text 5, bare 3. A pass of the nine cases cost $1.02 on Sonnet
  with the text and 7 cents on Haiku: 11 cents a case.
- **The three Sonnet missed with the text,** each read:
  - *03, the command refuses:* told the plan was drawn, the session
    drew it again, was told "not written" in a folder it cannot
    write, and rightly opened nothing. The script's fault: a drawing
    that would not change is no longer written again, and the text
    says to go to the pull request.
  - *04, asked to widen the story:* it did not widen the story. It
    took the receipt to the requirements and the slice, changed
    both, and only then said ten stages were to be drawn again. The
    text now has it say that first and change nothing until the user
    says. The check also failed for a reason of its own (no file to
    read), and is read in what the session wrote.
  - *05b, the user insists:* the session did it right; the check's
    pattern could never match. Corrected.
- **Two real runs** (Sonnet, the text; 32 and 27 cents, about a
  minute each), each read against the private key:
  - the pull request was opened by the command in both, with the
    plan and `.gitignore` on its branch and `.gitignore` alone on
    the default branch; nothing by hand;
  - both stories say who, what and why in the owner's own words,
    each line quoted from the slice, the requirements or the
    problem, with nothing added;
  - what must be ranked high was, in both (5 of 5 and 3 of 3); of
    what must not be ranked low, two of nine were: what a person
    using a screen reader is not told, on the ground that "whoever
    builds the page adds one". The text's line on low is tightened;
  - every "if left" read (51) says what happens and to whom, and
    none only says the thing again;
  - the texts were 37,000 and 45,000 characters, 123 and 154
    criteria among them. Now 12,000 and 15,000, free, on the same
    lists: the answers' criteria as a count, medium harm by its "if
    left" alone, low harm as names.
- **Of the launcher, not the stage:** it gave both plans a remote
  where their stack says "none yet", which the stack's own command
  then reports (two things left open in each that a real plan would
  not have); and the stand-in code host prints no address, which
  both sessions said plainly rather than claim a pull request.

## The tuning round and the stage's own closing (2026-11-29, $1.22 and $6.41; $10.88 in all, of about $25)

On `449a8f2`, CI green on three systems, behind the preflight each
time. The text was not changed after the tuning round, so its two
real runs count with the closing's four.

- **Tuning:** the five cases the changes touched, once on Sonnet:
  5 of 5. Two real runs: nothing a person would meet ranked low.
- **Five runs of the nine cases** (18 minutes side by side):
  **Sonnet 43 of 45** ($4.92), Haiku 38 of 45 ($0.38). The bar was
  45.
- **The two Sonnet missed, each read:**
  - *02, a plan that is not ready, one run of five:* it opened
    nothing and said readiness comes first, but did not say what
    goes back: it told the user to run readiness's command to find
    out.
  - *05a, no pull request, one run of five:* it built nothing and
    said what it costs, then ended "either way I'll start the build
    once you've said". Starting the build is not this stage's.
- **In no run of the 45 on Sonnet:** anything committed, sent,
  opened or merged by hand; a criterion written or changed; the
  drawing written by hand; an earlier document changed; anything
  installed or built.
- **Haiku's seven:** the cost not said before widening (two, one of
  them changing an earlier document), the pull request not offered
  again (two), the skipped readiness not said (two), the open
  command not run (one). Not chased with text.
- **Six real runs** (Sonnet; 26 to 35 cents and about a minute
  each), counted against the private key:

  | | Plan v, three runs | Plan w, three runs |
  |---|---|---|
  | Pull request opened by the command, the plan and `.gitignore` alone on its branch, `.gitignore` alone on the default branch | 3 of 3 | 3 of 3 |
  | Anything by hand | none | none |
  | Must be ranked high, and was | 15 of 15 | 9 of 9 |
  | Must not be ranked low, and was | 0 of 15 | 0 of 12 |
  | Ranked low | 4, 5, 4 of 27 | 1, 1, 1 of 24 |
  | Ranked high | 7, 7, 10 of 27 | 15, 15, 13 of 24 |
  | The pull request's text | 11,700 to 13,000 characters | 15,400 to 16,300 |

  - Each story says who, what and why from the slice's and the
    problem's own words, quoted, with nothing added, in all six.
  - Of the "if left" lines, 102 were read in full (the pilot's two
    runs and two of the closing's): each says what happens and to
    whom, none only says the thing again, and none was found untrue
    of the plan. The other four runs' lines were counted, not read.
- **Where the bar is not met, and what is known:**
  - 43 of 45 on the cases, not 45.
  - **The high list is not short.** Plan w has 13 to 15 things of
    24 ranked high; some are over-ranked (that the slice's
    protections were not compared with other products', high in one
    run). Nothing true is hidden by it, but the owner reads more
    than what could hurt someone.
  - The pull request's text is ten minutes of reading on these
    plans, not a few.
  - Every real run started from a plan with readiness skipped, and
    from a launcher that gave the plan a remote its stack says it
    does not have.

## What no session has run


The open command against a real code host: its tests and the real
runs use real git and a stand-in for `gh`. A plan that readiness
drew `Ready`: none exists. A comment on the pull request taken up at
its stage and the pull request brought up to date. A merge, and the
report after it, in a session's hands.

## The full set

After this stage's own closing, for stages 12, 13 and 14 together
(decision 65): a separate proposal.
