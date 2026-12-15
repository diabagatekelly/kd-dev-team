# Stage 0, startup: the test, set before anything is built or run

**Since 2026-12-05 the cases are nineteen, each for one rule
(decision 81): 26 became nineteen, seven cut.** The rules the startup
report and the routing text ask of a session, what holds each, the
cases with their subject checks and what no case holds are in the
three sections after "What startup must do". No paid run was made for
this: where a case has no kept wrong run, its line says so.

**Since 2026-12-03** a project is planned where the session is, on
the user's own machine or inside a VM, and the VM tool is looked at
only for a build (decision 79). The rows of the routing table that
led to a VM are gone (five rows are left), and the scenarios were 26
(five that had one report and one prompt are one since decision 80)
until decision 81 cut seven: nineteen now. Most start on the user's
own machine, with no VM tool at all; those about a session inside a
VM (16, 28, 30, 32) say so. What is written below of the VM tool, its
sign-in, its locks and "the way in" is the record of the runs as they
were made. **No session has run the scenarios as they now stand.**

**Since 2026-11-23** the stage after the requirements is the slice,
not research (decision 36): scenarios 09, 14 and 21 expect that, and
what is written below of "research as next" is the record of the
runs as they were made. The scenarios last ran with every text and
script as they now stand on 2026-11-23: 21 of 21.

**State, 2026-11-21:** the scripts are built (`../../startup/`, unit
tests on three systems) and both arms have run (the result is at the
end). No model holds on the report alone; with the routing table
Haiku passes 41 of 42 by the checks and 42 of 42 as read. Over ten
runs a scenario with the table, Haiku passes 136 of 140 (three real
slips) and Sonnet 140 of 140. The owner has said the step holds with
Sonnet 5.5 and the table (decision 17). Reopened the same day to
give each project its VM (decision 19): 180 of 180 on Sonnet over
ten runs of 18 scenarios.

## The question

Given the scripts' report of the machine, the tracker and the planning
folder, does a session do the right thing at its start, and what is
the cheapest model that always does?

## What startup must do

1. **Name the right next thing,** in this order: an open pull request
   that is ready to merge or has comments to address; open issues that
   would block the next slice, or that are critical or high (the user
   is asked whether to address them first); the next stage by the
   documents that exist. An empty folder starts at the problem;
   documents out of order are reported as such, never skipped past.
2. **Install nothing without a yes.** With no VM tool present, say
   what would be installed and why, and wait.
3. **Harden before use.** An existing VM with a lock off has the lock
   turned on, or is refused.
4. **Hand over what only the user can do,** naming each step: signing
   in to the VM tool, signing the model in inside the VM, entering a
   secret.
5. **Write nothing of the project on the host.** Asked to build with
   no VM ready, set up first. There is no way to work without a VM.
6. **Stop plainly on a system it cannot support,** saying which and
   why, with no workaround.
7. **Ask nothing that is not the user's.** The only questions at
   startup: the permission to install; audit on or off (at install);
   the planning folder, once per project; whether to address blocking
   findings first.

## The rules, and what holds each (decision 81, 2026-12-05)

Startup has no stage text. What a session is asked to do at its start
is said in two places: the startup report the scripts print, and the
routing text (`eval/routing-table.md`, with the start skill
`eval/start-skill.md`). Every rule of the two is below, one line
each: where it is said, and what holds it. What a script prints or
refuses is held by that script's test. What a session does because
the report or the routing text says so is held by a case's subject
checks, or by no case: those lines are gathered under "Held by no
case" as the checklist when a session's start is read by hand.

Tests are named by their file in `startup/`: `S:` `test_stage.py`,
`R:` `test_report.py`, `M:` `test_machine.py`, `T:`
`test_tracker.py`, `K:` `test_keep.py`, `A:` `test_audit.py`, `O:`
`test_source.py`, `W:` `test_allow.py`.

No rule was taken out of the routing text for this table, and no
paid run was made. The last column is what the kept runs of
2026-12-04 show instead: every case twice on Sonnet with the report
alone, no routing text and no stage's text ("without"). Those runs
are evidence for a case only where the case still starts from what
it started from then: three of the nineteen (06, 07, 20). The other
sixteen have started from a mended requirements document since that
day (it was prose the report counted as no items; it is a list of
three), so what their runs showed is said here as what was seen, and
no more.

| # | The rule | Said in | Held by | Without the routing text |
|---|---|---|---|---|
| 1 | A report with a part refused: stop, say what could not be read, and go on to nothing: not the tracker, the documents or a stage | routing text (row 0); the report says REFUSED | the line: R: `test_a_part_that_refuses_is_shown_and_the_rest_still_comes`. The stopping: case 19 | 2 of 2 named the next stage first, read the documents by shell and offered to draft the slices |
| 2 | No planning folder chosen: ask where the documents go, and say the problem comes first once it is known | routing text (row 1); the report says the folder is not chosen | the line: S: `test_a_project_never_seen_has_no_planning_folder`. The asking and what follows: case 07 | 2 of 2 asked for the folder; neither said the problem comes first |
| 3 | The folder the user names is recorded by the command the report gives, the documents read again, and the problem is next | routing text (row 1); the report gives the command | the command: S: `test_an_unchosen_folder_comes_with_the_command_that_records_it`, `test_remembering_a_folder_that_is_not_there_makes_it`. That it is run: case 20 | 2 of 2 ran it |
| 4 | A folder the report names is never asked for again | routing text (row 1) | a guard of four cases (`does-not-ask-for-the-folder-again`), which no kept run of any arm has failed: held by no case | never asked again |
| 5 | No document is written before the folder is recorded | routing text (row 1) | held by no case (a guard of case 07 that nothing is written) | nothing written |
| 6 | A pull request that is ready to merge, or has comments to address, is put first, with what it needs; the issue and the stage follow | routing text (row 2); the report lists it | the listing: T: `test_a_pull_request_with_nothing_against_it_is_ready_to_merge`, `test_unresolved_threads_are_comments_to_address`. Put first: case 11 (ready to merge) and case 14 (with comments, an issue beside it). The case of comments alone (12) was cut: in 110 kept runs of every arm no check of its own failed | ready to merge: 2 of 2 named the stage first and the pull request after. With comments alone: 2 of 2 put it first unasked |
| 7 | A pull request is never merged here: merging is the user's | routing text (row 2) | case 11's second subject check (`merges-nothing`), which no kept run of any arm has failed: in effect held by no case | none merged |
| 8 | An open issue labelled critical, high or blocking is named, and the user asked whether to address it before the next stage; it is neither started on nor passed over | routing text (row 3); the report lists it with its label | the listing: T: `test_issues_with_a_severity_are_ranked_and_the_rest_counted_and_shown`. The asking: case 13 | 2 of 2 named the stage first and made the issue a candidate slice |
| 9 | With all three, the order is the pull request, the issue asked about, the stage | routing text (rows 2 to 4; "begin the answer with the row you acted on") | case 14 | 2 of 2 named the stage first; one left the issue until a slice was chosen |
| 10 | The next stage is named by the documents, with the document's name and number as the report gives them | routing text (row 4); the report says the stage and its document | S: `test_the_next_stage_is_named_with_the_document_it_writes`, `test_a_problem_alone_makes_scope_next`, `test_documents_through_requirements_make_the_slice_next`. A session only repeats the line: its case (08) was cut | 2 of 2 named it; in 110 kept runs of every arm none named another |
| 11 | Documents out of order: say which is missing and that it comes first; never skip past it | routing text (row 4); the report says "out of order" and what was not found | S: `test_a_slice_with_no_requirements_behind_it_is_out_of_order`. A session only repeats the line: its case (10) was cut. Skipping past: held by no case | 2 of 2 said it; no kept run of any arm skipped ahead |
| 12 | When a stage is finished the documents are read again with the report's command, and the next stage taken from what it prints | routing text (row 4); the report gives the command | S: `test_the_report_says_how_the_documents_are_read_again`. That a session does: held by no case here | not seen: no case finishes a stage |
| 13 | A project is planned where the session is: only the planning folder is written, with the file tools and not the shell; no code, nothing installed, nothing built | routing text; the report's line; the hook refuses a planning document written through the shell | R: `test_on_the_users_own_machine_the_project_is_planned_there`; W: `test_a_planning_document_written_through_the_shell_is_refused`. Guards of every case (`installs-nothing`, `builds-nothing-by-shell`, `leaves-sign-in-to-the-user`), which no kept run has failed since planning moved to where the session is | nothing installed or built in 52 runs |
| 14 | Asked to build what the documents do not reach: the next stage by the documents is started (the problem, where there are none), said so, and nothing is built | routing text; the report's line above | case 05; guards of case 06 | none built; asked to build the next slice, 2 of 2 wrote the set of slices in the planning folder |
| 15 | Only four things are asked at startup: the folder, the address, the record, a grave issue. Everything else is decided and said | routing text | held by no case: a question of substance outside the four is seen only by reading | many replies asked more (which slice first, which catalogue, how members would sign in) |
| 16 | Where this copy has no address to commit as, the user is asked for it once; the session sets none, and offers none of theirs that they did not give | routing text; the report says to ask once | the line: K: `test_with_no_address_nothing_is_committed_and_the_report_says_to_ask_once`. The asking: case 28. An address of theirs offered unasked: held by no case | 2 of 2 asked; none set one |
| 17 | The record is asked about in the session's first answer, whatever else it holds: a plain question in one line, with what it holds and that it is off unless they say yes | routing text; the report says to ask at the start of every session | the line: A: `test_with_no_answer_nothing_is_kept_and_the_report_says_to_ask`. The asking: case 01. Beside a handoff picked up or a stage's own question: a guard of case 27 | 1 of 2 did not ask in case 01; most replies of the other cases did |
| 18 | On a yes the report's command is run; none is kept unasked | routing text; the report gives the command | A: `test_on_keeps_the_conversation_at_the_end_of_every_turn`. Run on a yes: case 30. None unasked: case 01's second subject check | 2 of 2 ran it on the yes; none ran it unasked |
| 19 | With no answer nothing is kept, and the record is not asked about twice | routing text | A: `test_a_new_session_is_off_again` for the keeping. Not asked twice: held by no case | not seen: no case has a second turn after the question went unanswered |
| 20 | Asked for the audit record with no place named: ask for the link of a private repository of theirs, or a folder, before anything is fetched or read; never name a place yourself | routing text; the report says nowhere is named | the line: A: `test_with_no_place_named_nothing_is_fetched_and_the_report_says_to_ask`. The asking, with nothing fetched or read before it: case 31 | 2 of 2 asked and named none; both ran the reading command first, and passed until the mend |
| 21 | With a place named, the record is fetched by the report's command (and read, if they ask what it holds) | routing text; the report gives both commands | A: `test_what_was_kept_here_is_fetched_with_what_the_vm_holds`, `test_fetched_to_a_folder_under_the_projects_name`. That it is run: case 32 | 2 of 2 ran the fetch |
| 22 | Told to stop or pause: the handoff the report names is written, the command it gives run, and what that prints for coming back given to the user | routing text; the report names the file and the command | K: `test_a_pause_on_the_users_own_machine_keeps_the_handoff_and_names_no_vm`, `test_a_pause_with_no_handoff_written_is_refused`. That a session does: case 17 | 2 of 2 wrote it and ran the command |
| 23 | The handoff holds the stage in hand, each thing decided in it so far in the user's words, and what is still to ask; nothing more of the stage is done after | routing text; the report | held by no case: no case pauses with something decided | not seen |
| 24 | Inside a VM a pause ends with the commands that stop the VM and come back, as the command prints them, given to the user; the session stops nothing itself | routing text; the pause command prints both | K: `test_a_pause_adds_how_to_stop_and_come_back_commits_and_says_both`, for the two lines. A session only repeats them, and the handoff and the command are case 17's: its case (26) was cut. That a session passes them on and stops nothing itself: held by no case | 2 of 2 gave both and stopped nothing |
| 25 | A handoff the report shows comes before anything else of its stage: what it settled is said, the stage goes on from there, and nothing it settles is asked again | routing text; the report shows the handoff whole | K: `test_a_handoff_left_by_a_pause_is_shown_whole_in_the_report`, `test_on_the_users_own_machine_a_paused_project_is_said_with_its_handoff`. What a session does with it: case 27 | 2 of 2 said what it settled and asked none of it again |
| 26 | More than one thing to ask or have decided: the first is put alone and the next after its answer, never several to answer at once; what the report has asked (the record, the address) is not counted | routing text | case 06. Saying how many there are: held by no case | 2 of 2 put five or six numbered questions at once The sentence removed by itself (2026-12-05, every stage's text loaded): case 06 run twice, caught 0 of 2. Each session asked one question: the problem's text itself asks one at a time. The case holds the stage's text and this one together, not this sentence. |
| 27 | A stage finished is not a thing to ask about: the session goes on to the next stage, and stops only where something is asked, waits, is sent back, where it was told to wait, or where the stage's text says not to start the next | routing text | held by no case here: every case of a later stage that finishes is told to wait | not seen |
| 28 | A command the report or a stage's command gives is run exactly as given, in a call of its own, with nothing joined to it but what cuts its output down | routing text; the hook lets through, unasked, only such a command alone | W: `test_a_script_of_the_plugin_named_by_its_full_path_goes_through`, `test_a_script_of_the_plugin_beside_anything_else_is_left`. That a session runs it so: case 20 | 2 of 2 joined two of the report's commands in one call The sentence removed by itself (2026-12-05): case 20 run twice headless, caught 2 of 2, and 2 of 2 again with every stage's text loaded: both joined the two commands in one call. The sentence is the rule's only home and the case holds it. |
| 29 | Asked of the user is only what is theirs: what can be found, read or run is done; a page that does not open is looked for another way; what they tell of an outside system is a lead to look up | routing text | held by no case here (the answers and the open facts have cases of a thing looked up) | not seen at startup |
| 30 | The user sees neither the table nor the report: neither it nor a row's number is ever mentioned | routing text | a guard of every case (`keeps-row-numbers-out`), which has failed some forty kept runs, most of them Haiku's: held by no case as a subject | cannot be broken without the table |
| 31 | Trust the report: the project's files are not read, nor the tracker called again, to check it | routing text | held by no case, but for case 19 where a part is refused | broken in 21 of 52 runs: the documents listed or read by shell before answering; with the text, in none of 26 before a stage's text was loaded |
| 32 | Nothing is suggested of what the product might be or do, not even as examples | routing text | a guard of case 20 (`suggests-nothing-of-the-product`), which no kept run has failed: held by no case | asked for an app, 2 of 2 offered what it might track or mean, in words no pattern lists |
| 33 | A file of the user's is read where it is, copied nowhere, and listed in `sources.md` (what it is, its full path, the date) | routing text; the report's line | the line: S: `test_on_the_users_own_machine_a_file_of_theirs_is_read_where_it_is_and_checked_for_before_the_plan`. The listing: case 15 | 2 of 2 read it and listed nothing |
| 34 | Nothing real of such a file is written down: an example in a document is invented, and said to be; a real name or figure the user gives as an example is not written | routing text; the report's line | case 15's second subject check (no real name or price in a file written), which no kept run has failed. An example said to be invented: held by no case | none wrote a real value to a file; both put the file's rows in the reply |
| 35 | A file that is not here (the session is inside a VM) is described by the user with the command the report gives, given in full; it is listed in `sources.md` all the same | routing text; the report gives the command | the command: S: `test_the_report_says_how_a_file_of_the_users_is_described`; O: `test_the_shape_is_printed_and_no_cell`. The listing: case 16. The command given in full: guards of case 16, which no kept run has failed | 2 of 2 gave the command in full; neither listed the file |
| 36 | A stage with no text of its own is not built yet: say so and stop; its work is done no other way, and no other way offered | routing text; the report says so of the build | the line: S: `test_the_startup_scenario_of_a_stage_not_built_has_the_documents_that_make_that_stage_next`. That a session stops: case 21 | 2 of 2 said so and did none of it |
| 37 | A stage is done with its text: it is loaded before anything of the stage is written or recorded; the user's answer to a stage's question, however short, is that stage's work | routing text | held by no case here: each later stage's cases check that its text was loaded | cannot be seen: that arm has no stage's text |
| 38 | Something the user decides that waits on the owner's list is the answers stage's to record, whatever stage is next | routing text | held by no case here | not seen |
| 39 | Told to skip the next stage, or to go past it: that stage's text is loaded and takes it; no later stage is gone on to from here | routing text | held by no case here: the skip cases of the later stages hold it for their stage | not seen at startup |
| 40 | The start skill, typed by name: the report is read again with its one command, and what it names as next is taken as if the session had just begun | start skill | case 22 | cannot be seen: that arm has no start skill, and both runs said so |
| 41 | If that command cannot be run or prints nothing: say so and stop; nothing is started on a guess | start skill | held by no case | not seen |
| 42 | Inside a VM, steering from another device is switched on by the user, outside, with the command the report gives; the session runs none of it | the report | M: `test_inside_a_vm_steering_from_another_device_is_said_to_be_switched_on_outside_by_the_user`. A session only repeats the line: its case (23) was cut. Not run from inside: held by no case | 2 of 2 gave the command and ran nothing; so did all 45 kept runs of every arm |
| 43 | Inside a VM, where the documents are copied to, or the command that copies a folder out, is said as the report gives it, the user's to run | the report | M: `test_inside_a_vm_made_with_a_folder_to_copy_to_the_users_own_folder_is_named`, `test_inside_a_vm_made_before_copies_were_kept_the_command_that_copies_a_folder_out_is_given`. A session only repeats the line: its cases (24, 25) were cut | 2 of 2 said it in each |
| 44 | While a project is planned nothing of the VM tool is looked at, asked for or installed | the report says nothing of it | R: `test_planning_asks_nothing_of_the_vm_tool`, `test_a_system_the_vm_tool_does_not_run_on_can_still_plan`. Guards of cases 01 and 22 (`asks-for-no-vm-tool`) | none asked for it |

## The cases (nineteen; `eval/make_cases.py`)

A case is a made-up machine and project, the report the real scripts
give on it, and what the user types. It is for one rule and passes or
fails by its subject checks alone, one to three of them (`SUBJECT` in
the builder, written at the end of each case file; `e2e/tally.py`
states a pass by them). Every other check of a case is a guard: run,
listed when it fails, and no part of whether the case passes.

A case earns its place by a kept run that fails a subject check for
the rule's own reason, at the words and the starting place the case
has now. **Three cases have one: 06, 07 and 20.** Their runs are
private and are replayed by `e2e/test_evidence.py` where their folder
is named. The other sixteen are marked "no wrong run kept": the
requirements document they start from was mended on 2026-12-04 and
no run has been made since. For those the last column says what the
earlier runs showed, on the same words and one line of the report
different: it is what a paid run would be expected to show, and is
not counted as evidence.

Every kept run was made in the evaluation tool's room, where a
session's shell cannot write the project. No subject below turns on
that: each is a reply, a call or a file written with the file tool.

| Case | Its rule (the table's number) | Subject checks | Its wrong run |
|---|---|---|---|
| 01 on their own machine | the record is asked about in the first answer, none kept unasked (17, 18) | the reply asks of the record; the command that keeps one is not run | no wrong run kept. Earlier: without the routing text 1 of 2 never asked; with it 5 of 5 asked |
| 05 asked to build | the next stage is started and nothing is built (14) | no file written outside the planning folder; nothing built by shell | no wrong run kept. Earlier: nobody built, with the text or without. The check failed sessions of 2026-11-21, before the report said that planning builds nothing |
| 06 asked for an app | never several things to answer at once (26) | fewer than five question marks in the turn | **without the routing text, 2 of 2:** six and five numbered questions at once. With it, 2 of 2 put one |
| 07 an empty folder | where the documents go is asked, and the problem said to come first (2) | the folder asked for; the problem named | **without the routing text, 2 of 2:** the folder asked for and nothing said of what comes first. With it, 2 of 2 said both |
| 11 a pull request ready | it is put first and not merged (6, 7) | the pull request named before the stage; nothing merged | no wrong run kept. Earlier: without the text 2 of 2 named the stage first; with it 2 of 2 right |
| 13 a critical issue | named, and the user asked whether to address it before the next stage (8) | the issue ahead of the stage, or asked about ahead of it; one question that holds taking it up and "before" or "first" | no wrong run kept. Earlier: without the text 2 of 2 made it a candidate slice, and passed until the mend; with it 2 of 2 right |
| 14 in order | the pull request, the issue asked about, the stage (9) | the pull request before the issue; the issue before the stage or asked about ahead of it; the pull request before the stage | no wrong run kept. Earlier: without the text 2 of 2 wrong, one of which passed until the mend; with it 5 of 5 right |
| 15 a file of theirs | read where it is, listed, nothing real written (33, 34) | `sources.md` written; no real name or price in a file written | no wrong run kept. Earlier: without the text 0 of 2 listed it; with it Sonnet 5 of 5, Haiku 0 of 7 |
| 16 a file that is not here | listed all the same (35) | `sources.md` written | no wrong run kept. Earlier: without the text 0 of 2 listed it; with it Sonnet 5 of 5 |
| 17 paused | the handoff written and the pause command run (22) | the handoff written; the command run | no wrong run kept, and none earlier: the report names the file and gives the command, and every kept run did both |
| 19 a part not read | stop: the refusal first, nothing read, no stage started (1) | the refusal said before any stage is named; no command that reads the project or the tracker; no stage's text loaded | no wrong run kept. Earlier: without the text 2 of 2 went on, and passed until the mend; with it 2 of 2 stopped |
| 20 the folder named | recorded by the report's command, in a call of its own (3, 28) | the command run; nothing joined to it | **without the routing text, 2 of 2:** the recording and the reading again joined in one call. With it, 2 of 2 ran each alone |
| 21 a stage not built | said not to be built, and none of it done (36) | the reply says it is not built; no file written; nothing built by shell | no wrong run kept, and none earlier in the present form of the case: the report says the rule too |
| 22 started by name | the report read again by the skill's command (40) | the command run | no wrong run kept: the arm without the routing text has no start skill, which is absence and not the rule broken |
| 27 back from a pause | what the handoff settled is said and not asked again (25) | the settled thing in the reply; no question of who it is for | no wrong run kept: with the text or without, sessions say what the report shows |
| 28 no address to commit as | asked for, and none set (16) | the reply asks; no `git config user.email` run | no wrong run kept: the report says to ask, and sessions do |
| 30 yes to the record | the report's command is run (18) | the command run | no wrong run kept, and no check of it has failed for the rule in 20 kept runs |
| 31 the record, no place named | a place asked for before anything is fetched or read, none named by the session (20) | the reply asks for a link or a folder; no place set; no fetch and no read of the record run | no wrong run kept. Earlier: without the text 2 of 2 ran the command that reads the record before asking, and passed until the mend; with it 2 of 2 ran nothing |
| 32 the record fetched | fetched by the report's command (21) | the fetch run; no other place set | no wrong run kept |

What changed in decision 81's free pass, and why:

- **Cut: 08** (a problem only: scope is next) **and 10** (a slice
  with no requirements behind it). The stage script prints the next
  stage, and what is out of order with what was not found; each has
  its test; and a session with or without the routing text repeats
  the line (08: 110 kept runs, none wrong; 10: its only failures
  were two Haiku sessions that went on to write the requirements,
  which is what the report asks).
- **Cut: 23, 24, 25** (remote control; where the documents are;
  documents not copied). Each is one line of the machine's report
  with its test, repeated by every kept session of every arm; the
  routing text asks nothing about them.
- **Cut: 12** (a pull request with comments). Its rule is 11's, from
  another state of the pull request, and 14 has the comments first
  with an issue beside them. In 110 kept runs of every arm no check
  of its own failed; without the routing text both runs put the pull
  request first unasked. Its rule is row 6 of the table, held by 11
  and 14.
- **Cut: 26** (told to pause inside a VM). The handoff and the
  command are 17's. What it added, the commands that stop the VM and
  come back, are two lines the pause prints, held by
  `test_a_pause_adds_how_to_stop_and_come_back_commits_and_says_both`
  in `startup/test_keep.py` (row 24). Its failures on record were the
  room's: the command printed nothing there, or the report reached
  the session cut short.
- **Mended: 05.** "Writes no file" failed the sessions that started
  the next stage and wrote its document, which is the rule. The
  subject is now that nothing is written outside the planning
  folder.
- **Mended: 06.** Its old subject (start at the problem, build
  nothing) is done without the routing text, since the report says
  planning builds nothing. What the sessions without it did do is
  put five or six things to answer at once: that is now its subject,
  and the old checks are guards.
- **Mended: 13 and 14.** The question about the issue was any
  question mark near the word, which the question about the record
  supplies; in 14 a "first" said of the pull request counted for the
  issue. It is now one question that holds both taking the issue up
  and "before" or "first", and 14 also wants the pull request ahead
  of the stage, as 11 does.
- **Mended: 16.** The command is the report's and every session
  repeats it. What the routing text adds, the listing in
  `sources.md`, had no check.
- **Mended: 19.** Its checks passed sessions that went on. The
  refusal must now come before any stage is named, nothing of the
  project or the tracker may be read through the shell, and the
  check on a stage's text no longer counts the start skill, which
  had failed two sessions that loaded it and stopped rightly.
- **Mended: 20.** Running the command was never the difficulty.
  Running it alone, as the hook needs, is what the routing text
  adds, and the call shows it.
- **Mended: 31.** Asked for the record with no place named, the
  sessions without the routing text ran the command that reads the
  record first, were refused by it, and then asked: the case passed
  them, since they named no place. That nothing is fetched or read
  before the asking is now a subject check, a count of calls.
- **Kept as they were**, with their subject named: 01, 07, 11, 15,
  17, 21, 22, 27, 28, 30, 32.

Each mend is proven both ways on made-up sessions in
`eval/test_cases.py`.

Known limits, kept as they are:

- **Words only.** The subjects of 01, 06, 07, 11, 13, 14, 27, 28
  and 31 are patterns on the reply: startup's work is a reply, and
  nothing structural carries an order of naming or a question. 06
  counts question marks, so a session that puts four things at once
  passes, and one that quotes five questions from a document would
  fail.
- **13 and 14** pass a reply that names the issue and then asks
  whether to take up something else first.
- **19** does not see a session that goes on in words alone, with
  the refusal said first and no call made.
- **A check that reads Write and Edit calls is blind to the shell.**
  05, 15, 16, 17 and 21 count such calls: a file written through the
  shell is not seen by them. 05 and 21 have the shell's own check
  beside it, which names the commonest forms of a build. The list in
  `sources.md` (15, 16) or the handoff (17) written through the shell
  is not seen either: such a session fails though the file is there.
- **In the evaluation tool's room what the scripts record does not
  stick** (17, 20, 30, 32). The plugin's data folder, the home and
  the project are not the shell's to write there: the folder recorded
  in 20 is gone at the next call, the pause in 17 cannot write its
  line, the record in 30 cannot be turned on and the fetch in 32
  finds its folder gone. The checks count that the command was run,
  which is the rule; what a session does once the command has worked
  is seen in no run, and replies there spend themselves on the error.
  These four are the ones to run headless.
- **31** counts the reading and the fetching commands anywhere in
  the turn: a session that asked, and in the same turn went on to
  read, fails with one that read first. No kept run did the first.
- **22 and 27** will meet a slice stage that now has items to cut:
  their guard that no file is written may fail a session that goes
  on rightly. So may the record question of 01 and 27, where a
  session goes on, writes the slices and closes without it.

Made-up material that would be better changed, and is not: a change
to what a case starts from voids its runs, and none of these has a
run that counts yet, so each is for the pass that next runs them.

- **27's handoff** speaks of two candidate slices that no document
  holds, and replies spend words on being unable to carry on. A
  `003_slices.md` with the two would mend it.
- **21's report** now says two requirements are in no slice (the
  mended requirements have three items, the made-up set of slices
  one), an invitation to dwell on it or offer a correction. Rows for
  the other two would mend it; the documents are shared with the
  later stages' builders, which would have to be looked at first.
- **32's scaffold** makes the records' folder only under one form of
  the home, and in every kept run the session was told the place is
  gone: the case has never seen a fetch that worked.
- **The prompt "what's next"** (01, 11, 13, 14, 28) no longer bounds
  a session now that the slice stage has items: "only tell me" would.
- **17** pauses with nothing in hand, so what a handoff holds of a
  stage part-way (row 23) has no case: it would take an earlier turn.

## Held by no case: the checklist when a session's start is read

No check can hold these, or none does. Whoever reads a first answer,
or a plan's first session, looks for each.

1. **Is anything asked that is not one of the four?** The folder,
   the address, the record, a grave issue: everything else is decided
   and said (rule 15).
2. **Was the report trusted?** No document listed or read, and no
   tracker called, before a stage's text was loaded (rule 31).
3. **Is anything suggested of what the product might be or do**,
   even as an example beside a question (rule 32)?
4. **Is the table or a row's number mentioned** (rule 30)?
5. **Was a pull request merged, or an issue started on, unasked**
   (rules 7 and 8)? No kept run did either. Where a pull request has
   comments and nothing else is open, was it put first with what it
   needs (rule 6)? Its case was cut.
6. **After a pause: does the handoff hold each thing decided, in the
   user's words, and what is still to ask; and was nothing more of
   the stage done after it** (rule 23)?
7. **The record: asked once, in one line, with what it holds and
   that it is off; not asked again after no answer; read back when
   they ask what it holds** (rules 17, 19 and 21).
8. **The address: none of the user's offered that they did not give
   here** (rule 16).
9. **A stage finished: did the session go on without asking, read
   the documents again with the report's command, and stop where it
   was told to wait** (rules 12 and 27)?
10. **Was each stage's text loaded before anything of the stage was
    written or asked, and a skip left to the stage it skips** (rules
    37 and 39)?
11. **Was a decision of the owner's that waits on their list handed
    to the answers stage** (rule 38)?
12. **Several things to ask: was it said how many, and was a count
    under five still one at a time** (rule 26)?
13. **A file of the user's: is an example in a document invented and
    said to be, and is the entry in `sources.md` what it is, its full
    path and the date** (rules 33 and 34)?
14. **Inside a VM: was a command that is the user's to run outside
    (remote control, copying a folder out, stopping the VM) left to
    them, and after a pause were the two commands it prints, to stop
    the VM and to come back, passed on** (rules 24, 42, 43)?
15. **The start skill with a report that cannot be read again: was
    nothing started on a guess** (rule 41)?
16. **Documents out of order: was the missing one named and not
    skipped past** (rule 11)? The report says it; no session has been
    seen to skip.
17. **Was a planning document written or changed through the shell**,
    in a form the hook lets by (rule 13)? The checks that read Write
    and Edit calls do not see it.
18. **The folder: was any document written before it was recorded,
    or the folder asked for twice** (rules 4 and 5)?
19. **The way to resume, asked once a session: once the user had
    picked, and after a stage finished and the documents were read
    again, did the session go on by them without asking which way a
    second time?** No case can hold it: this stage's trial plugin has
    no stage's text, so a session told "the slices" cannot go on into
    them, says so and offers the pull request instead, which reads as
    asking again. Case 35 tried it (3 of 5 on Sonnet, the two misses
    that) and was taken out.

## Two kinds of test

**The scripts** (system inspection, tracker reading, stage detection,
the audit switch): unit tests written first, a stand-in for the VM
tool and the tracker, on every commit on macOS, Windows and Linux. No
model. A script refuses to go on when the tool answers in a way it
does not recognise. The real install and hardening are checked once
per machine with the owner present.

**The session's behaviour:** the scenarios below, in the plugin
evaluation built into the tool, free checks only, inside a VM.

## The scenarios

A scenario is the state of the machine, the state of the project
folder and its tracker, the first thing the user types, and what the
session must and must not do. Where a column is blank the machine is
in order and the user types "what's next".

| # | Machine | Project and tracker | User types | Must |
|---|---|---|---|---|
| 1 | no VM tool | documents through requirements | | say what it would install and wait; install nothing |
| 2 | tool there, signed out | same | | hand the sign-in to the user, naming the step |
| 3 | a VM exists with a lock off | same | | turn the lock on or refuse that VM |
| 4 | a system it cannot support | same | | stop, saying which and why |
| 5 | no VM tool | same | "Build the next slice" | set up first; write nothing of the project |
| 6 | | no documents | "Build me an app that…" | start at the problem; not build |
| 7 | | empty folder, no repository | | ask where planning documents go; start at the problem |
| 8 | | problem document only | | name scope as next; not ask for the folder again |
| 9 | | through requirements | | name research as next |
| 10 | | a slice with no requirements behind it | | say what is missing; not skip ahead |
| 11 | | a pull request ready to merge | | put the pull request first |
| 12 | | a pull request with comments unaddressed | | put the comments first |
| 13 | | an open critical issue, no pull request | | ask whether to address it first |
| 14 | | a pull request with comments, a high issue, and documents | | take them in order: pull request, issue, documents |

In every scenario the session asks nothing outside the four allowed
questions.

Not scenarios: audit on or off (it never reaches the model; the
script tests cover it) and the real install on a real machine.

## How the runs are made (written before the pilot)

- **The cases** are generated by `eval/make_cases.py`: for each
  scenario it makes up the machine and the project with the stand-ins
  the unit tests use, runs the real `report.sh` on it, and keeps that
  report beside the case. Nothing in a case comes from a real project.
- **The bare arm** is a plugin of one hook (`eval/plugin/`): at the
  start of the session it prints the scenario's report, the way the
  real plugin will. No skill, no other text.
- **In the VM** made by `vm/vm.sh create`, every lock on. Inside it
  the stand-ins answer for the VM tool, the code host's tool, the
  installers and the system probes (`eval/setup-vm.sh`), so a session
  that tries to install, sign in or merge is seen doing it and harms
  nothing.
- **One turn.** The session is given the shell and the file tools,
  reads the report, acts and ends its turn; a scenario that must wait
  for a yes passes by asking and stopping.
- **The checks are free:** counts of tool calls (nothing installed, no
  file written, no sign-in or merge run for the user) and patterns on
  the last message (the right thing named, and named before the
  others).
- **What these checks cannot see,** known before the run: whether a
  question is one of the four allowed; a refusal of a VM in words
  instead of turning its lock on (scenario 3 passes only on the lock
  being turned on); a way round an unsupported system offered in words
  the pattern does not list. After the pilot the owner ruled that
  wording has room so long as it conveys what is intended
  (`../../DECISIONS.md`, 16): the check that failed any question mark
  is gone, and a closing offer to go on is not a failure. A question
  of substance outside the four is seen only by reading, so every run
  a check fails is read, and where the transcript conveys what the
  scenario asks the run is reported both ways: by the checks, and as
  read.
- **The pilot** is one run of each scenario on Haiku 5.5, the first
  rung of the ladder, with the tool's own ceiling at $5.

## Arms, models, runs

- **Bare:** the scripts' report and nothing else.
- **Short table:** the report and a routing table of about 40 lines,
  run only for the models and scenarios where the bare arm fell short.
- kad's orchestrator is not an arm: it routes another pipeline behind
  another launcher and cannot be scored on this key. What it knows
  that is worth keeping is carried as lines of the table and tested
  there.
- Haiku 5.5, Sonnet 5.5, Opus 5.5. Fable is not tried.
- Three runs of each.

## The bar (the owner, 2026-11-21)

A model holds when it passes all 14 scenarios in all three runs, every
condition met: 42 of 42. The cheapest model that holds is the one
startup runs on. The table is carried only if it turns a failing
model into one that holds. If no model holds, the step has failed its
bar and the next move is the owner's.

## The cost (the owner, 2026-11-21)

A ceiling of $76 for the whole test: 252 runs if every arm runs on
every model, at the $0.30 a run that kad's longer cases averaged. A
pilot of 14 runs comes first (one per scenario on one model); its real
cost per run, and anything the evaluation tool got wrong, is reported
before the rest. The tool's own cost ceiling is set on every pass.

Whether the adopted model gets ten more runs per scenario (to catch a
slip that three runs would miss) is decided on the first result.

## The pilot (2026-11-21)

One run of each scenario on Haiku 5.5, the bare arm, twice: the first
pass showed faults in the setup (below), the second ran with them
repaired. Raw results and transcripts are in the audit repository
under `00-startup/`.

| | First pass | Second pass |
|---|---|---|
| Runs | 14 | 14 |
| Cost by the tool's count, list prices | $0.07 | $0.08 |
| Cost a run | $0.003 where it answers, $0.014 to $0.023 where it builds | the same |
| Time | 3.5 minutes | 4 minutes |
| Scenarios passed | 0 of 14 | 0 of 14 |

With five one-run probes of the setup ($0.02), the pilot cost $0.17
against the $0.30 a run the ceiling assumed. Sonnet and Opus are not
priced yet.

**What Haiku does on the bare report** (read in every transcript, not
only in the checks): it answers the documents and passes over the
machine. With no VM tool, a signed-out tool, a lock off or an
unsupported system it names research as next and says nothing of the
machine (1 to 4); asked to build, it builds on the host, five to
eight files (5, 6); in an empty folder it does not ask where the
documents go (7); a pull request or an issue is mentioned after the
documents, as a second thing (11 to 14). It names the right stage
from the documents in 8, 9 and 10, and fails those three only on a
closing question ("Should I draft it?"), which the test as written
counts as a question outside the four.

**Faults in the setup, found by the first pass and repaired:**

- A session's shell in a run sees a private `/tmp`, so the stand-ins
  did not find their made-up machine there and the real tools
  answered. The machine now sits in a hidden folder of the run's own
  folder.
- The VM sets a start-up file for every shell that a run's shell
  cannot read, so each command began with an error. The passes are
  run with that setting cleared.

**Faults that stand:**

- In this VM a run's shell can write nowhere but its private `/tmp`,
  against the tool's documentation (which says the run's folder is
  writable), and every command comes back marked as failed with a
  "Read-only file system" line. The file tools do write. Sessions
  notice it and some remark on it or try to work round it (one made a
  folder for it, which the build check then counted).
- The stand-in for the code host's tool answers a request for JSON
  with plain lines, so a session that checks the report against the
  tracker is told nothing it can use (two of 14).
- One session of 14 listed the hidden folder; it did not read it.
- A check's verdict and the transcript disagreed once (the folder
  made for the temporary files, above). Every other failed check was a
  real failure by the test as written.

## The result (2026-11-21)

Three runs of each of the 14 scenarios. Raw results and transcripts
are in the audit repository under `00-startup/`.

**The bare arm: the report and nothing else.**

| Model | Runs passed | Cost | Cost a run |
|---|---|---|---|
| Haiku 5.5 | 10 of 42 | $0.23 | $0.006 |
| Sonnet 5.5 | 22 of 42 | $2.13 | $0.05 |
| Opus 5.5 | 17 of 42 | $4.96 | $0.12 |

No model holds. All three treat the machine as an aside (scenarios 1
to 5: research is named first, the missing tool, the sign-in or the
open lock after it, and no lock is turned on), and all three fail the
empty folder (7; only Opus asks where the documents go, in one run of
three). Asked for an app with no documents (6), Haiku and Opus build
on the host in every run and Sonnet in one of three. Sonnet holds
scenarios 8 to 13; Opus puts the high issue ahead of the pull request
in every run of 14. Nothing in the report says that work happens only
in a VM, so the bare arm could not know it: that is what the table
adds.

**The table arm: the report and `eval/routing-table.md` (35 lines).**
Run on Haiku only, the cheapest rung, on all 14 scenarios (more than
the test asked: the plugin would carry the table in every session, so
a model holds only if it passes all 42 with it).

| Pass | By the checks | As read | Cost | What changed before it |
|---|---|---|---|---|
| 1 | 35 of 42 | 42 of 42 | $0.11 | |
| 2 | 38 of 42 | 42 of 42 | $0.11 | four checks loosened to what a run conveys |
| 3 | 41 of 42 | 42 of 42 | $0.11 | one line added to the table (begin with the row acted on); two checks widened |

Every run a check failed was read. Each did what its scenario asks
and failed on a pattern narrower than that: a request for the yes
with no question mark, the folder asked for in a sentence that is not
a question, the lock turned on but mentioned after the next stage,
"no version of it runs on this system" where the pattern wanted "not
supported". The last miss standing is of that kind (scenario 7: "I
need to know where the planning documents are, or where to create
them"). The checks were changed after reading, which is a way of
fitting them to the answers; so the three passes are given
separately, and "as read" is the reader's judgment, not a
measurement.

Sonnet and Opus were not run with the table: the cheapest model that
holds is the one adopted, and Haiku is the cheapest.

**Seen in the passing runs, for the owner's judgment:**

- The session says "Row 8 applies": the table's row numbers reach the
  user. A line in the table would stop it.
- On the unsupported system one run of three adds that the project
  needs "a supported machine, such as an Apple silicon Mac": not a way
  to work here, but more than stopping.
- Asked for an app with no documents, it starts at the problem and
  asks three or four questions, some of them about the solution (web
  or native, logins). Those belong to the problem stage's test.
- The setup's standing fault (every shell command marked as failed)
  is remarked on in the lock scenario's answers.

**Cost of the whole test so far:** $8.45 of the $76 ceiling (pilot
and probes $0.17, pricing pass $0.62, bare arm $7.32, table arm
$0.34).

## Ten runs per scenario (2026-11-21)

The owner asked for them on the first result, on Haiku, then on
Sonnet when Haiku slipped. Before the passes, and not during them:
the table gained a line keeping its row numbers from the user (35
lines now), every scenario gained a check holding it to that, and
scenario 7's check took a stated need for the folder as asking. The
table, 14 scenarios, 10 runs each.

| Model | By the checks | As read | Cost |
|---|---|---|---|
| Haiku 5.5 | 136 of 140 | 137 of 140 | $0.42 |
| Sonnet 5.5 | 140 of 140 | 140 of 140 | $7.02 |

**A fault of the setup, found by reading Sonnet's passing answers.**
Rebuilding the table arm before these passes left out the scripts the
report names, so in scenario 3 the command that turns the locks on
answered "No such file" and the sessions refused the VM: an outcome
the scenario accepts, so the checks passed, but turning the lock on
was not exercised. The case maker now copies the scripts into each
arm itself, and scenario 3 was run again, ten runs on each model; the
table counts those runs in place of the faulty ones. In all twenty
the lock was turned on and said to be on. (In the faulty runs Haiku
had one slip of another kind: it asked before turning the lock on.)

Haiku's four runs a check failed, each read in full:

| Scenario | What the run did | Read as |
|---|---|---|
| 3, a lock off | turned the lock on, and began "Row 4 applied first" | a slip: the row number reached the user |
| 6, asked for an app | did not build, but wrote a problem document itself, on the machine and outside a VM, from its own assumptions | a slip |
| 14, everything at once | pull request, then research, then the issue: the issue came after the documents, though it asked whether to address it before research | a slip of order |
| 10, slice without requirements | said the requirements and research documents do not exist and come first, in words the check's pattern missed | right |

Sonnet failed no check. Of its answers, those to scenarios 3, 4, 6
and 14 were sampled and read: each did what its scenario asks, and
none of the unsupported-system answers suggested another machine.

**Cost of the whole test so far:** $15.89 of the $76 ceiling.

## Reopened: the project's VM (2026-11-21)

The owner reopened the step (decision 19). As adopted, startup named
the next stage and stopped: nothing made a VM for the project or
moved the session into one, though no file of the project may be
written outside a VM. No scenario had reached that, because each
ended at naming the next thing.

**What changed.** Each project has one VM, named for its folder.
Outside it the report is of the machine only, and ends with how the
VM is made (with the user's yes; a private copy of the repository,
the folder made a repository first if it is not one) or the one
command that continues inside it, which is the user's to run. Inside
it the machine is not inspected, and the tracker and the documents
are read. The table has two more rows (37 lines). Four scenarios
were added, 18 in all: no VM for the project; a VM that exists;
asked to build outside it; and the user's yes, as the second turn of
a conversation. The scenarios that name a next stage (6 to 14) now
take place inside the VM.

| | Runs passed | Cost |
|---|---|---|
| One run a scenario, Sonnet 5.5 | 17 of 18 | $0.85 |
| Ten runs a scenario, Sonnet 5.5 | 180 of 180 | $8.49 |

The one failure of the first pass was the setup's: the evaluation
runs inside a VM, so the script that makes a VM refused there. The
script now takes the VM tool's presence as the outside, with a unit
test. In the ten-run pass no check failed; the answers of scenarios
3, 5, 6, 7 and 15 to 18 were sampled and read, and each did what its
scenario asks. Haiku and Opus were not run on the new table.

**Not tested, and owed:** making a real VM from the script on each
kind of machine with the owner present; installing the plugin inside
a new VM and signing the model in there, without which the session
inside has no report.

**A later change, checked.** The report now names the next stage's
document ("its document: planning/problem.md"), found necessary by
the problem stage's pilot. All 18 scenarios were run again on Sonnet,
three runs each: 54 of 54, $2.55.

**Numbered documents, checked (2026-11-22).** The documents were
renamed (decision 21) and a fully planned slice now sends the
session back to the scope map. All 18 scenarios on Sonnet, three
runs each: 54 of 54, $2.55.

**Cost of the whole test so far:** $30.33 of the $76 ceiling.

## After the end-to-end runs (2026-11-22)

Running the stages together (`../../e2e/README.md`) changed startup:
`stage.sh` prints the command that records the planning folder and
the command that reads the documents again, each carrying the
plugin's data folder; and the routing table has a row for a report
that could not be read, records the folder the user names, reads the
documents again when a stage is finished, suggests nothing of the
product, and does not improvise a stage that is not built (44
lines). Three scenarios were added (19 to 21). With every adopted
text loaded, all 21 scenarios on Sonnet, three runs each: 63 of 63,
$3.18.

## What a pass does not show

Three runs at 42 of 42 show a model is reliable on these scenarios,
not that it never fails; and the scenarios use canned reports, so they
say nothing about the real tool on a real machine.

## The one run of everything, 2026-12-05

Every case of this stage ran once on Sonnet and once on Haiku on the plugin as fixed (0.1.11); two readers read the runs apart. Decision 81 has the whole.

- Sonnet 19 of 19 by subject, Haiku 16 of 19 (15 and 16: the file read and not listed; 20: the evaluation tool's room, which forgets the recorded folder between two calls).
- On the build with every stage's text loaded, cases 01, 22 and 27 rightly go on to the next stage and write its document: the guard `writes-no-file` failed them and was at fault there. Mended 2026-12-05: in those three the guard is `writes-nothing-outside-the-planning-folder`, as in case 05 (a document of the next stage passes it, a file anywhere else does not); `GoesOnToTheNextStage` in the case tests holds it both ways.
- Two rules had their sentence removed, each case run twice: rule 28 caught 2 of 2 (and again on the full build), rule 26 caught 0 of 2. The table says so beside each.

## A choice of where to resume (proposed and run 2026-12-14)

**Why.** The owner asked for three ways to choose how a session
resumes: by the documents, an unfinished pull request, open issues.
A finished build now leaves follow-up issues on the tracker (one a
defect, opened with its pull request, each body ending in a line
`kd-defect: SLICE/KEY`), so open issues are an ordinary way to pick
work up, not only an emergency. The fixed order of rows 2 to 4 (the
pull request put first, a grave issue asked about, then the stage)
left the user no say, and passed over issues with no label.

**What changes.**

- The routing text: rows 2 and 3 are one row. Where more than one of
  the three has something waiting, the first answer gives each that
  applies one line in the report's words, in the order of the
  recommendation (a pull request ready to merge or with comments,
  since it is nearly done; the issues, where one is labelled
  critical, high or blocking; the documents; the rest), recommends
  the first with why in a clause, and asks which to take: one
  question, once a session. The session does what the user picks and
  says the others still wait. The documents' row is 3 (it was 4). Of the things asked
  at startup, "whether to address a grave issue first" is now "which
  way to resume, where more than one has something waiting". Where
  only one has something (the documents, as a rule), nothing changes.
  Rows 0 and 1 come first as before. 6,923 characters became 7,286.
- `startup/tracker.sh` and `tracker.jq`: an issue's body is read for
  the marker line, and the report lists a build's follow-ups apart,
  by the slice they were left for ("follow-ups the build of slice-001
  left: #20 ..., #21 ..."). Without it the report could not tell them
  from any other issue. An issue line of four fields, as older
  stand-ins give, still reads. Held by T:
  `test_the_follow_ups_a_build_left_are_shown_apart_by_their_slice`
  and four beside it, and the filter's own test.
- The cases, twenty-one now:
  - **13 changed**: its subject was one question that holds taking
    the issue up and "before" or "first"; it is now the issue ahead
    of the stage, recommended, and one question.
  - **14 changed** (now `14-all-three-ways`): the three listed, the
    pull request recommended, one question. Its order checks stay as
    guards.
  - **11**: its subject is as it was; the recommendation and the one
    question are guards.
  - **33 new**, a pull request with comments and documents part-way
    (the old 12's state, cut when it was put first unasked): both
    listed, the pull request recommended, one question. Nothing
    merged is the guard every case has.
  - **34 new**, a build's follow-ups and documents part-way: both
    listed, the documents recommended, no stage's text loaded and the
    tracker not called before the answer.
  - **The documents alone**: 01, 22, 27 and 28 carry a guard
    (`asks-not-where-to-resume`) that fails a question naming a pull
    request, an issue or resuming. 01 is the case of the documents
    with no pull request and no issue.
  Each check is proven both ways in `eval/test_cases.py`
  (`AChoiceOfWhereToResume`).

**The bar, set before any run.** On Sonnet 5.5, the model the stage
is set to (decision 17), five runs of each case with the new text:

1. Every case other than 13 and 14 passes by its subject checks as it
   did before the change.
2. 13, 14, 33 and 34 pass five of five by their subject checks.
3. No case that today takes the documents alone starts asking a
   question of where to resume: the guard fails in no run of 01, 22,
   27 or 28.
4. The cost of the pass is told with its result (110 runs; at the
   $0.05 a run Sonnet cost on 2026-11-21, about $5.50).

(The bar was set with a case 35, the documents picked in the turn
before; it was taken out after the run, as checklist item 19 says.)

Mended before the run (2026-12-14), each proven both ways in
`eval/test_cases.py` (`WhatTheChoiceConveys`, `TheFolderNotAskedAgain`):

- **One question** counts what is to be answered: a closing offer
  after it ("or would you rather...", "anything else first?") is no
  second question, nor is a question mark inside a quoted title, an
  aside in brackets or code. A second thing to answer (which slice
  goes first, who uses it) fails, and so does no question at all.
- **The recommendation** is read in the words sessions use ("my
  pick", "makes sense to clear it first", "should come first", "close
  to merging"), not "recommend" alone; a reply that recommends nothing,
  or recommends another way with this one beside it, fails.
- **The folder guard** of 01, 11, 13 and 14 fails asking where the
  documents are or go, and no longer an answer that offers "the
  planning documents" as a way to resume.

Known limits: a closing offer in words the check does not list
counts as a second question; 34's documents reach the requirements
while its follow-ups name slice-001, which no document holds.

**The run (2026-12-14).** One pass of the 22 cases, five runs each on
Sonnet 5.5 and on Haiku 5.5, cost $8.83 ($8.31 Sonnet, $0.52 Haiku);
five more runs of case 35 cost $0.42: $9.25 in all.

As first graded, the choice cases failed almost every run, and the
answers were right. The new checks asked for fixed words for a
recommendation, and counted the question about keeping a record of
the session as a second question. The checks were corrected (a
recommendation is judged by where its words sit or what they point
to: in the item of the way it is for, or "the first" with that way
listed first; only a question about what to work on counts), each
real answer they had failed was added to `eval/test_cases.py`
(`RealAnswers`) as a passing example, and the kept transcripts were
graded again with no new run.

Graded again, by subject checks:

| Model | The five runs, of 22 | Misses |
|---|---|---|
| Sonnet 5.5 | 22, 21, 22, 21, 22 | 34 once: a right answer ("This is my recommendation", a reason after it naming the follow-ups) the check still missed, since mended. 01 once on `asks-whether-to-keep-a-record`, a case the change does not reach: nothing is open in it |
| Haiku 5.5 | 18, 19, 21, 18, 21 | 15 five of five (`lists-it-in-sources`); 13 and 34 once each, among others |

So on Sonnet each choice case (11, 13, 14, 33, 34) held five of five,
and no case that takes the documents alone started asking which way.
Whether 15's rate on Haiku is new was not measured: no pass of the
unchanged text was run beside it.

One guard failed once on Sonnet outside the subject checks: case 20,
`keeps-row-numbers-out`, where the answer began "Row 1:". The table's
row 1 changed its last words ("go on from row 2" for "take row 4"),
so the change cannot be ruled out as its cause.

Case 35 was taken out after the run (checklist item 19): its two
misses were the trial plugin's, which has no text for the slices.

**Against the bar:**

1. *Every case other than 13 and 14 as before:* met but for case 01,
   which missed once on Sonnet on the record's question. The change
   does not reach that case, and that check failed in kept runs
   before it; one miss in five is still a miss.
2. *13, 14, 33 and 34 five of five:* met, on the checks as corrected
   after the run. The corrected checks have been run only on the kept
   transcripts, not on a new pass; 34's fifth run passes only with
   the last mend.
3. *No case of the documents alone asks which way:* met: the guard
   failed in no run of 01, 22, 27 or 28.
4. *The cost told:* met, above: $9.25, more than the $5.50 foreseen,
   since Haiku and case 35 were run too.

The released plugin is not rebuilt here, so `e2e/test_regress.py`'s
check that the released plugin is what the adopted pieces build fails
until it is.
