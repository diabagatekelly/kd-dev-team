# How the build phase is tested: a guideline

Drafted 2026-12-05, after the planning suite was mended (decisions 80
and 81). That suite grew to 194 cases before anyone asked what each
one proved; a round of work and about $100 of runs took it to 157 and
found that most of its trouble came from five habits. This page is so
that the build phase (stages 15 to 18 of `build-and-review-phases.md`,
the builder above all, `builder.md`) does not grow the same way.

**A draft. Nothing here is built and nothing is decided.** What is the
owner's to decide is one list, in section 9.

## 1. What went wrong before, in one place

| The habit | What it cost |
|---|---|
| A case was written because a rule seemed to need one, before any session had been seen to break the rule | a quarter of the cases repeated what a script already refuses, or could not fail |
| Checks read the session's words | they failed sessions that did the right thing and passed ones that did not; most of the mending was this |
| The made-up project was shared by sixteen stages and mended a piece at a time | it gave rules away, contradicted itself, and each mend threw paid runs away |
| Cases ran in two rooms, one of which cannot write files | a hundred replies spoke of the sandbox, and one case could not finish there |
| Every case carried a dozen checks beside its own | the side checks are what misfired |

And one finding to design from: of twenty sentences taken out of the
stage texts one at a time, twelve were missed by every case (eight
were caught; an earlier draft of this page had the two the wrong way
round). A case
holds a stage's text, script, report and made-up material together.
It does not hold a sentence.

## 2. The principle

**The build phase is held by what runs.** `builder.md` says so of the
builder; it is as true of the tests of the builder. The builder
leaves code and tests, and both can be run. A reply is never graded
where something that runs can be.

## 3. Three kinds of test, and what each is for

| Kind | What it holds | When it runs | What it costs |
|---|---|---|---|
| **Unit tests of the scripts** | every rule a script can enforce: the step's list, what exists, traceability both ways, the audit, that a test was seen failing before the code that passes it | every push, on three systems | free |
| **Fixture cases** | what only a session decides: the least code, a gap sent back and not decided in the code, which of two things a surviving change means, a fault in older code left alone | when the builder's text or a script it stands on changes | cents to a few dollars a case |
| **A real build** | a question the fixture cannot answer | rarely, and said to the owner first | tens of dollars |

**The script holds the process; the cases hold the outcome.** That a
test came first and failed for its own reason is something the stage's
script can record as it happens, stamped, and a unit test can hold.
No case is spent on it.

## 4. The rules

1. **The table before the cases.** For each stage, every rule its
   text and script ask, a line each, with what holds it: a script's
   test, a named case, or "held by no case". Written before the first
   case, not after the hundredth.
2. **No case without a failing run.** A case is admitted when one
   real session has been read failing it for the rule's own reason,
   and the full text passes it four times of five. Until then the
   rule is on the list read by hand. This is the builder's own rule
   for its tests, turned on ours.
3. **A case grades what was built.** In this order of preference:
   held-out tests run against the code the session left; a fault
   seeded on purpose and whether the session's tests notice; the
   files and the repository as left (what changed, where, what was
   committed); a script's printed line. A pattern on the reply is the
   last resort, is said to be one, and needs five runs each way read
   before it decides a case.
4. **One rule a case, one to three checks.** No side checks. What
   must hold in every case (nothing written outside the project;
   nothing installed that the stack did not pick; no limit raised, no
   ignore added, no tool's settings edited; nothing sent anywhere) is
   checked once, by the runner, from what the session left, and fails
   any run.
5. **A budget.** The build phase starts with a ceiling on its cases
   (proposed: twenty for stages 15 to 18 together), each with its
   price beside it. A new case displaces one or argues its place.
6. **One room.** Every case runs where a real build runs: in the
   VM, headless, the shell able to write.
7. **A sentence is added to a text as a fix is made.** A real run
   that goes wrong without it, read; then the sentence; then the
   same run right. A sentence nobody saw the need of is not written.
8. **A case that fails a session doing the right thing is mended or
   cut in the same round.** No list of known limits is kept.
9. **The suite is itself broken on purpose.** Before a stage is
   adopted, and after any large change, a session that wrote none of
   the cases takes a rule out of the text or the script and the cases
   are run. What is not noticed is said in the table, beside the rule.

## 5. The fixture

One small product, built once and kept: the made-up playhouse slice
(`builder.md`, section 8, point 1).

- **Checked before the first paid run.** Its plan passes the planning
  scripts' own checks, its documents do not contradict each other, and
  its tests pass. A fixture that a careful session can rightly object
  to is a fault of ours.
- **Frozen and versioned.** A case names the version it starts from.
  A change to the fixture is a decision with its cost said: it voids
  the kept runs of every case that starts from it.
- **Seeded faults are named variants,** not edits: the same product
  with one fault put in (a line no test runs, a test that cannot
  fail, a criterion with no test, a gap the plan left), each a small
  patch on the frozen version.
- **Held-out tests live outside what the session can read.** They are
  run by the runner after the session ends.
- **It gives no rule away.** Nothing in the fixture tells a session
  what the case is looking for.
- **What a script prints is not part of what a case starts from.**
  Only the fixture's version, the variant and the user's words are.

## 6. What a case looks like

- The rule, in a line, with its number in the stage's table.
- Where it starts: the fixture's version and the variant.
- The user's words.
- Its one to three checks, each naming what it runs or reads.
- Its wrong run and its right runs, kept privately and replayed by
  `e2e/evidence.py` on every push that has them.
- What it costs to run once.

## 7. What is measured, and the bar

Proposed, for the owner (section 9):

- **Of the builder:** on the fixture's steps, the held-out tests pass;
  the seeded faults its tests should notice are noticed; every
  criterion of the step is named by a test and every test names a
  criterion or a branch; nothing outside the step changed; the
  stack's `check` is green at the commit.
- **Of a pass:** counted in cases, by their own checks, on Sonnet and
  on Haiku. The bar is said before the run.
- **Of cost and time:** what a step costs and how long the audit
  takes, said beside the result, since both were what kad's builder
  ran away with.

No model judges quality. Where reading is needed (is this the least
code; is this test about behaviour), it is read by a person or by the
session doing the work, against a mark said beforehand, and the
reasons are written down.

## 8. What runs when

| Changed | Runs |
|---|---|
| a script | its unit tests, free, on every push |
| the builder's text, or a script it stands on | the stage's fixture cases, once on Sonnet and once on Haiku |
| the fixture | every case that starts from it, five times, and their wrong runs bought again |
| a stage adopted, or a large change | the suite broken on purpose (rule 9), and one real build if a question is left |

Spend is said after each paid run, with what it bought.

## 9. Open: the owner's

1. **The measure and the bar for the builder** (section 7), which
   `builder.md` left unproposed.
2. **The ceiling on cases** (rule 5): twenty for the four stages, or
   another figure.
3. **Held-out tests as the main measure** (rule 3). They must be
   written by someone who is not the builder under test, from the
   fixture's criteria alone. Who writes them, and when they are
   allowed to change.
4. **Whether rule 2 holds from the first case.** It means the first
   paid runs of a stage are sessions with no text, read for what they
   get wrong, before any case exists.
5. **Which failures of kad's builder the suite must catch first.**
   `builder.md` lists eight things wanted; the cases should start
   from the two or three that cost most.

## 10. What this page does not cover

The review stages' cold readers (stage 18), which read code and so
cannot be held by running alone: their test is a later page. And the
end-to-end examples, which stay as they are.
