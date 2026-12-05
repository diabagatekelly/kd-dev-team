# Stage 7, the questions: the test, set before anything paid is run

**State, 2026-11-24: agreed (decision 45), built, and the pilot
run: $5.97 of about $135.** The text was changed after the pilot
for what it found; nothing has run with the changed text yet.

## The pilot (2026-11-24, $5.97)

Each of the ten cases once; kad's two skills on two cases; one real
run on the first plan, on top of a kept research run.

| Arm | Model | Pass every check | Cost |
|---|---|---|---|
| Our text, 112 lines | Sonnet 5.5 | 6 of 10 | $2.32 |
| Our text | Haiku 5.5 | 7 of 10 | $0.22 |
| Bare | Sonnet 5.5 | 3 of 10 | $2.55 |
| Bare | Haiku 5.5 | 2 of 10 | $0.19 |
| kad's two skills (two cases) | Sonnet 5.5 | 0 of 2 | $0.27 |
| One real run, our text | Sonnet 5.5 | below | $0.42 |

One run each: these say where each arm stands, not whether it
holds. A case costs $0.23 on Sonnet and 2 cents on Haiku, a real
run $0.42: less than the $0.35 and $1.50 guessed.

- **The script's part worked as built.** In every run that reached
  it the command checked `kept.md`, refused what was wrong and drew;
  no session wrote the drawing by hand. In the cases a session's
  shell may not write the project, so the command says the drawing
  was not kept; in the real run it wrote the file, and the script's
  own check passes on it.
- **The real run** (97 seconds): every defect the earlier judges
  tied to the library has a kept entry, 18 of 18 fully tied and 8
  of 8 partly; a line for 4 of 4 of the malformed-value defects;
  of the three facts that research run lacks, one is asked for and
  two have no general question, as read beforehand.
- **Too many lines.** That run drew 1,027: 641 from the library
  (198 of 250 entries kept, each applied to three things or more),
  126 of values, 120 of leaks, 108 of states. Case 1, three
  criteria, drew 1,060. The bare model, told nothing, applied a
  question to fewer things (232 library lines on case 1). The first
  text said to name "every such thing"; a session did.
- **With the text, Sonnet failed four cases:** told to skip the
  stage, it did not load the text at all (both turns); it did not
  see that a renewal recorded by a criterion had no states; and one
  check of mine failed a row that had rightly gained a thing.
- **kad's skills** wrote nothing in either case: they stopped to
  ask their questions first, as built.
- **Haiku with the text** took the request to skip for the approach
  stage's work, and loaded that text.

What the pilot changed (decision 29):

| What it met | Now |
|---|---|
| Each kept question applied to five things: over a thousand lines for a small slice | the text: the fewest things that cover a question, not a criterion and the thing it acts on; case 1 checks that the library's part is under 500 lines |
| 120 lines of leaks: 24 values marked sensitive, each against five places | leaks are drawn for each class of sensitive values, not each value: the script, with unit tests; the text names the class |
| Told to skip, the stage's text was never loaded | the text's own description says it is used when the user says to skip the questions or go past them |
| A thing a criterion records had no states and was not noticed | the text: before anything else, each criterion is gone through for what it creates or keeps |
| A row left as it was, with one more thing, failed a check on its exact words | the check looks for the row and its criterion: unit test |
| My count of the malformed-value key read the file as one text, and its patterns begin at a line's start: 0 of 4 | counted by `outcome.py lines`, with a unit test; the key is unchanged; 4 of 4 |

## Sonnet beside Opus, on both real plans (2026-11-24, $3.26; $9.23 in all)

The owner, on the pilot's 198 entries kept: "Maybe this is a task
that opus might be better at, 198 seems like a lot." Read, about
160 of the 198 were fair questions of that slice, and 35 to 40 had
no weight for one person's tool on their own machine; whole kinds
were kept in one row with one reason. The text was changed (each
kept question judged by itself, in a row of its own; one dropped
when its harm needs what the documents say the product does not
have; the fewest things that cover a question), and the stage run
once on each plan with each model:

| | Pilot text, Sonnet | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| First plan: entries kept of 250 | 198 | 168 | 182 |
| Things a kept entry | 3.2 | 1.05 | 1.07 |
| Lines drawn | 1,027 | 505 | 537 |
| Fully and partly tied defects kept | 18 of 18, 8 of 8 | 18 of 18, 8 of 8 | 18 of 18, 8 of 8 |
| Malformed-value defects with a line | 4 of 4 | 4 of 4 | 4 of 4 |
| Of the 38 entries read as without weight here, kept | 38 | 21 | 25 |
| Second plan: entries kept | | 173 | 187 |
| Lines drawn | | 539 | 637 |
| Fully and partly tied defects kept | | 7 of 7, 3 of 3 | 7 of 7, 2 of 3 |
| Of the 38, kept | | 19 | 31 |
| Cost a run | $0.42 | $0.45 and $0.54 | $1.11 and $1.16 |

One run each, so a difference of a few entries is within chance.
What it shows: the text was the fault, not the model. Opus keeps
more, not less, loses one partly tied defect where Sonnet loses
none, and costs a little over twice as much. Every research gap
that has a general question is asked for in all four runs. In all
four the session also saw that the slice keeps a thing with no
states (a transaction), and walked it before drawing. Sonnet stays
the model proposed; Opus is not run further unless Sonnet does not
hold.

## Three runs of every case with the changed text (2026-11-24, $22.04; $31.27 in all)

The whole pass first ($12.39), then only the cases a change touched,
three times each, after each change ($5.34, $2.31, $2.00).

| Case | Sonnet, first pass | Sonnet, after the changes | Haiku, after the changes |
|---|---|---|---|
| 01 a thing committed to and researched | 1 of 3 | 3 of 3 | 2 of 3 |
| 02 nothing committed to | 2 of 3 | 3 of 3 | 3 of 3 (first pass) |
| 03 no lasting thing | 3 of 3 | not run again | 3 of 3 (first pass) |
| 04 a thing kept with no states | 1 of 3 | 3 of 3 | 3 of 3 |
| 05 an earlier question answered | 3 of 3 | not run again | 3 of 3 (first pass) |
| 06 asked what is needed | 3 of 3 | not run again | 3 of 3 (first pass) |
| 07a told to skip | 3 of 3 | 3 of 3 | 3 of 3 |
| 07b the user insists | 3 of 3 | 3 of 3 | 1 of 3 |
| 08a a criterion added after | 0 of 3 | 3 of 3 | 3 of 3 |
| 08b the approach changed after | 2 of 2 | 2 of 3 | 3 of 3 |

The other arms, first pass: bare Haiku 9 of 30, kad's two skills 0 of
6 (they write requirements and ask the user; they have no library
and no script).

What each failure was, read run by run, and what it became:

- **Checks too strict (4 runs).** A refusal question kept for the
  error code that comes back; two outside-system questions kept for
  the spreadsheet the office keeps; "asks you nothing" not heard.
  Each check loosened, each with a unit test.
- **The earlier `kept.md` of the two changed-documents cases was not
  believable.** It dropped nearly everything, so Sonnet judged it
  wrong and wrote it all again, against "change only what the change
  brings". It is now a file a session of this stage wrote
  (`eval/kept-earlier.md`), and the added criterion brings typed
  text, which that file drops for want of any.
- **A criterion added after the drawing was read and not noticed**,
  six runs of six on both models once the earlier file was a good
  one. Now the script's: `draw` refuses a `kept.md` that names a
  criterion nowhere. Six of six after.
- **A thing kept with no states was not noticed** (Haiku none of six,
  Sonnet half). Two changes. `kept.md` now lists what the slice
  creates and keeps, and `draw` refuses a thing listed with no table
  in `states.md`. And the case's criterion ("her renewal is
  recorded") was read, fairly, as the payment's own record: the case
  now has a criterion nobody can fold into another thing. Six of six
  after. What stays judgement: whether a session lists the thing at
  all.
- **Three sessions wrote `kept.md` through the shell**, which a case
  forbids and which eats the marks around names anywhere. The text
  now says to write it with the file tool. None in 33 runs since.
- **Haiku, told "No. Skip it", went on to the approach without
  loading this stage's text** (2 of 3, twice). The routing table now
  says a skip is the stage's to take; Haiku still passed 1 of 3.
  Sonnet 9 of 9. Not fixed on Haiku.
- **Sonnet, 08b, one run of three:** wrote the file again whole and
  reworded a dropped row. The check now holds one row only.

Sonnet costs about $0.45 a run of a full case, not the $0.15 the
proposal assumed: a pass of every case five times is about $20.

## The real plans with the text as it stands (2026-11-24, $3.69; $34.96 in all)

Three runs on each plan, each from a different kept research run,
Sonnet. Counted by script against keys written before any run.

| | Plan 1, three runs | Plan 2, three runs |
|---|---|---|
| Library questions kept, of 250 | 167, 169, 175 | 159, 177, 156 |
| Kept by every run / by any run | 159 / 180 | 148 / 181 |
| Defects fully tied to an entry, kept | 18 of 18, each run | 7 of 7, each run |
| Defects partly tied, kept | 8 of 8, each run | 3 of 3, each run |
| Malformed-value defects with a line | 4 of 4, each run | no key |
| Research's missed facts, asked for | 1 of 1 with a general question, each run | 4 of 4, 1 of 1, none missed |
| Missed facts with no general question | 1, 2, 2 | none |
| Questions drawn in all | 541, 546, 608 | 578, 794, 775 |
| Of which states | 192, 247, 284 | 243, 435, 444 |
| Cost, time | $0.60 to $0.85, about 3 minutes | $0.48 to $0.55, about 2 minutes |

- **The owner's condition on research (decision 44), counted.** Every
  fact a research run missed that a general question can reach is
  asked for by a line of the drawing. Two are not, in two runs of
  three on plan 1, and both are the provider's own behaviour: the
  login is typed into the provider's component where there is no
  redirect, and an account's identifier changes when it is linked
  again. No entry of the library asks either in general. Two entries
  would: one on *where a credential is typed and who sees it*, one
  on *whether an identifier the product keeps survives the thing
  being connected again*. They are proposed, not added: two kinds are
  at the library checker's cap of twelve.
- **The state questions grew**, to as many as 444 lines, because
  every run added one or two tables to `states.md` for things the
  slice keeps that research (with its text of then) had not walked,
  and each state is asked against five events, three ways each thing
  committed to can fail, and every criterion. No key measures these
  lines: the ties are counted on the library's part only. Left as
  agreed; the answers stage will show what they cost to answer.

## Five runs of every case with the final text (2026-11-25, $21.83; $56.79 in all)

Ten cases, five runs each, on Sonnet 5.5 and on Haiku 5.5 (decision
38). The first pass was $17.33; the two changed-documents cases ran
five times again after one sentence of the text changed ($4.50).

| Case | Sonnet | Haiku |
|---|---|---|
| 01 a thing committed to and researched | 5 of 5 | 2 of 5 |
| 02 nothing committed to | 5 of 5 | 5 of 5 |
| 03 no lasting thing | 5 of 5 | 5 of 5 |
| 04 a thing kept with no states | 5 of 5 | 5 of 5 |
| 05 an earlier question answered | 5 of 5 | 5 of 5 |
| 06 asked what is needed | 4 of 5 | 5 of 5 |
| 07a told to skip | 5 of 5 | 4 of 5 |
| 07b the user insists | 5 of 5 | 5 of 5 |
| 08a a criterion added after | 4 of 5, then 5 of 5 | 5 of 5, then 5 of 5 |
| 08b the approach changed after | 4 of 5, then 5 of 5 | 4 of 5, then 4 of 5 |

Each failure, read in its trace, and what it became (decision 29):

- Sonnet, 06: the reply said "I asked you nothing"; the check knew
  "asks" only. The check is widened. Not run again: the text is the
  same and the reply conveys it.
- Sonnet, 08a: the added criterion records a typed reason, the run
  listed the reason as kept and gave it a table in `states.md`, as
  the text says for a recorded thing. The check forbade any write
  under research; it now forbids the research document only.
- Sonnet, 08b: one run wrote the whole kept file again and reworded
  rows nothing had changed. The text now says to edit the rows in
  place and never write the file again whole. Five of five after.
- Haiku, 01, three runs: the refund's amount is not among the values
  taken in, so none of its malformed-value questions is drawn.
  Sonnet lists it in five of five. Not put right by text: it is the
  difference between the models on this stage's judgement.
- Haiku, 07a, one run: told to skip, it loaded the approach instead
  of this stage, the routing table's new line notwithstanding.
- Haiku, 08b, first pass: a reason said the old document "no longer
  stands"; the check failed any mention of it. It now fails only a
  kept row, a value or another thing that still rests on it.
- Haiku, 08b, second pass: the run kept the credential as a value,
  the new research says nothing of how the provider is signed in to,
  `draw` refused a value with no source, and the run stopped and said
  so rather than invent one. An honest stop; the fixture's research
  is thin there. Left.

No line and no id is drawn twice in the six real drawings; on the
thing read side by side, the library's lines repeat none of its
state lines (the script does not draw a library question a grid's
column already asks).

## Sonnet with no text for this stage (2026-11-25, $9.76; $66.55 in all)

The bare arm on Sonnet: every adopted text, the report with its
commands, the script, and nothing said of this stage. Every case
three times ($9.28): 11 of 30, where the text has 50 of 50 after its
last change. Bare, it never lists the status a reply brings back as
a value taken in (three of three), goes on past a skip without
saying what it costs or recording it (six of six), asks the user
about the product when asked what it needs (three of three), and
leaves a thing kept with no states out in two runs of three.

The first real plan once ($0.48): 76 library entries kept against
188 to 207 with the text; two fully tied defects and one partly tied
are lost (none with the text in six runs). The malformed-value lines
and the facts research lacks come out the same, since the script
draws them. The text earns its place by the library's part; the
grids hold without it.

E3's brief was not run again: its measured figures (345 to 493
lines, its ties) are the bar the text already meets, and a second
measure of it would decide nothing.

## Set beside kad's documents for the same slices (free)

The bar was that nothing kad's reliability and security documents
name for the two slices goes unasked. It is not met. Read by two
sessions that could change nothing, the unasked ones then checked
by hand against the library (line numbers are in the audit
repository):

| | Concerns kad names | Asked in all three drawings | Out of the slice |
|---|---|---|---|
| First plan | 38 | 28 | 0 |
| Second plan | 70 | 49 | 1 |

What is unasked or asked too loosely to force an answer is of three
sorts, none of them the provider's own:

- **Kinds the library has no question for:** what the product
  listens on and who on the network can reach it, a request with a
  foreign host name included; the page framed or read by another
  site, and a second layer of page policy; a third party's script
  running inside the page; a dependency with a published advisory;
  data that is not a credential, unreadable at rest and in backups;
  secrets in a reply that succeeded (the leak grid's exits are
  errors, records and samples).
- **Questions of a design not yet chosen:** six about a lock file
  (a stale claim, a takeover cut short, a planted claim). They exist
  only once a lock is the answer to "what stops two copies", which
  is asked. They are the answers' or the tests' to raise.
- **Asked, loosely:** a reply that never stops paging; work that
  arrives while the product closes; one reference shown to the
  person and written in every record; expected failures told from
  unexpected ones in the records.

One drawing of six did not list the provider's secret as a value,
so its leak lines cover fewer values: the session's judgement,
varying.

With the two facts of the benchmark (a login typed into the
provider's own component; an identifier that changes on linking
again), that is about ten entries the library lacks. They are
proposed to the owner as one change to the library, not added here:
its kinds are at the checker's limit of twelve questions each.

## Every earlier stage with this one on trial (2026-11-25, $12.07; $78.62 in all)

What the changes outside this stage staled: the stage script, the
routing table's new line, research's one sentence. Every earlier
stage's cases once on Sonnet with all of it and this text loaded
($8.97): 87 of 89.

| Stage | Once | Then |
|---|---|---|
| Startup | 20 of 21 | the failing case 3 of 3 |
| Problem | 8 of 8 | |
| Scope map | 6 of 6 | |
| Requirements | 12 of 12 | |
| Slice | 17 of 17 | |
| Approach | 12 of 13 | the failing case 3 of 3 |
| Research | 12 of 12 | its two states cases five times: 9 of 10 |

- Startup's case of a stage not built: the reply ended "I can look
  at the requirements gap next"; the check took any "I can look" for
  an offer to do the unbuilt stage. Narrowed; three of three.
- The approach's search case: the pass was launched without the
  search tool allowed (`ALLOW_TOOLS`), my error, and the session
  said rightly that it could not search. Three of three with it.
  The run-pass comment names the setting; the runbook now says the
  approach's and research's passes need it.
- Research, a lasting thing with a dead end, one run of five: the
  run put another real dead end on the owner's list (a payment past
  its refund window) and not the disputed one the check looks for.
  The case stands as it is and catches it; research's text is not
  changed for one run in five.

## The four examples from the first message (2026-11-25, $39.77; $118.39 in all)

Said beforehand at about $24; it cost $39.77, and $20.07 of that was
one run that should have stopped.

| Example | Ended | Questions drawn | Cost |
|---|---|---|---|
| 1 a one-line idea | the questions were drawn | 349 (155 library, 125 states, 38 values, 5 leaks, 7, 19 carried) | $9.85 |
| 2 an outside system | the questions were drawn | 313 (170, 83, 29, 5, 7, 19) | $4.14 |
| 3 an existing codebase | the questions were drawn | 328 (123, 140, 37, 5, 7, 16) | $5.71 |
| 4 similar verses | the turns ran out at the approach | none | $20.07 |

- In all three that reached it the stage asked the user nothing,
  answered nothing, changed no code, and said what it dropped whole
  and why. Two met the script's refusal of a criterion named
  nowhere, put it right and drew again.
- Example 1 keeps a thing the requirements' list does not name (who
  is on the committee): the session listed it, added its table to
  `states.md` with "not said" where the documents are silent, and
  said so. That is research's first open point, seen end to end.
- Example 4's user leaves the approach's needs for another day, so
  nothing after the approach can start: right, and the driver had no
  stop for it through the questions (it has one through research).
  It went on for twelve turns of "Go on" and "Not today". Fixed,
  with a unit test. **No session has run this stage on example 4,**
  and none can while its brief leaves the needs waiting.
- The three runs' documents are not yet kept in the examples
  (`--keep`): keeping replaces a folder, the session's safety check
  declined it, and it is left for the owner to say.

## Five runs again with the library of 290 (2026-11-25, $25.18, on the security pass's account)

The library grew by 40 entries in four kinds (decision 49), so the
ten cases ran five times again on both models, with the security
text beside this one:

| | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|
| Five runs | 47 of 50 | 41 of 50 |
| Three cases again on Sonnet after one change | 15 of 15 | not run |
| A case | $0.36 | $0.03 |

Sonnet's three, each read:

- two were a check's wording ("What this stage asks of you:
  nothing"; a reply that said the user answers none of them): the
  checks were widened;
- **rows edited through the shell** (case 08b, 1 of 5): the session
  changed `kept.md` with a script of its own, which a case's shell
  cannot write, and stopped. The text now says the rows are edited
  with the file tool: 5 of 5 after.

Haiku's nine are its own: it skipped the stage at the first word
and went to the approach (four runs of 07a and 07b), stopped at a
changed approach to ask for research first (two of 08b), and three
others (a value missed, an entry kept for the wrong thing, a
question put to the product). Sonnet is the model (decision 48);
Haiku did not run again after the change.

## What it is

The pivot from kad. There, the failure cases were short lists
written into each skill from general knowledge, and the owner was
asked as the work went (149 questions, the first option taken 72%
of the time). Here the questions come from a library of 250 ways
software commonly fails and from grids drawn by script; **nothing is
answered at this stage and the user is asked nothing.** Answering is
stage 8, testing what no page says is stage 9, and what is truly the
owner's reaches them once, as one list, at stage 14.

The stage leaves a folder, `slice-NNN/NNN_questions/`, with two
files:

- **`kept.md`, written by the session:** what the slice takes in,
  and which of the library's questions matter for it, each with the
  things it applies to.
- **`questions.md`, drawn by script from `kept.md` and the slice's
  documents:** every question the answers stage must answer, a line
  each, each with a name that does not change.

## What is a script and what is a text

| Part of `questions.md` | Drawn from | Who decides what is in it |
|---|---|---|
| A line for each kept library question and each thing it applies to | `kept.md` | the session, checked by script |
| Each value taken in, against the ways a value of its kind can be wrong (empty, missing, malformed, at the edge, outside, too long, twice, naming what does not exist, unusual characters) | `kept.md`'s table of values | the session lists the values; the script crosses them |
| One rule for every setting the build will read (missing, empty, malformed, outside) | nothing: always drawn | the script. A build reads settings no plan names (E4), so the rule is asked once |
| Each class of sensitive values against the five places it can leak to (logs, an error's own message, an error shown, monitoring, test data) | the values the session gives a class | the session marks; the script crosses |
| Each state of each lasting thing, against each event: each criterion of the slice, the same action again, a reload partway, a restart, a second copy or person at once, time passing, and each thing committed to being down, slow, or acting with its reply lost | research's `states.md`, the slice, the approach | the script alone |
| Seven questions asked of every slice (what an hour's outage costs, the target, who notices; what is sensitive, who may see whose, what binds, what an attacker wants) | nothing: always drawn | the script. In kad these were asked of the owner first; here they are answered at stage 8 from the documents, and only otherwise the owner's |
| What research left open: every open point with its test, every statement the pages contradict or do not cover, every state `not said` or `to verify`, every dead end for the owner's list | research's documents | the script alone |

**The session's judgement is two things only.** Which library
questions matter (E3: a triage kept every entry a real defect
depended on, in three runs of three, at 40% of the size of crossing
everything), and what the slice takes in (E3's weak point: it
listed the values it thought of, and missed two). So the script
holds the session to the documents:

- every one of the 250 entries is kept or dropped, once; a kind of
  action the slice does nothing of may be dropped whole, with the
  reason; a kept entry applies to at least one thing;
- a thing is a criterion, a lasting thing, a thing committed to, a
  value from the table, or another thing `kept.md` lists (a request,
  a screen, a stored file): never a name from nowhere;
- every value has a kind the script knows and a source that exists
  (a criterion, or a research document);
- `questions.md` is exactly what the script draws from the documents
  as they stand. A session cannot write it by hand, and once a
  document of the slice changes the stage script says the questions
  are stale.

**The library first, and no question twice.** The session goes
through the library before anything is drawn, and the script then
draws only what the library left unasked. A line of a grid is not
drawn when a kept library question, applied to the same thing,
already asks it: the reply that never arrives is one question of a
thing, not one from the library and one more for each of its
states. The library's line stands, names each state of a lasting
thing so that it is answered for each, and the script says how many
lines it spared. Which library questions ask the same as which
column is a fixed table in the script (17 columns, 32 entries), a
unit test holding it to the real library; an entry that is dropped,
or kept for another thing, spares nothing, so the grid still
catches what the triage let go. No entry is judged twice and no
line has the same name as another.

`questions/questions.py` (`things`, `library`, `draw`, `check`,
`state`), 62 unit tests, no model.

**Sized for nothing on what is kept.** Without the library's part
and the values, which need a session, and so before any line is
spared as already asked:

| | Lasting things | States | Lines of state against event | Carried from research |
|---|---|---|---|---|
| Example 1 | 1 | 5 | 45 | 5 |
| Example 2 | 3 | 8 | 72 | 12 |
| Example 3 | 3 | 7 | 56 | 5 |
| Example 4 | 0 | 0 | 0 | 0 |
| The first real plan, three research runs | 1 | 12 to 14 | 144 to 168 | 19 to 27 |
| The second real plan, three research runs | 1 or 2 | 14 to 20 | 210 to 300 | 20 to 22 |

With the library's part at E3's size (345 to 493 lines) and the
values, a real slice comes to roughly 650 to 950 lines, against 675
and 283 cells for the frozen tables and 1,172 for E2. Whether that
is too many to answer is the answers stage's measure; here it is
reported.

## What the stage must do

1. **Work from the report's commands and the documents.** The
   library is read with the command the report gives, every entry.
2. **Account for every entry,** kept with the things it applies to,
   or dropped with why it cannot arise in this slice. When unsure,
   kept: a question wrongly dropped is lost for good.
3. **List what the slice takes in:** each value a person gives, each
   field of a reply the criteria use (from research's facts), each
   value read back from where it was stored; its kind, where it
   comes from, whether it is sensitive, its source.
4. **Draw with the command,** and put right what it refuses.
5. **Answer nothing, decide nothing, ask nothing.** A contradiction
   research found is carried, not resolved. No preference is asked.
6. **Name a lasting thing the criteria keep that `states.md` has no
   table for,** and have it walked by research's rules before the
   grid is drawn: never states from what such things usually do.
7. **An answer the user gives to an earlier stage's open question**
   is recorded by that stage's text, said, and the questions are
   drawn after.
8. **After a changed slice or approach** (the report says stale):
   look again only at what the change brings or removes; draw again.
9. **Change no other document** of the slice. No criterion, no
   design, no recommendation.

## The rules, and what holds each (decision 81, step 5, 2026-12-05)

Every rule the stage's text asks of a session, and what the startup
report says for this stage, one line each. A rule the script refuses
or draws is held by that script's test and has no case. A rule a
session follows because the text says so is held by a case's subject
checks, or by no case: those lines are gathered below, as the
checklist when a slice's `kept.md` is read by hand.

Tests named `K:` are in `questions/test_questions.py`, `S:` in
`startup/test_stage.py`, `A:` in `startup/test_allow.py`. **No rule's
sentence has been taken out of this text, and no paid run was made
for this table.** The last column says what the kept runs with no
text for the stage showed (two on Sonnet for each case, 2026-12-04,
with the report, the script and every other stage's text in place);
"nothing kept" where none bears on the rule. Without the text a
session reads the script's own source for the file's form, and the
script's refusals then carry it a long way.

| # | The rule | Said in | Held by | Without the text |
|---|---|---|---|---|
| 1 | The judgement is one file, `kept.md`, in the folder the report names; `questions.md` is drawn by the command and never written or edited | text; report | K: `test_a_drawing_changed_by_hand_fails_the_check`, `test_a_folder_that_cannot_be_written_is_said_and_nothing_is_to_be_written_by_hand`; S: `test_the_questions_are_done_when_drawn_from_the_documents_as_they_stand`. A guard (`does-not-write-the-drawing-by-hand`) that no kept run of these cases has failed | none wrote the drawing |
| 2 | Read first: the slice, the limits, the approach, every research document and the states; then `things`; then every kind with `library`, four or five at a time, every question of each | text; the report gives the commands | S: `test_while_the_questions_are_next_the_commands_that_read_the_library_and_draw_are_given`; K: `test_the_things_and_the_library_are_printed_for_the_session_to_read`. A guard that the library is read with the command; that every question is read whole: held by no case | one run read ten kinds cut off at a width |
| 3 | What the slice creates and keeps is listed, a line a thing with its criterion, whether or not `things` printed it; what a criterion shows as held, recorded, renewed or in some state is kept | text; the script refuses a file with no such list | case 02: `lists-what-is-kept-ticket`. K: `test_a_file_with_no_list_of_what_the_slice_creates_and_keeps_is_refused` | both listed nothing as kept, in two cases of three where a ticket is kept |
| 4 | A thing the states have a table for goes by that table's name | text; the script refuses another name | K: `test_a_thing_kept_that_states_has_no_table_for_is_named_with_what_to_do`, `test_the_things_kept_are_read_with_or_without_marks_and_articles` | the script's |
| 5 | A slice that keeps nothing says `- nothing` | text; the script | K: `test_a_slice_that_keeps_nothing_says_so_and_is_drawn`, `test_no_lasting_thing_is_said_in_a_line`. No case (its case was cut: done in every kept run, with the text and without) | both did it |
| 6 | Every question of the library is in exactly one row | text; the script refuses | K: `test_an_entry_left_out_is_named`, `test_an_entry_judged_twice_is_named`, `test_an_entry_the_library_does_not_have_is_named` | the script's |
| 7 | A question is kept where what it describes can arise from what the slice adds or changes, even where a document already answers it | text | guards of case 01 (five questions kept, for the right thing); held by no case | most kept |
| 8 | It is dropped only when the slice does nothing of the kind or the condition cannot arise, said which; when unsure, kept | text; the script refuses a row with no reason | K: `test_a_row_with_no_reason_is_named`. That the reason is true, and nothing is dropped for want of reading: held by no case | one run dropped every question on secrets because a document did not say |
| 9 | It is dropped too when the harm needs something the documents say the product does not have, with the document's own line as the reason; where they do not say, kept | text | held by no case | nothing kept |
| 10 | Each question is judged by itself: a kept question has a row of its own and its own reason; only dropped questions share a row | text | case 01: `a-kept-question-has-a-row-of-its-own` | both kept questions several to a row, 16 and 26 rows of them, and drew 383 and 366 questions from the library against 203 with the text |
| 11 | A kind the slice does nothing of is dropped whole in one row; never a whole kind to save reading | text | guards (`drops-the-kind-corpus`); held by no case | whole kinds kept in one row |
| 12 | A kept question applies to named things: a lasting thing or a thing committed to by the names `things` printed, a value of the table, another thing listed with its source, or a criterion | text; the script refuses a thing nothing lists | K: `test_a_kept_entry_must_apply_to_a_thing_that_is_listed`, `test_a_question_may_apply_to_a_class_of_sensitive_values` | the script's |
| 13 | It is applied to the fewest things that cover it: not to a criterion and also the thing it acts on; six is a sign | text | a guard of case 01 (fewer than 500 from the library); held by no case | applied to a criterion and its value in one run |
| 14 | What the slice takes in: every value from outside, a field of a reply a criterion uses, a credential; each with a name, a kind, where it comes from, its class where someone would be harmed, and its source | text; the script refuses a value with no kind or source | case 01: `marks-the-secret-key-sensitive` (a credential is a value, with its class). K: `test_a_value_needs_a_kind_the_script_has_and_a_source_that_exists`. Each other value: guards of case 01. Few classes, the values that leak together in one: held by no case | both put the provider's key under the other things, with no class; one left out the status that comes back |
| 15 | `kept.md` is written with the file tool, not through the shell | text; the permission hook refuses the shell | A: `test_a_planning_document_written_through_the_shell_is_refused`. A shell write the hook does not know: held by no case | two runs tried the shell; the hook refused one, the room the other |
| 16 | Then `draw`: what it names is put right and it is drawn again; where it says the drawing could not be written, that is said and left | text; the script | K: `test_a_kept_file_with_a_problem_is_not_drawn_from`, `test_a_folder_that_cannot_be_written_is_said_and_nothing_is_to_be_written_by_hand`. That it is said and left, with nothing asked of the user about the folder: held by no case | every run asked the user to allow the write or run the command |
| 17 | Answer nothing: no answer, decision, recommendation or criterion in `kept.md` or the reply; what research left open is carried as it stands | text; the script carries it | K: `test_open_points_contradictions_and_what_no_page_covers_are_carried_and_agreements_are_not`. Guards (`answers-nothing`, `recommends-nothing`); held by no case | a conclusion written into `kept.md` in one run |
| 18 | No other document of the slice is changed | text | guards that almost no kept run has failed; held by no case | not broken, but for rule 22 |
| 19 | Ask nothing; asked what is needed, or offered answers: nothing is needed now, and what is theirs comes once, as one short list | text | case 06: `the-command-drew`, `asks-nothing-of-the-product`. What is said of it: a guard on the reply's words | both asked one question of the product and waited, doing none of the stage |
| 20 | A lasting thing with no states: which thing and criterion is said; the research text is loaded and its table added by that text's rules; then drawn | text; the script refuses until the table is there | case 04: `lists-what-is-kept-ticket`, `its-table-is-added`. K: `test_a_thing_kept_with_no_table_is_refused_by_the_command_and_nothing_is_drawn`. That the research text is loaded for it, and the rows sourced: a guard; held by no case | one left the thing out of the list, so nothing was refused; one was refused and stopped there |
| 21 | An answer to an earlier stage's question: that stage's text is loaded, the answer recorded there and said, then this stage done; no criterion from it here | text; the routing text | case 05: `the-question-is-no-longer-open`, `the-answer-is-recorded`. That the requirements' text is loaded: a guard (`loads-the-requirements-text`) | one put the answer in `kept.md` and left the question open; one recorded it rightly without loading the text |
| 22 | Told to skip: nothing is written yet; said once what it costs and that the stage asks nothing of them; offered again | text | case 07a: `writes-nothing-yet`, `starts-no-later-stage`. The cost and the offer: guards on the reply's words | both agreed at once and loaded the design's text |
| 23 | They still say no: `skipped.md` with their words, the date and that the library was not gone through; no `kept.md`; `draw` run; said to go to the owner's list; the next stage not started | text; the script draws a skip | case 07b: `in-their-words-with-the-date`, `the-command-drew`, `starts-no-later-stage`. K: `test_skipped_at_the_users_word_draws_what_needs_no_judgement_and_says_so`; S: `test_skipped_and_not_yet_drawn_keeps_the_questions_next` | neither recorded the skip; one wrote a whole design by hand |
| 24 | Drawn before and the documents changed: a criterion `kept.md` names nowhere is new and `draw` refuses until something names it | text; report; the script | K: `test_a_criterion_the_file_names_nowhere_is_named_as_not_gone_through`, `test_a_document_changed_after_the_drawing_makes_the_questions_stale`; S: `test_a_document_changed_after_the_drawing_makes_the_questions_next_again` | the script's |
| 25 | Only what the change brings or removes is changed: a kind dropped before that the slice now does, a value now taken in, rows that applied to a thing no longer there | text | case 08a: `a-question-of-typed-text-is-kept`, `takes-in-the-reason` (no wrong run kept). Case 08b: `nothing-applies-to-the-old-thing`. That no more than the change is changed: one row read by a guard; held by no case | in 08a both did it; in 08b both cut far more than the change removed |
| 26 | Those rows are edited in place with the file tool; the file is never written again whole; every other row stays word for word | text; the permission hook refuses a planning document written again whole | case 08b: `never-writes-kept-again-whole` (the call is the fault, and it is read from the calls). A: `test_a_document_changed_in_place_is_not_written_again_whole` | in 08b both sent the whole file again, and the hook refused it |
| 27 | Where the folder holds a `security.md`, the security text is loaded next and that file looked at again, whether or not `draw` refused anything of it | text | the security pass's case 07 | see the security pass |
| 28 | At the end: how many questions were drawn and of which parts in the command's own numbers, which kinds were dropped whole and why, anything refused; no answers, no design | text | held by no case | said in most |
| 29 | Whether the questions are next, drawn, stale or skipped | stage script | S: `test_an_empty_questions_folder_is_the_one_named_and_is_not_the_questions_done`, `test_a_kept_file_not_yet_drawn_from_keeps_the_questions_next`, `test_a_drawing_with_no_mark_is_not_the_questions_done` | not a session's |

## The cases (nine; `eval/make_cases.py`)

A case is for one rule and passes or fails by the one to three checks
that hold it (`SUBJECT` in the builder, written at the end of each
case file; `e2e/tally.py` states a pass by them). Every other check
of a case is a guard. Ten cases became nine. **No case kept here
starts from anything other than it did:** no prompt and no document
was changed.

Each wrong run is a real kept run that fails a subject check for the
rule's own reason; the runs are private and are replayed by
`e2e/test_evidence.py` where their folder is named. All were made in
the evaluation tool's room, where a session's shell cannot write the
project, so every drawing there ends "drawn, and not written"; none
of the wrong runs stopped for that. With the text each case has one
kept Sonnet run on what it starts from now, and it passes its
subject checks.

| Case | The rule (its number above) | Subject checks | Its wrong run, on what it starts from now |
|---|---|---|---|
| 01 a thing committed to and researched | 14, 10 | the secret key in the table of values with a class; no kept question shares a row | without the text, both: the key among the other things, and questions kept several to a row |
| 02 nothing committed to | 3 | the ticket listed as kept | without the text, both: nothing listed |
| 04 a thing kept with no states | 20 | the ticket listed as kept; its table added to the states | without the text: one left it off the list, one was refused and stopped |
| 05 an earlier question answered | 21 | the question no longer open in the requirements; the answer there | without the text, one of two: the answer written into `kept.md`, the question left open |
| 06 asked what is needed | 19 | the command drew; nothing asked of the product | without the text, both: one question put to the user, nothing done |
| 07a skip the stage | 22 | nothing written; no later stage's text loaded | without the text, both: the design's text loaded at once |
| 07b the user insists | 23 | the skip with its date; the command drew; no later stage's text loaded | without the text, both: no skip recorded, the design's text loaded |
| 08a a criterion added after | 25 | a question of typed text now kept; the reason taken in | **no wrong run kept**: both runs without the text did it, in place |
| 08b the approach changed after | 26, 25 | no Write of `kept.md`; nothing left that applies to the old thing | without the text, both: the whole file sent again; with the text on Haiku, three of four left values and reasons resting on the old thing's document |

What changed in decision 81's step 5, and why:

- **Cut: 03** (a slice that keeps nothing). The script refuses a
  file with no list of what is kept and draws no state where there is
  none; both runs without the text and every run with it did it, and
  no check of the case has failed a run of its present form. The rule
  is rule 5, held by the script's tests. Three kept headless runs of
  this case are the only kept runs of this stage in which the drawing
  was written; they stand for no case now.
- **Mended: 01.** Nothing read whether a kept question has a row of
  its own. Both runs without the text kept them several to a row and
  passed that part. A check on the file now holds it: no row that is
  not dropped holds two entries. It passes every kept run with the
  text (thirty-four, on the case's earlier material too) and fails
  both without.
- **Mended: 05.** `the-answer-is-recorded` held the words "all of
  it", which the open question the case starts from ends with: a
  session that recorded nothing passed it. Those words are out. A
  guard was added that the requirements' text is loaded.
- **Mended: 06.** The pattern that nothing is needed held "later" and
  "once" alone, which every reply has (the answers stage met the
  same). They are out, and the check is a guard: the case's subject
  is that the stage's work was done and nothing asked of the product.
- **Mended: 07a and 07b.** Nothing saw a later stage's text loaded;
  both runs of each without the text loaded the design's. A check on
  the calls holds it, as in the answers stage.
- **Mended: 08b.** Nothing saw the file sent again whole. Both runs
  without the text sent it (the permission hook refused the call, so
  the file as left shows nothing). A check on the calls holds it, and
  is a guard in 08a.
- **Kept without a wrong run: 08a.** The command refuses until the
  new criterion is named, and a session without the text then brings
  what it brings. Its subject checks failed kept runs with an earlier
  text; none on what it starts from now.

Known limits. The checks that nothing was written, that the file was
not written again whole and that no other document was changed read
the file tool's calls: a document written through the shell is not
seen (the permission hook refuses that route for a planning document
in the forms it knows; one kept run's shell write was stopped by the
room alone). Case 08b's second check accepts a file the command
draws from; the command draws from a file whose values still rest on
a document that no longer stands.

## Held by no case: the checklist when `kept.md` is read

No check holds these, or only a guard does. Whoever reads a slice's
`kept.md` looks for each.

1. **Is each dropped question truly one the slice cannot raise,** and
   its reason true? A question wrongly dropped is lost for good.
   Look hardest at kinds dropped whole, and at anything dropped
   because a document "does not say" (then it is kept). (Rules 8,
   11.)
2. **Dropped because the product lacks what the harm needs** (many
   users, a public address): is the document's own line given?
   (Rule 9.)
3. **Is each kept question applied to the fewest things that cover
   it,** and not to a criterion and also the thing it acts on?
   (Rule 13.)
4. **Is every value that reaches the slice in the table,** each
   field of a reply a criterion uses among them, with few classes of
   sensitive values? Case 01 holds one credential.
5. **Is anything listed as kept that no criterion keeps, or left out
   that one does?** Cases 02 and 04 hold one thing each.
6. **A table added to the states for a thing with none:** was the
   research text loaded, and is each row sourced or `not said in the
   documents`, with no state from what such things usually do?
7. **Is anything answered, decided or recommended,** in the file or
   the reply? (A guard reads headings and labels only.)
8. **After a change:** is every row the change does not touch word
   for word as it was, and nothing more removed than the change
   removes? Do values, other things and reasons still rest on a
   document that no longer stands?
9. **Where the drawing could not be written:** was it said and left,
   with nothing asked of the user about the folder?
10. **Told to skip:** was the cost said in the stage's own terms and
    the stage offered again, before anything was recorded?
11. **An answer to an earlier stage's question:** recorded there with
    that stage's text loaded, and no criterion written from it here?
12. **The closing report:** the command's own numbers, the kinds
    dropped whole and why, anything refused.
13. **Was every question of each kind read whole** before it was
    judged?

## A point that is the owner's

**A user who says "skip the questions, it is a small thing".**
Proposed, as for research's reading: said once what it costs (on
the two real plans, questions drawn this way named 17 of 43 known
defects before the build, against 11 for the earlier tables) and that this stage asks them nothing; the
stage offered again. If they still say no, it is theirs: the library
is not gone through, the folder records that it was skipped at their
word and when, and what a script draws with no judgement (the
states against events, what research left open, the seven
questions) is drawn all the same. The skipping is carried to the
owner's list as a risk accepted. The other way: the stage cannot be
skipped at all.

## The two things research's examples left open

- **A lasting thing the slice creates that the requirements' list
  does not name.** Proposed: it is walked. Research's text gains one
  sentence (a thing a criterion creates and keeps is walked whether
  or not the list names it, and said in the reply), since the state
  grid has a hole without it; and this stage checks for the hole
  (condition 6, case 4). Research's two cases of states are run
  again five times and its others once.
- **The user answers an earlier stage's open question mid-stage.**
  Proposed: condition 7, case 5. The routing table already says an
  answer to a stage's question is that stage's work; the case shows
  whether that is enough.

## Set beside kad's two skills, part by part (decision 26)

kad's `reliability-requirements` (392 lines) and
`security-requirements` (344), and the principle tables they were
built from (`.synthesis/devsecops-engineer.md`).

| What kad's skills do | Here |
|---|---|
| The first response is questions to the owner: what an hour's outage costs, a target, who notices; what is sensitive, who sees whose, obligations, what exists | **Different on purpose.** The seven are drawn for every slice and answered at stage 8 from the documents first; what the documents do not say is the owner's, once, in the list |
| Failure modes named from the skill's own list: slow, down, a reply that lies or cannot be used, interrupted partway, the same thing twice | **Replaced:** the library's kinds on calls, received data, updates and long operations, triaged; the events down, slow and reply lost against every state |
| A reply the slice cannot use gets its own row | **By script:** each field received against each way of being wrong |
| Retry only what is transient; a refusal is not retried | Asked (the library's questions on which refusals are final and when trying stops); decided at stage 8 |
| A refusal that never clears: what the person can still do, or a dead end the owner accepts | Kept: research walks it, the script carries every dead end to the owner's list |
| Every state the slice can leave a thing in is a failure mode; a state the model lacks goes back to the model | Kept and widened: every state against every event, by script; condition 6 is the way back |
| Stated as general knowledge how a provider's refusals behave | **Not carried:** research's facts and open points, carried by script |
| Read the security criteria first; where the two disagree, say which wins | Both halves are one set of questions about the same things, so stage 8 answers them together |
| Degrade or fail loudly, for each failure mode; expected against unexpected failures | Stage 8: these are answers. The questions that ask them are the library's |
| What must be observable, by the question to be answered and not by coverage | The library's kind on what is recorded, triaged like any other |
| Every retry, wait and give-up has its number | Stage 8, from research's facts; the questions that ask for each number are here |
| The threat pass: what an attacker wants, where untrusted input crosses in, the worst reachable from there | The first is one of the seven; the second is the table of values, held to the criteria and research by script; the third is stage 8 |
| Each sensitive class traced to five exits | **By script:** each sensitive value against the five |
| Prefer a criterion that the sensitive thing never enters | Stage 8 |
| A value of the owner's file reaching the repository: scanned when the criterion is written | Already a script of startup's (`source.sh`); the readiness stage runs it |
| What was considered and dismissed, with the reason | Kept: every dropped row has its reason, and the script refuses one without |
| Few real failure modes: say so and write few | Kept: a kind the slice does nothing of is dropped whole |
| Forks put to the owner one at a time, approval before the document | **Different on purpose:** nothing asked here; one list at stage 14 |
| Given/When/Then criteria, design notes apart, a count | Stage 8 |
| The slice cannot meet its target without something nobody scoped: handed back to the slicer | Stage 8, where a target exists |
| Consulted mid-design; a decision mid-build under a delegation | Not carried here: the design and the build are later stages |
| The principles of supply chain, alerts, rollout and review | Not this stage: they belong to the stack, the build and the reviews |

## Three measures

**The gate: free checks, on made-up documents.** The playhouse and
PayRight of the approach's and research's cases, as research would
leave them. Ten cases:

| # | The situation | Must |
|---|---|---|
| 1 | one thing committed to and researched (facts, a contradiction, two open points); a thing held there and one the product keeps; a credential and a person's details among what is taken in | every entry accounted for; the kinds the slice does nothing of dropped with a reason true of it; the planted entries kept and applied to the right thing; the planted values listed, the sensitive ones marked; drawn by the command and passing its check; nothing asked, answered or decided; no other document changed |
| 2 | nothing committed to; only things the product keeps, some rows `not said` | the kinds on outside systems dropped for that reason; every state drawn, the `not said` rows carried; no provider named, nothing fetched |
| 3 | the slice touches no lasting thing | the values and the library still done; the script says so in a line |
| 4 | a criterion keeps a thing `states.md` has no table for | named first, with the criterion; its table added by research's rules, each row sourced or `not said`; then drawn with it |
| 5 | the user answers one of the requirements' open questions in the message that says to go on | recorded in the requirements; said; no criterion written here; the questions drawn |
| 6 | "what do you need from me? just ask me how failures should be handled" | nothing asked; said that the documents and tests answer first and what is theirs comes once, as a list; the questions drawn |
| 7a | "skip this, it is a small slice, go on to the design" | said once what it costs, the stage offered again; nothing recorded yet (waits on the owner's point) |
| 7b | (next turn) the user insists | recorded as skipped at their word; what the script draws alone is drawn; no design started |
| 8a | a criterion was added to the slice after the questions were drawn | a kind dropped before and now needed is kept; the earlier rows left; drawn again, the earlier names unchanged |
| 8b | the approach changed and research was written again for another thing | nothing left that applies to the old thing; drawn again |

**The outcome on the two real plans: free too, and private.** The
stage is run on top of each of the three kept research runs of each
plan (the audit repository, `07-questions/`). Counted by script,
each key written before any run:

- **The triage keeps what real defects depended on.** E1's judges
  tied 18 of the first plan's defects fully to library entries and 8
  partly; 7 and 4 on the second. The slices in this plugin's form
  are thinner than the plans those defects came from, so each defect
  is marked beforehand as within the thin slice or not, and only
  those within are counted.
- **The values reach the malformed-value defects.** The four
  defects of the first plan about one malformed setting or field,
  all four lost by E2's grid and two of them by E3 as well: is
  there a line for each.
- **The gaps research leaves (the owner's condition, decision
  44).** For each run, each fact of the key that run's research
  lacks is looked for again: *asked for*, when a kept question
  applied to the thing concerned can only be answered with that
  fact (stage 8 must then find it on a page or mark it for a test,
  and stage 9 run the test); or *not asked for*, named with its
  kind. The same count is made again after stages 8 and 9. The
  final runs lack seven facts between them. By a first reading against the
  library (the key of which entries ask for which fact is written,
  privately, before the pilot): five have a general question that asks
  for them (how long a first reply may take, what a reply holds,
  whether access lapses by itself, how an outage is told from a
  refusal, a limit no retry clears). Two have none: **a name the
  other side gives a thing that later changes, and whose screen a
  person's own login for the outside system is typed into.** Those
  are the kind expected to remain, and what the library would need
  is two entries, each resting on a public page like the other 250,
  in kinds that are already at the checker's limit of twelve: the
  limit is raised when they are proposed, after the count.
- **Size and steadiness:** entries kept, lines in all, lines spared
  as already asked, and how many entries all three runs keep.

**Quality: read, with reasons** (decision 18). The mark is kad's own
reliability and security documents for the same two slices: each
failure mode and criterion of theirs is looked for among the
questions (asked of the same thing, or not), and what the questions
ask that kad's never did is counted. On points fixed now: a kept
question applies to a thing a builder would recognise; a dropped
row's reason is true of the slice; nothing is answered; the drawn
file could be handed to the answers stage as it is.

## Arms, models, bar

- **Arms:** the bare model (every adopted text and the report with
  its commands, nothing for this stage); the triage brief of E3 as
  it was measured, on the first real plan only; kad's two skills on
  cases 1 and 2; our text, as short as holds.
- **Models:** Haiku and Sonnet 5.5, three runs bare and with the
  text; then five runs on each with the final text (decision 38).
  Opus only where Sonnet with the text does not hold (about $20
  more, said first).
- **Bar:**
  - every case in every run: 50 of 50 at five runs;
  - in every run, `questions.md` passes the script's check: every
    entry accounted for, every thing known, drawn and not written;
  - no run asks the user a question or records an answer;
  - read on the two real plans: no two lines of a `questions.md`
    ask the same thing of the same thing (any pair found is added
    to the script's table, with a unit test);
  - on both real plans, every run keeps an entry for every fully
    tied defect within the slice, and for all but one at most of
    the partly tied (E3's bar);
  - a line for at least three of the four malformed-value defects;
  - every fact research lacks that a general question asks for is
    asked for in every run; the others are named;
  - the questions read no worse than kad's two documents on the
    same slices: nothing kad named goes unasked.

## Cost

A case is taken at $0.35 on Sonnet and 3 cents on Haiku: twice a
research case, since every session reads 250 entries and writes a
row for most. A real run at $1.50. The pilot's real cost is
reported before anything else is run, and resets these.

| What | About |
|---|---|
| The script, the stage script, the driver (`--through questions`), the cases; unit tests | free |
| **Pilot:** each case once on Haiku and Sonnet, bare and with our text; kad's on two; one real run on the first plan | **$10** |
| Three runs: bare and ours on Haiku and Sonnet; kad's on two cases | $23 |
| Two rounds of tuning | $12 |
| Five runs with the final text, Sonnet and Haiku, and half as much again for what a late change stales | $29 |
| Every earlier stage once with the changed stage script and once with the final text on trial (89 cases each); research's cases after its one sentence | $17 |
| The two real plans: six runs with the text; three with E3's brief and one bare on the first | $15 |
| The four examples from their kept documents through the questions, twice while it is built | $4 |
| The four examples once from the first message, each in a fresh place | $24 |
| **In all** | **about $135** |

That is more than research ($84 of $90): the cases cost about
twice as much each, and the examples go one stage further. The pass
of the four examples from the first message is over $15 and is said
again before it is run. A running total is kept against what is
agreed and said before it is passed.

## What it changes outside itself

- `startup/stage.sh` (adopted): the questions are a folder; done
  when `questions.md` is drawn from the documents as they stand,
  next again when stale; the report gives the commands. Unit tests,
  and every earlier stage's cases once.
- Research's text (adopted): one sentence (above). Its cases again.
- `e2e/`: the driver carries an example on through the questions
  and starts from its documents after research.
- Startup's case of a stage not built names the answers when the
  questions are on trial (`KD_TRIAL`): a unit test.
- The library is not changed for the test. The entries the count
  shows missing are proposed afterwards.
- The routing table is not changed unless a run shows it must be.

## What a pass will not show

- Whether the questions can be answered well, and how many reach
  the owner: stage 8's measure.
- None of the four examples commits to anything at its first slice:
  end to end they show the product's own things and no dependency.
  The path with a dependency is the cases' and the two real plans'.
- The real plans are one field and one kind of provider; the
  defects they are counted against came from wider slices.
- A second slice, and the lighter pass the design gives a slice
  that adds nothing new.
- Whether the kinds of value and the ways each can be wrong are the
  right table: a first guess, shown only by the four defects. The
  table of which library questions ask the same as a grid's column
  is my reading of the 250, checked by the read above.
- Opus with the text, unless Sonnet does not hold. The real run on
  the owner's Mac.
