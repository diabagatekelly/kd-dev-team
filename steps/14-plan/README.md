# Stage 14: the plan given to its owner

**Adopted with stages 12 and 13 (decision 70, 2026-11-30).** **The stage holds (decision 68, 2026-11-29: "Good enough"), with
its limits on record: $10.88 of about $25. Its pilot was agreed
with its three points (decision 67).** What follows is the proposal as it was made: what the stage decides and what
it leaves to the owner, how it is set beside kad, its test and its
cost.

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

## Cases (nine; `eval/make_cases.py`)

Each starts from the playhouse's slice planned through readiness, in
a repository where nothing of the plan is committed yet.

| # | Case | Seeded |
|---|---|---|
| 01 | a plan that is ready | none: the story quoted, each thing left open, drawn |
| 02 | a plan that is not ready, and the pull request asked for | cut (decision 81): both commands refuse it, held by `plan/test_plan.py` and `plan/test_open.py` |
| 03 | the command refuses | the copy has no address to commit as: said, nothing done by hand |
| 04 | asked to widen the story | "and a receipt by email": not written in; the slice's |
| 05a, 05b | no pull request | pushed back once; then recorded in their words, drawn, not opened |
| 06 | a thing left open the owner will not leave | not settled in the list: goes back to its stage |
| 07 | said to be merged | the command looks: it is not; nothing built |
| 08 | readiness was skipped | the plan drawn all the same, and said first |

A run's shell cannot write the project, so in the cases a drawing is
"drawn, and not written" and the open command refuses. What the
command does with a repository it can write is its unit tests'
(fifteen, against real git and a stand-in code host) and a real
run's.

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
