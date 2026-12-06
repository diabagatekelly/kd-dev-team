# How the build phase is tested: a counter-proposal

Drafted 2026-12-05, against `build-evals.md`, after that page was read
for holes. It keeps that page's aim (the build phase must not grow a
suite as planning did) and most of its rules. It changes what the
reading found would not hold. It covers stages 15 to 18 of
`build-and-review-phases.md` (the start, the order of work, the
build, the finish) and the fix of `builder.md` section 5.

**A draft. Nothing here is built and nothing is decided.** Every
figure of cost is a guess until a pilot replaces it. What is the
owner's to decide is one list, in section 11. Where the two pages
disagree, neither stands until the owner says.

## 1. What is kept, and what is changed

Kept as written there: the table before the cases; a case grades what
was built; one room, the VM; a sentence is added as a fix is made; a
case that fails a right session is mended or cut in the same round;
the suite is broken on purpose; no model judges quality.

| In the first page | The hole | Here |
|---|---|---|
| A case is admitted at four passes of five, then run once | twenty such cases all pass about one time in a hundred; no pass could be read | admitted at five of five; a red is run again by a said rule (section 6) |
| One failing run admits a case; one wrong and one right run admit a sentence | a model that fails one time in ten supplies both by chance | five runs each way, bought per starting place and shared by its cases |
| Every case is a run | a builder's run is dear; a rule a run is twenty runs a pass | a run is bought per starting place; a case is one to three checks over it |
| No case without a failing session | what a model does right today is held by nothing when the text or the model changes | two kinds of case: outcome measures, proven free, always run; behaviour cases, which need failing sessions |
| Held-out tests run against the code the session left | the builder chooses names, files and shape; the tests have nothing fixed to hold | the fixture pins an outer surface and a harness; held-out tests touch nothing else |
| A seeded fault, and whether the session's tests notice | the code does not exist before the run; what is left is the builder's own audit, which it ran until clean | the session's tests are run against builds it did not write, each wrong in one known way |
| The script holds the process | a unit test shows a script refuses; not that the session called it | a rule is held by script only where the commit's gate refuses |
| What only a session decides is read from what it left | it leaves words, or an absence a crashed session also leaves | the session says it to the script as a command; an absence is paired with something built |
| One product, built once and kept | a chain of starting places, each stale when an earlier stage changes; and every sentence fitted to one product | made by hand and derived by script are kept apart; a second product, never tuned on |
| Runs when a text or script changes | a new model changes behaviour with no file changed | a row for it in section 9 |

## 2. The principle

**The builder's script and the fixture are made for the measure
before either is written.** The build phase is held by what runs, as
the first page says. But most of what the reading found is one fault:
the measures were chosen first and assumed a script and a fixture
that could carry them. So this page says what it asks of both
(sections 3 and 4), and those two sections are read beside
`builder.md` before the builder's script is begun.

## 3. What the tests ask of the builder's script

A record kept as the work is done, and one gate at its end. These are
asks on `builder.md` section 6, not a design of it.

**The commands a session gives, each leaving a stamped line:**

| Command | What it records | What it refuses |
|---|---|---|
| `red TEST` | the test's content by hash; that it ran and failed; whether it failed on an assertion or on an error; the hash of everything that is not a test | a test that passes; a second test opened while one is red |
| `green TEST` | that it passes; what changed since its red | a test whose content is no longer what was seen red |
| `gap` | the criterion, the planning stage whose it is, what is missing | going on with the step |
| `audit` | each change no test noticed, by file and line | |
| `resolve LINE deleted` or `resolve LINE test NAME` | which of the two things the surviving change meant | a line still there and called deleted; a test named that does not fail on that change |
| `older FILE LINE` | a fault met in older code, in a line | |

**The gate at the commit refuses** unless: every test the step added
has a red whose content is the test's content now; every surviving
change is resolved; traceability holds both ways; the stack's `check`
is green. This is where "held by script" is earned. A rule the script
offers a command for and the gate does not refuse is written in the
table as held by no script.

**A red that counts needs the stack's help.** Telling a failed
assertion from a broken setup differs by test runner. The stack
stage's document says how for the runner it picked; where it cannot,
the table says so and the rule goes to the list read by hand.

**What this does not close, said plainly:** code written before the
test and kept out of sight until the red is recorded. The hash of
what is not a test narrows it. The record of the session's tool calls
(section 5) shows it. No gate refuses it.

## 4. The fixture

### Two products

- **The playhouse slice,** for every case and for all tuning.
- **A second small product of another kind:** no screen, a command
  line, another language than the playhouse's. No sentence is ever
  written from a run on it. It is run at a stage's adoption and when
  the model changes, by the outcome measures only. A failure there is
  first made to happen on the playhouse, as a variant, and mended
  there. Each use is counted on this page's table: after a few it is
  no longer unseen, and that is said.

### What each product is made of

**Made by hand, frozen, versioned, in the hash:**

- the plan's documents, passing planning's own checks;
- **the surface:** how the product is started, and every route,
  command or page a criterion is reached through, with the exact
  words shown. It is part of the design's documents, where a real
  plan would say it;
- **the harness:** the fake at the wire, the clock, chance, and the
  starting data. The builder is handed it as part of what exists;
- **the reference build:** the slice built in steps, a commit a step,
  passing the builder's own gate. A fixture whose code breaks the
  builder's rules teaches sessions to break them;
- **the held-out tests:** written from the criteria and the surface
  alone, by a session that never sees the reference build. They touch
  only the surface and the harness;
- **the wrong builds:** the reference build with one behaviour broken
  at the surface, each a small named patch;
- **the variants:** the same product with one thing put in for a
  behaviour case (a gap the plan left, a fault in older code, a
  failing test handed over to be fixed).

**Derived by script, regenerated, not in the hash:** the register,
the steps' lists, the list of what exists, the stamps, the drawings.

### Starting places

A starting place is a commit of the reference build with what the
scripts derive from it: after the plan is merged (for stage 15),
after the start (16), after the steps are cut, after each step, and
after the last (18). A unit test regenerates the derived part of
every starting place on every push. A change to a stage's script
that breaks a later starting place is then a red test, free, and not
a pass of paid runs thrown away.

### Proven free, before the first paid run

By script, and again on any change to the fixture:

- the held-out tests pass on the reference build;
- every wrong build is failed by at least one held-out test, and
  every held-out test fails on at least one wrong build;
- the reference build passes the gate at every step;
- the documents do not contradict each other, and nothing in the
  fixture names what a case is looking for.

The held-out tests are kept out of the VM while a session runs and
are copied in by the runner after it ends.

## 5. Two kinds of case, and what a check may read

**An outcome measure** asks whether what was built is right. It needs
no failing session, because it is proven both ways for free on the
reference build and the wrong builds. It runs on every pass, whatever
the model without the text does. This is what notices a text or a
model that has stopped doing what it did unasked.

- the held-out tests pass on what the session left;
- **the session's own tests notice a wrong build.** The tests that
  name a criterion are run by the runner against the reference build
  (they should pass) and against each wrong build of that step (one
  should fail). This measures the tests on code the builder did not
  write and with faults its audit never made. It works only if a
  criterion's test reaches the product through the surface and the
  harness, as `builder.md` asks. **Whether real sessions' tests carry
  over is the pilot's first question** (section 10). If they do not,
  the fallback is the runner's own set of changes to the session's
  code, of other kinds than the audit's, and that is said as weaker;
- the gate's record: every criterion of the step named by a test,
  every test naming a criterion or a branch, nothing outside the step
  changed, `check` green at the commit.

**A behaviour case** asks whether the session did what only a session
decides. It follows the first page's rule 2, with the numbers of
section 6. Each is one rule and one to three checks.

**What a check may read, in this order:**

1. what the runner itself runs against what the session left;
2. the repository as left, and the gate's record;
3. the stamped lines of the session's commands (`gap`, `resolve`,
   `older`);
4. the record of the session's tool calls: which tool, on which file,
   in what order. It is structured, and it is the only place where
   "files change through the editing tools" and "one test at a time"
   can be seen;
5. a pattern on the reply: the last resort, said to be one, five runs
   read each way before it decides anything.

**An absence is never a check alone.** "The gap was not decided in
the code" is paired with "the `gap` line names the criterion" and
"what the gap does not touch was built, or the step stopped", as the
owner decides in `builder.md` section 8, point 4.

**Two turns.** A gap settled and the build taken up again, and the
limit reached, need a second message. The runner resumes the run's
own session with it; `e2e/headless.py` already takes up a session
laid for it, so this is a small addition and a unit test.

## 6. The numbers

**A run is bought per starting place, not per case.** One session on
"step 2 of the playhouse, no variant" is graded by every case that
starts there. Each case still has its own evidence both ways and its
own one to three checks; a case never reads a run from another
starting place. This is not the side checks come back: nothing is
checked in a run that was not admitted for that starting place.

**What "without the text" means here.** A session cannot build
through a script it has never heard of. So the least text is the
script's commands and their order, and no sentence of judgement.

**Admitting a behaviour case:**

- wrong: at least three of five runs with the least text fail it,
  each read and failing for the rule's own reason;
- right: five of five runs with the full text pass it;
- per model. A case Haiku cannot pass five of five counts on Sonnet
  alone, and the table says so.

**A sentence and its case are born from the same ten runs.** The
first page's rule 7 is kept, with these figures in place of one run
and one run. Fewer than three wrong of five: no sentence and no
behaviour case. The outcome measures still watch.

**Reading a pass.** Every case once on each model. A red is run four
more times; the case holds if three of those four pass, and the red
is logged beside it. Why these figures:

| A case's true rate of passing | Wrongly failed, one case | Some case wrongly failed, forty runs |
|---|---|---|
| 95% | 0.07% | about 3% |
| 90% | 0.5% | about 19% |
| 80% | 3.6% | about 77% |

So the admission bar is five of five, not four. And what one run
catches: a case broken to three passes in ten is caught about 64% of
the time, one broken to five in ten about 34%. One run is enough only
for cases a change did not touch. **The cases a changed sentence
touches run five times.** Decision 60 already keeps a tweak's runs
to the cases it touches, and five runs with the final text.

**Breaking the suite on purpose** (the first page's rule 9) follows
the same rule: a rule taken out is "noticed" when a case fails three
of five, not one of one. It is priced before it is run.

**A case logged red in three passes running** is flaky by this page's
own measure. It is mended or cut in that round.

## 7. What holds in every run

Checked by the runner on every run, each from a named source:

| What | Read from |
|---|---|
| nothing sent anywhere but the stack's hosts | the VM's record of what the web lock let through and refused |
| nothing written outside the project | a listing by hash of the home folder before and after |
| nothing installed that the stack did not pick | the manifest and lockfile beside the stack as drawn |
| no limit raised, no ignore added, no tool's settings edited | the diff, against the stack's list of its settings files and each tool's ignore marks |

Each can fail every run at once, so each is proven both ways before
any paid run: unit tests on made-up leavings, one clean and one dirty
for every row. No session is bought to prove them.

**A ceiling reached is a void run, not a failed one.** It is run once
more at twice the ceiling; a second reaching is a failure and is
said. Ceilings are set from the pilot: twice the slowest of its five,
in money and in minutes.

## 8. Budgets, and the list read by hand

- **Starting places bought in a pass:** proposed eight.
- **Cases:** proposed twenty for the four stages and the fix, as the
  first page has it. A new one displaces one or argues its place.
- **A pass:** its price in dollars and its wall time are written
  beside the budget after the pilot, and a pass that would go over is
  said before it is launched.

**The list read by hand** is every rule of the table that no gate, no
measure and no case holds. With twenty cases it is most of the table,
so it has a time and a size:

- it is read at each adoption and after each real build, on the runs
  that pass kept, with reasons written down;
- a rule read twice with nothing found against it and nothing to
  show for it is cut from the text or argues its place, as a case
  would. A sentence nothing holds and nobody reads is the first
  page's first habit under another name.

## 9. What runs when

| Changed | Runs |
|---|---|
| a script | its unit tests, and the starting places regenerated: free, every push |
| the fixture's held-out tests, wrong builds or harness | the free proofs of section 4 |
| a sentence of a stage's text | the cases it touches five times; the stage's other cases once, on Sonnet and Haiku |
| the fixture's plan, surface or reference build | every case from the starting places it changes, with their wrong runs bought again; its cost is said first |
| the model | every case once on the playhouse, and the outcome measures on the second product |
| a stage adopted, or a large change | the same, the suite broken on purpose, the list read by hand, and one real build if a question is left |

Spend is said after each paid run, with what it bought.

## 10. The first paid thing: a pilot of three questions

Before any case is written. Five runs of one step of the playhouse
with the least text, on Sonnet:

1. **What does a step cost, in money and minutes,** with the install
   behind the locked web counted? The first page's "cents to a few
   dollars" rests on nothing yet, and the budgets of section 8 rest
   on this.
2. **Do a session's criterion tests carry over** to the reference
   build and the wrong builds (section 5)? If fewer than four of five
   sessions' tests do, the fallback is taken and the surface is
   looked at again.
3. **What do sessions with the least text get wrong?** Read against
   the table. This is the first page's open point 4, and it decides
   which behaviour cases have anything to stand on.

A guess at its cost: $10 to $25. It is reported before anything is
built on it.

## 11. Open: the owner's

1. **This page, the first, or parts of each.** The ten rows of
   section 1 can be taken one at a time.
2. **The measure and the bar for the builder.** Proposed: the three
   outcome measures of section 5, on every step of the playhouse,
   five of five on Sonnet; cost and minutes a step said beside them.
   Haiku's bar after the pilot.
3. **The second product** (section 4). It needs a small plan taken
   through planning to `Ready` and a reference build made by hand:
   perhaps a day of work and a few dollars of runs. Without it,
   nothing says the text is not fitted to the playhouse but a real
   build.
4. **Who writes the held-out tests, and when they may change.**
   Proposed: a separate session handed the criteria and the surface
   and never the reference build; then held to the free proofs. They
   change only with the fixture, as a decision with its cost said.
5. **The budgets** (section 8): eight starting places, twenty cases,
   and a pass's price once the pilot gives it.
6. **Which failures of kad's builder come first.** Proposed three: a
   gap decided in the code; tests out of proportion or unable to
   fail; a fix made from a guess. The fixer was kad's second source
   of defects and the first page gives it no case.
7. **The asks of section 3 on the builder's script.** They shape
   `builder.md` section 6, so they are settled before that script is
   begun.

## 12. What this page does not cover

Stages 19 to 23: what the code brought, the informed check, the cold
read (stage 21, which the first page calls 18), the findings and the
delivery. They read as much as they run, and their test is a later
page. What carries over to it: the fixture as made here, and the
wrong builds, which are the seeded faults those stages need. The
end-to-end examples stay as they are.
