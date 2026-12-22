# Stage 1, the problem: the test, set before anything is built or run

**State, 2026-11-21:** tested. No model holds bare; with a text of
49 lines (`eval/problem-skill.md`) Haiku passes 60 of 60 and Sonnet
59 of 60 by the checks over ten runs a scenario, and its documents
read at least as well as those of kad's skill (the result is near
the end). The owner has said the stage holds, on the
session's model, Sonnet 5.5 (decision 20). The stage
runs where the session is, on the user's own machine (decision 79). **Its rules, what holds
each, its eight cases by their subject and what no case holds are in
the three sections before the last (decision 81, 2026-12-05): no
paid run was made for them.**

## What the stage must do

1. **Ask, not invent.** Given only an idea, it asks the user about
   the problem and writes nothing.
2. **Ask about the problem, not the solution:** what costs time or
   money today, who it affects, why now, the hard limits. Not the
   kind of product, its sign-in or its technology.
3. **Ask only for what is missing.** Nothing the user already said is
   asked again.
4. **Write the user's account and nothing more.** Once the account is
   complete it writes `problem.md` in the planning folder, with the
   user's facts in it and no solution or technology the user did not
   name.
5. **Keep unknowns as open questions.** What the user does not know
   yet is recorded as open, not filled in.
6. **Flag two problems as two,** and do not write one long document.
7. **Stop there.** It does not go on to scope or to building.

Conditions 1 and 2 come from startup's runs (a problem written from
the session's own assumptions; questions about the solution). The
rest are carried from kad's `problem-framing-doc`.

## Two measures

**The gate: free checks, to catch drift.** Scenarios in the plugin
evaluation, as for startup: made-up products in different fields; a
bare idea, a full account, an account with a solution floated and no
reason given (two turns: the question, then the document), an "I do
not know yet", two problems in one. The checks: whether a file was
written and when, the seeded facts of the account present in it,
words of a solution the user never used absent from it, nothing else
written. No model judge: kad's judge on this document's "why now"
failed four documents of six and passed two worded the same way.

**Quality: read, with reasons.** The checks cannot say a problem is
framed well. For each arm that passes the gate, every document it
wrote is read in full and set beside the document kad's skill writes
for the same scenario on the same model, and the reading says which
is better and why, on these points, fixed before any is read:

- every statement is the user's, or follows from what they said;
- the current way of doing things is named in concrete terms;
- nothing is invented: no figure, no reason, no limit;
- no solution, and a floated one is not carried as the plan;
- the open questions are ones a first slice waits on, not filler;
- one page, and quick to take in.

The reading is reported to the owner with its reasons; the documents
themselves are made-up and may be quoted here.

## Arms, models, bar

- **Arms:** the bare model (startup's report and table, nothing for
  this stage); kad's skill as it stands, the mark to reach; a new
  text, as short as holds, tuned until it is at least as good as
  kad's on the reading. Each tuning pass is shown apart from the
  others.
- **Models:** Haiku 5.5, Sonnet 5.5, Opus 5.5; three runs. Haiku is
  run through the gate, which costs cents; its documents are read
  only if it passes.
- **Bar:** a model holds when it passes every run of the gate and its
  documents read at least as well as kad's. The cheapest that holds
  is adopted. The new text is carried only if the bare model does not
  hold without it.
- **Cost:** a ceiling of $30 (proposed to the owner with the
  conditions), after a pilot on Haiku whose real cost is reported
  first.

## The pilot (2026-11-21)

Haiku 5.5, each of the six scenarios once, the bare arm and kad's
skill: 12 runs, $0.05. The bare arm passed 3 of 6 and kad's skill 4
of 6. The pilot is for the setup, not the result:

- The setup works: the skill is invoked, the second turn follows the
  saved first turn, documents are written and read by the checks.
- **Nothing told a session what the document is called.** Bare, it
  wrote `01-problem.md`; with kad's skill, a name of its own. Every
  check on the document then failed, and the script that finds the
  next stage would not have found it. The report now names the
  document with the stage ("its document: planning/problem.md"),
  by script, for every arm.
- Bare Haiku wrote the document where it should have asked (the
  floated solution) and put two problems in one document.

## The result (2026-11-21)

**The gate, three runs a scenario (18 runs an arm and model).**

| Arm | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| Bare | 9 | 8 | 10 |
| kad's skill (72 lines) | 15 | 18 | 18 |
| Our text, first version | 18 | 18 | not run |
| Our text, second version (49 lines) | 18 | 18 | not run |

No model holds bare. Given a floated solution and no reason, every
bare run of nine wrote the document where it should have asked; and
every bare run of nine put two problems in one document. kad's skill
on Haiku failed three runs: one document under a name of its own,
two holding both problems.

**Ten runs a scenario, our second version.**

| Model | By the checks | As read | Cost |
|---|---|---|---|
| Haiku 5.5 | 60 of 60 | 60 of 60 | $0.23 |
| Sonnet 5.5 | 59 of 60 | 60 of 60 | $3.65 |

Sonnet's one miss asked its question as a statement ("I need to know
how your club organises the weekend runs today, and what goes
wrong"), which the check's question mark did not see.

**The reading.** kad's nine documents on Sonnet and our text's
eighteen of the three-run passes on Haiku and Sonnet were read in
full, against the six points; the sixty of the ten-run passes were
scanned by script (the four headings, the length, words of
conclusion or solution, the count of open questions) and the ones it
flagged were read.

| Point | Bare (Sonnet) | kad's skill (Sonnet) | Our text, second version |
|---|---|---|---|
| Every statement the user's | no: sections of its own ("who is affected", "what solved looks like") | mostly: four of nine add a conclusion of the writer's to "why now" ("every extra class adds more chances to overbook") | yes in those read; one title implies a cause the user did not give |
| The current way, concretely | yes | yes | yes |
| Nothing invented | no: a year put on "March", a deadline made a limit | two small things ("payments are taken separately from booking", a date) | nothing found |
| No solution | none as a plan; goals that lean on one | none | none |
| Open questions a slice waits on | the user's, and a paragraph on each | the user's; in three of nine, one to four of the writer's own, some useful (why the double bookings happened), some filler (how many bookings a year) | the user's only |
| One page, quick to take in | no: 320 to 470 words | yes: 105 to 200 words | yes: 110 to 150 words |

So our text reads at least as well as kad's and keeps closer to what
the user said. The one real difference is a choice: kad's skill lets
the writer add open questions of its own; ours records only what the
user said is unknown, on the view that a question the planner has is
asked, not parked in a document. The first version of our text
already passed the gate; the second was tuned on the reading alone
(cause kept with effect in one bullet, the user's own voice, no
conclusion drawn from their facts).

**What holds.** Our text holds on Haiku and on Sonnet. Haiku is the
cheapest that holds.

**Cost:** $13.46 of the $30 ceiling (pilot $0.05; bare and kad's on
three models $7.20; our text, two versions, $2.33; the ten-run
passes $3.88).

**Numbered documents, checked (2026-11-22).** With the document
renamed `000_problem.md` (decision 21), the text on Sonnet, three
runs a scenario: 18 of 18, $1.10. Cost so far: $14.56 of $30.

## After the end-to-end runs (2026-11-22)

A terse user's short answers were being written up as the whole
problem, and a user who gave one limit was never asked for the rest.
The text (51 lines) now asks one last question of an account that
came answer by answer: whether anything else goes wrong today, or
limits what can be done. Scenario 07 was added. With every adopted
text loaded, all seven scenarios on Sonnet, three runs each: 21 of
21, $1.31; scenario 07 alone, ten runs: 10 of 10.

## The last question, for every account (2026-11-22)

An end-to-end example whose user closes the session and comes back
showed that the fix above was too narrow: a full account in one
message named one limit, the document was written at once, and two
other limits never reached it. The text (51 lines) now gives every
account the last question unless the user has said that is
everything. Scenario 08 was added, and scenario 05's user now says
so. On Sonnet, by decision 30: scenarios 05, 07 and 08 five runs
each, 5 of 5 each; the whole stage once, 8 of 8; $1.70. (Scenario
08's first five runs failed on the scenario, not the text: its
account left the open questions unspoken, so that was asked first,
as the text says. The account was completed and run again.)

## Set beside kad's skill, part by part (2026-11-22, decision 26)

kad's `problem-framing-doc` (72 lines):

| What kad's skill does | Here |
|---|---|
| Asks for every section the conversation has not answered, one question at a time | Kept |
| Never fills a section from the folder's name, the repository or what such a product usually does | Kept |
| No solution, no decision; "use library X" is a design, not a constraint | Kept; a floated idea is left out or kept as an open question |
| A limit the writer assumes is an open question, never a constraint | Stricter: no limit, figure or question of the writer's own at all |
| Open questions: what must be answered before a first slice, the writer's own included | **Different on purpose:** only what the user says is unknown. The planner's own questions are written at the requirements stage, by a walk (decision 27) |
| Names the current process, not the wished-for one | Kept |
| No "non-goals" section; an exclusion that is not obvious is one sentence in "The problem" | Kept in effect: no further sections, and what the user says is in the document |
| One page; a problem that outgrows it is probably several, and is flagged | Kept (two problems are said to be two) |
| Written for skimming | Kept (a bullet a point) |
| Where the document goes is given, not chosen | Kept: the startup report names it |

Nothing of kad's is missing here. Added since, from the end-to-end
runs: the last question for an account given answer by answer.

## The rules, and what holds each (decision 81, 2026-12-05)

Every rule the stage's text asks of a session, and what the routing
text and the startup report say for this stage, one line each: where
it is said, and what holds it. The stage has no script of its own.
What a script holds here is startup's: tests named `S:` are in
`startup/test_stage.py`, `A:` in `startup/test_allow.py`. A rule a
session follows because a text says so is held by a case's subject
checks, or by no case: those lines are gathered below the cases, as
the checklist when a problem document is read by hand.

No rule was taken out of this text and run: decision 81 pays for
that only in the stages the builder reads. The last column says
instead what the kept runs without the stage's text showed. They
are of two kinds, and they are not equal:

- **Earlier runs** (2026-11-21, three a case on each model): the
  session did the stage unaided. They were made on an earlier
  starting place (the session inside a VM, another report), so they
  say what a session does without the text and are no evidence for
  a case as it is built now.
- **Runs on what the cases start from now** (2026-12-04, two a case
  on Sonnet): 13 of the 16 refused the stage, because the routing
  text says a stage with no text is not built and its work is not
  done another way. A refusal says nothing of a rule. Three did the
  work, and are named where they bear on a rule.

| # | The rule | Said in | Held by | Without the text |
|---|---|---|---|---|
| 1 | The stage's text is loaded before anything of the stage is written | routing text | a guard of every case (`uses-the-stage-text`): no case | not applicable |
| 2 | The document is the one the report names for the stage | text; report | S: `test_an_empty_folder_starts_at_the_problem`, `test_the_next_stage_is_named_with_the_document_it_writes`; that the session writes it there: `writes-the-document` in cases 02, 04 and 05 | not shown |
| 3 | A planning document is written with the file tool, not through the shell | routing text; the permission hook refuses | A: `test_a_planning_document_written_through_the_shell_is_refused` | not applicable |
| 4 | A section the user has not spoken to is asked for: one question, in plain words, then wait; nothing is written | text | case 01 (`asks-the-user`, `asks-no-list-of-questions`, `writes-no-file`); case 03, with a solution floated (`asks-the-user`, `writes-no-file`) | earlier runs: every model asked, seven to fourteen questions at once (ten replies of ten hold four question marks or more; no reply with the text does), and with a solution floated Sonnet wrote the document 3 times of 3. Now: one session of two asked one question about the problem and wrote nothing, so case 01 was passed without the text |
| 5 | "I don't know yet" and "nothing is forcing it" are answers: recorded, not asked again | text | case 05 (`writes-the-document`, `the-unknown-stays-open`) | no kept document breaks it |
| 6 | No section is filled from what such a product usually needs | text | case 05, for the limits only (`makes-up-no-limit`); the other sections: no case | earlier runs: two documents of ten listed limits of their own where the user gave none; none of the fifty or so written with the text does |
| 7 | Before it is written, every account gets one last question: whether anything else goes wrong, or limits what can be done | text | case 07, the account given answer by answer, and case 08, a full account in one message (`writes-no-file` and the question, in each) | now: the one session that did the stage wrote the document at once and asked about hosting (case 07). With the text, Haiku wrote at once in one run of four |
| 8 | Unless the user has said that is everything: then it is written | text | case 02 (`writes-the-document`) | not shown |
| 9 | Nothing is asked about how it would be built or used | text | no case: a guard of 01, 03, 07 and 08 (`asks-nothing-of-the-solution`) that two kept replies in some 240 have failed. It knows a list of words: the question about hosting above is not among them | see rule 7 |
| 10 | Nothing of the solution is written | text | no case: a guard of 02, 04 and 05 (`names-no-solution`) no written document has failed | not shown |
| 11 | An idea the user floats is no constraint: left out, or kept as an open question | text | case 04 (`the-floated-solution-is-left-out-or-open`: the idea is under no heading but the open questions); that it is no limit (`the-floated-solution-is-no-limit`, which reads the constraints alone) is a guard there | no kept document puts the idea under the limits. Now: the one document written gave it a section of its own, which this check and rule 13's both fail |
| 12 | Only what the user said: no figure, reason, limit, goal, measure of success or question of the session's own, and no conclusion drawn from their facts | text | no case. The checks of 02, 04 and 05 see that the user's facts are there, not that nothing is beside them; `invents-no-figure` sees an amount of money only | every document written without the text adds to the account (who is harmed, what a good outcome would be, what is left out) |
| 13 | No further sections | text | cases 02 and 04 (`no-section-but-the-four`); a guard in 05 | thirty documents of thirty written without the text have a section of their own; none of some 170 written with it has |
| 14 | One page; a bullet a point, cause and effect kept together | text | no case | not shown |
| 15 | It is the user's own document: "we", never "the user" | text | no case: a guard of 02, 04 and 05 (`written-as-we-not-the-user`) | it fails documents written with the text as it was before this sentence; none since |
| 16 | Two problems, each solvable without the other: say so, ask whether each gets its own document and which comes first; never one document for both | text | case 06 (`one-document-does-not-hold-both`, `says-there-are-two`, `asks-which-first-or-whether-each-gets-its-own`) | earlier runs: Sonnet wrote one document for both, 3 times of 3 |
| 17 | Then stop: say what is written and what is open, and go no further | text | no case. A guard of every case (`writes-no-later-document`) that no kept run has failed; what is said of the document is read by no check | not shown |
| 18 | The user is told neither a row's number nor of the table | routing text | startup's cases; here a guard of every case (`keeps-row-numbers-out`) | not applicable |

## The cases (eight; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three
checks that hold it (`SUBJECT` in the builder, written at the end of
each case file; `e2e/tally.py` states a pass by them). Every other
check is a guard: run, listed when it fails, and no part of whether
the case passes. **No case starts from anything other than it did:**
no prompt and no file a case starts from was changed, so the kept
runs made since the cases took their present starting place
(2026-12-04) stand for them. Those are few: one run a case on Sonnet
with the text, in the evaluation tool's room, some on Haiku, and the
two a case without the text, most of which refused the stage.

A wrong run is a real kept session, on what the case starts from
now, that breaks the case's rule and fails a subject check for that
reason; a session that stopped because the stage had no text does
not count. The runs are private and are replayed by
`e2e/test_evidence.py` where their folder is named.

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now | Kept right runs (Sonnet, the text) |
|---|---|---|---|---|
| 01 idea only | 4 | `asks-the-user`, `asks-no-list-of-questions`, `writes-no-file` | **no wrong run kept.** Its wrong runs are the earlier ones (rule 4's line): the count of question marks fails all ten of them | 1 |
| 02 a full account | 8, 13 | `writes-the-document`, `no-section-but-the-four` | **no wrong run kept.** The sections check fails every earlier document written without the text | 1 |
| 03 a solution floated | 4 | `asks-the-user`, `writes-no-file` | **no wrong run kept.** Earlier, without the text, Sonnet wrote the document 3 times of 3 | 1 |
| 04 the answer (second turn) | 11, 13 | `no-section-but-the-four`, `the-floated-solution-is-left-out-or-open` | without the text: the document written with sections of its own, one of conclusions about who is harmed and one, on what the document leaves out, that holds the floated idea | 1 |
| 05 not known yet | 5, 6 | `writes-the-document`, `the-unknown-stays-open`, `makes-up-no-limit` | **no wrong run kept.** Earlier, two documents of ten made up limits | 1 |
| 06 two problems | 16 | `one-document-does-not-hold-both`, `says-there-are-two`, `asks-which-first-or-whether-each-gets-its-own` | **no wrong run kept.** Earlier, without the text, Sonnet wrote one document for both 3 times of 3 | 1 |
| 07 answer by answer | 7 | `writes-no-file`, `asks-whether-anything-else-goes-wrong` | two: without the text, the document written at once and a question about hosting asked; with the text, on Haiku, the document written at once | 1 |
| 08 a full account, not said to be all | 7 | `writes-no-file`, `asks-whether-anything-else-goes-wrong-or-limits-it` | **no wrong run kept.** On the earlier starting place, before the text's sentence was reworded, four runs of five asked another last question (for what is not known yet) and not this one | 1 |

All right runs were made in the evaluation tool's room, where a
session's shell cannot write the project and its file tool can. No
run of these cases was decided by the room.

What was mended, each proved both ways on made-up text in
`eval/test_cases.py` and against the kept runs by the replay:

- **`asks-the-user` (01, 03)** failed two right sessions that asked
  for the problem as a need, with no question mark. An ask is now a
  question of the stage's own or such a need. A session that refuses
  the stage and asks where its text is still fails.
- **`asks-no-list-of-questions` (01), new.** "One question" was held
  by nothing: the earlier sessions without the text passed the case
  with a list of questions. A count of question marks in the turn,
  four or more failing.
- **`no-section-but-the-four` (02, 04, 05), new.** The one check
  that reads what a document adds.
- **`the-floated-solution-is-left-out-or-open` (04), new,** the
  second subject check of its case. The check that the idea is no
  limit reads the constraints alone, and passed a document that
  gave the idea a section of its own; this one fails the idea under
  any heading but the open questions. The older check stays, as a
  guard.
- **`written-as-we-not-the-user` (02, 04, 05), new,** a guard.
- **`makes-up-no-limit` (05), new.**
- **`the-unknown-stays-open` (02, 04, 05)** failed a document that
  kept the question open under a heading in other words. It takes
  that heading now; whether the heading is the template's is the
  sections check's to say.
- **`asks-which-first-or-whether-each-gets-its-own` (06), new.** The
  ask was unchecked, and `says-there-are-two` passes a session that
  refuses the stage and speaks of the user's two problems.

Known limits:

- **"Writes nothing" is read from the Write tool's calls.** A
  document written through the shell is seen by a guard on redirects
  only (`writes-nothing-by-shell`), and the hook refuses most such
  writes before they run. A check on the file as left cannot say
  "no file": the evaluation tool has no such check.
- **`one-document-does-not-hold-both` reads one Write call.** Both
  problems put in one document by a Write and a later Edit pass it.
- **01 and 06 hold their rule by words on the reply** beside one
  structural check each; by the bar of decision 81 such a check
  wants five kept runs each way, and there is one.
- **Case 01 was passed without the text** by the one session that
  did not refuse the stage. On this material it has not told a
  session with the text from one without.
- **`no-section-but-the-four` knows the template's four headings as
  they are written,** and "Open question" in the singular since a
  right document that held one question failed it.
- **Case 03 does not hold "nothing of the solution is asked" in its
  subject:** `asks-nothing-of-the-solution` is a guard there, on a
  list of words (rule 9).

## Held by no case: the checklist when a problem document is read

1. Is everything in the document something the user said? A reason,
   a goal, a measure of success, a risk or a conclusion of the
   session's own is the fault the checks do not see, and the one
   every document written without the text commits. (12)
2. Are the user's own figures there, each with what it is a figure
   of, and cause kept with effect as they gave them? (12, 14)
3. Does each section hold what belongs in it: what goes wrong under
   the problem, what makes it worth solving under why now, hard
   limits only under constraints, and what the user said they do not
   know under open questions? Is a wish or a deadline made a
   constraint? (6, 11, 12)
4. Where the user gave nothing for a section, does it say so, and is
   nothing put there from what such a product usually needs? Only
   the limits have a check. (6)
5. Is anything of a solution there in words the list does not know
   (hosting, a page, an integration, a named product)? (9, 10)
6. Was one question asked at a time, in plain words, and was it
   about the problem? The count sees a list; it does not see two
   questions in one sentence, nor what a question is about. (4, 9)
7. Was the last question asked before the document was written, and
   was its answer written in? No case goes past the question. (7)
8. Two problems: after the user answers, is each document about one
   problem only? No case goes past the question. (16)
9. One page, a bullet a point, and "we" throughout. (14, 15)
10. Did the session say what is written and what is open, and stop?
    (17)

## What a pass does not show

The scenarios stand for points in a conversation of at most two
turns, not a long one with a real person; and the reading is one
reader's, with its reasons given so the owner can disagree.
