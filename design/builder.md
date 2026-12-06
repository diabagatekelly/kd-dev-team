# The builder: a plan

**Replaced 2026-12-06 by `build-phase.md`, the one page for the
build and the review.** Kept as the record of how that page was
reached; where they differ, that page stands.

Written 2026-11-30, from the owner's review of what kad's builder set
out to do and where it went wrong, and their word on six opening
proposals: "I will go with all your suggestions, I think this will be
a good place to start, then we can iterate" (decision 71). This page
is the plan for the part of the build that writes code: stage 17 of
`build-and-review-phases.md`, and what stages 15, 16 and 18 must hand
it and take from it. **Nothing here is built, and nothing has been run
by a session.** What the owner has still to decide before any of it
is written is one list, in section 8.

**Changed since this was written** (2026-12-04): a project is now
planned on the user's own machine, and the VM is for the build alone
(decision 79). Section 7 says what that asks of stage 15. And a real
plan has reached `Ready`: the owner's second, made by hand on
2026-12-03.

## 1. What the builder is for

What the owner wanted from kad's builder, and what became of each:

| Wanted | In kad | Here |
|---|---|---|
| Tests that say what the product does, written first, each able to fail | held: tests before code, seen failing, a break caught on purpose | kept, and made one test at a time again |
| Tests in proportion: coverage as the result of testing real behaviour, never padding | a step failed on any changed line no test ran, and a review listed every export and branch with no test. Nothing said when to stop: each criterion tested at two levels, its wording sentence by sentence | the plan's criteria are the list; a break no test notices is the only reason for a test beyond it |
| Proof by breaking the code, not by a figure | held, but run once at the end as a score | run at each step, as the audit of the step's tests |
| A problem caught where it is made | a reviewer reading each step: each reading a launch, each finding a fix; findings spent on what a tool decides | the stack's checks, run by the builder in each cycle while it still knows why the code is as it is |
| A fix made with the same care as a build | fixers followed a reviewer's guess at the mechanism and wrote tests that could not fail: the second source of defects | fewer fixes, each from something run; the fixer handed a failing test |
| The builder builds and does not decide | about twenty decisions taken in the middle of one build; fixes that grew into new stories | a gap in what is built goes back to planning; a finding that needs a new criterion is its own item |
| A fresh builder a step | helpers copied, sentences pinned, because each saw one step | each builder handed a list, made by script, of what exists |
| A sound structure | held | kept: the design's parts are what the builder builds inside |

Kad judged code three ways: by reading it, by measuring it and by
running it. Nearly all that failed came from reading. All that worked
came from running: the first failing run, the break made on purpose,
the test through the real parts, the cold read. The builder here is
held by what runs.

## 2. The cycle

The builder is test-driven, one test at a time.

**The list.** The criteria of the step, as stage 16 names them, each
by its name in the plan. The builder does not add to the list.

**The outer cycle, a criterion at a time.**

1. *Red.* One test for the criterion, at the outermost level the
   project's tests can drive (a request, the page, the command line),
   through the real parts, faking only the wire to an outside system,
   the clock and chance. It names the criterion. It is run and seen
   to fail on what it asserts, not on a missing part or a mistake in
   its own setup.
2. *Green.* The least code that passes it. Nothing the test does not
   ask for.
3. *Tidy.* The stack's size, lint and duplication checks are run on
   what changed, and the code is changed until they pass, with the
   tests still green. The builder never raises a limit, adds an
   ignore or edits a tool's settings: those are the stack's.

**The inner cycle, only when needed.** Where the least code needs a
branch the criterion's test cannot reach (an outside system that
fails part way, the edge of a sum, two requests at once), a small
test for that branch is written first, named for the branch, and
seen to fail. It asserts nothing a criterion's test already asserts.
The fault is put in at the part the design names; all inside it is
real.

**The audit, at the end of the step.** A script changes each line the
step added, one small change at a time, and runs the tests. A change
no test notices means one of two things, and the builder says which:

- the line was written ahead of any test: it is deleted;
- a test is missing: it is written, seen to fail on that change, and
  names the criterion or the branch it holds.

A line of the step that no test runs is read the same way, and the
first answer is to delete it. Coverage of changed lines stays one of
the stack's checks; it no longer asks for a test.

**The commit.** The stack's one `check` command, green, as its own
command and its output read; then the commit, a step a commit, naming
the criteria it completes.

## 3. The rules that hold throughout

- **One test a criterion.** The same thing is never asserted at two
  levels. No test for a constant, a type, or wiring a criterion's
  test already passes through.
- **Words shown to a person are held once.** The builder is told
  where they live; a test asserts on the name, not the sentence typed
  again.
- **What exists is used.** Before the step the builder is handed a
  list, made by script, of the test helpers and the shown words
  already in the project. One that exists is used, not written again.
- **Every run is real,** and files change through the editing tools,
  not the shell.
- **Inside the step.** A fault met in older code is a line of the
  report, not a change.

## 4. A gap

Something the builder needs that the plan does not say. One question
sorts it: would the answer change what is built, or only how?

- **Only how** (a name, the order of two checks with one outcome):
  the builder decides, and says so in its report.
- **What is built** (a rule, a state, a number, a message, what a
  person can do next): the builder does not invent it. It goes back
  to the planning stage whose it is, is settled and drawn again
  there, and the build goes on from the plan as it then stands.

**Open:** whether the builder stops at once, or builds what the gap
does not touch and then stops. Kad built the rest.

## 5. A fix

- Only what was confirmed by running something is fixed: a failing
  check, a break no test noticed, a fault a reader reproduced.
- The fixer is handed a test that fails on the fault, at the level
  that reaches it, and what the fault is. It is not handed a
  suggested mechanism.
- Where a criterion's test should have caught it, that test is
  corrected, not joined by a second. A test that is rewritten keeps
  what it asserted.
- A finding whose answer needs a new criterion is not fixed here: it
  goes to planning and is built as its own item, in its own pull
  request.

## 6. What a script does, and what a session does

| By script | By the session |
|---|---|
| the step's list: its criteria, by name | the tests and the code |
| what exists: test helpers and shown words | which of the two things a surviving change means |
| traceability both ways: every criterion of the step named by a test, every test naming a criterion or a branch | sorting a gap |
| the audit: one small change a line, the tests run, what no test noticed | the report: what was decided, what went back, what was met in older code |
| the stack's `check`, and its parts for the tidy step | |
| the drawing of the step, stamped, as in planning | |

The stage follows planning's pattern: a script with `next`, `draw`
and `state`, a document of the session's own judgement, a stamped
drawing, and `startup/stage.sh` naming the next stage.

## 7. What the builder needs from the stages beside it

- **Stage 15, the start:** a branch from the merged plan, the
  manifest and lockfile from the stack as drawn, `check` green on an
  empty project, the register of criteria.
- **Stage 16, the order of work:** the slice cut into steps, each
  naming its criteria and the test through the real parts.
- **Stage 18, the finish:** changes with this plan. The audit moves
  from the finish to each step; the finish keeps traceability over
  the whole slice, the README followed on a clean clone, and what the
  next slice needs.

**Since decision 79, stage 15 is also where the VM begins.** Planning
no longer makes one, so the start of the build does, and it starts
from what planning left: a plan merged in the project's repository,
on the user's own machine. What exists for it, built and unit-tested
when planning ran inside a VM and no longer reached by the startup
report: `startup/machine.sh` (`inspect`, `install`, `secure`,
`create`, `web lock`), the list of sites a VM may send to, and the
stack's `## The VM` (the runtime and the hosts an install fetches
from). What nothing says yet, and section 8 asks:

- how the merged plan and the code reach the VM, and how the built
  branch comes back out to be sent and opened as a pull request;
- whether a VM is ever given the user's sign-in to the code host;
- how the startup report on the user's machine knows a build is next
  and hands over, now that its rows about a VM are gone.

## 8. Open: the owner's, in the order they block the work

One list, from this page and from section 7 of
`build-and-review-phases.md`. Each has what is proposed; none is
decided. They are put to the owner one at a time.

**Before anything is built**

1. **How the builder, and stages 15 and 16, are tested before they
   are adopted.** Known: scripts are tested free on three systems; a
   session's behaviour needs a small product to stand on; a whole
   build is dear ($38 to $65 for a first slice in kad). Proposed:
   the made-up playhouse slice built once and kept as the fixture,
   with faults seeded into it, where a run is cents to a few
   dollars; one real build only where a question cannot be answered
   another way. The measure and the bar are not yet proposed.
2. **Where the build's VM comes from, and what it may reach**
   (decision 79). Proposed: stage 15 makes it, with the user's yes,
   from the project's repository as it stands after the plan is
   merged; its web is locked to the stack's hosts; it is never given
   the user's sign-in to the code host, and the branch it builds is
   fetched out and sent from the user's own machine, as an audit
   record is. The other way is a VM that holds a token and opens the
   pull request itself: fewer steps, and the user's sign-in beside
   packages nobody has read.
3. **Which plan the first real build is made from.** The owner's
   second plan reached `Ready` and is theirs to build by hand. For a
   measured build the design asked for a product of another kind
   than the stages were tuned on. Proposed: the fixture for the
   cases, the owner's plan for their own hand test, and a held-out
   product only if those two leave a question open.

**Before the builder's text is written**

4. **A gap met in the build: stop at once, or build what it does not
   touch and then stop** (section 4). Kad built the rest. That a gap
   in what is built goes back to planning, and is never decided in
   the code, is this plan's and not open.
5. **A fresh builder a step, or one for the slice.** Proposed: fresh,
   handed the list of what exists; measured on the first pilot.
6. **A reviewer beside the builder at each step.** Proposed: none.
   The stack's checks and the audit of each step stand where the
   reading reviewer stood; one is added only if the first real build
   shows mistakes being built upon.
7. **The limit on a slice's build, in money and hours, and what
   happens at it.** Proposed: said once before the build; at it, stop
   at the end of the step in hand, leave the branch, say what is
   built.

**Before the review's stages are written**

8. **Three cold readers, or one.** Proposed: three for a first slice
   and for one that adds a dependency, a lasting thing, stored data
   or a secret; one otherwise.

**Measured on the first pilot, not decided:** what the audit costs in
time at each step (kad's pass over a whole slice took 13 minutes),
and what one test at a time costs against a batch. Both are said to
the owner before anything is built on them.

## 9. Order of work

Free first, as for every stage: the scripts and their unit tests
(the list, what exists, traceability, the audit), the session's
text, the cases. Then the measure, the test and the cost as one
proposal to the owner, and nothing paid before their yes. Stages 15
and 16 are built before it, since the builder stands on what they
hand it.
