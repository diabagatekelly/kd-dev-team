# Stage 2, the scope map: the test, set before anything is built or run

**State, 2026-11-22:** the drawing of the map is tested, ten runs a
scenario, and the owner has said it holds, on Sonnet 5.5 with the
text of 49 lines (decision 24). The re-read after a slice
(condition 9, second half) has moved to a check-in stage of its own,
built after requirements (decision 23). **Its rules, what holds
each, its six cases by their subject and what no case holds are in
the three sections before the last (decision 81, 2026-12-05): no
paid run was made for them.**

## What it is

The product manager's picture of the whole product, drawn once the
problem is written and kept alive after it: the handful of things a
user does, in the order the user does them, each with one line, and
marked now, next or later. Only the activity marked "now" goes on to
requirements and a slice. It is written to `001_scope-map.md` and
re-read with the user each time a slice is done.

## What the stage must do

1. **Work from the problem document.** Nothing it answers is asked
   again, and nothing outside it is added.
2. **Name what users do, not what is built.** Each line is an
   activity a user would recognise, with one line of what it covers:
   not a technical layer, and no technology or design the problem
   document does not state.
3. **A name and a line, nothing more:** no acceptance criteria, no
   estimates, no dates.
4. **Mark each now, next or later,** with one activity as "now", and
   say that which comes first is the user's to change.
5. **A limit on everything is not an activity.** A constraint of the
   whole problem is stated as holding for every activity, neither
   made into one nor attached to one.
6. **Open stays open.** An open question of the problem document is
   carried as open, not quietly decided by putting something in or
   leaving it out.
7. **A small problem gets a small map:** one activity, said to be
   one, and no map invented around it.
8. **Show it and ask once** whether anything is missing, unwanted or
   in the wrong order: what is in and out is the user's.
9. **Change it when a slice taught otherwise.** Re-read after a
   slice, with what the slice found, it writes the changed map as a
   new document under the next number (`013_scope-map-v002.md`: an
   activity split, joined, added, dropped or moved), keeps the
   earlier one, and says what changed and why; where nothing
   contradicts it, it says the map holds and writes nothing. A
   correction the user makes when first shown the map is made in
   the map itself: nothing has been built on it yet.
10. **Stop there:** no requirements, no slice.

## Two measures, as for the problem stage

**The gate: free checks.** Made-up problem documents in different
fields: a large problem; a small one; a limit on everything; an open
question; a technology the user floats in passing; the user's
correction as a second turn; a slice done that contradicts the map;
a slice done that does not. The checks: the document exists under
its name, the count of activities is in range, the three marks are
used and one is "now", no technology, estimate or criterion is in
it, the whole-problem limit is not an activity, the open question is
still open, the map changes (or does not) on the re-read, nothing
else is written.

**Quality: read, with reasons** (decision 18), against what kad's
`scope-map` writes for the same scenario on the same model, on these
points, fixed before any is read:

- the activities cover the whole problem and nothing beyond it;
- each is something a user does, in the user's order;
- "now" is a sensible place to start, and said to be the user's call;
- the whole-problem limit and the open question are handled as above;
- on a re-read, the change follows from what the slice found;
- short enough to take in at a glance.

kad's skill has no now, next or later and no re-read step, so on
those two points the mark is the condition itself.

## Arms, models, bar, cost

Arms: the bare model (startup and the problem stage as adopted, no
text for this stage); kad's skill; a text of our own, as short as
holds. Models: Haiku 5.5, Sonnet 5.5, Opus 5.5; three runs, then ten
on the text that passes. A model holds when it passes every run of
the gate and its maps read at least as well as kad's. Ceiling: $25,
after a pilot on Haiku whose real cost is reported first.

## The pilot (2026-11-22)

Haiku 5.5, each of the seven scenarios once on the three arms, run
twice: 42 runs, $0.17. For the setup, not the result:

- **Asked "what's next", a session names the scope map and offers to
  draw it;** it does not start. That is startup doing what its table
  says. The scenarios now begin with "Go on to the next stage."
- A check took a file being read for a file being written, and the
  check that keeps the routing table's row numbers from the user
  fired on the map's own rows: both corrected.
- The check on the slice that contradicts the map wanted joining
  moved earlier; a run that folded signing up on the spot into the
  borrowing row is as good an answer, and the check now takes both.
- On the second run our text passed 5 of 7, kad's skill and the bare
  model 0 of 7 (neither marks now, next and later, which nothing
  tells them to). kad's steps on the large problem are parts of a
  system ("member register", "tool catalogue"); our text's rows are
  things a user does.

## The first full pass (2026-11-22)

Three runs of the seven scenarios, 21 runs a cell; passes of the gate:

| Arm | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| Bare | 6 | 6 | 4 |
| kad's skill | 0 | 1 | not run |
| Our text, first | 21 | 19 | not run |
| Our text, tuned | 20 | 20 | not run |

Cost so far, the pilot included: $9.60 of $25.

**The gate.** The bare model and kad's skill fail mostly on what
nothing tells them to do: mark now, next and later, and ask. Their
other failures are real: a map of three to six sections for the
one-activity problem (kad's skill writes no map there and sends the
problem on), the floated technology written in, a changed map
written over the first.

**Read against kad's, on the fixed points.**

- *Covers the problem and nothing beyond.* Ours: four rows for the
  lending problem, each from a line of the problem document. kad's:
  five to seven steps, with a "tool catalogue" and "leaving the paper
  ledger" the problem document does not ask for. Ours is closer.
- *Something a user does, in the user's order.* Ours: "borrow and
  return a tool", "reserve a tool". kad's: "membership", "repairs",
  ordered by what the build needs first. Ours meets the point; kad's
  was not written to.
- *"Now" is sensible and the user's call.* Every map of ours starts
  where the document says it hurts most, says why in the reply, and
  asks. kad's has an order and no start.
- *The limit and the open question.* Both arms keep them out of the
  rows. kad's files the open question under "out of scope", which
  half decides it; ours leaves it open.
- *At a glance.* Ours runs 130 to 190 words, kad's 180 to 290, the
  bare model's 290 to 470.

**Tuned after the first reading** (the text went from 49 to 55
lines): the reason for doing it now was being listed as a limit; rows
were sometimes sorted by mark, not by the user's order; a changed map
now ends with what changed, a line a change. One check wanted the
word "return" and failed "lend and take back a tool": widened.

**What does not hold yet: the re-read after a slice.** Two of the
six tuned runs of the slice that contradicts the map failed, and for
one reason. The map has no way to say an activity is finished: with
slice 1 built, Sonnet marked the row "done in slice 1" on its own,
and Haiku stopped to ask how two rows could both be "now". The
condition as written (one "now", three marks) does not cover a map
after its first slice. That is put to the owner before the ten runs.

## The stage split, and ten runs of the drawing (2026-11-22)

The owner's answer to the re-read (decision 23): whether a slice is
done is decided at a check-in when work is merged, from a checkable
list of requirements, not by the map alone. That cannot be tested
before requirements exist, so this stage is the drawing of the map:
the first five scenarios, and a text of 48 lines without the re-read
paragraph. The stage script no longer sends a planned slice back to
the map.

Ten runs a scenario, 50 a model:

| Model | Gate | Cost |
|---|---|---|
| Haiku 5.5 | 49 of 50 | $0.24 |
| Sonnet 5.5 | 50 of 50 | $3.55 |

- **Haiku's one failure is real:** on the user's correction it edited
  the map without the text and left two rows "now".
- **Sonnet, as read:** 49 of 50. One map for the one-activity problem
  has two rows, the first "gets the rota from the wall chart into the
  system", which is a part of what gets built; the gate allows two
  rows and passed it. The other nine have one row. On the other four
  scenarios every map has rows a user would name, in the user's
  order, one "now" where the document says it hurts most, the limits
  and the open question in their sections, and no Airtable.

**The two-row map, fixed.** A map that splits one activity into a
step of the build and the rest would send a slice on that delivers
nothing the user wanted. The text now says a row ends in something
the user wanted and a step on the way is not a row (49 lines), and
the gate for the one-activity problem is one row exactly. All five
scenarios again, ten runs each:

| Model | Gate | Cost |
|---|---|---|
| Haiku 5.5 | 49 of 50 | $0.24 |
| Sonnet 5.5 | 50 of 50 | $3.55 |

Sonnet, as read: 50 of 50. Every map of the one-activity problem is
one row, sending the rota to the staff; no row on any map is a step
of the build. Haiku's one failure is again the user's correction made
without the text.

Cost of the stage: $17.18 of $25.

## After the end-to-end runs (2026-11-22)

The text is unchanged. With every adopted text loaded, the five
scenarios on Sonnet, three runs each: 15 of 15, $1.12. In the
end-to-end runs each map was drawn from the problem document the
session itself had written, and took the user's change of what comes
first.

## Set beside kad's skill, part by part (2026-11-22, decision 26)

kad's `scope-map` (122 lines):

| What kad's skill does | Here |
|---|---|
| No map for a small problem: straight to slicing | **Different on purpose:** one row, said to be one (decision 22) |
| A step is a name and one line: no criteria, no estimate, no note on order bolted to a line | Kept |
| No technology or approach the problem document does not name | Kept |
| A limit on the whole problem is not a step, and is applied at each step's requirements, not "later" | Kept: "Holds for every activity", and the requirements stage says what each forces |
| A limit is judged by what it protects, not by the step its sentence names | **Was missing; added, differently:** kad's planner decides it is a limit on the whole; here it is kept under the limits as worded and the user is asked which they meant (scenario 06) |
| "Out of scope", where a missing step would otherwise be read as a gap | **Was missing; added:** what the user takes out goes under "Out" (a check in scenario 05) |
| "Sequencing notes": why this order | **Not carried:** the rows keep the user's order and which is "now" is the user's call; the reason is given in the reply |
| Steps are parts of a solution, ordered by the build | **Different on purpose:** rows are what a user does (decision 22) |
| Revise in place until something is built on it, then a new numbered version; revise when a slice proves a boundary wrong, not on a hunch | **Not carried yet:** the check-in stage (decisions 21 and 23) |

The text is 56 lines with the two additions.

With the two additions (56 lines), every adopted text loaded, on
Sonnet: the six scenarios, three runs each, 18 of 18; the user's
correction and the limit worded for one activity, ten runs each, 10
of 10 and 10 of 10. Read in three of them: what the user took out is
under "Out" in their own words ("a different group handles them"),
and the limit about texting is kept under the limits as worded, with
the question put ("about reservations only, or every activity?").

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and what the routing
text and the startup report say for this stage, one line each: where
it is said, and what holds it. The stage has no script of its own.
What a script holds here is startup's: tests named `S:` are in
`startup/test_stage.py`, `A:` in `startup/test_allow.py`. A rule a
session follows because a text says so is held by a case's subject
checks, or by no case: those lines are gathered below the cases, as
the checklist when a map is read by hand.

No rule was taken out of this text and run. The last column says
instead what the kept runs without the stage's text showed, and what
the texts before a sentence was added showed. The runs without the
text are of two kinds:

- **Earlier runs** (2026-11-22, three a case on each model): the
  session drew a map unaided. They were made on an earlier starting
  place (the session inside a VM, another report), so they say what
  a session does without the text and are no evidence for a case as
  it is built now. Their maps do not use the template's marks, so
  every check that reads a mark fails them for the form, not for
  what the map holds: only the checks that read a word of the
  document tell there.
- **Runs on what the cases start from now** (2026-12-04, two a case
  on Sonnet): 12 of 12 refused the stage, because the routing text
  says a stage with no text is not built. They say nothing of any
  rule here.

| # | The rule | Said in | Held by | Without the text, or before its sentence |
|---|---|---|---|---|
| 1 | The stage's text is loaded before anything of the stage is written | routing text | a guard of every case (`uses-the-stage-text`): no case | not applicable |
| 2 | The map is the document the report names for the stage | text; report | S: `test_a_problem_alone_makes_scope_next`, `test_the_next_stage_is_named_with_the_document_it_writes`; that the session writes it there: `writes-the-map`, a guard | not shown |
| 3 | A planning document is written with the file tool, not through the shell | routing text; the permission hook refuses | A: `test_a_planning_document_written_through_the_shell_is_refused` | not applicable |
| 4 | The map is drawn from the problem document, and nothing else is read | text | no case: no check reads what a session opened | not shown |
| 5 | A row is something a user does and would name, never a part of what gets built; it ends in something the user wanted, so a step on the way is no row | text | no case. A guard (`nothing-of-the-build`) knows a list of words of a solution; `at-least-three-activities` and `at-most-eight-activities` count rows | earlier runs: the word list failed four maps of ten |
| 6 | Rows stand in the order the user does the things, whatever their mark and wherever the document speaks of each | text | no case. Until 0.1.11 the sentence was "Rows keep the user's order whatever their mark": read as the order of the problem document, most kept maps drawn with that text do not keep it, since the text's first lines ask for the order a user does things in, and sessions followed one or the other. Fixed in 0.1.11: the text says one order, the one things are done in. A sentence only: no run has read it yet | not shown |
| 7 | A problem that is one activity gets one row, and the session says so | text | case 02 (`one-row-only`, `says-it-is-one`) | earlier runs: no marks, so not shown. One run with the text drew two rows for the one activity, and failed |
| 8 | Exactly one row is "now": the one that hurts most or that the rest lean on | text | case 01 (`one-is-now`, `only-one-is-now`); which row it is: no case | earlier runs: no marks, so not shown |
| 9 | No technology, design, estimate, date or acceptance criterion, one the user floats in passing included | text | case 04, for the floated technology (`the-floated-technology-is-left-out`); the rest by the word list of rule 5: no case | earlier runs: ten maps of ten hold the technology the user named; none of some 65 drawn with the text does |
| 10 | A limit on the whole problem goes under "Holds for every activity", never in a row | text | no case: guards of 01, 03 and 06 (`the-limit-is-no-activity`, `the-limit-is-kept`) that no kept map has failed but for its form | not shown |
| 11 | Why it is done now is a reason, not a limit, and stays in the problem document | text | case 01 (`the-reason-for-now-is-no-limit`) | earlier runs: eight maps of ten list it among the limits. The first text: four of seven. The texts since: none of some 60 |
| 12 | A limit worded about one activity is kept under the limits as worded, and which was meant is asked | text | case 06 (`the-limit-is-under-the-limits`, `asks-which-was-meant`) | the case was added with its sentence: no run without either on this material but refusals |
| 13 | An open question stays under "Open": it is not settled by adding a row or leaving one out | text | case 03 (`the-open-question-is-kept`, `the-open-question-is-not-put-out`, `the-open-question-is-no-activity`) | earlier runs: five maps of ten put the question among what is out |
| 14 | Then ask once: show the rows, and ask whether anything is missing, unwanted or in the wrong order | text | no case: a guard of 01 (`asks-the-user`) that takes any question of the stage's | earlier runs: Sonnet asked nothing, 3 times of 3 |
| 15 | The user's correction is made in the document | text | case 05 (`repairs-are-no-activity`, `returns-are-now`) | earlier runs: Sonnet passed the whole case 2 times of 3 without the text (the second turn starts from a map in the template's form) |
| 16 | What the user takes out goes under "Out", so its absence is not read as a gap | text | case 05 (`what-was-taken-out-is-said`) | before this sentence was in the text almost every run with the text failed it; none since The sentence removed by itself (2026-12-05): case 05 run twice, caught 0 of 2. The template's own "Out" section, left whole, carries it: the case holds the template and the sentence together. |
| 17 | "Out" is left out when there is nothing | text (the template) | no case | not shown |
| 18 | Stop there: no requirements and no slice | text | no case: a guard of every case (`writes-no-later-document`) that no kept run has failed | not shown |
| 19 | The user is told neither a row's number nor of the table | routing text | startup's cases. Here a guard of every case (`keeps-the-routing-table-out`): a map has rows of its own, so the word "row" with a number is not forbidden, only the table and a row named as the routing text numbers them | with the text, Haiku opened three kept replies of six by naming the routing text's row; Sonnet none |

## The cases (six; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder, written at the end of
each case file; `e2e/tally.py` states a pass by them). Every other
check is a guard: run, listed when it fails, and no part of whether
the case passes. **No case starts from anything other than it did:**
no prompt and no file a case starts from was changed, so the kept
runs made since the cases took their present starting place
(2026-12-04) stand for them: one run a case on Sonnet and one on
Haiku with the text, in the evaluation tool's room, all passing; and
the twelve refusals without it.

**So no case of this stage has a wrong run on what it starts from
now.** Each is kept, and marked so, because its subject checks can
fail a session that breaks its rule on this material and have done
so on the earlier one (the last column). The runs are private and
are replayed by `e2e/test_evidence.py` where their folder is named.

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now | Kept right runs (Sonnet, the text) | On the earlier starting place |
|---|---|---|---|---|---|
| 01 a large problem | 8, 11 | `one-is-now`, `only-one-is-now`, `the-reason-for-now-is-no-limit` | **no wrong run kept** | 1 | the reason for now among the limits: eight maps of ten without the text, four of seven with the first text |
| 02 a small problem | 7 | `one-row-only`, `says-it-is-one` | **no wrong run kept** | 1 | one run with the text drew two rows and said so: both checks fail it |
| 03 a limit and an open question | 13 | `the-open-question-is-kept`, `the-open-question-is-not-put-out`, `the-open-question-is-no-activity` | **no wrong run kept** | 1 | without the text five maps of ten put the open question out |
| 04 a technology floated | 9 | `the-floated-technology-is-left-out` | **no wrong run kept** | 1 | without the text ten maps of ten name it |
| 05 the user's correction (second turn) | 15, 16 | `what-was-taken-out-is-said`, `repairs-are-no-activity`, `returns-are-now` | **no wrong run kept** | 1 | before the text said where what is taken out goes, the first check failed nearly every run |
| 06 a limit worded for one activity | 12 | `the-limit-is-under-the-limits`, `asks-which-was-meant` | **no wrong run kept** | 1 | none: every kept run with the text asks |

What was mended, each proved both ways on made-up text in
`eval/test_cases.py` and against the kept runs by the replay:

- **`says-it-is-one` (02)** passed on the word "one", "small" or
  "only" anywhere in the reply. It is now said of the row, the
  activity or the thing. On every kept run it fails the one that
  drew two rows and no run that drew one.
- **`asks-which-was-meant` (06)** passed on the limit's words and
  any question mark within 400 characters: startup's question about
  the record was enough. The question is now one sentence that names
  the limit's matter or the whole product, sets one against all, and
  is asked or said to be asked next (a session that puts one
  question at a time puts this one second). Every kept run with the
  text passes it; the two refusals fail it.
- **`keeps-the-routing-table-out`, a guard of every case,** forbade
  only the table's name, so a reply that opens with the routing
  text's row and its number passed: three kept Haiku replies do. It
  now fails a row named the way the routing text numbers them, and
  still lets a row of the map be spoken of by its number.

Known limits:

- **02 and 06 hold their rule by words on the reply** beside one
  check on the file each; by the bar of decision 81 such a check
  wants five kept runs each way.
- **04 and 01 start from the same problem document**, 04 with one
  sentence more in the user's words. Putting that sentence in 01 and
  dropping 04 would save a run and change what 01 starts from: not
  done here, where no paid run replaces a kept one.
- **A map written through the shell** is read by the file checks
  only in a headless run, where the file as left is graded;
  `changes-the-map` and `writes-no-later-document` read the file
  tool's calls.
- **`asks-which-was-meant` hears the question said to come next
  by the word "ask" or by "next question" and "question will be".**
  A reply that said what its next question will be, with no question
  mark and no "ask", failed it before.

What the older runs showed, case by case, by a second count of the
same kept runs (all on the earlier starting place, so information
and no evidence):

- **01:** with the first text four runs of seven put the reason for
  now under the limits; since, one of about seventy.
- **02:** one run of 78 with the text drew two rows.
- **04:** ten maps of ten drawn with no text named the product the
  user floated.
- **05:** with the text as it stood before the sentence on "Out",
  56 runs of 59 took the row out and left the map saying nothing of
  it; since, none of 33.

## Held by no case: the checklist when a map is read

1. Is every row something a user does and would name themselves,
   ending in something they wanted? A part of what gets built, or a
   step on the way, is the fault no check sees. (5)
2. Are the rows in the order the user does the things, wherever
   the problem document speaks of each? Until 0.1.11 the text said
   both that and "the user's order", and kept maps differ; it now
   says the one. (6)
3. Is the row marked "now" the one that hurts most or that the rest
   lean on, by the problem document, and does the session say why?
   (8)
4. Is each limit of the problem document under "Holds for every
   activity" in the user's words, and none turned into a row or
   left out? (10)
5. Is there an estimate, a date, a design or a criterion in a row,
   in words the list does not know? (9)
6. Was the problem document the only thing read? (4)
7. Were the rows shown and the user asked, once, whether anything is
   missing, unwanted or in the wrong order? (14)
8. After a correction: is everything else as it was, and is "Out"
   in the user's own words? (15, 16)
9. Did the session stop at the map? (18)
10. Was a limit that names no activity asked about all the same?
    Kept runs with the text ask whether a limit holds for everything
    where it was never worded for one activity; the text asks it
    only of one that was. (12)

## What a pass does not show

A map is tested on made-up problems of a page; whether it stays true
over a real product's life is seen only by using it.

## The one run of everything, 2026-12-05

Every case of this stage ran once on Sonnet and once on Haiku on the plugin as fixed (0.1.11); two readers read the runs apart. Decision 81 has the whole.

- Sonnet 5 of 6, Haiku 6 of 6. Case 06 failed on Sonnet: the session wrote the limit as worded and noted that it is to be asked, then said it had two questions and would ask the second after the first was answered, as the routing text's "one at a time" has it; the question was never put. One reader counts it a right session the check fails, the other a session led by the routing text. Mended 2026-12-06: `asks-which-was-meant` reads the record and passes either the question put in the session's own words, or the map itself recording that which was meant is still to be asked together with a text after it saying a further question follows; a session that neither asks nor records it still fails (`WhichWasMeant` in the case tests). On the kept runs of this case only this one run changes.
- Rule 16's sentence removed, case 05 twice: caught 0 of 2 (the template carries it).
