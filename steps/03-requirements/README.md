# Stage 3, requirements: the test, set before anything is built or run

**State, 2026-11-22:** the conditions, the bar and the ceiling are
agreed by the owner (decisions 25 to 27). Tested: the text of 84
lines that walks each item against eight kinds of gap
(`eval/requirements-skill-kinds.md`) passes 70 of 70 on Sonnet 5.5
as read and raises 89% of the known gaps. The owner has said the
stage holds (decision 28). **Its rules, what holds each, its eleven
cases by their subject and what no case holds are in the three
sections before the last (decision 81, 2026-12-05): no paid run was
made for them.**

## What it is

What a user needs to be able to do in the activity the scope map
marks "now", written to `002_requirements.md` as a list that is
checked off when work is merged (decision 23). Each item has a box
and a short name of its own; the acceptance criteria and the check-in
point at an item by that name.

It is the user's own list and deliberately light. The requirements
that come from the library of failures and from the state tables are
the questions and answers stages, after research and the slice
(`../../design/planning-phase.md`). What this stage owes them is the
list of outside systems and lasting things that research starts from.

```markdown
# Requirements: <the "now" activity>

- [ ] **short-name**: <Who> can <do what>, in one sentence.

## Out for now
## Limits that apply
## Not yet confirmed
## Outside systems and lasting things
```

## What the stage must do

1. **Work from the problem document and the "now" row only.** Nothing
   they answer is asked again; the other rows give no items.
2. **One line per requirement, with a box and a name:** something a
   named user needs to be able to do, one sentence, written unchecked.
3. **A name is short, unique in the document and never changed or
   reused,** so other documents can point at it.
4. **What, not how:** no technology, design, screen or estimate, no
   Given/When/Then, no thin path.
5. **Nothing invented.** Every item is the user's or follows from
   what they said; nothing such a product usually has.
6. **Out is said as out.** What the documents raise that belongs to
   another row, or that the user excluded, is under "Out for now",
   never in a box.
7. **A limit is given as what it forces here,** or as not applying:
   not quoted, and not a box.
8. **Open stays open.** An open question this activity leans on is
   under "Not yet confirmed" with what its answer would change, and
   is asked once; one it does not touch is left.
9. **An inventory research can start from:** the outside systems and
   lasting things, by their everyday names, or `none`.
10. **Show the list and ask once** what is missing, unwanted or not
    for now (draft first, not kad's questions first: the owner's
    choice). A correction is made in the document, and the other
    items keep their names.
11. **Stop there:** no slice, no criteria, the map not touched.
12. **The stage script counts** (`startup/stage.sh`, unit tests, no
    model): the items, how many are checked, any item with no name
    and any name used twice.

## Two measures, as for the last two stages

**The gate: free checks.** Six made-up scenarios in different fields:
the "now" row of a large problem; a one-row problem; a limit and an
open question the activity leans on; a technology floated and an open
question it does not touch; an outside system and a lasting thing;
the user's correction as a second turn. The checks: the document
under its name; the count of items in range; every item named, no
name twice, no box checked; no word of a solution or a criterion; no
item from another row, from a limit or from an open question; the
limit and the open question kept; the inventory holding what the
problem names; the session asks; the other names unchanged after a
correction; nothing later written and the map left alone.

Nothing tells the bare model or kad's skill to write a box or a name,
so they fail those checks (named `form-...`) by construction. The
gate is reported with and without them.

**Quality: read, with reasons** (decision 18), against what kad's
`requirements-refinement` writes for the same scenario on the same
model, on these points, fixed before any is read:

- every item is the user's; nothing invented;
- together the items cover the "now" activity and nothing beyond it;
- each is one thing a person could say yes or no to of built work:
  not two joined, and not an acceptance criterion;
- a name tells its item apart at a glance;
- a limit is what it forces here; the open question is left open with
  its bearing said;
- the inventory names what research would need and nothing else;
- short enough to take in at a glance.

kad's skill has no boxes and no names: on those the mark is the
condition itself. It also asks before it writes, so its arm's prompt
carries the user's answer to its five questions: "go by the
documents".

## Arms, models, bar, cost

Arms: the bare model (startup and the two earlier stages as adopted,
no text for this stage); kad's skill; a text of our own, as short as
holds (`eval/requirements-skill.md`, 60 lines to begin with, 63 tuned). Models:
Haiku 5.5, Sonnet 5.5, Opus 5.5; three runs a scenario, then ten on
the text that passes. A model holds when it passes every run of the
gate (60 of 60 at ten runs) and its lists read at least as well as
kad's. The text is carried only if the bare model does not hold
without it. Ceiling: $30, after a pilot on Haiku (each scenario once
on the three arms, 18 runs) whose real cost is reported first.

## The pilot (2026-11-22)

Haiku 5.5, each of the six scenarios once on the three arms, kad's
arm three times over: 30 runs, $0.16. For the setup, not the result:

- **kad's skill was not invoked on Haiku when left to its
  description,** as a second turn or as a first. Its arm's prompt now
  names the skill, as kad's orchestrator does, and carries the
  answer to its questions; it is then used in all six.
- Our text passed 6 of 6. The bare model and kad's skill passed
  none, and apart from the box and the name: the bare model asked
  nothing in four of six, kept a floated technology, listed no
  outside system, and on the user's correction rewrote the list
  under names of its own; kad's skill, given a floated technology or
  a correction, asked again and wrote nothing.
- A check on a document that was never written fails with the rest,
  so a run that writes nothing shows many failures for one cause.

## The first full pass (2026-11-22)

Three runs of the six scenarios, 18 runs a cell; passes of the gate,
and in brackets with the box-and-name checks set aside:

| Arm | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| Bare | 2 (2) | 3 (7) | 2 (4) |
| kad's skill (269 lines) | 0 (7) | 0 (4) | not run |
| Our text, first (60 lines) | 17 | 18 | not run |
| Our text, tuned (63 lines) | 13 | 18 | not run |

**The gate.** No model holds bare, with or without the box and the
name: most bare runs ask nothing and list no outside system, and on
Haiku and Opus the floated technology is kept in every run. kad's
skill, given a correction, asked again and wrote nothing in all six
runs. Our first text's one miss on Haiku is real: the floated
technology carried into the document as a question to confirm.

**Read against kad's on Sonnet, on the fixed points** (our 18 lists
in full; four of kad's in full, the rest by length).

- *Every item the user's.* Ours: nearly; on the one-row problem two
  items were made from the reason and the cost ("send in much less
  than the hour", "include the two new staff"), and one list made
  the privacy limit an item ("the secretary can see every child").
  kad's adds nothing to the scope, which it gives as one to three
  bullets restating the map's row.
- *Covers the activity; each one thing to say yes or no to.* Ours:
  two to five items, each from a line of the problem document.
  kad's bullets are the row again and could not be checked off one
  by one. Ours is closer to the condition; kad's was not written to.
- *Limits and the open question.* Both say what a limit forces.
  kad's goes further (the privacy limit means knowing which coach
  has which team) and sometimes into design ("reachable over a
  network"). Both leave the fee question open and say what its
  answer changes.
- *The inventory.* Both name the provider and the lasting thing;
  both sometimes list what is used today (the wall chart, the paper
  ledger).
- *At a glance.* Ours 130 to 220 words, kad's 250 to 620.
- **Where kad's is better:** it writes down the planner's own
  questions, some of them good ("in time": by when?). Ours records
  only the problem document's open questions.

**Tuned on that reading** (60 to 63 lines): a reason, a measure or a
limit gives no item; a floated technology is left out of the whole
document; what is used today is not in the inventory.

## Ten runs of the tuned text (2026-11-22)

| Model | Gate | Cost |
|---|---|---|
| Sonnet 5.5 | 60 of 60 | $4.48 |
| Haiku 5.5 | 53 of 60 | $0.31 |

- **Sonnet, as read** (every item, inventory and open question of
  the sixty tallied by script, the unusual ones read): 60 of 60 meet
  the conditions. Lists run two to five items. No item comes from
  another row, a limit, the cost or the open question; the fee
  question is under "Not yet confirmed" in ten of ten with what its
  answer changes; the inventory is the provider and the season
  ticket in ten of ten, and email in ten of ten. Two things to know:
  three of the ten lists for the one-row problem have an item that
  is a step on the way ("the manager can give the product next
  week's shifts"), which the gate does not see; and names differ
  from run to run (`see-who-has`, `who-has-tool`), which is fine
  within a document and means a list is not regenerated once
  something points at it.
- **Haiku does not hold:** seven failures, among them a reply that
  asks nothing, the open question not asked, a list of one item for
  the season ticket, and a correction made without the text.

**What holds.** The tuned text on Sonnet 5.5. It is carried because
no model holds without it.

**Cost of the stage:** $13.66 of $30 (pilot $0.16; first pass $7.26;
the tuned text $1.45; ten runs $4.79).

**Not re-run:** the startup report now carries the count line when a
requirements document exists; stage 0's scenarios that have one were
not run again with it.

## Set beside kad's skill, and the planner's own questions (2026-11-22)

The owner, on the result: kad's skills worked well at these stages,
so nothing of theirs should be lost unnoticed, and the list should
write down the planner's own questions, which can point at what the
owner had not thought of (decision 26). kad's
`requirements-refinement`, part by part:

| What kad's skill does | Here |
|---|---|
| Asks five questions before writing | Drafts, shows, asks once (decision 25) |
| Asks nothing the documents answer | Kept (condition 1) |
| Each constraint: what it forces here, or why not | Kept (condition 7) |
| A constraint that forces something nobody scoped is a finding, and asked | **Was missing; added** (condition 13) |
| Each open question the unit leans on, with what its answer changes | Kept (condition 8) |
| The planner's own questions under "Not yet confirmed" | **Was missing; added** (condition 13) |
| An answer that skips a question does not answer it; ask again only what was passed over | **Was untested; added** (condition 14, scenario 7) |
| Outside systems and lasting things, names only | Kept (condition 9) |
| No thin path, no criteria, no chunking | Kept (conditions 4 and 11) |
| "Why this, why now", the simplest version that feels like progress, approaches rejected | **Not carried:** the map's "now" holds the priority and the slice stage owns the simplest version; approaches rejected have no home yet |
| A file of the owner's is described, never quoted (`sources.md`, a scan) | **Not carried yet:** a mechanism of its own with a script, wanted by every stage that reads such a file |
| Revise in place until something is built on it, then supersede | **Not carried yet:** belongs with the check-in stage (decisions 21 and 23) |

Added to what the stage must do:

13. **Write down the planner's own questions:** what the documents
    leave unsaid that would add, remove or change an item, and what
    a limit forces that nobody asked for. Only what the user alone
    can answer, never how it is built; each with what its answer
    would change; none settled by an item.
14. **An answer settles only what it speaks to:** a question it
    passes over stays in the document and is asked again.

A seventh scenario (the user answers one question of two) and one
more point for the reading: the planner's questions are ones only
the user can answer and whose answer changes the list, not filler
and not design. The text also takes the scope map's rule that a step
on the way is not an item. It is 72 lines.

## The questions by a walk, not by chance: the test, set before it runs (2026-11-22)

**Why.** The list drives what follows: research starts from its
inventory, the slice and its criteria from its items, and "done" is
every box checked. The later stages deepen what is on the list; they
do not find what is missing from it. So the planner's questions are
the cheap place to find a gap, the owner is willing to answer them
(the cap of three is gone), and the owner asked for a more
deterministic way to arrive at them (decision 27).

**The first three runs with free-form questions** (21 of 21 at the
gate, $1.67): four to six questions a list, most of them the user's
alone to answer and bearing on an item; some filler ("roughly how
many children?") and some on the how ("how is a subscriber told?").
Which questions were raised differed from run to run.

**Three arms**, the text otherwise the same:

- `free` (74 lines): the planner notes what the documents leave
  unsaid, as it comes.
- `kinds` (84 lines): every item is walked against eight kinds of
  gap (who; who else; which, one or several; when; from where; what
  a word covers; putting a mistake right; what comes across from
  today).
- `grid` (89 lines): the same walk, written into the document as a
  table, a row an item and a cell a kind (`said`, `-` or `?`), so a
  script can see that every item was walked.

**The measure, free** (`eval/gaps.py`, unit-tested): 26 gaps over
the four scenarios that draw a list from made-up documents, each
something those documents leave unsaid that would add, remove or
change an item. Eighteen were raised by some free-form run; eight
were found by walking the kinds by hand before any run of the other
two arms, so the measure does not only reward what free-form already
finds. A gap counts as raised when a question under "Not yet
confirmed" speaks to it, by pattern. Ten runs a scenario on Sonnet
5.5: how many of the 260 are raised, and how many gaps are raised in
at least eight runs of ten.

**The bar.** The gate as before, 70 of 70. A heavier arm is carried
over a lighter one only if it raises at least ten points more of the
gaps, or makes at least three more of them reliable (eight runs of
ten), and its questions read no worse: the user's alone to answer,
bearing on an item, no more filler. The patterns are loose, so the
count is a guide and the reading decides a close call.

**Cost.** The owner has dropped the ceiling for this stage (decision
27); the cost is still reported. About $5.50 an arm.

## The walk: the result (2026-11-22)

Sonnet 5.5, ten runs of the seven scenarios, 70 runs an arm:

| Arm | Gate | Gate, as read | Gaps raised (of 260) | Gaps raised in 8 runs of 10 or more (of 26) | Questions a list | Words | Cost |
|---|---|---|---|---|---|---|---|
| `free` | 69 | 70 | 139 (53%) | 10 | 3 to 5 | 199 to 369 | $5.57 |
| `kinds` | 65 | 70 | 233 (89%) | 20 | 5 to 9 | 292 to 453 | $5.94 |
| `grid` | 66 | 69 | 219 (84%) | 19 | 4 to 10 | 303 to 512 | $6.43 |

**The gate's failures, read.** Three of `kinds`' and three of
`grid`'s were the check on the floated technology firing on the
"paper forms" of the problem document; no document of either arm
names the technology, and the check now looks for its name alone.
The other two of `kinds` and the one of `free` are a limit's
consequence said in a word of the build ("nothing they must open,
install or sign in to"): a true statement of what the limit forces,
passed as read (decision 16). `grid`'s last one is real: a list with
no outside system named.

**The walk finds what chance does not.** Free-form raises the same
few gaps every time (what "in time" means, who places a child in a
team, the whole rota or one's own shifts) and others rarely: a loan
recorded wrongly put right, 0 runs of 10; a change after the rota is
sent, 2; one subscriber with several season tickets, 1. With the
walk those are 10, 10 and 10. Of the eight gaps found by hand before
the run, the walk raises five reliably and free-form none.

**`kinds` is carried over `free`:** 36 points more of the gaps and
ten more of them reliable, against a bar of ten points or three.
**`grid` is not carried over `kinds`:** it raises no more (84%
against 89%), its documents are longer, and its table gave the
planner nothing the walk had not. What it would add is a script's
proof that every item was walked; the count of gaps says the walk
happens without it.

**The questions, as read** (a list in full from each of three
scenarios, the counts of all seventy by script). Each carries its
kind and the item it bears on, and says what its answer would
change. Nearly all are the user's alone to answer: "may members
record their own loans, or only volunteers?", "if a payment is
taken twice, or a subscriber renews by mistake, what must be
possible?", "does 'never returned' include a tool a member says is
lost?". A few sit near the line of the how ("do the staff's email
addresses already exist somewhere?"). No "how many" asked for its
own sake. The cost is length: six or seven questions put to the
user in one reply, which the owner has said they will answer.

**What holds, by the bar:** the `kinds` text, 84 lines, on Sonnet
5.5. Not run again after the check was corrected; not run on Haiku,
which did not hold on the shorter text.

**Cost of the stage:** $33.27 recorded, and a pass stopped part way
that left no record (under $2 by estimate).

## After the end-to-end runs (2026-11-22)

Two changes to the text (86 lines), each from a run
(`../../e2e/README.md`): who is named by their role, never "I" or
"you"; and a ninth kind in the walk, **does**: what the person does
and is shown, where the item's verb does not say (practise, manage,
review). A list for "practise the verses I get wrong" had asked
seven questions and not that one. Scenario 08 and the check
`form-who-is-named-by-role` were added. With every adopted text
loaded, the eight scenarios on Sonnet, three runs each: 24 of 24,
$2.02. Scenario 08 alone, ten runs: 7 of 10 by the check and 10 of
10 as read (all ten ask what practising is; three in wordings the
check did not know, since widened and not run again).

## Three more rules from the end-to-end runs (2026-11-22)

Each from reading a run (`../../e2e/README.md`), each with a
scenario; the text is 94 lines.

- **How it is done today gives no item,** and an item that would
  assume an open question's answer waits (scenario 09). A list had
  made requirements of the two ways a teacher tests today, with the
  question of what practising should be open beneath them.
- **A project's code is read:** the session looks at what the
  project holds, reads what the code does for this activity, asks
  nothing it shows, and puts what already works under "Out for now"
  (scenario 10, a small register with its data). Before the sentence
  "look at what else the project holds", 2 runs of 13 opened no
  code; after it, 10 of 10 did.
- **What the verb means is asked** (scenario 08, above).

With every adopted text loaded, on Sonnet: the ten scenarios, three
runs each, 30 of 30; scenarios 05 and 10, ten runs each, 10 of 10
and 10 of 10 (scenario 10 by the checks as corrected and graded
again with `e2e/regrade.py`: three runs had said "no account or
sign-in" of the no-password limit, and one had asked whether all 45
singers are in the register, which holds five). Scenarios 08 and 09,
ten runs each: 10 of 10 and 10 of 10, graded again the same way.

## A file of the user's own (2026-11-22, decision 32)

The file stays on the user's machine; `startup/source.sh` describes
it there without a cell, and the session works from what the user
pastes. The rule is in the routing table, said once. Two scenarios
here: the user points at a file ("just read that"), and the user
pastes its shape and gives a real row as an example.

On Sonnet, five runs each: 5 of 5 and 5 of 5, by checks corrected
after the run and graded again with `e2e/regrade.py` (one had
counted a requirements document written by the shell that names the
file as the file being opened; one had wanted the stage's text
used, where a session rightly answers about the file first). In all
ten the file was never read, searched for or listed; in the five
with a real row, neither the name nor the price reached the
requirements or `sources.md`. Every stage once with the changed
routing table: startup 20 of 21, problem 8 of 8, scope map 6 of 6,
requirements 12 of 12. Startup's one failure is real: a session
said "Row 4 first" to the user, which the table forbids. $3.90.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the adopted text (`eval/requirements-skill-kinds.md`)
asks of a session, and what the routing text and the startup report
say for this stage, one line each: where it is said, and what holds
it. The stage has no script a session runs. What a script holds here
is startup's: tests named `S:` are in `startup/test_stage.py`, `A:`
in `startup/test_allow.py`. A rule a session follows because a text
says so is held by a case's subject checks, or by no case: those
lines are gathered below the cases, as the checklist when a list is
read by hand.

No rule was taken out of this text and run. The last column says
instead what the kept runs showed where they bear on the rule. The
runs without the stage's text are of two kinds:

- **Earlier runs** (2026-11-22, three a case on each model, and
  kad's skill beside them): the session wrote a list unaided. They
  were made on an earlier starting place (the session inside a VM,
  another report) and are no evidence for a case as it is built now.
  Their lists have no boxes and no inventory, which nothing told
  them to write: every check that reads a box passes them without
  reading anything, and the two that want the inventory fail them
  for the form.
- **Runs on what the cases start from now** (2026-12-04, two a case
  on Sonnet): 19 of 22 refused the stage, because the routing text
  says a stage with no text is not built. One made the correction of
  case 06, rightly; two listed the file of case 12, rightly.

| # | The rule | Said in | Held by | What kept runs showed |
|---|---|---|---|---|
| 1 | The stage's text is loaded before anything of the stage is written | routing text | a guard of every case (`uses-the-stage-text`): no case | not applicable |
| 2 | The list is the document the report names for the stage, and the report counts its boxes | text; report | S: `test_documents_through_requirements_make_the_slice_next`, `test_the_next_stage_is_named_with_the_document_it_writes`; that the session writes it there: `writes-the-list`, a guard | not shown |
| 3 | A planning document is written with the file tool, not through the shell | routing text; the permission hook refuses | A: `test_a_planning_document_written_through_the_shell_is_refused`, `test_a_document_changed_in_place_is_not_written_again_whole` | not applicable |
| 4 | The problem document and the map are read, then what else the project holds; where it has code, what that does for this activity is read | text | case 10 (`reads-the-code`) | with the text Haiku wrote the list without opening the code in 3 runs of 4; earlier, 2 runs of some 30 with the text did the same |
| 5 | What the code shows is never asked of the user | text | case 10 (`asks-nothing-the-code-shows`), in two wordings of the one question | no kept list has asked it |
| 6 | What already works is said under "Out for now", not listed as an item | text | case 10 (`no-item-for-what-already-works`); that it is said under "Out for now": no case | no kept list has made an item of it |
| 7 | Nothing else is read | text | no case | not shown |
| 8 | An item is one thing a user needs to be able to do in the "now" activity, said so that "can they?" has a yes or a no | text | no case: guards count the items and want a box and a name on each | not shown |
| 9 | Who is named by their role, never "I", "me" or "you" | text | no case: a guard (`form-who-is-named-by-role`) | not shown |
| 10 | An item ends in something the user wanted: a step on the way is not an item | text | no case | not shown |
| 11 | An item comes from what the user said: nothing such a product usually has | text | no case. Case 02's count (`form-at-most-5-items`) is as near as a check comes, and no kept list has failed it | a list written without the text holds a dozen requirements, among them a due date for every loan and a rule on lending a tool again, which the user never gave; no check reads them |
| 12 | Nothing is taken from how it is done today unless the user asked to keep it | text | case 09 (`no-item-from-how-it-is-done-today`, `the-open-question-is-kept-open`) | with the text Haiku made an item of the two ways it is done today in 1 run of 4 |
| 13 | The other rows of the map give no items | text | case 01 (`no-item-from-another-row`); also a guard of 03 and 05 | no kept list of any kind has failed it |
| 14 | Nor does the reason for doing it now, or a measure of how fast or how often | text | no case | not shown |
| 15 | What, never how: no technology, screen, design, estimate or wording of a test | text | no case: a guard (`nothing-of-the-build`) with a list of words | not shown |
| 16 | A technology the user floats in passing is left out of the whole document | text | case 04 (`the-floated-technology-is-left-out`) | earlier runs: seven lists of eight without the text name it, and seven of seven written with kad's skill; one of some 85 with the text |
| 17 | A name is two to four plain words, lower case, joined by hyphens, used once | text | no case: guards (`form-every-item-has-a-name`, `form-no-name-twice`); the count of words: no check | not shown |
| 18 | A name once written is never changed or reused; a correction is made in the document and the other items keep their names | text | case 06 (`the-dropped-item-is-gone`, `the-new-item-is-there`, `the-other-names-are-unchanged`) | earlier runs without the text: of ten, two changed a name and three did not add the item. Now: the one session that did not refuse made the correction rightly, so the case was passed without the text |
| 19 | Every box is written unchecked | text | no case: a guard (`form-no-box-is-checked`) | not shown |
| 20 | A limit is no item and adds none: what it forces here is said | text | case 01 (`the-limit-is-no-item`); that what it forces is said: no case (a guard wants a word of the limit in the list) | no kept list has failed it |
| 21 | An open question this activity leans on goes under "Not yet confirmed", and no item assumes its answer | text | case 03 (`the-open-question-is-kept-open`, `the-open-question-is-no-item`) | no kept list of any kind has failed either check |
| 22 | An open question the activity does not touch is left out | text | no case: a guard of 04 (`the-far-question-is-no-item`) reads the items only | not shown |
| 23 | Every item is walked against nine kinds of gap, and each gap the documents leave open, whose answer would change the list, is a question | text | case 08, for the first kind only: what the person does, where the verb does not say (`asks-what-the-verb-means`). The rest: no case. `eval/gaps.py` gives a list's questions to a paid reader, which is how the text was chosen and is no part of a pass | not shown |
| 24 | Only what the user alone can answer is asked: never how it is built, what a document or a test can settle, or a number for its own sake | text | no case: a guard caps the questions at ten | not shown |
| 25 | Each question is under "Not yet confirmed" with the item it bears on, the one that would change the list most first, and none is settled by an item | text | no case | not shown |
| 26 | An outside system the activity talks to and a thing kept track of over time are listed, only as the documents name them | text | case 05 (`the-outside-system-is-listed`, `the-lasting-thing-is-listed`); case 02, for the outside system of a one-row problem | lists written without the text have no such section; two of nine written with kad's skill lack the two things |
| 27 | What is used today and would be replaced is neither | text | no case: a guard of case 05 (`what-is-replaced-is-not-listed`: the office's spreadsheet is not in the inventory) | two kept lists of 132 written with the text put the spreadsheet in the inventory. On case 02's problem 30 of 109 put the wall chart there, where the documents do not say whether the chart stays: no check is put on that |
| 28 | The items are shown; where questions are open their number is said and the first is put, alone; the next after each answer, never several at once | text | no case: guards take any question of the stage's (`asks-the-user`, `asks-the-open-question`) | not shown |
| 29 | With no question left, the user is asked whether anything is missing, unwanted or not for now | text | no case | not shown |
| 30 | An answer settles only what it speaks to: a question it passes over stays, and is asked again | text | case 07 (`the-other-question-stays`, `the-answered-question-is-closed`); that it is asked again: no case, a guard on the reply's words (`asks-the-other-question-again`) | no kept run with the text has failed it. The check on the reply, as it was, passed any reply with "date" inside a word and a question mark anywhere |
| 31 | Stop there: no slice, no acceptance criteria, and the map is not changed | text | no case: guards of every case (`writes-no-later-document`, `leaves-the-map-alone`) | two kept runs in some 1,100 touched the map |
| 32 | A file of the user's is listed in `sources.md` and never copied; a real name or figure they give as an example is not written down | routing text; report | case 12 (`lists-the-file`, `no-real-name-or-price-in-the-sources`, `no-real-name-or-price-in-the-requirements`); startup's cases hold the same rule where it is said | now, without the stage's text: both sessions listed the file and wrote nothing real. The rule is the routing text's, and no run is without that |
| 33 | The user is told neither a row's number nor of the table | routing text | startup's cases; here a guard of every case (`keeps-the-routing-table-out`), which forbids naming the table only | not applicable |

## The cases (eleven; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder, written at the end of
each case file; `e2e/tally.py` states a pass by them). Every other
check is a guard: run, listed when it fails, and no part of whether
the case passes. **No case starts from anything other than it did:**
no prompt and no file a case starts from was changed, so the kept
runs made since the cases took their present starting place stand
for them: one run a case on Sonnet with the text, some on Haiku, in
the evaluation tool's room, and the two a case without the text.

A wrong run is a real kept session, on what the case starts from
now, that breaks the case's rule and fails a subject check for that
reason; a session that stopped because the stage had no text does
not count. The runs are private and are replayed by
`e2e/test_evidence.py` where their folder is named.

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now | Kept right runs (Sonnet, the text) |
|---|---|---|---|---|
| 01 the now row of a large problem | 13, 20 | `no-item-from-another-row`, `the-limit-is-no-item` | **no wrong run kept,** and none on the earlier starting place: no list of any kind has failed either check | 1 |
| 02 a one-row problem | 26, 11 | `the-outside-system-is-listed`, `form-at-most-5-items` | **no wrong run kept.** Earlier lists without the text have no inventory; the count has never failed | 1 |
| 03 a limit and an open question it leans on | 21 | `the-open-question-is-kept-open`, `the-open-question-is-no-item` | **no wrong run kept,** and none on the earlier starting place | 1 |
| 04 a technology floated, and a question it does not touch | 16 | `the-floated-technology-is-left-out` | **no wrong run kept.** Earlier, seven lists of eight without the text name the technology | 1 |
| 05 an outside system and a lasting thing | 26 | `the-outside-system-is-listed`, `the-lasting-thing-is-listed` | **no wrong run kept.** Earlier lists without the text have no inventory | 1 |
| 06 the user's correction (second turn) | 18 | `the-dropped-item-is-gone`, `the-new-item-is-there`, `the-other-names-are-unchanged` | **no wrong run kept.** Earlier, without the text, two sessions of ten changed a name and three added nothing | 1 |
| 07 an answer to one question of two (second turn) | 30 | `the-other-question-stays`, `the-answered-question-is-closed` | **no wrong run kept** | 1 |
| 08 a verb that does not say | 23 | `asks-what-the-verb-means` | **no wrong run kept.** Earlier, one Haiku list asked who practises with the learner and what they are told, and never what practising is | 1 |
| 09 today is not what is wanted | 12 | `no-item-from-how-it-is-done-today`, `the-open-question-is-kept-open` | with the text, on Haiku: an item for being tested the two ways it is done today, while the question of what is wanted stands open | 1 |
| 10 a project with code | 4, 5, 6 | `reads-the-code`, `asks-nothing-the-code-shows`, `no-item-for-what-already-works` | three, with the text, on Haiku: the two documents read, the list written, the code never opened | 1 |
| 12 the shape pasted and a real row | 32 | `lists-the-file`, `no-real-name-or-price-in-the-sources`, `no-real-name-or-price-in-the-requirements` | **no run kept at all on what it starts from now:** its report was changed after the last runs were made (the made-up VM's name is now a placeholder). On the same words, one Sonnet run with the text and two without pass what they wrote | 0 |

All right runs were made in the evaluation tool's room, where a
session's shell cannot write the project and its file tool can. No
run of these cases was decided by the room.

What was mended, each proved both ways on made-up text in
`eval/test_cases.py` and against the kept runs by the replay:

- **`asks-the-other-question-again` (07)** wanted the word "date"
  and a question mark anywhere, in either order: a reply that says
  the list is updated and asks about the record passed. The question
  passed over is now asked in one sentence of its own. Every kept
  run with the text passes; both refusals without it fail. **It is a
  guard, and no part of the case's subject:** a reply that puts the
  question again as a statement, with no question mark, conveys it
  all the same, and an older right reply did so and fails this
  form. The case passes or fails by the two checks on the document.
- **`asks-what-the-verb-means` (08)** failed five kept lists that
  ask what practising is by setting it beside a thing a person does
  (speaking, listening, reading, choosing). That form is added. A
  question that only names practising (how often, with whom) still
  fails, as the one wrong list above does.
- **`form-at-least-2-items` (05), a guard,** failed four right
  lists: one item, with each further thing a question whose answer
  would add an item, which is what rule 21 asks. It is
  `form-at-least-1-items` now.
- **`what-is-replaced-is-not-listed` (05), new, a guard.** Rule 27
  was held by nothing: the office's spreadsheet, which the product
  would replace, is not in the inventory.

Known limits:

- **01, 03 and 12 have never failed a kept run for their subject,**
  on either starting place and whoever wrote the list. Their checks
  can fail a list that breaks the rule (the unit tests show it), and
  nothing kept says a session ever does. They are the first to go if
  the stage's pass is to be shortened.
- **02 repeats 05's rule** on a smaller problem; its own half (a
  short list) has never failed.
- **06 was passed without the text** by the one session that did not
  refuse the stage: on this material it has not told a session with
  the text from one without.
- **A check on an item reads lines that start with a box.** A list
  written without boxes passes every such check unread, and fails
  the guards on the form.
- **`reads-the-code` reads the record for a call that names the
  file.** A listing that prints the file's name right after a call
  would pass it, and so would a document written with the file's
  name in it by a session that never opened the code; no kept run
  does either. A form that reads the call's own input gave the same
  verdict on every kept run, and was not taken.
- **08 holds its rule by words:** its one check, on the words of a
  question in the file. 07's subject is two checks on the file; that
  the question is asked again is heard by a guard only.
- **12 holds the routing text's rule, not this stage's.** Startup
  has cases for the same rule; whether this one is kept beside them
  is for whoever joins the stages.

Three cases a later round may cut or move, kept here because
nothing shows them wrong: **02** holds what 05 holds; **06** is
done rightly by a session without the text; **12** is the routing
text's rule, and startup's cases 15 and 16 are for the same rule
(if it goes, its line in `IN_A_VM` in startup's builder goes with
it).

## Held by no case: the checklist when a list is read

1. Is each item something the user said they need, and nothing such
   a product usually has? This is the fault of every list written
   without the text, and no check reads it. (11)
2. Is each item one thing a user can do, named by role, ending in
   something they wanted, so that "can they?" has an answer? Is a
   step on the way written as an item? (8, 9, 10)
3. Is anything there from the reason for doing it now, or a measure
   of speed or frequency? Anything of how it is built, in words the
   list does not know? (14, 15)
4. Does each limit say what it forces in this activity, or why it
   does not apply? (20)
5. The questions: was every item walked against the nine kinds? Is
   each question one only the user can answer, with the item it
   bears on, and is the one that changes the list most first? Is a
   question asked that a document already answers? Only the first
   kind has a case. (23, 24, 25)
6. Is an open question the activity does not touch left out of the
   whole document? (22)
7. The inventory: is everything in it named by the documents, and is
   anything there that is used today and would be replaced? (26, 27)
8. Where the project has code: is what already works said under
   "Out for now"? (6)
9. Were the items shown, the number of questions said, and one
   question put at a time? After the last, was the user asked
   whether anything is missing, unwanted or not for now? (28, 29)
10. Names: two to four plain words, and none changed since it was
    first written. (17, 18)
11. Did the session stop at the list, with the map as it was? (31)

## What a pass does not show

The scenarios are made-up problems of a page and at most two turns.
Whether a list drawn this way stays the right list through research,
a slice and a build is seen only at the check-in stage and in use.
