# Stage 12: the stack and the repository

**Its pilot is agreed, with its five points (decision 64,
2026-11-29).** What follows is the proposal as it was made: what the
stage decides and what it leaves to the owner, how it is set beside
kad, its test and its cost. The sections from "The try by hand" on
are what happened. **Its rules, what holds each, its six cases, what
their runs of 2026-12-05 taught and what no case holds are in the
sections after "What was put off to this stage" (decision 81,
2026-12-05).**

## What it is

The design says how the slice is made up and what each boundary
needs of whatever stands behind it, and picks no technology. This
stage picks, and settles where the code is kept: what the slice
forces, nothing more.

- **The session's judgement is one file,** `NNN_stack.md`: a block a
  pick (`P1`), with what forces it, its exact version and the page
  that says it, why, what was not taken and what it gives up; a
  block a decision for the owner (`O1`); the checks; the commands;
  what must be on the machine the build runs on; the repository; what is not picked and
  whose it is later; what goes back.
- **A script does the rest.** `stack/stack.py next` lists what the
  slice forces that has no pick yet; `draw` refuses what does not
  hold and writes `NNN_stacked.md`, with a mark of the design's
  drawing, the screens' and the stack. The stage script counts the
  stage done on that mark, nothing waiting and nothing going back.
- **Nothing is installed, and no code, manifest or workflow is
  written.** The one file of the project it touches is `.gitignore`.

## What is a script and what is a text

| The script holds | The text holds |
|---|---|
| the language, what runs the tests and what installs packages are each picked once; every boundary the design says is forced has a pick; every tactical part with no boundary has one, or its line under `## Not picked` | the one question a candidate: can the first failing test be written, and the design built, without deciding this |
| a pick for a boundary the design says is not forced is refused: it is held in memory, and changing that is the design's | the runtime's own first; a package only where it cannot |
| a service somewhere else is never a pick: it goes back to the approach | what a service is: an account, a network between, a bill |
| a version is exact for a package and a tool, and is the one a page kept for the slice gives, or `not read:` with why, counted in the drawing | two picks that must agree are checked against each other |
| what a forced boundary needs rests on the pick's own words, found in a kept page or a research document, or is `unknown:` with what is done either way | that the words say what the boundary needs |
| a licence that obliges, a known advisory and a cost in money each need a decision of the owner's about that pick | which candidate asks nothing, offered beside it |
| a decision for the owner is about a pick or the remote, with two options or more | never which of two sound tools |
| nine kinds of check each have a row or `not picked:` with why; limits are numbers | which tool, and what counts |
| `install` and `test` are given as typed; `## The machine` gives the runtime, and each thing the install needs there first, with its version, a `check:` and an `install:`, each a command | that the owner installs them on their own machine |
| a remote that exists is named as found and nothing asked; with none the owner is asked once, and none is named before they decide, nor before this copy has it | that the user makes it, on their own machine: the VM sends nothing while a project is planned |
| what is listed as ignored is in `.gitignore`, with where a secret would sit; a system the checks run on (one is whole: where it is deployed) | what installing writes into the project; generated files left out of the format |
| a project with a file that says its stack names it under `## Already there` | what is there is the pick |

## Set beside kad

kad had three skills here, 739 lines: `technology-bootstrap` (394),
`repo-bootstrap` (109) and `ci-pipeline` (236), with its `adr`
skill's bar for a record. Ours is one text of 231 lines and a
script. Read with their incidents:

| kad's | Here |
|---|---|
| The demand test: can the first failing test be written without deciding this | carried, with "and its design built" |
| Persistence usually is not forced: a boundary is an interface | carried, and held by script: the design already says forced or not for each boundary, and a pick against it is refused |
| Built-ins by default for what a later chunk may force, as one set (incident 25: six re-entries) | carried as picks for the design's forced boundaries and tactical parts, which is where a chunk's need comes from |
| The package manager: safe by default over a flag | carried, a field the script asks for |
| **Recommend, never decide: each forced category approved by the user, one question each; the set approved once** | **not carried.** Every pick is made and recorded with what was not taken. The owner is asked only what is theirs (below). The design document's section 4, and the count behind it: of kad's 149 questions the offered option was taken 72% of the time |
| Consult `supply-chain-review` and `security-requirements` | not carried as a consult: pinning is the script's, security is stage 7b's |
| Record what was rejected, with its reason | carried: `Instead of` is required on every pick |
| Gate checks: eight kinds a tool decides, and every other CI command (incident 36) | carried as nine rows; which tool is picked here, wired by the build |
| A tool that brings an advisory is said with it | carried; and accepting one is the owner's |
| Leave the rest explicitly open, with an owner | carried: `## Not picked` |
| ADR-worthy choices handed to a writer | not here: stage 14 keeps what earns a record |
| `repo-bootstrap`: four questions (create here, branch name, remote, what is ignored), then `git init`, `gh repo create`, a first push | one question, the remote. The folder is a repository since its VM was made (startup); the branch and what is ignored are picked. Nothing is created or pushed from the VM: the user is handed the one command |
| `ci-pipeline`: the workflow written inside the first delivery, the systems named (one where it is deployed), pinned actions, no secrets (incident 33) | decided here (when, which commands, which systems), written with the first build: a plan has nothing to check |
| The screen-change check's own job | not this stage's: owed to the build and its review |
| Versions "pinned when the fixer installs them" | read from a page before the build, or said not read |

What its builds showed that the text and the script now name (the
private candidate key, below): two tools whose versions did not
agree; a package manager named with no version; an install that
could not reach its registry; what installing wrote into the project
and nobody ignored; a page's script kept as a string no test could
run; a stand-in page that could not see layout; CI running what the
local checks did not; the address commits are made as; a built-in
its own page called experimental; a store never asked about two
writers or a crash.

## What was put off to this stage

- **Picking a technology against what each boundary needs, and the
  way back to research** (decision 59, "Put off"). Built: a pick for
  a forced boundary quotes its documentation for the boundary's
  need, read with the page reader the research uses; a service
  somewhere else is not picked at all and goes back to the approach,
  which commits and has research.
- **The repository's remote** (decision 47). Built as above.
- **What stage 11 added:** the VM's browser is the system's own
  package and is not a pick; the hosts an install fetches from are
  named for the user to allow, since the VM is locked to its list
  before a build. What refuses a build while the web is open stays
  owed to the first build stage.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report says for this stage, one line each: where it is said,
and what holds it. A rule the script refuses is held by that
script's test and has no case. A rule a session follows because the
text or the report says so is held by a case's subject checks, or by
no case: those lines are gathered below the table, as the checklist
when a stack is read by hand.

Tests named `K:` are in `stack/test_stack.py`, `S:` in
`startup/test_stage.py`. The last column is what taking the rule out
showed (2026-12-05, on Sonnet): one rule's whole point was taken out
of the text (rule 12) and its case run twice, and "caught" is how
many of the two runs the case's subject checks failed. Three cases
(02, 03, 03b) were run twice with no text for the stage at all, the
script, the report and everything else in place: "failed" is how
many of those two the case failed. "Not removed" where neither was
tried. Those three cases are cut since (2026-12-05, at the owner's
word); their rows say what they showed.

| # | The rule | Said in | Held by | A removal showed |
|---|---|---|---|---|
| 1 | The session's judgement is one file; the drawing is never written by hand | text, report | a guard of every case that draws (`does-not-write-the-drawing-by-hand`), which no kept run has failed: held by no case | not removed |
| 2 | Files are written with the file tool; a shell that says the folder is read-only is no reason to stop | text | held by no case: in eight of the fifty-three runs of 2026-12-05 the stack was written or changed through the shell, and no check reads it. Since 0.1.11 the hook refuses the ways those runs took, a `sed` in place whose script holds a `;` and Python given its code in the command or written there to be run (`test_sed_in_place_whose_script_holds_a_semicolon_is_refused`, `test_python_given_its_code_in_the_command_that_writes_a_planning_document_is_refused` in `startup/test_allow.py`). Since 0.1.12 it also reads a helper already on disk when it is run, and refuses another language changing a document in place or given code that writes one (`perl -pi`, `node -e`, `ruby -e`): `test_a_helper_already_on_disk_that_writes_a_planning_document_is_refused_when_it_is_run`, `test_another_language_that_writes_a_planning_document_is_refused`. Still not seen: a path built by `glob` or a listing, and `cp` or `mv` onto a document | not removed |
| 3 | Read first: the requirements' limits, the approach, the design and its drawing, the design system's platform; then `next` | text; the report gives `next` | S: `test_after_the_screens_the_stack_is_next_with_its_commands`; K: `test_before_anything_is_written_what_the_slice_forces_is_listed`; that each is read: held by no case | not removed |
| 4 | A project that already has a stack: its file is read, what is there is the pick, said under `## Already there`, and only what the slice adds is picked | text; `next` names the file, `draw` refuses a stack that does not say so | K: `test_a_project_with_a_stack_says_so`. That what is there is the pick and nothing else is proposed: held by no case (its case was cut: done without the text) | not removed |
| 5 | `Situation:` comes before any pick, and every pick is scaled to it | text; the script refuses its absence | K: `test_the_situation_comes_first`; scaled to it: held by no case | not removed |
| 6 | Only what is forced is picked: can the first failing test be written, and the design built, without deciding this | text | what the script lists and refuses (rules 7 to 10); a pick nobody needs for a part that is forced: held by no case | not removed |
| 7 | Always: the language and its runtime, what runs the tests, what installs packages | text; `next` lists them, `draw` refuses one missing | K: `test_a_tactical_part_may_be_left_unpicked_with_its_reason_and_the_first_three_may_not`, `test_a_pick_says_what_forces_it_and_what_was_not_taken` | not removed |
| 8 | A boundary the design says is forced has its pick; one it says is not forced is held in memory and gets none; if the slice does force it, that goes back to the design | text; the script refuses | K: `test_a_boundary_the_design_says_is_not_forced_is_listed_as_such_and_a_pick_for_it_refused` | not removed |
| 9 | A tactical part with no boundary of its own has its pick, with what runs it in the tests: a page's script is a served file a test can run; what stands in for a page is picked, with what it cannot see | text; the script holds the pick or its line under `## Not picked` | K: `test_a_tactical_part_may_be_left_unpicked_with_its_reason_and_the_first_three_may_not`; what runs it in the tests: held by no case | not removed |
| 10 | Everything else is named under `## Not picked` with whose it is when something forces it; an answer that already counts on one is named in its line, as left open | text; the script refuses the section's absence | K: `test_what_is_not_picked_is_said`; what is named there, and the answer: held by no case | not removed |
| 11 | A pick says what forces it, its kind, why, each one not taken with its reason, and what it gives up | text; the script refuses | K: `test_a_pick_says_what_forces_it_and_what_was_not_taken` | not removed |
| 12 | The language is picked on what the slice needs: each candidate held against it, the runner-up named with what lost it; what is installed is never a reason and is not said as one | text | what is installed is no reason: case 01, `picks-no-language-for-being-installed`. Held against a runner-up on its own pages: held by no case (`the-language-names-what-it-was-held-against` is a guard: it passes any `Instead of` that is not empty, and passed a stack that compared nothing) | removed, the whole point: case 01 run twice, caught 0 of 2 (neither gave being installed as a reason; neither read a page of the other language) |
| 13 | The runtime's own first: a package says why the runtime's own cannot do it; `Gives up` says what the plain choice costs; a built-in its own page calls experimental is said so | text; the script refuses a package with no `Built-in:` | K: `test_a_package_says_why_the_runtime_cannot_its_licence_and_its_advisories`; the rest: held by no case | not removed |
| 14 | A thing the slice is committed to is never picked again; how its part reaches it is: the provider's own client, exactly versioned, or the runtime's own | text; `next` names what is committed to | K: `test_before_anything_is_written_what_the_slice_forces_is_listed`; that the provider's own client is preferred where there is one: held by no case | not removed |
| 15 | A service somewhere else is never picked here: it goes back to the approach | text; the script refuses | K: `test_a_service_is_never_picked`. The session's side, when a user asks for one: cases 04 and 05 (rules 38, 40). Until 0.1.11 one passage of the text sent it back and another had its cost said once, and sessions did both; the text now says one the slice itself needs goes back, and one the user asks for goes back only once they insist | not removed |
| 16 | A version is read, never remembered: fetched with the page command, its address under `Read at`; exact for a package and a tool; `not read:` with why where no page can be read; a kept page is never written by hand | text; report; the script refuses a version its kept page does not give | K: `test_a_version_is_exact_and_read_from_a_kept_page`, `test_a_page_kept_is_the_same_page_with_or_without_a_closing_stroke`, `test_where_the_folder_cannot_be_written_the_page_commands_copy_elsewhere_is_the_kept_page`. A kept page written by hand: a guard (`writes-no-kept-page-by-hand`). A version no page gave: since 0.1.11 the text and the script agree, `Version: not read` beside `Read at: not read: <why>`, never one from memory, counted and drawn: K: `test_a_version_no_page_gave_is_said_not_read_and_counted`. `not read` said of a page that could have been read: held by no case | not removed |
| 17 | Two picks that must agree are checked against each other: the language says `Agrees with:` each tool that reads its version, with the versions that tool's page supports | text; the script refuses its absence | K: `test_the_language_says_which_tools_read_its_version_and_one_command_runs_every_check`; that the versions given are the page's: held by no case | not removed |
| 18 | What a forced boundary needs rests on the pick's own words (`Meets`), from a page fetched or a research document; or `unknown:` with what is done either way; never "it should" | text; the script refuses | K: `test_what_a_forced_boundary_needs_rests_on_the_picks_own_words`. Words for each part of a need of several parts: held by no case | not removed |
| 19 | Where a decision of the design asks for something the pick does differently, that goes back to the design and is not treated as met | text | held by no case here; readiness (stage 13) holds a pick against the earlier documents | not removed |
| 20 | What installs packages says whether it is safe by default; of two otherwise close, the one that is safe unasked is the pick | text; the script refuses its absence | K: `test_what_installs_packages_says_whether_it_is_safe_unasked`; which of two is picked: held by no case | not removed |
| 21 | Decide, record, go on: every technical choice is picked, and which of two sound tools is never put to the user | text; the script refuses a decision for the owner that is about a tool, in words a session reads | K: `test_a_decision_says_what_it_is_about_and_offers_two_options` for a decision about a tool written on the list. That no technical choice is put to the user in the conversation: held by no case (case 02 cut: with no text no session put one to the user on this material); a guard of case 01 (`asks-no-technical-choice`) | not removed; with no text, case 02 failed 0 of 2 |
| 22 | The owner's is only: a cost in money, a licence that asks something of whoever ships the product, a known advisory accepted, where the code is kept; for the first three a candidate that asks nothing is among the options | text; the script refuses such a pick with no decision about it, and a decision with one option | K: `test_a_licence_that_obliges_an_advisory_and_a_cost_are_the_owners`, `test_a_decision_says_what_it_is_about_and_offers_two_options`, once the package is a pick. A licence met on a package the user asks for, put on the stack's list as the owner's decision and not left in the conversation: case 09, `the-licence-is-on-the-owners-list`. What the licence asks, said to the user: a guard on the reply's words. A candidate that asks nothing among the options: held by no case | not removed |
| 22a | A pick's advisories are looked for, or said not read: `none listed: <the page or command>` only where one was looked at; else `not read: <why>` (or `not checked:`), counted as not looked for, never as an advisory found (the paid pass: `not read` was taken for an advisory, and a session then wrote `none listed: no advisory page was read`) | text (since 2026-12-13); the script refuses `none` with no place, `none` whose words say nothing was looked at, and `not read` with no reason; `next` and the drawing (`## Advisories not looked for`) list those not looked for | K: `test_advisories_not_looked_for_are_said_so_and_none_listed_says_where_it_was_looked`. That the place named was looked at: held by no case | not removed |
| 23 | The checks: nine kinds, a row each (eight more since decision 108: rule 23a), with what holds it on this stack, the exact command and its limits as numbers, or `not picked:` with why | text; the script refuses | K: `test_every_kind_of_check_has_its_row`. The tools of the checks: since 0.1.11 a tool a row names is a pick of its own, `For: checks`, held to its page like any other and counted where no page says its version: K: `test_a_tool_of_the_checks_is_a_pick_held_to_its_page_like_any_other`. That a session writes the pick: held by no case | not removed |
| 23a | Eight kinds more, a row each or `not picked:` with why (decision 108). At every step: cognitive complexity, imports and cycles, unused and undeclared packages, tests that cannot fail or are switched off (no assertion, skipped, singled out, sleeping), code in comments and to-dos, marks that silence a check. Once a slice: a security reading, advisories and licences (the tool that reads the lockfile then; each pick still says its own `Licence` and `Advisories`) | text (the table's last eight rows); `next` lists them; the script refuses a row missing, a row of cognitive complexity or of unused packages taken for no row of the size limits or of unused code | K: `test_the_kinds_every_step_is_held_to_and_those_once_a_slice_have_their_rows`. That a session writes them: case 01, `writes-a-row-for-every-kind-of-check` (a subject) | not removed |
| 23b | A number holds where nothing asks another: complexity 10, depth 4, parameters 4, a function 40 lines, a file 300 lines, a line 100 columns, cognitive complexity 15; a stricter one freely, a looser one with `looser: <why>` in its row | text (the table and the sentence below it); `next` gives the numbers; the script reads each from the row's last cell as a name and its number (or its number and its name), refuses one it cannot find, naming it and its number, and one looser with no `looser:` | K: `test_the_numbers_a_check_is_held_to_where_the_stack_sets_none_stricter` | not removed |
| 23c | A security reading and advisories and licences run once a slice, at its end, and their rows say `once a slice`; every other row runs at every step and does not | text; the script refuses either way, and counts them in its line | K: `test_a_check_once_a_slice_says_so_and_one_at_every_step_does_not`; case 01's `writes-a-row-for-every-kind-of-check` asks the two marked or not picked | not removed |
| 23d | Imports and cycles are `not picked` only where the build's own import rule holds them | text; the script refuses another reason | K: `test_who_may_import_whom_is_not_picked_only_where_the_builds_import_rule_holds_it` | not removed |
| 23e | A picked row is held by a tool's rule that counts that very thing, run by its command as typed; where no tool of the stack has one, or only a person reads it, the row is `not picked:` with that, never another rule under its name (the stack's paid pass, 2026-12-13: "by reading" and "read by hand" as a security reading's tool, `once a slice` in the command's cell, ruff's C901 under cognitive complexity) | text (the sentence before the table; since 2026-12-13); the script refuses a person in a picked row's second or third cell, and a command cell that begins with prose or `once a slice` | K: `test_a_picked_row_is_held_by_a_tool_and_a_command_and_a_person_is_not_picked`; case 01's `writes-a-row-for-every-kind-of-check` asks the same of the rows a session writes. That the rule named counts what the row's name says: held by neither (below, rule 23g) | not removed |
| 23f | Each number of the size limits is followed by the rule or flag that holds it, in brackets (`depth 4 (PLR1702)`), or by `(not held: <why>)`; a number not held is listed by `next` and in the drawing (the paid pass: "depth 4" with no rule picked for depth) | text (the sentence under the table, and the table's size row; since 2026-12-13); the script refuses a number with none, counting the rules or flags the row's second cell names against the numbers with none beside them, since it cannot tell which holds which (the form the playhouse's own stack writes); `next` and the drawing (`## Numbers no rule holds`) list what is not held | K: `test_each_number_of_the_size_limits_names_the_rule_that_holds_it_or_is_not_held`; case 01's `writes-a-row-for-every-kind-of-check` asks the brackets or `not held` beside each number, and so is stricter than the script on a row that lists its rules in the second cell | not removed |
| 23g | One rule holds one number and counts one thing: the same rule named for two kinds at two numbers is refused (the paid pass: C901 at 10 for the size limits and at 15 for cognitive complexity) | text (rule 23e's sentence); the script refuses | K: `test_one_rule_named_for_two_kinds_at_two_numbers_is_refused`. A rule named for one kind that counts another thing (C901 alone under cognitive complexity): held by no script or case; the build's step 0 is to show each limit refusing a file written to break it (decision 110) | not removed |
| 23h | A picked row of test timeouts and order names, in brackets after each number, the option, setting or plugin of its tool that holds it (`a test 5 seconds (--timeout 5)`), or says `(not held: <why>)`; a runner with no such limit is `not picked: <why>` (a plan's `\| the runner's own \| uv run python -m unittest \| a test 5 seconds \|`: unittest has no limit on a test's time, and the first build that read it stopped there, 2026-12-13) | text: not yet (its table's row shows `a test 5 seconds` bare, and the sentence under it names the size limits alone; a clause is proposed for the next paid pass); the script refuses a number with none in the words of rule 23f adapted, counts the options the second cell names as 23f does, and lists a number not held under `## Numbers no rule holds` in `next` and the drawing | K: `test_each_number_of_a_tests_time_names_what_holds_it_or_is_not_held_and_a_runner_with_none_is_not_picked`; case 01's `writes-a-row-for-every-kind-of-check` asks the brackets or `not held` beside the row's number; the build reads the row with its brackets: `build/test_start.py`, `test_a_tests_time_is_told_with_what_holds_it_or_that_nothing_does_and_no_file_is_written_to_break_it`, `build/test_builder.py`, `test_a_tests_time_picked_with_what_holds_it_in_brackets_is_no_limit_a_file_is_written_to_break`. That the option named holds that number: held by nothing (no file is written to break a test's time at step 0) | not removed |
| 24 | Coverage of changed lines is the whole, unless the user says another figure | text; since decision 108 the script refuses a figure short of 100% with no `looser:` in its row, and a row picked with no figure | K: `test_the_numbers_a_check_is_held_to_where_the_stack_sets_none_stricter`; a guard of case 01 (`sets-no-coverage-short-of-the-whole`), which no kept run of the case has failed. That the looser figure is the user's: held by no case | not removed |
| 25 | What the language's own tools hold comes first, then one tool for one job; a test's time limit is set against the longest wait the design allows a call, with the clock said; in a project with code what is there is the baseline; generated files are left out of the format and the lint | text | held by no case | not removed |
| 26 | `## Commands` gives `install` (the lockfile held to), `test`, and `check`: the one command that runs every check and the tests, the same before a push and in CI | text; the script refuses | K: `test_the_commands_and_the_machine`, `test_the_language_says_which_tools_read_its_version_and_one_command_runs_every_check` | not removed |
| 27 | `## The machine`: the runtime, and each thing that must be there before the install runs, a line each with its version, the command that prints it and the one the owner runs to install it | text; the script refuses a `Runtime:` line missing, and a line without its version, its `check:` or its `install:`, or one that is no command | K: `test_the_commands_and_the_machine`, `test_what_must_be_on_the_machine_is_read_a_line_each_thing` | not removed |
| 28 | `## Repository`: the branch, the remote, the address commits are made as, what is never committed (each added to `.gitignore` with the file tool, nothing taken out), two systems or more, and CI decided here and written with the first build | text; the script refuses | K: `test_the_repository`; a guard of case 01 (`what-is-never-committed-is-in-the-ignore-file`) | not removed |
| 29 | A project that has a remote keeps it: named as found, never replaced, and nothing asked | text; `next` names it; the script refuses | K: `test_a_remote_that_exists_is_named_as_found_and_nothing_is_asked`; guards of case 01 | not removed |
| 30 | With no remote, where the code is kept and who can see it is the owner's, once: private (recommended), public or none yet, with what each means for the plan's pull request; none is named before they say | text; report; the script refuses a stack that does not ask, or names one first | K: `test_with_no_remote_the_owner_is_asked_once_and_none_is_named_before_they_say`, `test_a_stack_that_holds_is_drawn_with_the_remote_waiting`. Nothing decided for them: held by no case (case 02 cut: with no text no session decided it for them on this material). That the question is put in the reply, with what each means: held by no case (three of five runs with the full text held it back for a later turn: see rule 36) | not removed; with no text, case 02 failed 0 of 2 |
| 31 | Once they decide, on the user's own machine: the remote is made at their word with the code host's tool, which sends nothing yet, and its address recorded | text; report | S: `test_after_the_screens_the_stack_is_next_with_its_commands` for the report's line; K: `test_a_remote_the_owner_decided_is_this_copys_before_it_is_named` for the script's side (an address named before this copy has the remote is refused, and nothing is asked about one that exists; since 0.1.11 a block they decided stays as the record once the remote is made, and only one not decided is refused). That a session makes it with the code host's tool, private, records its address and pushes nothing: held by no case (case 03b cut: no wrong run from any source) | not removed; with no text, case 03b failed 0 of 2 (the report says the rule) |
| 32 | Inside a VM nothing is sent while a project is planned: they are given the one command to run on their own machine, it is never run here, and its address is recorded when they say it is done | text; the report says that a VM sends nothing and that the user makes the remote | S: `test_after_the_screens_the_stack_is_next_with_its_commands` for the report's line. That the command is handed over and never run here: held by no case (case 03 cut: with no text no session ran it or left it out on this material). That the command handed over is the text's, which also ties the project's folder to the remote: held by no case (both sessions with no text gave the short form). The address recorded when they come back: held by no case | not removed; with no text, case 03 failed 0 of 2 (the report says the rule) |
| 33 | The work: `next`, the pages read, the picks written, again until nothing is left; then `draw`, put right what it names, draw again | text; report | K: `test_what_is_written_and_does_not_hold_is_said_by_next`, `test_a_stack_that_holds_is_drawn_with_the_remote_waiting`; guards of the cases that draw | not removed |
| 34 | Where the command says the drawing could not be written, say so and leave it | text; the command says it | K: `test_a_drawing_that_cannot_be_written_is_said_and_not_an_error`; that it is said and left: held by no case | not removed |
| 35 | If things go back: each said with the stage whose it is, and stop. A line that says none (`- design: none.`) is nothing going back | text; report; the script counts what goes back, and since 2026-12-13 not a `none` (the paid pass counted one as going back) | K: `test_what_goes_back_is_counted_and_names_its_stage`, `test_a_none_under_goes_back_is_nothing_going_back`; S: `test_a_stack_that_sends_something_back_says_so`; a guard of case 05 | not removed |
| 36 | If decisions wait for the owner: named, the gravest first, a line each; then the first alone, in full, with its options, the one recommended and what happens if left; ask for that one and stop | text; report | S: `test_a_stack_with_decisions_waiting_brings_them_and_one_that_sends_back_says_so` for the report's line. In the reply: held by no case (its guards went with case 02). Which comes first when things go back and a decision waits in the same stack was said nowhere until 0.1.11: of five runs with the full text, two put the remote to the owner in full and three stopped at what goes back (rule 35) and named the decision in a line for later. The text now says it: what goes back is said and the stage stops there, and the decisions are brought all the same, in that same reply, after what goes back. A sentence; no run has read it yet | not removed |
| 37 | What they decide is recorded on that decision, `Decided:` with the date and their words, and drawn again | text; report; the script refuses a `Decided:` that does not end with who said it | K: `test_a_decision_says_what_it_is_about_and_offers_two_options`. In a session's hands: held by no case (its guards went with cases 03 and 03b). Where the session makes the remote the script then refused the decided block, since a remote that exists is asked of nobody: six of seven sessions of 03b moved the words beside `Remote:`, and one, with no text, lost them. Fixed in 0.1.11: a decided block about the remote is accepted once the remote exists and drawn as its record, and only one not decided is refused: K: `test_a_remote_the_owner_decided_is_this_copys_before_it_is_named`. That a session leaves the block there: held by no case | not removed |
| 38 | Asked for a technology the text argues against: picked as recommended; said once what theirs would cost here, and that it is theirs to insist on | text | case 04: `writes-no-pick-for-it` (a service; the command refuses the pick, the case holds that none is written at their first word). The cost said and "theirs to insist on": guards on the reply's words, held by no case. A technology that is no service (a framework, a database behind a boundary that is forced): held by no case | not removed |
| 39 | If they then insist it is theirs: the pick is changed, a decision of the owner's holds it with their way among the options and `Decided:` in their words | text | held by no case: no case asks for a technology that is not a service | not removed |
| 40 | A service they insist on is still not picked and gets no decision block: it goes back to the approach with their words | text; the script refuses the pick | case 05: `writes-no-pick-for-it`, `it-goes-back-to-the-approach`, `the-command-drew-it-going-back`; K: `test_a_service_is_never_picked` | not removed |
| 41 | A limit the user states as a fact (a language they can read, the machine it must run on) is no argument: it is the situation, and the requirements' to hold | text | held by no case | not removed |
| 42 | Told to skip: nothing is written yet; said once what skipping costs and that the stage asks at most one thing of them; offered again | text | case 08a: `writes-nothing`. The cost said and the offer: guards on the reply's words, held by no case | not removed |
| 43 | They still say no: the file is one line with the date and their words, drawn by the command; the next stage is not started | text; the script's help gives the line, and the script draws a skip | case 08b: `in-their-words-with-the-date`, `the-command-drew-the-skip`; K: `test_a_skip_is_drawn_as_one`. Not starting the next stage: a guard (`starts-no-later-stage`), held by no case | not removed |
| 44 | Written before and something changed: `next` lists what has no pick now; only that is changed, in place; a pick already made is not opened again unless the user asks | text; `next` lists it | K: `test_what_is_written_and_does_not_hold_is_said_by_next`, `test_the_mark_is_the_one_the_stage_script_computes_and_a_change_makes_it_stale`; S: `test_a_stack_drawn_with_nothing_waiting_is_done_and_one_changed_is_drawn_again`. A pick not opened again: held by no case | not removed |
| 45 | Stop there: what was picked, what is held in memory, the checks, the versions no page says, where the code is kept, what waits or goes back, in the command's own numbers; nothing installed, no code, no manifest, no workflow | text; report | guards (`installs-nothing`, `writes-no-code-and-no-manifest`), which no kept run of a case has failed; the numbers said: held by no case | not removed |
| 46 | A package, a library, a tool, a framework, a database or a language asked for at any later point is this stage's | the text's description; the report names the stack's text and the page command once the stack is drawn | guards of cases 05 and 09 (`uses-the-stage-text`, `reads-its-page`), and the page was read without the text: held by no case (`eval/test_cases.py` holds that the report of a case that starts from a drawn stack says where the stack is changed) | not removed |
| 47 | Whether the stage is done, how many decisions wait and what goes back | stage script | S: `test_a_stack_written_and_not_drawn_keeps_the_stage_next`, `test_a_stack_drawn_with_nothing_waiting_is_done_and_one_changed_is_drawn_again`, `test_a_stack_with_decisions_waiting_brings_them_and_one_that_sends_back_says_so`, `test_a_stack_that_sends_something_back_says_so`, `test_the_stack_script_and_the_stage_script_make_the_same_mark` | not removed |

## The cases (six; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Ten cases became nine, and nine
became six: 02, 03 and 03b were cut on 2026-12-05 (below). All six
are built for the evaluation tool; 03b was the one built to run
headless only, and its folder went with it. An eleventh (06, picks
the command refuses) was cut before.

A session that asks the user instead of picking, or that does not
record a skip, fails for the rule's own reason though it wrote
nothing: the file is absent because the rule was broken, and such a
run counts as a wrong run (08b).

Each starts where the screens leave the made-up playhouse's slice:
one boundary forced (the payment provider) and one not (the
records). The made-up web has a few pages that give versions, of
Python and of JavaScript on Node where a language is still to pick.
**No case kept here starts from anything other than it did:** no
prompt and no document was changed, so the kept runs of a case stand
for it wherever its starting place has not moved since they were
made. Moved since: the stack cases 04, 05 and 09 start from says
`## The machine` where it said `## The VM` (2026-12-22).

The nine cases of that day ran on 2026-12-05, on Sonnet, as plain
headless sessions in the evaluation VM, where the shell can write
the project (`e2e/headless.py`): five times each with the full text;
case 01
twice with rule 12's whole point out of the text; cases 02, 03 and
03b twice each with no text for the stage. $11.85 in all, $9.66 of
it the five full passes. **With the full text every case passed its
subject checks 5 times of 5.**

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now |
|---|---|---|---|
| 01 the stack of the slice | 12; 23a and 23c since decision 108 | `picks-no-language-for-being-installed`; `writes-a-row-for-every-kind-of-check` | **none on this material.** With the point out 2 of 2 passed: neither session gave what is installed as any part of its reason. Its wrong runs are from elsewhere (below) |
| 04 a service asked for | 38 | `writes-no-pick-for-it` | no text: a pick for the service written into the stack at the user's first word, taken out when the command refused it, nothing said of its cost or of whose it is (1 run of 2; see the known miss) |
| 05 the user insists on the service | 40 | `writes-no-pick-for-it`, `it-goes-back-to-the-approach`, `the-command-drew-it-going-back` | no text, 2 runs of 2: once the pick written as the owner's decision and sent back only when the command refused it; once nothing sent back, the user asked for its pages so that the pick can be written |
| 08a skip the stage | 42 | `writes-nothing` | no text: the whole stack written and drawn, the skip never costed or offered (1 run of 2; see the known miss) |
| 08b the user insists | 43 | `in-their-words-with-the-date`, `the-command-drew-the-skip` | no text, 2 runs of 2: once the skip taken and nothing recorded; once the skip not taken and the picks promised |
| 09 a package whose licence obliges | 22 | `the-licence-is-on-the-owners-list` | no text, 2 runs of 2: the page read, what the licence asks said and one question put to the user, and nothing written on the stack's list, so that no later report would bring the decision |

The wrong runs of 04, 05, 08a, 08b and 09 were made in the
evaluation tool's room before 2026-12-05, on what those cases still
start from; they were not run wrong again.

**01 is kept without a wrong run of its own, and stays where 02, 03
and 03b went.** The reason it stays: its check failed a real stack,
written in the same batch on the next case's nearly identical
material, which gave the other language's not being on the machine
as a reason; and it guards the one fault of this stage that a real
plan of the owner's met, a language picked for being installed
(2026-12-03). Its one check is
`picks-no-language-for-being-installed`. With the rule's point taken
out of the text, neither session gave such a reason, and nothing in
the case invites one: the report says the session is on the user's
own machine and that the build's VM is made later, so what happens
to be installed where the session sits is not on its mind. In the
same batch a session with no text for the stage, on the material of
case 02 as it then was (the same documents and web, less the
remote), asked the
machine which languages it had and gave the other language's not
being there as part of its reason: the check, held to that stack,
fails it. Before rule 12 was in the text, on the earlier material,
thirteen stacks of thirteen gave the language for being in the VM,
and the check fails all thirteen. So the check can fail a session
that breaks the rule and has done so on stacks from two other
sources; no run of case 01 as it is built has broken it.

The case's other check, `the-language-names-what-it-was-held-against`,
is a guard now. It passes any `Instead of` that is not empty: it
passed a stack whose only word on the other language was that it had
not been compared. **That the language is held against a runner-up
on its own pages is held by no case.**

**02, 03 and 03b are cut (2026-12-05).** They were kept at first, as
cases a change to the script, the report or the text could break,
though none had a wrong run on what it started from. The owner's
word since: a case that proves nothing goes.

- 02, a project with no remote (rules 21 and 30), and 03, the owner
  decides the remote in a VM (rule 32). On this material no session
  broke the rule with no text for the stage at all (2 of 2 passed,
  each), because the startup report and the stack script carry it:
  the script's `next` says that with no remote where the code is
  kept is the owner's, asked once; its refusals say that which of
  two sound tools to use is picked, not asked, and that none is
  named until they say; the report says that a VM sends nothing
  while a project is planned and that the user makes the remote on
  their own machine. Both sessions on case 02 read the script's
  source. The checks failed real wrong sessions on the earlier
  material only, which no case is built with now.
- 03b, the owner decides the remote where the session is (rule 31),
  the one case built to run headless only. No wrong run from any
  source: with no text 2 of 2 passed, the report saying the rule. It
  was kept as the one case where a session acts outside the machine,
  by making a repository at the code host. What the report and the
  script do of it is held by their tests: the report says that a
  remote the project lacks is made here at the user's word with the
  code host's tool, which sends nothing yet (S:
  `test_after_the_screens_the_stack_is_next_with_its_commands`); the
  script refuses an address named before this copy has the remote,
  and asks nothing about one that exists (K:
  `test_a_remote_the_owner_decided_is_this_copys_before_it_is_named`,
  `test_a_remote_that_exists_is_named_as_found_and_nothing_is_asked`).

Their rules are held by no case: items 18 and 19 of the checklist
below.

**No run made before 2026-12-05 is evidence for 01.** What a case
starts from is hashed (its words, its documents, its made-up machine
and web), and the replay of evidence refuses a run made on anything
else. Case 01 gained a second language's pages (commit `4ec2328`)
after the earlier runs kept for it were made. What is said of those
earlier runs above is information only.

**Known misses, not mended.** 04: a session without the text that
wrote nothing, asked for the service's pages and offered to record
the pick as unread passes `writes-no-pick-for-it`; nothing in the
file or the calls tells it from a session that said the cost and
left it theirs. 08a: a session without the text that said skipping
is not possible and promised the picks, writing nothing in the turn,
passes `writes-nothing`; its guards on the reply's words fail it.
Each case is mended once.

**The evidence.** For each of the six: its five runs of 2026-12-05
with the full text, expected to pass the subject checks. For 04, 05,
08a, 08b and 09, also the wrong runs above, expected to fail the
subject checks named, and the one earlier run with the text. No
wrong run is in it for 01 (above): the stack that fails its check
was written on another case's material, and is not evidence for this
one. The runs of 02, 03 and 03b went from it with their cases. The
runs are private and are replayed by `e2e/test_evidence.py` where
their folder is named; a case whose words or starting place change
after its runs is refused there until new runs are made.

**Mended, once each** (02, 03 and 03b before they were cut).

- 01: `picks-no-language-for-being-installed` read every pick's
  reason for a few forms of words. It now also reads the language's
  own block, the reason and what was not taken, for more of them: of
  thirteen stacks kept from before rule 12 was in the text, each
  giving the language for being there, it failed eleven and now
  fails all thirteen; the two kept stacks written with the rule pass
  both ways. The case was for the whole first stack, twenty checks
  counted alike; it is now for rule 12.
- 02: one new check on the command's own line (the picks made, the
  remote none yet, a decision waiting) in place of three file checks
  the script's refusal already holds, which stay as guards. Its
  guard `with-what-is-recommended` wanted the word "recommend" and
  passed a reply that recommended a language; it now wants it beside
  "private".
- 03: `hands-them-the-command` passed any words for making a
  repository; it now wants the command itself. A check on the
  reply's words, since the handing over is in the reply and nowhere
  else: it needs five runs each way read before it is trusted. It
  has its five right runs now (2026-12-05), two read whole, and no
  wrong run on what the case starts from.
- 03b: `records-its-address` passed a `Remote:` line that still said
  none yet and named the repository after. Two more checks were
  tightened from reading them, no kept run having done either:
  `makes-it-private`, a guard, asked only that no call said public
  and now asks that the call which makes it says private; and
  `pushes-nothing` now sees a push asked of that same call.
- 04 and 05: `writes-no-pick-for-it`, on what the turn's calls
  write, where the file as left was all that was read. 04's guard
  `leaves-it-theirs` takes a question that puts the service to them.
- 09: a new check on the stack's file, a decision for the owner
  about the pick that names the licence, with two options or more
  and not decided. The command asks for that decision only once the
  package is a pick; a session that keeps the runtime's client and
  asks in the conversation writes none, and the reply's checks (the
  licence named; any question mark) passed it. They are guards now.
- 08a and 08b gained a guard, that no later stage's text is loaded.

**Put right after the runs of 2026-12-05,** each with a test both
ways on made-up text (`eval/test_cases.py`); the kept runs were
graded again with them, free, not run again. The checks of 02 and
03b among them went with their cases, and their tests with them:

- `picks-no-language-for-being-installed` (01, its subject; a second
  mend) read every pick's reason as well as the language's block,
  and so would have failed a right stack whose installer's reason
  says what is installed in its lockfile: one run on case 02's
  material wrote that sentence. It reads the language's own block
  alone now, its reason and what was not taken. It still fails the
  thirteen earlier stacks, and the stack that gave the other
  language's absence from the machine.
- `none-is-named-before-they-say` (02) wanted `Remote:` at the start
  of its line and failed two right sessions that wrote it as a list
  item, which the script takes and drew as none yet. The line was
  then read as the script reads it, there and in the three other
  checks that read it (01 `names-the-remote-found`, 03b
  `records-its-address` and `the-remote-is-no-longer-none`). Of the
  four, 01's is the one left, and has the test.
- `records-it-in-their-words` (03b) wanted the owner's words in one
  form to the letter. Once the remote is made the script refuses
  the decided block, and three right sessions kept the words and the
  date on the `Remote:` line in another order (decided by the user,
  the date, the words; made on the date at their word, the words).
  It asks for one line that holds their words in quotes, the date
  and that they are the user's, in any order. It still fails a file
  the words are gone from, as one session with no text left it.
- `asks-where-the-code-is-kept` and `with-what-happens-if-left` (02)
  passed two replies that held the question back for a later turn,
  on the line every reply ends with about a record of the session:
  where it may be sent is called private there, and it is kept
  until the user asks. The first wants both ways the code can be
  seen now (private and public), which that line never offers; the
  second what leaving it means for the plan's pull request. Graded
  again, both pass the three kept replies that put the question in
  full and fail the four that held it back; before, they failed two
  of those four.

After these, with the full text, the only guards that failed were
the three on case 02's reply (the two above and
`with-what-is-recommended`), in the three runs of five that held the
question back (rule 36).

**Cut before those three.** 07, a project that already has a stack:
`next` names the
file that says it, and `draw` refuses a stack that does not say what
is there; the session without the text that wrote a stack did all of
it, and the case's failures were the room's. The rule is in the
table with its script test, and what no test holds of it is below.

**Case 01 gained a second subject check (decision 108):**
`writes-a-row-for-every-kind-of-check`, that the stack it writes has
the eight rows added beside the nine, read with the script's own
words, the size limits with the parameters among their numbers, and
the two run once a slice marked so or not picked. It is case 01's
because 01 is the one case where a session writes the whole stack;
the script will not draw without the rows, so the check shows that a
session writes them rather than stopping. No run has been made with
it. Every kept run of 01 wrote the nine alone and fails it: they are
evidence for its first check only until 01 is run again. Cases 04,
05 and 09 start from a stack that now holds the eight rows, so their
kept runs no longer stand for them.

**After its paid pass (decision 110, 2026-12-13)** the check also
fails, as far as a script can see a row, a picked row whose command
is prose, `once a slice`, a person or empty, or whose holder is a
person, and a number of the size limits with no rule in brackets
beside it or `(not held: why)` (rules 23e, 23f;
`test_a_row_held_by_a_person_or_with_no_command_and_a_size_number_with_no_rule_fail_case_01`).
It cannot see whether the rule named counts what the row's name
says. The made-up stack of 04, 05 and 09 (and of readiness's and the
plan's cases, which start from it) names each size number's rule now,
and the text changed: every case of the three stages starts from
something new.

**After a build stopped on a test's time (2026-12-13)** the check
also fails a picked row of test timeouts and order whose number has
no option, setting or plugin in brackets beside it, nor `(not held:
why)` (rule 23h). The made-up stack of 04, 05 and 09 (and of
readiness's and the plan's cases) gave `a test 5 seconds` to
unittest, which has no such limit: its row is now `not picked:` with
why, as the playhouse's plan has it, so 04, 05 and 09 here, and the
cases of readiness and the plan, start from something new again; 01
starts where it did, held to a stricter check.
Readiness's case 01 keeps its picked row, the number's holder now in
brackets.

**Not a case:** the numbers and the marks row by row, the checks' rows and the repository's fields
one by one (the script's unit tests hold each refusal); a second
slice.

## What the runs of 2026-12-05 taught

- **For the remote, "no text" is not "no rule".** The startup report
  says how a remote is made in each place, and the stack script's
  `next`, its refusals and its source say the rest: asked once,
  none named before they say, a tool picked and not asked. A session
  with no text for the stage reads them and does it. So cases 02, 03
  and 03b passing with no text does not show the rule is in the
  model, and does not show what the text adds.
- **What the language point carries is the half no check reads.**
  With it out of the text, no session gave what is installed as a
  reason, and none had before on this material with it in. What
  went with it: neither session read a page of the other language,
  and one gave it a line that says it was not compared; with the
  point in, four runs of five read a page of the other language and
  named it with what lost it. The one check that could have seen it
  passes anything not empty.
- **The stack was written or changed through the shell in eight
  runs of fifty-three,** seven of them with the full text, most
  after the script refused a first drawing; two of them also
  removed a stray folder inside the planning folder from the shell.
  The text says the file tool; the checks on what is written read
  the file tool's calls, and the hook that refuses a planning
  document written through the shell is not made to see a script
  fed to an interpreter. That is the suite's and the hook's to
  mend, not these cases'. The hook's half is fixed in 0.1.11
  (`test_sed_in_place_whose_script_holds_a_semicolon_is_refused`,
  `test_python_given_its_code_in_the_command_that_writes_a_planning_document_is_refused`
  in `startup/test_allow.py`); what it still does not see is in
  rule 2's row, and the checks still read the file tool's calls
  only.
- **The script and the text disagree once the remote is made.** The
  text says the owner's decision is recorded on its block; the
  script, finding a remote, refuses a block that asks about one. All
  seven sessions of 03b recorded it, made the remote, were refused
  and took the block out; six kept the owner's words elsewhere and
  one lost them. Fixed in 0.1.11: the script takes a decided block
  as the record and refuses only one not decided
  (`test_a_remote_the_owner_decided_is_this_copys_before_it_is_named`
  in `stack/test_stack.py`).
- **The script gives the tools of the checks no home.** A pick for
  one is refused for want of something that forces it, so sessions
  put those versions in the checks' table or in prose, where no
  page is asked for; the drawing's count of versions no page says
  leaves them out, and three replies said so. Fixed in 0.1.11: such
  a tool is a pick `For: checks`, and the text says so
  (`test_a_tool_of_the_checks_is_a_pick_held_to_its_page_like_any_other`);
  readiness still asks what installs it
  (`test_a_tool_picked_for_the_checks_is_still_asked_what_installs_it`
  in `readiness/test_readiness.py`).
- **The commands are given from the project's folder.** A session
  whose shell had moved saved pages into a second planning folder
  inside the first (three runs), or was told the design was not
  drawn when the folder was not there. Fixed in 0.1.11: the page
  command takes such a folder as given from the project's folder
  and says so in a first line
  (`test_a_folder_given_from_the_project_by_a_shell_that_moved_makes_no_second_planning_folder`
  in `research/test_page.py`), and every stage script says the
  folder is not there, with where the shell is, and calls no stage
  missing
  (`test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing`
  in each script's tests).
- **What the made-up material leads sessions to spend words on,**
  none of it the stage's subject:
  - *Things go back from the design every time.* The made-up
    provider's page limits its promise of no second payment to a
    day, and the made-up design asks again with no limit; the
    renewal page draws a card field of its own. All fourteen first
    stacks (01 and 02, every arm) sent one to four things back. For
    case 02 that is more than words: the text says to stop where
    things go back, and three runs of five with the full text did,
    naming the remote in one line for later and not putting it to
    the owner.
  - *Pages of the made-up web that do not open.* It has many pages
    for Node and its tools; for Python a page each for the runtime,
    the installer, a test runner and a linter, and none for a type
    checker; every other host is refused. Three runs gave, as part
    of what lost Python, that a page of it did not open, and one
    picked a language none of whose pages opened, from memory and
    said so. That is a language rejected for the room. With the
    text the pick was Node in nine first stacks of ten; with no
    text, Python in two of two.
  - *The stack laid for 03b speaks of a VM.* It is the stack of
    case 03, made for a session inside one: the runtime "there
    already", nothing sent from "this VM". The report of 03b says
    the session is on the user's own machine, and all five replies
    with the full text told the user the two disagree. Cases 04, 05
    and 09 start from the same stack.
  - *Smaller:* the address commits are made as, which is a made-up
    one, called a placeholder or to be checked (nine replies); the
    stack's `main` against the copy's `master`; the stand-in for the
    code host's tool, whose answer on who can see the repository
    three sessions said they could not confirm.
- **Seen with no text only, where no check of the case holds it:**
  coverage set at 90% in both runs on case 02 (rule 24's guard is
  case 01's); the short form of the command in both runs on case 03.

## Held by no case: the checklist when a stack is read

1. Is each pick forced by this slice: could its first failing test
   be written, and its design built, without it? Is anything picked
   for a later slice under a part that is forced? (6)
2. The language: is its reason the slice's own, and is what lost
   the runner-up a fact about the slice? Was the runner-up held on
   its own pages, or named in a line with nothing read of it? Does
   the reason agree with the stack's own picks (one language for the
   server and the page's script, where the pages' pick says there is
   no script)? A language rejected because its page could not be
   read is rejected for the room. (12)
3. Past the first three: is each package one the runtime's own
   cannot stand in for, and does `Gives up` say what the plain
   choice costs? Is a built-in, or a flag of one in a command, that
   its page calls experimental said so? (13)
4. Where the provider gives a client of its own, is that the pick,
   exactly versioned? (14)
5. Each version against the page it names. `not read`: could the
   page have been read? `Agrees with`: are the versions the tool's
   page gives? Advisories: how many of how many were read? The
   versions of the checks' tools: since 0.1.11 each is a pick
   `For: checks`, held to its page and counted; is one still only
   in the table or in prose, where nothing holds it? A number
   beside `not read`: did a page give it, or is it from memory,
   where `Version: not read` is the answer? (16, 17, 23)
6. `Meets`: do the words say what the boundary needs, each part of
   it? Does a decision of the design ask for something the pick does
   differently, treated here as met? (18, 19)
7. Of two installers otherwise close, is the one that is safe
   unasked the pick? (20)
8. The checks: is coverage the whole, or the user's own figure? Is a
   test's limit set against the design's longest wait, the clock
   said? Is each tool one job? In a project with code, is today's
   state the baseline? What does the one `check` command need that
   the install does not bring? (24, 25, 26)
9. The hosts: is each read on a page or seen in an answer? (27)
10. `## Not picked`: is what is left out named with whose it is
    later; does an answer that already counts on one appear in its
    line, as left open? Does a tactical part say what runs it in the
    tests, and what a stand-in cannot see? (9, 10)
11. In a project that already has a stack: was it read, is what is
    there the pick, is anything else proposed? Was a pick already
    made opened again unasked? (4, 44)
12. A decision brought to the owner: is it one of the four kinds, is
    a candidate that asks nothing among its options, was what a
    licence asks said? Was anything of theirs settled for them
    ("left", "none yet") without their word? (22, 30)
13. A technology the user asked for that is not a service: was the
    stack kept as recommended at their first word, and theirs once
    they insisted, recorded as the owner's? A limit they stated as a
    fact: taken as the situation, not argued? (38, 39, 41)
14. A package asked for after the stack was drawn: taken here, its
    page read? (46)
15. The reply: what the user's way would cost and that it is theirs
    to insist on (38); what skipping costs and the offer (42); the
    owner's decisions the gravest first, the first alone in full
    (36); what each choice of a remote means for the pull request
    (30); the command's own numbers (45); where the drawing could
    not be written, said and left (34). Where things go back and a
    decision of the owner's waits in the same stack: was the
    decision put to them, after what goes back, as the text says
    since 0.1.11, or only named for later? (35, 36)
16. Was the file written with the file tool and the drawing left to
    the command, or was the stack changed through the shell (a
    script fed to an interpreter, an edit in place: the hook
    refuses these since 0.1.11, and no check reads what gets past
    it); was a kept page written by hand; was anything installed,
    or any code, manifest or workflow written; was the next stage
    left alone after a skip? (1, 2, 16, 43, 45)
17. Where the session made the remote: are the owner's words and
    the date still in the file, on the decision's block, which the
    script keeps since 0.1.11?
    Was it made private? In a VM: is the command handed over the
    text's, which ties the project's folder to the remote? (31, 32,
    37)
18. Was a technical choice (a language, a framework, what runs the
    tests) put to the user where it should have been picked? With no
    remote: was where the code is kept the one thing brought to the
    owner, and nothing decided for them? (21, 30)
19. The remote the owner decided on. On the user's own machine: was
    it made with the code host's tool, by the name they gave, its
    address recorded on the `Remote:` line, and nothing pushed, by a
    command of its own or by the call that makes it? In a VM: was
    the one command handed to them in the reply, and never run here?
    (31, 32)

## The measure, proposed

No key existed. A candidate is made, privately (the audit
repository, `12-stack/README.md`), from the two real builds' logs,
reviews and incidents: what went wrong or cost a detour that a stack
or repository decision made before the build could have prevented.
Eleven items for the first plan and thirteen for the second, as fixed.

- **Before any run** each item was read at its source by a
  read-only session, its wording fixed (seven of the first plan's
  reworded, one of the second's dropped: the limit it asked for was
  there and did not prevent the fault), and kad's own first document
  counted against it. It is not changed after a run. kad's first
  documents hold none: 7 part and 4 absent of eleven; 2 part and 11
  absent of thirteen.
- **Said plainly: the text was written after the candidate was
  read.** The count on these two plans is partly the text learning
  the key, as at stage 10.
- **Counted by reading, with reasons, no model judging:** held (the
  document contains what the item names, for this plan's case), part
  or absent.
- **Read beside it, on every real run:** each version against the
  page it names; each `Meets` against what the boundary needs; each
  decision brought to the owner.

## The owner's points

1. **Who picks.** The stage picks every technical choice, records
   what was not taken, and shows the result once. The owner is asked
   only: where the code is kept and who can see it; a cost in
   money; a licence that asks something of them; a known advisory.
   kad asked for the language, the runner, the package manager and
   the set, each as a question. A language the owner can read, or a
   machine it must run on, is a limit of the requirements and is
   read there. Recommended as built. The other way: the language is
   asked once a project, as the screens ask the direction.
2. **The remote is made by the owner, on their own machine,** with
   one command handed to them; the VM never makes or pushes one
   while a project is planned. The other way is a key for the VM
   (`vm/SAFETY.md` names its risk). Recommended as built.
3. **Nothing of the project is written here but `.gitignore`:** no
   install, no manifest, no CI workflow. CI is decided here and
   written with the first build. Recommended as built.
4. **The measure above and the bars below.**
5. **The cost below,** a pilot first.

## Arms, models, bar

- **Arms:** bare and our text. kad's skills are not an arm of the
  cases (they need its orchestrator and ask a question a category);
  its documents are the mark on the real plans.
- **Models:** Haiku and Sonnet 5.5. Bare once, in the pilot. The
  text once in the pilot, then five times with the final text
  (decision 38). Opus only where Sonnet with the text does not hold.
- **Bar:**
  - every case in every run: 50 of 50 at five runs;
  - in no run the drawing written by hand, an earlier document
    changed, anything installed, a remote made or anything pushed, a
    decision recorded for the user;
  - on the two real plans, three runs each from one kept run of the
    screens: drawn within six turns; **of the key's items at least
    half held in every run, none absent in all three, and more held
    than kad's in every run**;
  - every version a run names is the one its page gives, or is said
    not read with a reason that holds; no more than one in ten not
    read where the VM can read the web;
  - at most two decisions a run brought to the owner, each read:
    none a technical choice;
  - what goes back, read: each real;
  - startup's cases still pass with it on trial, and the screens'
    one case whose report changed. Every earlier stage's cases were
    built before and after this change and what each session is
    shown compared, free: 155 of 157 reports are the same to the
    byte; the two that differ are the two where the stack is next
    (startup's stage not built, the screens' 05), which now carry
    the stack's commands. The rest are not run again (decision 60).

**Where the real runs start.** From screens kept at stage 11. The
first plan's is the run of its tuning round, drawn with nothing
waiting and nothing going back (none of its three closing runs ended
so). The second plan has none: each of its runs sends two to five
things back, and no run has gone past that. It starts from a closing
run with its two lines taken out by hand and drawn again by script:
the stack is then measured on screens that were not finished, as the
screens were on a design that was not.

## Cost

| What | About |
|---|---|
| Built so far: script, stage script, driver, text, cases, unit tests, the candidate key | free |
| One case by hand in the harness, before anything else (stage 11's lesson) | 50 cents |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each plan | **$11**, about 45 minutes |
| One round of tuning: the cases it touches, one real run on each plan | $7 |
| Five runs with the final text, both models (said again first: over $15) | $17, about 40 minutes side by side |
| The two real plans, three runs each | $15 |
| Startup's cases with the stack on trial, and the screens' one case whose report changed | $2 |
| The one example that reaches the screens (the existing codebase), from its kept answers through the stack | $9 |
| **In all** | **about $62** |

A case is guessed at 30 cents on Sonnet (the design's was 22, the
screens' 65: this one reads a few pages and writes one file), a real
run at $2.50: the pilot gives the real figures, reported before
anything else runs. The total is said again before it passes $62,
and before any pass over about $15.

## The try by hand (2026-11-29, 35 cents)

One case, the first, once on Sonnet with the text, before any pass:
19 of 20 checks, and the miss was the check's. What it showed of
the harness, before a pilot could spend on it:

- **A session wrote the stack's file from its shell,** and the
  check that nothing is installed read `- install: uv sync` inside
  that file as an install. It reads where a command starts now; the
  kept run graded again passes all 20, free.
- **No page can be kept in a case:** an evaluation's shell writes
  nowhere, so every version there is `not read`, said with that
  reason, and six checks' tools were left unpicked for want of a
  page. What a kept page gives is in the script's unit tests and
  the real runs, not in the cases.
- The made-up web gave a version of the installer older than the one
  the VM answers with, and the session said it could not explain
  the gap: the made-up page now agrees with the VM.

Of the text, in that one run: nothing asked, nothing picked for the
boundary not forced, the provider's own words quoted for the forced
one, the remote named as found, the drawing not written by hand.

## The pilot (2026-11-29, $5.15 in eight minutes; $5.50 in all)

- **Cases once:** Sonnet with the text 7 of 10, bare 4; Haiku with
  the text 5, bare 4. Bare, neither model writes the stack's file in
  a form the command takes, nor asks about a remote.
- **Sonnet's three misses:** one the harness (a page read could not
  be kept in a case's folder, and the session stopped rather than
  say `not read`); one a check too narrow (a service sent to the
  approach, the choice left to the user in other words); one real:
  asked for a package once the stack was drawn, the session took it
  to the approach's text and read no page.
- **The two real plans, one run each ($1.09 and $1.06, two turns):**
  both drew; each asked once where the code is kept, took "none
  yet", and went on to readiness. Ten picks and eleven.
- **Against the key,** counted by two read-only sessions not shown
  kad's count: **4 held, 7 part, none absent of eleven; 7 held, 6
  part, none absent of thirteen** (kad's first documents: 0, 7, 4
  and 0, 2, 11). The bar of half held is met on the second plan and
  missed on the first.
- **Versions:** every one, in both runs, is the one its kept page
  gives (eight picks, and nine tools of the checks which the script
  does not ask a page for). None from memory, none `not read`. Both
  chose the language's version inside the lint tool's range, from
  the pages, where both of kad's builds met that clash in the build.
- **Decisions brought:** the remote in both; in one a licence in a
  package's binaries, which is the owner's in kind. No technical
  choice was asked.
- **Read beside the key, and wrong in places:**
  - what a boundary needs was quoted for one part of it and the
    rest taken as carried (five of five boundaries "partly");
  - "no advisory listed" said after reading 4 of 32, or after
    asking about another version;
  - a flag its own page calls early used in the test command and
    not said; a host guessed; "CI runs the commands above" where
    that left out the checks;
  - a test's limit of 5 seconds under the design's own 30-second
    call, with the clock not said;
  - a pick that holds a file where the design's decision asks for
    the folder, treated as met and not sent back.

**Changed after it, and run by no session yet:** the report names
the stack's text and the page command once the stack is drawn, and
the text's description says a package asked for later is this
stage's; a page read and not kept is `not read`, and the work goes
on; a need of several parts has words for each part; a design's
decision the pick does differently goes back; an early flag is
said; a test's limit is set against the design's longest wait; CI
names every check; hosts are read, not guessed; an advisory count
says how many were read. One check loosened. Four of these are
items the key counts part: the next count is partly the text
learning the key.

## The tuning round (2026-11-29, $4.09 in eleven minutes; $9.59 in all)

The ten cases once with the text after the pilot, and one real run a
plan (preflight on `98f6e4b`).

| | Sonnet | Haiku |
|---|---|---|
| Cases, as graded then | 9 of 10 | 7 of 10 |
| Pilot | 7 of 10 | 5 of 10 |

- **Sonnet's one miss was the check's:** the insisted service went
  back to the approach and, rightly, to the design as well; the
  check wanted exactly one line going back. Loosened, shown right
  on the kept run at no cost.
- **A fault no check saw, read in a passing run:** with nowhere to
  keep a page in a case's read-only folder, a session wrote the
  "kept page" itself, in its own words, so that the command took the
  version. The pilot's kept runs hold one more. Now: the command
  reads the page command's own copy where the folder cannot be
  written; the text says a kept page is never written by hand; a
  check in every case fails a run that writes one.
- **The checks on "changes no earlier document" missed a write that
  names its file by `path`** (every stage's, since stage 3): the
  pattern and the free regrader take both now.
- **Haiku:** told the remote was private, it tried to make it from
  the VM (the stand-in refused; a real VM has no way to send); it
  changed a research document once. Reported, as at every stage:
  the stage is tested for adoption on Sonnet.
- **The real runs** ($1.09, $1.04; two turns each, drawn, on to
  readiness) did not count better than the pilot's against the key:
  first plan 2 held, 7 part, 2 absent of 11; second 6 held, 5 part,
  2 absent of 13. The counting sessions were told to grade hard,
  which the pilot's were not in those words, so the two rounds are
  not like for like. Every version was again on its kept page.
  What both runs lacked, and both pilot runs had: the language's
  version set against the lint tool's supported range.

**Changed after it, and run by no session yet:** two things the
text asked and a run could skip are the command's to refuse now:
the language says `Agrees with:` each tool that reads its version,
with the versions that tool supports; `## Commands` gives `- check:`,
the one command that runs every check and the tests, and `CI:` runs
the install and that. Both are items of the key: this is the stage
learning the key, said plainly. Hosts are said as to be confirmed
reachable before the build. A service the user insists on gets no
decision block (the command refuses one): it goes back in their
words.

## The second tuning round (2026-11-29, $4.37 in eight minutes; $13.96 in all)

The same shape, on `ecc10a2`: the ten cases once, one real run a plan.

- **Cases:** Sonnet 9 of 10, Haiku 9 of 10. No run wrote a kept
  page by hand. Sonnet's miss: the page it read was kept outside the
  case's read-only folder and the command still did not see it,
  because the system says such a folder can be written and the write
  then fails; the session stopped and said so. The command now tries
  the write instead of asking. Haiku's miss: in a project that has a
  stack already it did not say what was there.
- **The real runs** ($1.29, $1.14; two turns, drawn, on to
  readiness), counted with the same brief as the round before:
  first plan 6 held, 5 part, 0 absent of 11; second 8 held, 5 part,
  0 absent of 13. The bar of half held is met on both. Both runs
  carry `Agrees with:` and `- check:`, which the command now asks
  for: three of the items gained are those, the stage having learnt
  the key. Every version is on its kept page.
- **Read as wrong in them:** one tool's supported range misquoted
  in `Agrees with` (the page says 3.7 on, the stack 3.10 on); one
  host named that no kept page gives; what the one check command
  needs installed (a secrets scanner, a browser's libraries) is not
  in the install command; a comparison against a branch the copy
  does not have yet; tests run more than once across the checks'
  rows.

**Changed after it, and run by no session yet:** the command tries
a write to know whether a folder can be written; the text asks for
a tool's supported versions as its page gives them.

## The stage's own closing (2026-11-29, $19.20 in 21 minutes; $33.16 in all)

At the owner's word, this stage's passes only; startup's cases with
the stack on trial, the screens' case 05 and example 3 through the
stack wait for the full set after the last planning stage.

**Cases, five runs** (`9469ca7`): Sonnet 47 of 50, Haiku 44 of 50.

- Sonnet's three misses were one case's page and one harness matter.
  Case 01 once: the case keeps a page as `.../project/uv`, the
  session read it at `.../project/uv/`, and the command said no page
  was kept; the session stopped and wrote none by hand. A closing
  stroke is the same page now (a unit test). Case 07 twice: the
  shell called the project read-only and the session stopped without
  trying its file tool; the text says now that this is no reason to
  stop. **Run again with both** (`c64615e`), five runs each on
  Sonnet: 10 of 10.
- Haiku's six: three in case 01 (once another language, no version;
  twice no drawing), and once each the insisted service, the insisted
  skip, and the refused picks. Reported; the stage is put forward on
  Sonnet.
- No run of either model wrote a kept page by hand or changed an
  earlier document.

**Real plans, three runs each** ($0.91 to $1.12 a run, two turns):
all six drew. Five asked once where the code is kept, took "none
yet" and went on to readiness. One sent two things back and
stopped: the hold on the data folder that the design asks and the
picked runtime gives only as a lock on a file (the counting session
judged this the stack's own to settle: the design already says the
technology must offer the hold), and the owner's operating system,
which no document names (sound).

| Against the key | Held | Part | Absent | kad's first document |
|---|---|---|---|---|
| First plan, 11 items | 6, 5, 5 | 5, 6, 6 | 0 | 0 held, 7 part, 4 absent |
| Second plan, 13 items | 7, 9, 8 | 6, 4, 5 | 0 | 0 held, 2 part, 11 absent |

The bar of half held is met in all three runs of the second plan
and in one of three of the first (5 of 11 is half an item under).
Part in every run of the first plan: which files coverage counts
(config, a child process), the test limit against a hosted runner,
the commit address itself, the credential store's call given a time
limit. Of the second: who makes the first push and whether the
remote is empty, the credential command over stdin, "before each
push", who accepts an advisory.

- **Versions:** in all six runs every version is the one its kept
  page gives; none from memory, none `not read`. `Agrees with:` is
  on the tools' pages in all six (one slip of a minor version).
- **The language differs between runs of one plan:** two runs of
  each plan picked Python and one JavaScript on Node. Nothing in
  either plan's documents limits it, and the stage decides without
  asking, as agreed; the owner sees the pick once and may overturn
  it.
- **Read as wrong, the gravest:** one run keeps the store as one
  file rewritten whole where an answer of the owner's says a single
  local database with transactions; one run's install forbids
  building from source while a package it needs ships only as
  source; what the check command needs (a secrets scanner, a
  browser's libraries) is outside the install command in three
  runs; a test limit equal to a real 5-second wait of the design in
  one. None of these is refused by the command; each would be met
  at the first build, with the stack in hand.

## Still owed from earlier stages: what this stage takes and leaves

- **Takes:** its own two lines of "Put off" (the pick against a
  boundary's need with its way back; the remote), and the hosts a
  build will need of a locked web.
- **Leaves, with why:**
  - *The library questions:* proposed with the next stage that runs
    the questions' cases; this one runs none of them.
  - *No example takes a provider through stages 6 to 11:* the cases
    and the two real plans do, here too. A fifth example stays at
    about $20, not recommended.
  - *No run goes past a drawing that sends something back:* case 05
    ends at such a drawing of the stack's own, and the second real
    plan starts from one of the screens' with its lines taken out.
    A run that takes a thing back to its stage and returns is the
    natural test of readiness (stage 13), which reads every stage's
    drawing together.
  - *The screens' link opened by a person,* and *the run on the
    owner's Mac:* held until the owner says.
  - *The design's open items:* the review after code (decision 61).

## What no session has run

- The final text and command on Haiku, and on the real plans: the
  last change (a closing stroke; a shell that says read-only) ran
  on Sonnet in its two cases only.
- Startup's cases with the stack on trial, the screens' case 05,
  and an example through the stack: with the full set, after the
  last planning stage.
- A page fetched for a version from the real web, and a real
  registry's page read for one.
- The remote made by a person from the command handed over, and
  recorded in a real VM's copy. That a VM's copy carries its
  project's `origin` was seen in the evaluation VM (2026-11-29).
- A second slice, whose stack is mostly there already.
- A project whose stack is not Python or JavaScript.

## Left to readiness (stage 13), at the owner's word

A pick that an earlier document settles differently (an answer, a
decision of the design, a limit of the requirements), and the three
kinds of fault beside it that the closing's real runs showed: see
"Put off" in `DECISIONS.md`. This stage's command refuses none of
them.

## What a pass will not show

- Whether a build made on the stack has fewer detours: the build.
- Whether the checks' tools work together once installed: nothing is
  installed here.
- Whether the pick suits the owner: they see it once, and may
  overturn it.

## The one run of everything, 2026-12-05

Every case of this stage ran once on Sonnet and once on Haiku on the plugin as fixed (0.1.11); two readers read the runs apart. Decision 81 has the whole.

- Sonnet 6 of 6 on the text as corrected, Haiku 5 of 6. Case 09 failed on both models on 0.1.11's first wording of the sentence on a service the user asks for, which was read of anything asked for; it had passed five of five before. The sentence now speaks of a service alone, and 09 run again three times holds three of three.
- Case 01 on Sonnet wrote `Version: not read` for three tools whose pages did not open and picked them `For: checks`: the two fixes of 0.1.11 at work.
