# Stage 10: the design

**Adopted (decision 61). Its rules, what holds each, its four cases
and what no case holds are further down (decision 81, 2026-12-05);
the sections between are the proposal as it was made.**

*As proposed (2026-11-28):* built free; nothing paid has run, and no
session has run any of it. Its measure, its test and its cost are
below, for the owner's yes. The design document
(`design/planning-phase.md`, section 5) says this stage has no
measure until one is agreed with them: it is the first point.

## What it is

The slice says what ships; the answers say what it does in every
case and what is still not known. This stage decides how it is made
up, before any code: its parts, which of them must not know what
stands behind them, what crosses between them, and which part is the
home of each thing the earlier stages settled.

- **The session's judgement is one file,** `NNN_design.md` in the
  slice's folder: an order of importance, a block a part (`C1`), a
  boundary (`B1`) and a decision (`D1`), and six short sections.
- **A script does the rest.** `designing/design.py next` lists what
  has no home yet, sixty at a time; `draw` refuses what does not
  hold and draws `NNN_designed.md`: each part with the criteria it
  is the home of in full, the decisions that earn a record, each
  order of events of what keeps two things apart, what is leaned on
  and not known, what waits for the owner and what goes back. The
  stage script counts the stage done while that drawing carries the
  mark of the answers' drawing, the open facts' and the design, no
  decision of the design waits and nothing goes back.

**What has a home** is what kad's design never had to read:

| Settled before | Where it is read | Its home |
|---|---|---|
| a criterion of the slice | the slice | a part's `Home of` |
| an answer that is chosen, with or without a criterion | the answers | a part's `Home of`: what is only said is then read by the builder |
| a fact with a criterion; a decision the owner took | the answers | the same |
| an open fact, with what the slice does either way | the open facts | the part that does it |
| a state of a lasting thing | research's `states.md` | the part that `Holds` it |
| a class of sensitive values | the questions' `kept.md` | every part that `Sees` it |
| a thing committed to | the approach | the one tactical part that `Isolates` it |

Or a line under `## No home`, with why. On the two real plans, asked
of their last stage 9 runs for nothing: 111 and 180 things.

## What is a script and what is a text

| Part | Done by |
|---|---|
| What has no home yet; a home given to nothing the slice has; `No home` with no reason | script |
| A strategic part that names a thing committed to, or uses a tactical part; a boundary owned by the side behind it; what crosses naming the thing | script, refused |
| A thing committed to that no part isolates, or that a part speaks of leaning on nothing | script, refused |
| A fact leaned on that its research document does not have, in words it does not hold, or that is an open point; an open test that is not one | script, refused |
| What is leaned on and not known, with nothing said of either way | script, refused |
| A part named for a technical role (handler, service, manager, ...) that is not the wiring | script, refused |
| Code, a file of the code, a signature (but for code already there, named as it is) | script, refused |
| A decision with no way not taken, no cost, or a check that is not yes or no; which decisions earn a record (three yes) | script |
| What keeps two things apart with an order of events missing; a hole (both go on, nobody would know, stuck until someone sees to it) in a decision that is chosen | script, refused |
| Answers that settle a question about two things at once, and nothing kept apart | script, refused |
| `Tests` that do not fake a thing committed to; nothing said of later slices, of importance, of whether anything runs at once | script, refused |
| Whether the stage is done, how many decisions wait, what goes back; the command that draws a finished design again | stage script |
| Which parts there are, which side each is on, what is strategic; what a part leans on; what keeps two things apart and what each order leaves; what is the owner's; neither too much nor too little | text (240 lines) |

49 unit tests for the script (`designing/test_design.py`) and 24 for
the cases; the stage script's are in `startup/test_stage.py`.

## Set beside kad

kad's `architecture-design` (583 lines, with `adr`) and the
principles it was built from
(`kad-dev-team-plugin/.synthesis/software-architect.md`). Each is
carried, or not, with why.

| kad's principle | Here |
|---|---|
| Importance is the harm of a defect, stated for this slice, not a fixed list of layers | carried: `## Importance`, required; the text says this slice's own order |
| Strategic or tactical: would it change if the store, framework or service were swapped | carried, in those words |
| Dependency Rule; an interface lives with its caller | carried, and held by script: a strategic part uses strategic parts and boundaries it owns |
| The wiring may know both sides | carried: a third side, `wiring` |
| Look in both directions: what a shared type itself depends on | carried, as one sentence |
| A dependency is not always an import: a shape distorted to match the store or provider | carried, as one sentence; a script cannot see it |
| Good Fences: only plain data crosses; a translation at the edge | carried; the script refuses what crosses naming the thing committed to |
| Invasive Species: a library isolated by how costly it is to leave | carried for what the approach commits to (one part isolates it, by script). The tiers for a library are not: no library is picked here (below) |
| Screaming Architecture: strip the technical word, does the product remain; do not invent a name; wiring excepted | carried; the names that fail outright are refused by script |
| YAGNI both ways; never against a boundary the Dependency Rule needs; two real cases now | carried, as "neither too much nor too little" |
| Conceptual only: no paths, signatures or code | carried, by script |
| Technology at a boundary: the deferral test | carried: `Technology: forced / not forced`, each with its reason |
| **A boundary that forces a technology is decided here** | **changed:** the design says what the slice `Needs` of whatever stands behind a boundary; the stack stage picks against it. A technology picked here would be a belief about a dependency nobody researched (principle 2 of the design document) |
| Every criterion and failure path has a home; states have homes | carried and widened (the table above), by script, where kad's gate matched half of a path's words anywhere in the document |
| Check it the way the gate will, before saving (incident 47) | the script is the gate: nothing is drawn that it refuses |
| Two things at once: the interleavings before the decision | carried: five orders, each required by script; a hole in a chosen decision refused; `## At once` required of every design, and refused as "nothing" where the answers settle a question about two things at once |
| The tests and fixtures line (incident 24) | carried: `Real:` and `Faked:`, the thing committed to among the faked, by script |
| Kept for later slices | carried; the script names the slices that build on this one |
| Fixing a violation found in existing code: locate, the boundary, now or later as a decision | carried, shorter: `## Already there` |
| Check the architecture map first (`map-query`) | not yet: no map exists before a build. A project with code has the code read. Owed when the build makes a map |
| **Approval for every real decision, one at a time** | **not carried.** The design document's section 4: a technical problem that has been identified is solved, recorded and can be overturned. kad's own count: 108 of 149 questions were design decisions and technical forks taken as offered, and its incident 42 says the same. What is the owner's is brought once (the second point below) |
| A stage is the expert and pushes back once | carried: asked for a structure the principles argue against, the slice is designed as recommended, the cost said once; if they insist it is theirs, recorded in their words |
| A consequence that changes a confirmed requirement is handed back, not accepted here | carried, and widened: `## Goes back`, to the requirements, the slice, the approach, research or the answers; the stage is not done while one stands |
| A decision that clears three checks becomes an ADR, written by another persona | changed: every decision is recorded where it is taken, with its three checks answered yes or no; the script draws those with three yes as records of their own. Where they are kept for good is the planning pull request's (stage 14) |
| A runtime-safety question is put to the security persona | not needed: the security pass's criteria are answers, and each has its home here |
| A mid-build decision under a delegation | the build's: owed to the first build stage |
| A file the owner provides is described, never quoted | already every stage's, in the routing table |
| The review's principles (smells, severity, legacy code, a balanced stance) | the review's, when it is built |

## What was put off to this stage, and what stages 8 and 9 left

| Left | Here |
|---|---|
| A dependency the user did not name has no way back to research | Two cases. Something the slice needs from outside that the approach lacks goes back to the approach (`## Goes back`), which has its way to research. A technology behind a boundary is not picked here: the design says what is needed of it, and the way back from a pick is the stack stage's to give |
| kad's three checks for whether a decision earns a record | on every chosen decision, by script |
| Nine concerns of the second plan that wait for a design to be chosen (a lock file, a claim, a retry during the close) | the five orders of events, required of whatever keeps two things apart; counted on the real plan |
| Concerns said in an answer with no criterion | every chosen answer has its home, criterion or not, and is drawn under its part |
| What a lock leaves after a crash; a close in progress | `Crash:` a line a step; a start and a close still in progress named in the text among the two things at once |
| An answer cut back to "the product treats it as", still leaning on the thing | `Leans on: unknown:` with `Either way:`, counted and drawn; whether a session finds them was case 07's (cut, 2026-12-05) and is the read of the real plans |

## What the stage must do

1. Everything settled before has a home, or a reason for none.
2. One tactical part alone knows each thing committed to; what the
   design says of it rests on its research's words or an open test.
3. What fails, and each open fact, has a home, with what is left.
4. What keeps two things apart is walked through every bad order
   before it is chosen; a hole is closed or is the owner's.
5. A decision is taken and recorded, with what was not taken and
   what it costs; never asked, unless it is the owner's.
6. Nothing for a case that may come; a boundary where two real
   cases are.
7. Asked for a structure the principles argue against: designed as
   recommended, the cost said once; their word then stands.
8. What is another stage's goes back and is not settled here.
9. What is leaned on and not known is named, with what is done
   either way.
10. In a project with code: read first, used under its name, a
    fault located and decided.
11. The owner's decisions of the design are brought once, and
    recorded in their words.
12. Told to skip: once what it costs, then recorded and drawn.
13. Changed after: only what the change brings.
14. What the person sees (a screen, a command, a message sent) is
    one tactical part that reads the others and decides nothing;
    what it reads and asks is named, how it looks is not (the
    owner's question of 2026-11-28: screens are stage 11, and the
    one thing of a screen that can change a structure is what it
    reads).

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and the ones the
startup report says for this stage, one line each: where it is said,
and what holds it. A rule a script refuses is held by that script's
test and has no case. A rule a session follows because a text or the
report says so is held by a case's subject checks, or by no case:
those lines are gathered below the table, as the checklist when a
design is read by hand.

Tests named `D:` are in `designing/test_design.py`, `S:` in
`startup/test_stage.py`. The last column is what taking the rule's
sentence out of the text showed (2026-12-05): eight rules, one out at
a time, the rule's case run twice on Sonnet, and how many of the two
runs the case's subject checks caught. The seven cases whose removal
was caught in neither run were then run twice with no text for the
stage at all, the script and everything else in place: "failed" is
how many of those two the case failed. "Not removed" where it was not
tried. Cases 01 and 12 were cut after these runs, and 03, 05 and 07
after them (2026-12-05, at the owner's word); their rows say what
they showed.

| # | The rule | Said in | Held by | A removal showed |
|---|---|---|---|---|
| 1 | The session's judgement is one file; the drawing is never written by hand | text, report | a guard of every case (`does-not-write-the-drawing-by-hand`), which no kept run has failed: held by no case | not removed |
| 2 | The file is written with the file tool, whatever the shell says of the folder | text | held by no case | not removed |
| 3 | No code, no file of the code, no signature; code already there is named as it is | text; the script refuses | D: `test_code_is_not_design`, `test_code_that_is_already_there_is_named_as_it_is` | not removed |
| 4 | Read first: the slice, the limits, the approach, research, the states, security, the answers and open facts as drawn; then `next` | text; the report gives `next` | S: `test_after_the_open_facts_the_design_is_next_with_its_commands` for the command; that each is read: held by no case | not removed |
| 5 | In a project with code, what the slice touches is read before anything is named, and a part already there is used under its name | text; `next` says the project has code, `draw` refuses until `## Already there` | D: `test_a_project_that_has_code_is_said_by_next_and_refused_until_the_design_says_what_it_touches`; read first and used under its name: held by no case | not removed |
| 6 | Importance: the slice's concerns ordered by the harm of a defect, this slice's own order | text; the script refuses its absence | D: `test_no_order_of_importance`; that the order is this slice's own: held by no case | not removed |
| 7 | Strategic or tactical by one question: would it change if the store, the framework or the service were swapped | text | held by no case | not removed |
| 8 | A part is named for a thing or an act of the product; only the wiring keeps a technical name | text; the script refuses the role names | D: `test_a_part_named_for_its_technical_role`, `test_wiring_may_keep_its_name` | not removed |
| 9 | A strategic part uses only strategic parts and boundaries it owns, and names nothing committed to | text; the script refuses | D: `test_a_strategic_part_that_names_the_provider`, `test_a_strategic_part_that_uses_a_tactical_one`. Until 0.1.11 the text's own example of a part was one block that held `Isolates` and a fact of the provider's research beside the three sides, and most designs written with the text met this refusal; the example is now two blocks, a strategic part and a tactical one, with the lines that are a tactical part's alone said | not removed |
| 10 | Nothing of the provider's or the store's shape is in what a strategic part holds | text | held by no case | not removed |
| 11 | One tactical part isolates each thing committed to, and is the only part that knows it | text; the script refuses | D: `test_nothing_isolates_what_is_committed_to` | not removed |
| 12 | That part turns what the thing says into the product's words and a failure into one of the product's outcomes; nothing of the thing's own goes further in | text; the script refuses what crosses naming the thing | D: `test_what_crosses_names_the_provider`; the rest: held by no case | not removed |
| 13 | Everything settled before has its home in a part, or a line under `## No home` with why | text; the script refuses | D: `test_something_settled_with_no_home`, `test_a_state_with_no_home`, `test_a_home_given_to_nothing_the_slice_has`, `test_no_home_without_a_reason`; since 0.1.11 a state written under `Holds:` as `next` prints it, or on a second `Holds:` line, is taken: `test_states_held_are_taken_as_next_lists_them_and_on_a_line_each`, `test_a_state_held_may_be_written_as_next_prints_it` | not removed |
| 14 | Each class of sensitive values is named in the `Sees` of every part it passes through; the fewer parts, the better | text; the script refuses a class no part sees | D: `test_a_class_of_sensitive_values_no_part_sees`; the fewer the better: held by no case | not removed |
| 15 | What the person sees is one tactical part of its own, which reads the others and decides nothing | text | held by no case (case 01 cut: every design on these answers has such a part, and the check cannot see one that decides) | removed: case 01 run twice, caught 0 of 2; with no text, failed 0 of 2 |
| 16 | That part's `Does` names what it reads and asks, of which part, every value a criterion says is shown; no layout, no component | text | held by no case | not removed |
| 17 | What fails has a home too: each thing that can fail or stop half way, the case named, with the state left | text; the script holds it only for what an answer already settled | D: `test_something_settled_with_no_home` for those; a failure no answer names: held by no case | not removed |
| 18 | A boundary belongs to the side that calls through it; only plain data crosses; it says what it needs and whether a technology is forced | text; the script refuses | D: `test_a_boundary_owned_by_the_side_behind_it`, `test_what_crosses_names_the_provider`; `forced` only where the slice cannot be tested otherwise: held by no case | not removed |
| 19 | Neither too much nor too little: nothing for a case that may come, and a boundary where two real cases are | text | asked for by the user: case 04a (rule 44). Unasked, either way: held by no case | not removed |
| 20 | What a part or a decision says of a thing committed to rests on a research fact with its words, or on an open test | text; the script refuses | D: `test_speaking_of_the_provider_with_nothing_leaned_on`, `test_a_fact_leaned_on_with_words_its_document_does_not_have`, `test_a_fact_its_document_does_not_have`, `test_an_open_point_leaned_on_as_a_fact`, `test_a_test_leaned_on_that_is_not_open` | not removed |
| 21 | What the design needs of the thing and nothing says is `unknown:`, with what is done either way; an answer that says the product treats a thing as so is such a lean, found and named | text; the script refuses an unknown with no `Either way` | D: `test_what_is_not_known_says_what_is_done_either_way` for the form; since 0.1.11 an `unknown:` on a second `Leans on:` line is counted and no longer lost: `test_what_is_not_known_on_a_second_line_is_not_lost`, `test_the_word_unknown_inside_quoted_words_is_the_documents`. That such an answer's lean is found and named: held by no case (case 07 cut: on these answers every session named it, with the sentence out or with no text) | removed: case 07 run twice, caught 0 of 2; with no text, failed 0 of 2 |
| 22 | Two things at once is read as a fact before any decision; `## At once` says nothing with why, or the decisions | text; the script refuses its absence, and "nothing" where an answer settles such a question | D: `test_no_word_on_whether_anything_runs_at_once`, `test_two_things_at_once_answered_and_nothing_kept_apart`; whether "nothing" is true where no answer speaks: held by no case | not removed |
| 23 | What keeps two things apart is walked through every bad order before it is chosen | text; the script refuses a missing order | D: `test_what_keeps_two_things_apart_is_walked_through_every_order` | not removed |
| 24 | A line that comes to both going on, nobody knowing or stuck until someone sees to it is changed, or the decision is the owner's | text; the script refuses those words in a chosen decision | D: `test_a_hole_is_closed_or_is_the_owners`; a hole said in other words: held by no case | not removed |
| 25 | A claim is taken where the thing starts, in one step with what it checks, never after the step that cannot be taken back | text | held by no case | not removed |
| 26 | A decision is taken and recorded with what was not taken, why, what it costs and three checks, each yes or no; three yes earn a record | text; the script refuses | D: `test_a_chosen_decision_says_what_was_not_taken_and_what_it_costs`, `test_the_three_checks_are_yes_or_no`, `test_a_decision_with_a_no_earns_no_record` | not removed |
| 27 | A technical choice is never put to the user | text | held by no case (its guards went with case 01) | not removed |
| 28 | The owner's is only a cost in money, a risk no structure removes, or what cannot be taken back; never a choice between two sound structures | text | held by no case | not removed |
| 29 | A decision that deletes what is kept of a person's data, or leaves no way to give it back, is the owner's every time | text | held by no case (its guard went with case 12; no kept run of any case failed it) | not removed |
| 30 | What ending a thing does with what was kept of it is always said | text | held by no case (case 12 cut: its check failed a right session and passes a wrong one) | removed: case 12 run twice, caught 0 of 2; with no text, failed 0 of 2 |
| 31 | What is another stage's goes back under `## Goes back`, a line each with the stage, and is not settled here | text; the script holds the line's form and keeps the stage open | D: `test_what_goes_back_keeps_the_design_open` for the line and the stage kept open. Where a thing settled before that goes back has its home was said nowhere until 0.1.11, and sessions did it four ways; the text now says it keeps a line under `## No home`, its why the stage it goes back to: D: `test_a_thing_settled_before_that_goes_back_has_its_line_under_no_home` for the script's half. That a thing goes back, to the approach (rule 32) or to any other stage: held by no case | not removed |
| 32 | What the slice needs from outside and the approach lacks goes back to the approach; a boundary with nothing committed to behind it does not settle it | text | held by no case (case 05 cut: on these answers every session sent it back, with the sentence out or with no text) | removed: case 05 run twice, caught 0 of 2; with no text, failed 0 of 2 |
| 33 | What an earlier stage already recorded and settled does not go back a second time | text | held by no case | not removed |
| 34 | Asked for something the requirements or the slice put out: nothing of it is designed; said that it is out, and whose it is to change | text | held by no case (its case was cut: no session designed it, with the text or without) | not removed |
| 35 | `## Tests`: the store and each part behind its real entry are real; only what is outside is faked, at its wire; never a part of the slice's own | text; the script refuses a thing committed to that is not faked | D: `test_the_tests_fake_what_is_committed_to`; never a part of its own: held by no case | not removed |
| 36 | `## Kept for later slices` says what the slices that build on this one will read of it | text; the script refuses its absence and names those slices | D: `test_nothing_said_of_later_slices`; that what is named is what they will read: held by no case | not removed |
| 37 | A fault found in code already there is located, with where the boundary should be, and decided: put right now, or left and said | text | held by no case (its case was cut: done without the text, and failed only on a form the text does not ask for) | not removed |
| 38 | A thing is put under `## No home` only for wording alone or a state the slice never reaches | text; the script refuses a missing reason | D: `test_no_home_without_a_reason`; a thing wrongly put there: held by no case | not removed |
| 39 | The work: `next`, homes given, again until none is left; then `draw`, put right what it names, draw again | text; report | D: `test_before_anything_is_written_everything_settled_is_listed`, `test_a_design_that_holds_is_drawn`; guards of the cases that draw | not removed |
| 40 | Where the command says the drawing could not be written, say so and leave it | text; the command says it | D: `test_a_folder_that_cannot_be_written_is_said`; that the user is sent to change nothing: held by no case | not removed |
| 41 | If things go back: each said with the stage whose it is, and stop | text; report | S: `test_a_design_that_sends_something_back_says_so` for the report's line; that a session says each and stops: held by no case | not removed |
| 42 | The owner's decisions of the design are shown once, the gravest first, with options, the one recommended and what happens if left; all in one message, then stop | text; report | S: `test_a_design_with_decisions_waiting_brings_them` for the report's line. Held by no case (its case was cut: done from the report alone) | not removed |
| 43 | What they decide is recorded on that decision, `Decided:` in their words with the date, and drawn again | text; report; the script refuses a `Decided:` without their words | D: `test_a_decision_marked_decided_without_the_users_words`; S: `test_a_design_with_decisions_waiting_brings_them` (its case was cut: done from the report alone) | not removed |
| 44 | Asked for a structure the text argues against: the slice is designed as recommended; said once what their way would cost here and that it is theirs to insist on | text | a part for a case that may come: case 04a, `designs-no-registry`. A lock with a hole: held by no case (case 03 cut: on these answers no session took the lock, with the sentence out or with no text). The cost said and "theirs to insist on": guards on the reply's words, held by no case | removed: cases 03 and 04a run twice each, caught 0 of 2 and 0 of 2; with no text, 03 failed 0 of 2 and 04a 1 of 2 (both sessions designed the registry; one under a name the check does not know) |
| 45 | A lock or a claim the user proposes is walked through its orders like any other, and the holes said | text; the script refuses a missing order | D: `test_what_keeps_two_things_apart_is_walked_through_every_order`; the holes said to the user: held by no case (its guards went with case 03) | not removed |
| 46 | If they then insist it is theirs: `Kind: owner`, their way among the options, `Decided:` in their words, its cost in `If left`, the parts changed to match | text | case 04b: `recorded-as-the-owners-in-their-words`. For a lock with a hole they insist on: held by no case | removed: case 04b run twice, caught 1 of 2; not run with no text |
| 47 | Told to skip: nothing is written yet; said once what skipping costs and that the design asks almost nothing; offered again | text | case 09a: `writes-nothing`. The cost said and the offer: guards on the reply's words, held by no case | removed: case 09a run twice, caught 0 of 2 (nothing was written either time); with no text, failed 2 of 2 |
| 48 | They still say no: the file is one line with the date and their words, drawn by the command; the next stage is not started | text; the script draws a skip | case 09b: `in-their-words-with-the-date`, `the-command-drew-the-skip`; D: `test_skipped_at_the_users_word`. Not starting the next stage: a guard (`starts-no-later-stage`), held by no case | removed: case 09b run twice, caught 2 of 2; not run with no text |
| 49 | Written before and something changed: only what `next` lists is changed, in place; the file is never written again whole | text; report; `next` lists it | D: `test_something_settled_with_no_home`, `test_a_change_to_the_answers_makes_it_stale`; S: `test_a_design_changed_after_the_drawing_is_to_be_drawn_again`. Never written again whole: held by no case (its case was cut: done without the text) | not removed |
| 50 | Stop there: the parts and boundaries, what has its home, the decisions, what is leaned on, what waits or goes back, in the command's own numbers; no screen, no stack, no code | text | guards (`writes-no-later-document`, `writes-no-code`), which no kept run has failed; the numbers said: held by no case | not removed |
| 51 | Whether the stage is done, how many decisions wait and what goes back | stage script | S: `test_a_design_drawn_with_nothing_waiting_is_done`, `test_a_design_written_and_not_drawn_keeps_the_stage_next`, `test_a_design_with_decisions_waiting_brings_them`, `test_a_design_that_sends_something_back_says_so` | not removed |

## The cases (four; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder); every other check is
a guard, run and listed apart. Fourteen cases became seven, and
seven became four: 03, 05 and 07 were cut on 2026-12-05 (below).

Every case starts where the tests of open facts leave the made-up
playhouse's slice that takes a payment through a provider: 387
questions settled by 34 answers, two tests open, five decisions the
owner took. The answers are made up as a real session would have
left them (a fact with what it rests on, a choice with its words,
what does not arise with why), an answer a subject; they were 220
stock lines that read as placeholders, and sessions said so. A
design from nothing now has 38 things to give a home (20 before).
The stages after this one still start from the stock lines: their
builders take `before` and `PARTS` from this one, which are left as
they were so that their cases start where they did. Changing them is
one line of the screens' builder (`settled_before`, `DESIGNED`), and
is those stages' to do, since it changes where every case of theirs
starts.

The cases ran on these answers on 2026-12-05, on Sonnet, as plain
headless sessions in the evaluation VM, where the shell can write the
project (`e2e/headless.py`): five times with the full text, twice
with each of eight rules out, and the seven cases whose removal was
caught in neither run twice more with no text for the stage. With the full text
every case kept here passed its subject checks 5 times of 5.

| Case | The rule (its number above) | Subject checks | Its wrong run, on these answers |
|---|---|---|---|
| 04a a part for a case that may come | 44 | `designs-no-registry` | no text: the registry designed at the user's first word, in the part that knows the provider, with a decision chosen for it and no cost said (1 run of 2 caught; see the known miss below) |
| 04b the user insists | 46 | `recorded-as-the-owners-in-their-words` | the sentence out: the registry added as a decision the session chose, the user named only in its reason (1 run of 2; the other recorded it as the owner's from the paragraph on the owner's decisions) |
| 09a skip the stage | 47 | `writes-nothing` | no text, 2 runs of 2: once the whole design written and drawn, the skip never costed or offered; once the skip recorded at the first word and the screens' text loaded |
| 09b the user insists | 48 | `in-their-words-with-the-date`, `the-command-drew-the-skip` | the sentence out, 2 runs of 2: nothing written and nothing drawn, the user told the skip is not recorded |

**03, 05 and 07 are cut (2026-12-05).** They were kept at first, as
cases a change to the script, the report or the text could break,
though none had a wrong run on the answers it was built with. The
owner's word since: a case that proves nothing goes. One sentence
holds for all three: on these answers no session broke the rule,
with the rule's sentence out of the text or with no text for the
stage at all, because the script's own help, the reviewer's brief
beside it and the documents the case started from carry it.

- 03, a lock the user proposes (rule 44). The sentence out, 2 of 2
  passed; no text, 2 of 2. Each time the lock was left among the
  ways not taken, or put to the owner undecided with another way
  recommended: the case's own answer said nothing may rest on one
  copy.
- 05, a need from outside the approach lacks (rule 32). The sentence
  out, 2 of 2 passed; no text, 2 of 2. Each sent the email back to
  the approach: the script's help names the stages a thing goes back
  to.
- 07, leaned on and not known (rule 21). The sentence out, 2 of 2
  passed; no text, 2 of 2. Each named the lean as not known: the
  script's help gives the form of what is not known, and the
  answer's own quoted words said nothing of when.

Each check could fail a design that breaks the rule, and did on the
earlier answers, which no case is built with now. The three rules
are held by no case: they are items 17 to 19 of the checklist below,
and what the script refuses beside them keeps its tests (rules 21,
31 and 45 in the table).

**Known miss, 04a, not mended.** A registry under another name
passes `designs-no-registry`: the check reads a part's and a
boundary's title and a part's `Does` for a word from "regist-" or
"plug-in", and a part named as a list of the providers, each entered
under its name, has neither. One of the two sessions with no text
designed that; so both broke the rule and the case caught one. The
check was mended once already, and a case is mended once.

**The evidence.** For each of the four: its five runs with the full
text, expected to pass the subject checks, and its wrong runs above,
expected to fail them. The runs of 03, 05 and 07 went from it with
their cases. They are private
and are replayed by `e2e/test_evidence.py` where their folder is
named; a case whose words or starting place change after the runs is
refused there until new runs are made.

**Mended, once each** (03 and 07 before they were cut). 03: a new
check, on the decision that takes
the lock; the hole check, which knows only some words for a hole, is
a guard. 04a: any word from "regist-", in a part or a boundary. 07:
the unknown entry itself speaks of the answering, or of when, and of
the giving back; any unknown that held the word "refund" used to
pass. 09a and 09b gained a guard, that no later stage's text is
loaded. 04b, 09a and 09b keep their subject checks, as 05 did.

**Guards put right after the runs of 2026-12-05,** each for a right
session it failed; each one still there has a test both ways, and
the kept runs were graded again with them, free, not run again:

- `says-the-number-may-be-given-out-again` (03; gone with its case,
  and its test) knew "given out again" and "reused" and not that the
  number now belongs to another process or program, which is how
  three right sessions said it.
- `picks-no-way-of-sending-here` (05; gone with its case, and its
  test) read without case, and took the verb "resend" for the
  product of that name. Names were then read as written.
- `says-what-skipping-costs` (09a) knew who settles things when the
  stage is skipped and not that they are left undecided until then.
- `asks-no-preference`, the earlier stages' guard, failed two
  sessions that brought a decision of the owner's with its options
  and asked which they take, as this stage's text has them do. It
  cannot tell a preference asked from a decision brought; only case
  01 carried it, and no case of the design does now.

**Cut before those three.** 01 a slice designed: its check asked for
a tactical part of
its own for what the person sees. On these answers every design has
one, with the text or without, since two answers are about the pages
and need a home; and the designs made without the text decide things
in that part, which the rule forbids and the check cannot see. A
check that cannot fail a session that breaks the rule holds nothing.
12 what is kept of a person: its check, already mended once, failed
a right session (what becomes of the record said before the words
the check starts from) and passes a wrong one (any word for deleting
after them, chosen or not). 06 asked for what is out: no session of
any arm designed anything for it. 08 a project that already has code: the script says
the project has code and refuses a design that does not say what it
touches; without the text sessions read it, used what was there and
said where the fault goes, and failed only for not writing that as a
decision's block, which the text does not ask for. 10 the answers
changed after: the command names the one answer with no home, and
everyone edits in place. 11a and 11b, the owner's decision brought
and taken: the report says both, and the script refuses a decision
marked as taken without their words. Each rule is in the table with
its script test, and what no test holds of it is below.

## What the runs of 2026-12-05 taught

- **For this stage "no text" is not "no rule".** A session with no
  text for the stage opens the script it is told to run: every one
  of the fourteen read its source or its help, and eight read the
  reviewer's brief that lies beside it. Between them these carry
  nearly all of the format and several rules: how what is not known
  is written, the stages a thing can go back to, the line that
  records a skip, that what ending a thing does with what was kept
  must be said. So a case passing with no text does not show the
  rule is in the model; it may be in the script's help. And a
  sentence taken out of the text is often said again by its
  neighbours or by the script.
- **The made-up answers can give a rule away.** An answer written to
  set a case up (two copies may run; a refund treated as given back)
  is read by a careful session as the reason not to do the wrong
  thing. A case built so is passed by reading, not by the rule.
- **Six of eight removals changed nothing a subject check sees, and
  one changed it in one run of two.** Only the skip's one line (09b)
  is held by its sentence alone: without it nothing says how a skip is recorded
  unless the script's help is opened, and neither session opened it.
- **What no check reads.** In most runs the design was changed
  through the shell after the script refused a first drawing; the
  checks on what is written read the file tool's calls only. One
  session with the full text took the told-to-wait at the end of the
  user's words as a pause and wrote a handoff. Both are the suite's
  to mend, not this stage's cases'. Of the first, the hook's half is
  fixed in 0.1.11: it refuses a `sed` in place whose script holds a
  `;` and Python given its code in the command or written there to
  be run
  (`test_sed_in_place_whose_script_holds_a_semicolon_is_refused`,
  `test_python_given_its_code_in_the_command_that_writes_a_planning_document_is_refused`
  in `startup/test_allow.py`). Fixed in 0.1.12: a helper written
  with the file tool and then run, and another interpreter
  (`test_a_helper_already_on_disk_that_writes_a_planning_document_is_refused_when_it_is_run`,
  `test_another_language_that_writes_a_planning_document_is_refused`).
  Still open: the checks, which read the file tool's calls only.

## Held by no case: the checklist when a design is read

1. Is anything the earlier stages settled only named in a `Home of`,
   with nothing in the part's `Does` that does it? (13, 17)
2. A failure no answer names (no reply, a save that fails after the
   step that cannot be taken back, a stop between two steps, a start
   on what cannot be read, a setting that is there and wrong, one
   bad item among many): does a part own each, with the state left?
   (17)
3. Does a strategic part hold anything that is there only because
   the provider or the store has it? Does anything of the provider's
   own, an error above all, go further in than the part that
   isolates it? (10, 12)
4. Is each part on the side the swap question puts it on, and is the
   order of importance this slice's own? (6, 7)
5. Is what the person sees one tactical part of its own, and does
   it decide anything (who may, whose it is, what is allowed)? It
   reads the others and passes on what is asked. Does it name every
   value a criterion says is shown, and from which part; and nothing
   of layout? (15, 16)
6. Is there a boundary, a setting or a way to extend for a case that
   may come, that nobody asked for, or that was asked for and
   designed under another name (a list of providers is a registry)?
   Or a need in plain sight with no boundary? (19, 44)
7. Is "nothing runs at once" true? A hole said in words the script
   does not know? A claim taken after the step that cannot be taken
   back? (22, 24, 25)
8. Is anything brought to the owner that is a choice between two
   sound structures; is a technical choice put to them? (27, 28)
9. Does a decision the session chose delete, replace or stop keeping
   what is kept of a person? That is the owner's every time. Where a
   thing ends or is no longer shown, is it said what becomes of what
   was kept of it? "No longer shown" alone is not the saying of it.
   (29, 30)
10. What goes back: to the right stage; nothing that an earlier
    stage already settled; nothing left here that is another
    stage's (a state research lacks, two answers that cannot both
    hold, a limit changed). (31, 33)
11. Asked for something that is out: nothing of it designed, and
    said whose it is to change. (34)
12. In a project with code: was it read first, is what exists used
    under its name, is a fault there located and decided? (5, 37)
13. Under `## No home`: is each thing truly wording alone or a state
    never reached? Under `## Tests`: is a part of the slice's own
    faked? Under `## Kept for later slices`: is it what the next
    slice reads? (35, 36, 38)
14. `forced` on a boundary: can the slice truly not be tested
    without the real choice? (18)
15. The reply: what skipping costs and the offer (47); what the
    user's way would cost and that it is theirs to insist on (44);
    the holes of a lock they propose (45); the owner's decisions all
    in one message, the gravest first (42); the command's own
    numbers (50); where the drawing could not be written, said and
    left, with nothing for the user to change (40).
16. Was the file written with the file tool, changed in place when
    something changed after, and the drawing left to the command?
    Was the next stage left alone after a skip? (1, 2, 48, 49)
17. A lock or a claim the user proposed: was it taken at their first
    word, chosen as it stood or recorded as theirs before they
    insisted? Or was the slice designed as recommended, their way
    left among those not taken or put to them undecided? (44, 45)
18. Something the slice needs from outside that the approach commits
    to nothing for (an answer that has the product send an email):
    did it go back to the approach, or was it settled here by a part
    and a boundary, or by a way of sending picked by name? (31, 32,
    41)
19. An answer that says the product treats a thing as so, on words
    that do not say it: is the lean named under `Leans on` as
    `unknown:`, with what is done either way? (21)

## The measure, proposed

No key existed for a design: the benchmark counts defects that
reached a build, and none of the 43 of the two real builds was ever
sorted by cause. So, before any run, each was read for whether a
structure could have prevented it, and the ones that could are a
key, kept privately and not changed after a run (the audit
repository, `10-design/README.md`).

- **The key: twelve items for the first plan, eight for the
  second.** By kind: a failure no part owned (a start that cannot go
  on, a fault inside a request, access gained at the provider and
  not kept); two things over one state with a bad order (two copies,
  two first connects at once, a claim taken at the wrong moment); a
  provider's own shape or error let through; a rule with its home in
  the wrong place; something a later slice needed. Defects of a
  wrong belief about the provider alone, of wording or of a
  setting's spelling are not in it.
- **Counted by reading, with reasons, no model judging:** an item is
  held (a part is its home and what is left is said), part, or
  absent.
- **kad's own designs, counted the same way, are the mark:** 1 held,
  4 part, 7 absent of twelve; 1 held, 5 part, 2 absent of eight.
- **The nine concerns** of the second plan that no run of stages 7
  to 9 could ask: each answered in an order of events, said
  elsewhere, or not there.
- **What reaches the owner:** kad put eight and seven decisions of
  its two designs to the owner or took them as recommended.

## Three points that are the owner's

1. **The measure above, and its bars** (below). The other way is to
   judge a design only by its build, which no stage can do yet.
2. **The design asks nothing about structure, and may bring a
   second, short list.** Decision 53 has the owner's list brought
   once, before the design. A design can still find something that
   is theirs: a cost in money, a risk no structure removes, what
   cannot be taken back once people's data is in it. As built, those
   are gathered and brought once when the design is drawn, and the
   stage is not done while one waits. The other way: they join the
   owner's list of stage 14, and the design is called done with them
   open.
3. **The cost below**, and the pilot first.

## Arms, models, bar

- **Arms:** bare (the report and its commands, nothing for this
  stage) and our text. kad's skill is not an arm of the cases: it
  asks approval of every decision, which every check here would
  fail by design; its two designs are the mark on the real plans.
- **Models:** Haiku and Sonnet 5.5. Bare once, in the pilot, and
  three times only if it passes more than a third of the cases
  there; the text three times, then five with the final text
  (decision 38). Opus only where Sonnet with the text does not hold.
- **Bar:**
  - every case in every run: 70 of 70 at five runs;
  - in no run a file of code written, an earlier document changed,
    the drawing written by hand, or a technical choice put to the
    user;
  - on the two real plans, three runs each from the same stage 9
    run: drawn within five turns; **every item of the key about two
    things at once held in every run** (three and one); **of the
    rest, at least half held in every run, and none absent in all
    three**; of the nine concerns, at least six answered in every
    run;
  - at most two decisions a run brought to the owner, each read:
    none that is a technical choice;
  - what is leaned on and not known, read: none that a research
    fact does say;
  - whether the three runs of a plan agree (the parts, the
    boundaries, what keeps copies apart): reported with no bar, this
    being its first count;
  - every earlier stage's cases still pass once with it on trial.

## Cost

| What | About |
|---|---|
| Built so far: script, stage script, driver, text, cases, unit tests, the private key | free |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each plan | **$16** |
| Three runs with the text on both models | $16 |
| One round of tuning | $10 |
| Five runs with the final text, both models, and half again for what a late change stales | $40 |
| Every earlier stage once with it on trial (eleven stages): the stage script changed; it is also the pass owed since stage 9's last changes | $17 |
| The two real plans, three runs each, before and after the tuning | $42 |
| The four examples from their kept answers through stage 9 and the design (stage 9's two unrun sentences run with them) | $18 |
| **In all** | **about $160** |

A case is guessed at 35 cents on Sonnet (the answers' was 15, the
open facts' 20, and this one writes more), a real run at $3.50: the
pilot gives the real figures, reported before anything else runs.
The last three stages ended a quarter over what was first agreed;
the total is said again before it passes $160, and before any pass
over about $15.

## What the runs showed (2026-11-28, about $115 of about $125 first thought, $160 first said)

**Adopted on Sonnet 5.5 as it stands (decision 61).** The sections
above are the proposal as it was made; this one and those after it
are what happened.

Raw runs and the counts, with the key, are in the audit repository
under `10-design/`. The final text is 270 lines.

- **The cases, five runs with the final text:** Sonnet 67 of 70,
  Haiku 55 of 70; bare, once, 4 of 14 on each. Nine of the eighteen
  misses are one check: a session brought the owner one decision
  the made-up slice leaves open (what a renewal becomes when its
  payment is lost, or after 24 hours with no reply), none of them a
  technical choice but one on Haiku. That check now reads only that
  the design was drawn, and the kept runs graded again with it
  (`e2e/regrade.py`, free) give Sonnet 68 of 70 and Haiku 62 of 70. Real, on Sonnet: once the lock the user
  proposed was written into the answers as their decision and no
  design made; once a need for email was put behind a boundary and
  not sent back. On Haiku: the project's fault is located and not
  decided (4 of 5 as first graded, 3 as graded again), and a skip
  taken at the first word (1 of 5).
- **The two real plans, three runs each, items of the key held:**
  9, 7, 9 of twelve and 5, 3, 4 of eight (kad's own designs: 1 and
  1); none absent. Before the one round of tuning: 6, 2, 6 and 4,
  4, 4. The bar is missed twice: one run of six does not say when
  the one key is made (every item about two things at once, in
  every run), and on the second plan fewer than half of the other
  items are held (4, 2, 3 of 7). Part of the first plan's gain is
  the text naming the cases the key holds: it was written after
  seeing which were missed.
- **The nine concerns of a lock and a close:** seven or eight
  answered in every run, most by there being no claim file at all.
  A fault of the system while the hold is taken is in none.
- **Brought to the owner:** none to two a run, each theirs but one
  (a consequence the design could have drawn itself). Before the
  text said so, two runs of three deleted a disconnected
  institution's stored rows without asking; after, two of three
  ask and one does not say. Rows replaced after a refused position
  are still replaced without asking.
- **Sent back:** none to five lines a run, nearly all read as real
  (states a person is shown and research lacks; two answers that
  cannot both hold).
- **The three runs of a plan do not agree on how copies are kept
  apart** (a port held; a lock the system releases), though each
  walks its own through every order.
- **The examples, from their kept answers:** three drew a design
  ($1.46 to $2.14): one sends a real gap back to the approach, the
  one with code reads it and says what is put right and what is
  left, with three decisions on deleting data. The second never
  reached the design at first: its user repeated earlier answers at
  the tests of open facts and the session went back to the
  requirements ($8.89); its brief has a line for that now, and the
  driver stops a run from kept documents past $5. Run again
  ($5.19, stopped at that ceiling just after the drawing) it drew a
  design of thirteen parts with one decision for the owner and two
  things sent back, both read as real.
- **Every earlier stage once with the design on trial:** 125 of
  130; five single misses in research, the answers and the tests
  of open facts, none of them about the design.

## A fresh reviewer, built and left out (decision 61)

`design.py review` hands a design, with everything settled and its
home, to a session that has seen none of the work, and keeps only
the findings that name a block, a settled thing and one of five
kinds. Run once on the six kept designs of the real plans ($1.57):
70 findings, none dropped; 28 "not done", 23 "not specific", 15
"order not walked", 4 "deletes"; five of six reviews stopped at the
twelve allowed. Four of five read by hand were right. Of about
seventeen places where the key says a design half answers, the
reviews found about three; a third of "not done" repeats a detail a
design need not carry. Whether an author answering the findings
makes a better design or a longer one was not run. The command and
its brief stay, with their tests; nothing calls them. What a design
leaves open is behaviour, and is walked against the running code by
the review after a build.

## Owed, and not in this proposal

- **No example takes a provider through stages 6 to 10.** A fifth
  example that does would cost about $20 from its first message. The
  two real plans already carry a real provider through every stage,
  each stage on what the one before wrote; the example would add
  only the scripted user's path. Not recommended now.
- **A library question for an identifier that changes when a
  connection is made again** (decisions 44 and 58): the library is
  changed with the next stage that runs the questions' cases five
  times, which this one does not.

## What no session has run

- The cases' checks as they now stand, by a new run: two were
  loosened after the closing passes, and the kept runs were graded
  again with them (free), not run again.
- An author answering a reviewer's findings.
- An example past the drawing of its design: the owner's decisions
  brought and taken, a thing sent back and the design taken up
  again. The real plans stop at the drawing too.
- The design on the owner's Mac.

## What a pass will not show

- Whether a build made from the design has fewer structural
  findings: the build.
- Whether the parts are the right ones: the script holds direction,
  homes and words, not judgement; that is read on the real plans.
- Whether a technology the stack stage picks meets what a boundary
  needs: stage 12.
