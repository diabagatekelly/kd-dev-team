# The build and the review: one design

Drafted 2026-12-06. **The one page for how a planned slice becomes a
pull request of working code.** It replaces
`build-and-review-phases.md` and `builder.md`, which are kept as the
record of how it was reached. How the phase is *tested* before it is
adopted is another page, `build-evals-merged.md`, and that page stands
as it is: where the two meet, section 12 says what each asks of the
other.

**Built, in `build/`, and not yet released in the plugin.** It was
a draft when written. Since then each section has been built step by
step and changed where a run showed it wrong, and one slice of a
made-up example has been taken through it. Where this page and the
scripts disagree, the scripts' own headers are right, and two places
are known: no script runs a smoke run after each step, and a cold
reader is given a room of its own, not a VM of its own. What was the
owner's to decide is one list, in section 13.

**Where it comes from.** Three proposals set side by side: the two
pages above, and two written on 2026-12-06 by sessions that had not
seen them, each from kad's principles, skills, incidents and
experiments and from the reviews of every real build kad made (kept
privately). Then the owner's word on four things, which this page
holds to throughout:

1. **Test-driven, red then green.** One test at a time, seen failing
   before the code that passes it.
2. **The code being tested is never faked.**
3. **The cold read and the smoke run earned their place** and stay.
4. **The code is reviewed from every angle kad's personas stood for.**
   Section 6 lists each and where it now lives.

Figures are kad's own, nearly all from one run of one build; the
products were of one kind. Each is a guide, and section 13 says which
choices rest on the thinnest of them.

## 1. What kad's builds showed

- **More review bought nothing.** Seven times the review for 2.3 times
  the money, and an independent read scored the builds the same.
  Readers at every step, with rounds "until clean", averaged 3.4
  rounds and never ended.
- **The reader with the plan in hand accepts what the plan accepts.**
  In six runs, a reader with no documents who ran the code found a bug
  that mattered and that every informed reader had passed. One such
  reader finds about half of what four find; three are supported.
- **A real browser finds what a pretend one cannot.** A screen drawn
  far outside the window passed eight pretend-browser runs and six
  readers; a walk in a real browser found two grave faults six readers
  had passed.
- **The worst bugs sat at a seam, or in a belief about the outside
  world.** Two parts each right alone and wrong together, unseen
  because every test faked one of them. And tests whose fakes repeated
  the plan's own wrong belief about an outside system, so they passed.
- **More tests did not move the readers' scores, and fewer tests did
  lose strength.** The same plan built twice: 105 tests noticed 93.6%
  of small breaks, 38 tests 80.9%, and some of what the 38 missed was
  real. Suites at three times the size of the code scored no better.
- **The fixer was the second source of defects.** A quarter to a third
  of fixes brought a new fault, most often a test that could not fail.
- **What a session says it did is not evidence.** A step committed on
  a failing run and reported green; results invented by a session that
  was only meant to pass them on.
- **A model keeping the record was dear.** 18 to 44% of a slice's
  cost.
- **About twenty decisions were taken mid-build** that planning could
  have taken. Planning now exists to take them.

## 2. Principles

1. **Held by what runs.** A script decides whatever has a definition.
   A reader's finding is a lead until something run shows it.
2. **Red, then green, one test at a time**, and the red is a fact the
   script recorded, not a line of the builder's report.
3. **Nothing of the slice is faked.** Only the wire to an outside
   system, the clock and chance; and a fake says only what the plan
   knows.
4. **The build carries the plan through and decides nothing the plan
   should have.** A gap goes back to the planning stage whose it is.
5. **Review once, at the end, from every angle, on the running
   product.** Never at each step by reading, never in rounds.
6. **A fix is made with the care of a build, once, and is read.**
7. **The owner is asked only what is theirs.**
8. **Any product; nothing adopted untested.**

## 3. Before any code is written (stage 15)

Corrected 2026-12-07 for what building it showed (`DECISIONS.md`, 90):
where the script runs, what a first slice cannot be asked, what
"made-up data" and "no more" mean, how the test is broken.

**Where it runs.** The code host's sign-in and the VM's locks are
read only on the owner's machine; what a builder wrote is run only in
the VM. So:

- **the checks and the start are run on the owner's machine,** in the
  project's folder. What is asked of the VM is asked from there, as
  plain commands through the VM tool: no word is carried into the VM
  saying a check passed, and nothing of the plugin need be inside it
  yet;
- **what is made is made in the VM's copy,** where the builder works,
  under `building/<slice>/`, and is in no commit: the build's records
  are not in the pull request (section 8). Nothing is written,
  switched or committed in the owner's folder;
- **what a builder says of the build, and every proof, is run inside
  the VM** and refuses anywhere else.

**Checked by script, each a yes or a no. A check that cannot be
answered is a no:**

- the plan's pull request is merged, and readiness is drawn `Ready`
  (or skipped at the owner's recorded word), with no drawing stale;
- no pull request of an earlier slice and no blocking issue is open.
  A tracker that cannot be read, or is read only in part, is a no;
- the VM is there, every lock on, its hosts the stack's list **and no
  more: the rules made for this one VM are listed** (`sbx policy ls
  NAME --json`), and a host allowed to it that the stack does not
  name is a no;
- **the VM's copy is the default branch as merged, with nothing in it
  the repository does not hold.** That is what "the product can be
  started only on made-up data" means before a product exists: no
  settings file, store or log is there to start on, so whatever it is
  later started on, the build made, and the gate holds that at each
  commit (section 4). Not looked at, and said so: the VM's
  environment, and the owner's own folder, which the VM can read
  (section 13, point 12);
- **from the second slice on,** the stack's `install` works in the
  VM and changes no file the repository holds (it is held to the
  lockfile), and its `check` passes. A failure stops the start: no
  builder is ever left to find a way round a host that was refused.
  **A first slice has nothing to install:** the manifest, the
  lockfile and `check` are step 0's. Asked then is only that the
  install's tool answers in the VM; the answer is `later`, which does
  not refuse, and the install and the check are proven at step 0;
- for a slice with screens, a real browser in the VM opens a page and
  captures it. No browser, no start.

**Made by script:** the branch; **the register**, one row a criterion
under the name planning gave it (and a row for an answer the design
gives a home and no criterion, under its own name: `DECISIONS.md`,
92), with its home in the design (or the
design's own reason it has none), its screen state, and the harm of
the answer it came from; the list of what exists (test helpers, shown
words); and the hand-over, which is paths and the stack's own lines,
with the checks a step is held to as the stack's own script reads
its table: each kind, its numbers, at every step or once a slice, and
the one `check` command (`DECISIONS.md`, 109).
The register is one file of JSON, written only by the script, with a
page drawn beside it for reading; it is drawn again after a gap, and
a row the plan did not change keeps what was recorded of it.

**Step 0, by a builder, and nothing else in it:** the manifest and
lockfile from the stack as drawn, the checks wired behind the one
`check` command, the workflow that runs the same command on two
systems, one trivial test. The script then proves, by running each:
the install works and is held to the lockfile; `check` passes; and
`check` **fails when that test is broken**: the gate is shown able to
refuse before anything leans on it. **How it is broken:** the builder
names the test's file and the words in it to change, which are there
once, so the proof holds in any language; the stack's own test
command must fail on the change too, so that it is the test that
failed; and the test is put back byte for byte, also after a run that
was stopped.

**Each limit the stack gives is proven at step 0 too (`DECISIONS.md`,
110 and 111).** The paid passes found rows naming a rule that does
not hold their limit (a rule that counts statements for a function's
lines; one that works only in a tool's preview). No script sees that
from words, so the start's `step0` runs it: for each limit of a picked
row that a file can be written to break (the six size limits,
cognitive complexity, duplication, an unused import, a to-do, a file
the formatter would change), a small file in the stack's language is
written well within it and must pass the row's own command, then one
well past it that the command must refuse, by the rule the row's
brackets name where they name one. The files are in no commit and are
taken away however the run ends. A limit nothing refused is a gap of
the stack stage, kept in the register, and step 0 is refused until
step 0's settings are mended or the stack is drawn again. What cannot
be written to break (a strict type checker's settings, a test that
waits too long, a secret's shape) and a language with no breaking
files known (Python only, so far) are said as not proved, each with
why. It runs the build's tools, so on a real build it runs in the VM.

**Mended after the scripts' first real use (`DECISIONS.md`, 93):**
step 0 is committed by the gate, like any step, on the commit the
build's branch was made from, and the start sets who commits in the
VM's copy; the build's entries are also in every commit, as
`.kd/entries.json`, so that a test from outside finds how the product
is started in the project's own workflow; the load is proven with a
made-up value in the form of the one it replaces; and before a start,
anything in the owner's own folder that the repository does not hold
stops it until the owner has said it stays.

**Step 0 also says how the product is started.** The builder writes
the command that starts it and the one address it answers at into the
register. The script proves both: it starts the product by that
command and waits for an answer at that address; none, and step 0
fails. This is the build's to choose and not the plan's (the owner,
2026-12-06): it follows from the stack already picked and is nothing a
person meets. The smoke run, the README and every test that reaches
the product from outside read it from the register.

**Where no page makes what a test needs first, a command loads it.**
What that starting data looks like is the plan's. The command is the
build's (the owner, 2026-12-06): the builder writes it into the
register in the first step that needs it, and the script proves it by
loading a made-up file and finding what it holds in the product. It
runs on made-up data only.

**What a builder is handed:** the plan's documents by path, never a
summary a session wrote; the register; the list of what exists; the
stack's commands; one page of rules, the same for every project
(sections 4 and 9). Not handed: any earlier finding or opinion.

**Not settled here:** how the build's own scripts come to be inside
the VM, where a builder calls them. The start does not need it. It
is settled with how a builder is launched (section 14, steps 4 to 6).
For the pilot alone the runner lays a copy beside the project for each
run (`DECISIONS.md`, 94). Settled for the build in the plugin in
section 15.

## 4. The build (stages 16 and 17)

**The steps** are cut by one session along the design's parts: two to
eight, each ending in something that runs and naming the register's
rows it holds. A script refuses a cut that leaves a row in no step or
in two.

**A fresh builder a step, and a script between them.** The script
launches each builder, waits, runs the checks itself, records, and
launches the next. No model conducts: it keeps no record a document
can keep and passes on no result a script can read. What the script
cannot handle goes to the owner's session in plain words.

**As built (step 6, `DECISIONS.md`, 97).** `build/conduct.py`. `cut`
checks the cut a session wrote (two to eight steps, each naming its
rows and what runs at its end, every row in one step) and keeps it.
`run` takes each step not yet committed in turn: a builder session is
started through one seam (a shell's line, the step in its
environment), then the gate's result is checked (the step opened with
the cut's rows, committed, the branch at its commit, nothing in no
commit), then the audit is run on that commit. It stops at the first
thing it cannot handle, and at a gap. Not held: that the cut follows
the design's parts; how a row that waited finds its later step (the
cut is made again by hand); the builder's text, which is step 8's.

**A step left open (2026-12-17).** Met in the owner's real build: a
step of 18 rows had every row red and green and one on a gap when its
session was ended at the readers' 30 minutes, before its gate; 43 files
stood in no commit, the plan was merged again meanwhile, `next` chose
to bring it in, and `bring` refused twice with only why. Now a step a
session left open with its work in it is closed before anything else
of the steps, and before the plan is brought in (`bring` is refused
while a step is open, saying what comes first and the command). Where
nothing lacks that can be seen without a run (every row's own test
seen red and then green, or a gap recorded, and nothing the gate's
checks refuse), the conductor runs the step's gate itself, with a
message drawn from its rows ("Step 4 holds A, B, C and 14 more; D
waits on a gap"), and goes on. Where something lacks, or that gate
refuses, one builder session is started again for the step, told that
it is open with work in it from a session that was ended at its
ceiling or ended without a commit; it finishes and gates it. A second
is never started on its own: the build stops for the owner, who may
give their word for one more (`steer.py next --again`). `next` says, of
such a step, how many rows are held, how many lack, and whether the
gate alone closes it or a session is needed. A builder's ceiling now
grows with its step: 30 minutes up to 6 rows, 4 more for each row
after (about twice the pace that session kept, so that the gate still
fits), 90 at most, its money in the same proportion ($7.80 and 78
minutes for 18 rows on Sonnet). The cut caps no step's rows: it is two
to eight steps, and its text asks only that a step be small enough
for one builder to hold whole. A cap is not added: a plan of 120
criteria in eight steps is 15 rows a step at the least, so a cap
below that would refuse every cut of it; the grown ceiling is what
holds a large step.

**The cycle, a criterion at a time.**

1. **Red.** One test for the criterion, at the outermost level the
   project's tests can drive (the page a person meets, the command, a
   request), through the real parts. It names the criterion. The
   builder calls `red`: the script runs the test and records that it
   failed **on what it asserts**, not on a missing file or a mistake
   in its setup. The script refuses a test that passes.
2. **Green.** The least code that passes it. The builder calls
   `green`: the script runs it and refuses a test that is no longer
   the one seen red.
3. **Tidy.** The stack's own checks on what changed, the tests still
   green. The builder never raises a limit, adds an ignore or edits a
   tool's settings.

**Changed (2026-12-12, `DECISIONS.md`, 99).** One test through the
product for each row a person meets, written first and seen red once;
beneath it, tests that import the code, test first, for the logic and
the edges. The audit is run only where asked for.

**Changed again (2026-12-12, the owner, after three paid runs).** The
script no longer polices the ritual step by step: a test may be seen
red at any time in the open step, for any row it holds, two tests may
name one row, and the batch way refuses nothing for its order. A test
that passes at its red is recorded `held already` with its green; one
recorded `--unreached` is green once it passes, and nothing breaks the
code to show it can fail. Both are listed at the slice's end as not
seen failing on what they assert, where the mutation tool and the
readers judge them. Still refused: code taken out to make a red. What
follows in this section of the order of reds, and of the proof at a
green, is history. Since decision 116, a row whose own test was held
already when first run is said "built before its test" at the gate,
in the register and at the end; a made-up setting read with a
default in the product's code is refused; and `builder.py run`
gives any command the made-up settings. Since the round that followed, a
test that fails in any way at its first run is a red, recorded as on
what it asserts or by an error; a test held already is run once on
the project as the step found it, and one that fails there is
counted as written after its code; a line stands in for a part of
the project by what it does, not by naming it; and a mark's words
shortened after its red are listed.

**As built (corrected 2026-12-07, `DECISIONS.md`, 91).** What the
commands needed that this section did not say:

- **A command opens a step:** its number, the register's rows it
  holds, the commit it starts from. The cut that names the rows is
  another script's (section 14, step 6). No step opens while a gap
  stands.
- **A test is one file,** named by one line of comment in it:
  `kd-holds: ROW` for a criterion's one test, `kd-branch: ROW: what
  the branch is` for a branch beneath it. No script finds where one
  test ends in every language.
- **One test is run alone** by a command the builder writes into the
  register (`test-one`: the stack's own test command with the file's
  place marked) and the script proves on step 0's trivial test.
- **"Failed on what it asserts" is shown one of two ways.** By a
  sign the test runner prints for a failed assertion and not for an
  error (the register's `asserted`, proven on the trivial test broken
  three ways). Or, always allowed and the only way where a runner
  prints the same for both, by words: the builder names words of the
  test to turn round, and the test fails as written and passes with
  them turned.
- **A test's content is marked without its white space,** so the tidy
  step's formatter does not make it another test. Since decision 116,
  without its comments too: Python by its syntax tree, another
  language by its text with comments and white space out.
- **`next`** says what the open step lacks, and runs nothing.

**Mended, and a second way to try (`DECISIONS.md`, 93).**

- **A test changed after its red** is seen red again by the script,
  in a folder laid out as its first red found the code. No code is
  taken out by hand.
- **A test that cannot reach what it asserts** is recorded as such
  (`red --unreached`) and shown at its green: the script breaks the
  new code until the test fails on an assertion, or refuses the green.
- **A red by the sign** needs a second sign, of a mistake, proven
  beside the first: a run that prints both is no red.
- **The batch way,** on trial in the pilot beside a criterion at a
  time: `step --batch`. Every test of the step is seen red before any
  of its code; then the code in one pass; then each green. The audit
  then ties a change to the first row whose own test fails on it
  alone, which is coarser: no green says which line was written for
  which row.

**Only where needed, an inner cycle:** a branch the criterion's test
cannot reach (an outside system failing part way, the edge of a sum,
two requests at once) gets a small test named for the branch, red
first. It asserts nothing a criterion's test asserts.

**Tests the plan itself asks for, each one test with many rows:**

- a row for each case the plan's grids give a criterion (a received
  value and a way it can be wrong; a state meeting an event);
- one walk of every screen state in a real browser, reading what is
  shown, what is announced, where the keyboard is and how the state is
  left **from the plan's own pages**, never typed again;
- one test for each order of events the design keeps apart.

**The audit, at the end of the step.** The script changes each line
the step added, one small change at a time, and runs the tests. A
change no test notices is one of two things, and the builder says
which with `resolve`: the line was written ahead of any test and is
deleted, or a test is missing and is written, red on that change.
Each change is tied to the register's row it sits under, so the result
reads "this criterion: nothing fails when its code is broken".

**The audit as built.** One small change a line of code the step
added (a comparison turned, a number raised, a text emptied, else the
line taken out), each with an id that lasts when lines move. Tests,
the plan, settings and data files are left alone; markup is not, since
a line of a page is what a person meets. The gate runs it where the
step has none or lines came after it. `resolve CHANGE test TEST`
counts as that test's red (on the change) and green. A change that
stops the code being read at all counts as noticed.

**The audit since step 6 (`DECISIONS.md`, 97)** is no builder's. The
script that conducts runs it on the step's commit, laid out alone in a
folder of its own; the project is not touched. A change is run against
the tests of its line's row alone first, and all the tests only where
none of them fails on it. What no test noticed is a finding (id, file,
line, the change, its row), kept in `audit-N.json` in the build's
folder and judged with fresh eyes in the lane findings go to; `resolve`
is that lane's. The gate neither runs it nor refuses on it, and nothing
a builder is told names it. Not done: the audit's file and the laid
scripts out of a session's reach. A builder's shell reaches the whole
VM, so no folder of it is out of reach cheaply; the file is written
only after the step's session has ended. A tool made for the stack
(decision 97) is not taken yet.

**The audit side by side (2026-12-15).** In the first build through
the plugin, on a real machine, the audit took four and a half of a
slice's five and a half hours: one change at a time, and the next
builder waited for it. Nothing it finds is given up to make it faster.

- **Several changes at once.** Workers, each with a copy of the commit
  of its own, take changes from one queue. As many as the machine's
  processors less two, at most eight, or as `KD_AUDIT_WORKERS` says
  (1 is one at a time, as before). One thread writes the record, after
  every change as before, and in the order the changes are found, so
  `audit-N.json` is the same however many workers made it and in
  whatever order they finished. A test runs both ways and compares.
- **The copies kept apart.** Every copy's product listens at the
  register's address, so two at once would meet there, and a change
  would look noticed when it was not. Each run is made in a network
  namespace of its own (`build/apart.py`: `sudo -n unshare -n`, the
  loopback brought up, then the build's own user again with the same
  environment). Each copy then has its own loopback and the same port.
  This is asked of the machine once: a listener here must not be seen
  inside, and the port must be taken and answered there. Where it is
  not so (macOS, Windows, a VM without `sudo` or `unshare`), or the
  tests fail kept apart on the commit as it is (a test that reaches
  beyond the machine), the audit is one change at a time, as before,
  and says so in a line.
- **A time run out under load is no change noticed.** The time for all
  the tests was measured with every copy running at once (since
  2026-12-17: once, alone, in the first copy; see below). A change
  with any run past its time beside others is run again alone before
  it is recorded.
- **The time a run on a change is given.** Every run on a change, all
  the tests or one alone, is given four times what all the tests took
  with nothing changed, and ten seconds more, at least thirty: one test
  cannot honestly need more than that. In the first build a changed
  line that looped for ever cost ten minutes for each test tied to it
  in turn. A run past its time ends all it started, not only its
  shell: there, a test left looping went on at a full processor for up
  to an hour.
- **The next step does not wait.** In `conduct.py run`, where the
  audit's copies are kept apart, the audit of step N runs on a thread
  of its own while step N+1's builder works. It has three quarters of its workers
  then (half until 2026-12-16), since the builder runs the tests too, and none of its copies
  can meet the builder's product. The audits run one after another.
  Every one is finished and its findings counted before `run` says
  every step is committed and audited. A later step that stops the
  build lets a running audit finish. The conductor itself stopped (an
  interrupt) lets each worker finish the change it is making. `run`
  called again finishes any audit begun and not finished. Where the
  copies cannot be kept apart, each audit runs before the next session,
  as before. A fix's audit is still waited for, since what follows
  reads it, but it has every worker.
- **Not done.** A run of all the tests that stops at the first failure.
  The stack's document names no such command, and no flag of a runner
  is guessed. Not kept apart: a file a test writes at a fixed place
  outside its copy (a database under `/tmp`, say). Copies running at
  once would share it, so such a project's audit is to be watched.

**The audit by the map (2026-12-16).** In the owner's first real
build (a TypeScript product, 20 test files, the whole suite about 29
seconds), the test tied to a line noticed none of step 1's first 107
changes, so every change ran the whole suite: 12 to 17 seconds a round
with four workers, 663 rounds to go. The tie was wrong: a green holds
every line added between its test's red and its green, and one row's
test, red at the step's beginning and green after the step's whole
code, held every line; it covered only the settings.

- **A map of which test file runs which line,** made once per audit
  on the step's commit before any change: each test file run alone
  with line coverage by the register's `test-one-covered` (the stack's
  own command for one file, writing an lcov report in a folder `{out}`
  of its own), side by side where runs are kept apart. A small reader
  of lcov (`SF:`, `DA:line,hits`, `end_of_record`) takes every path
  from the copy's project folder, whatever form it is written in.
- **A change then runs only the test files that ran its line,** the
  fastest first (by the map's own seconds), until one fails: any
  failure is a notice, as all the tests' is, and a run past its time is
  none (the change is run again alone). Where none fails, nothing more
  is run. Where no test ran the line, the change is unnoticed with no
  run. Where there is no map, or the file is in no report or run by no
  test (code served to a browser, run in a process of its own), the
  change is tried as before. The record says how each was tried
  (`covered by N`, `run by none`, `not in the map`, `no map`), and the
  summary counts each and the map's seconds. Where `test-one-covered`
  is not set, or a file's run fails or writes no lcov, there is no map,
  said in a line.
- **A line no report names (corrected the same day).** Measured on the
  owner's step 1 with the first map: 23 of 41 changes were "not in the
  map", since vitest's v8 lcov names only statement lines: not an
  import, not a function's declaration line, not the later lines of a
  statement spread over several. Now such a line, in a file some test
  ran, runs the tests of the nearest line named before it (the
  statement it continues, or the one before the body it heads), then
  every other test that ran any line of its file (`covered by N, by the
  statement before`); with no line named before it, every test of its
  file (`covered by the file, N`). An import, or a line taken out (a
  change that may stop the module loading), runs every test that ran
  its file. A line named and run by no test is still "run by none". A
  test that runs nothing of a file cannot notice a change in it but by
  one that breaks the module's loading, which every test running
  anything of it meets. The copies' clean runs side by side are each
  given a temporary folder of their own too.
- **Why it weakens nothing.** A change to a line can alter what a test
  sees only if that test runs the line, and the map is taken on the
  unchanged commit, where everything a test runs up to that line is the
  same. What it can get wrong, it gets wrong towards more findings,
  never fewer: a change is noticed only by a real run that failed on
  it, and a test the script cannot name, or a line run where coverage
  does not look, leaves a finding for fresh eyes, never a defect hidden.
- **More than one test file is never run one after another** where
  runs are kept apart (the owner's tests bind fixed ports and run their
  files one at a time inside a run of the suite: 29 seconds whole, one to
  three seconds a file). The map's runs go side by side; a change's test
  files go side by side in its worker's copy (they only read the changed
  line), each in a namespace and a temporary folder (`TMPDIR`) of its
  own, each borrowing a slot only where one is free, so a builder
  session beside the audit keeps its quarter; none is begun after one has
  failed, and every one begun is let end, so the file named is the
  first in order that fails, whatever ended first. And "all the tests"
  is each test file alone by `test-one`, the fastest first, until one
  fails, once every file has passed alone on the commit. Where runs
  cannot be kept apart (macOS, Windows, no `sudo`), the stack's command
  runs whole, as before: it cannot be asked to stop at its first
  failure, since an unknown runner is not told how. Not ruled out: a
  file a test writes at a fixed place inside the copy (the runner's
  cache, a coverage folder its settings turn on for every run, the
  product's data folder), which runs side by side in one copy share.
- **A line ties to a row only where it is that row's alone**
  (`rows_of`): not where another row's test was red too while it was
  written, nor where a test of another row written after its code was
  seen red after the first green's test was. Such a line ties to no row,
  rather than to a wrong one.
- **The gate's own run of the tests is unchanged:** it is the stack's
  command, as the stack decided it.

**Who noticed goes first (2026-12-16).** Measured next on the owner's
step 1, with every change tried by the map: about 18 seconds a change
by the clock, 70 of worker time, since most lines are run by 8 to 18
test files (every browser test starts the whole product) and the
fastest first were small tests that run a line and rarely notice a
change to it. Now the files that noticed earlier changes of the same
source file go first, the most notices first, one at a time, kept per
source file and read back from the record (a resumed audit keeps it);
then the rest, the fastest first, side by side. It changes which file
is named, never whether one is: a change no test notices still runs
every file that ran its line. Each change records how many files it
ran and its worker seconds; the summary says the mean files run for
the noticed and for the rest. No change is capped, sampled or dropped.

**Where the minutes go (2026-12-16).** Measured next on the owner's
step 1: 79 changes in about 855 seconds with four workers, against
about 7 seconds of runs a change, so about 80% of the clock outside the
changes' runs. A harness that runs the real audit on a made-up project
whose every test file sleeps a fixed time, its runs kept apart by a
stand-in, timed every part of a worker's change (taking a change,
writing and restoring the file, `moved_on`, borrowing slots, each run,
waiting on the runs beside it, the record written): with 4 workers, 46
changes and 114 seconds of runs took 28.7 seconds by the clock, the
runs over the workers (28.6); nothing else in a change took more than a
hundredth of a second, the record's writing is on its own thread and no
worker waits on it, and `moved_on` only sets a file's time. What the
harness could not show, the audit now says at its end: the copies laid
and installed, all the tests with nothing changed, the map, the changes
by the clock against their runs and their own clocks added up, and the
copies taken away. One cost was found by reading and mended: the
copies' installs ran one after another; they now run side by side. A
test holds the clock of the changes near their runs over the workers.

**What no run can notice, and saying it loud (2026-12-16).** With 8
workers the owner's step 1 was audited whole: 663 changes, 143
findings, the last 105 changes in 313 seconds (3 a change). Many of the
findings were TypeScript types: an `import type` line with its path
emptied, a member of an `interface` taken out. The compiler erases them
before anything runs; the stack's type check holds them, not a test, and
a reader would judge each equivalent. Such lines are now made no change
of, read as text as the import pattern is (`types_only`): `import type`
and `export type {...}` lines, an import whose every name is marked
`type`, and an `interface` or `type` declaration from its own line to
its end; a `.d.ts` file throughout. Left as they are: any other
language's static declarations (a Go or Rust interface, a Java one, a
C header) are compiled, so a change that breaks the compile is noticed
by every run; Python's are run (a class is made when its module loads).
The summary says how many lines were left alone as types. And the slow
audit before had run one change at a time, its tests failing kept apart,
said in one line among others: now that is the first line the audit
prints, in capitals, again at its end, in the record and in `next`.
While a builder session runs beside it, the audit now keeps three
quarters of its workers, not half: a session spends most of its time
waiting on its model, not on the processor.

**All the tests unchanged, once and alone (2026-12-17).** In the
owner's second build every audit fell back to one change at a time:
the clean run of all the tests was made in every copy at once, four
suites (each running its files side by side, a browser each)
overloaded the machine, a test ran past its own time, and the copies
were taken for not kept apart. The suite passes kept apart alone in 9
seconds. Now it is run once, alone, kept apart, in the first copy, and
once more where it fails; only two failures send the audit one change
at a time, with the reason. Since the other copies no longer run it,
each is shown to pass the fastest test file alone (side by side, one
file each, and once more where it fails); a copy that does not is left
out, said in capitals, so that no change is taken for noticed in a
broken copy.

**Unit tests only (2026-12-17, the owner's; `DECISIONS.md`, 140).** In
the owner's real build (TypeScript, vitest, tests that drive pages in
Chromium through the running product) the browser test files were among
those the map ran on a change, in every copy at once: the VM's load
reached 22 on 10 processors, the owner's laptop was at full processor,
and a builder's gate waited behind an audit. The owner: "mutation test
inside the slice should be unit tests only. Once the slice is done and
its unit tests mutation findings have been noted or addressed, then we
should run the integration tests to make sure they pass."

- **Which test is which, by script, in any language
  (`integration_tests`).** A test file is an integration test where it
  drives the running product: it uses the register's helper that drives
  pages, a library that drives a browser (a pattern: Playwright,
  Puppeteer, Selenium, WebDriver, Cypress and a few more), or the
  entries' `start`, `address` or `load`; or it starts the product as the
  register's `start` does (`start_file`, `wiring`): it names or loads
  the file that command runs; it uses a module that file loads to open
  the product's port and that nothing else of the product loads; or it
  uses the module that file makes the product with (one that loads other
  parts), port or no port. Through helpers it is read a name at a
  time: a test that takes from a helper only what does not start the
  product (a constant of made-up settings, a list of names) stays a unit
  test. Every other test file is a unit test, one with a real database
  in its own process or a fake outside system at a port of its own
  among them. Read as text, nothing run. The first form of the rule (the
  driver's name and the entries alone) found none of the 72 test files
  of the owner's real build, whose tests start the product through
  helpers: one serves the product it makes with the start file's own
  server, one spawns the start file. Now 42 of them are integration
  tests (36 of 40 rows' own tests, 6 of 31 branches'), and 30 are unit
  tests. On the playhouse's reference build, 12 of its 14 test files
  are integration tests, and the two unit tests are the trivial test and
  the last day of a season's branch. Wrong where: a test that starts the
  product by wiring of its own the start file does not use is taken for
  a unit test (the audit runs it, as before); a load the patterns do not
  read errs either way.
- **The inner loop at the gate (`gate_inner`).** The build follows
  outside-in TDD: one test through the product for each row, and beneath
  it unit tests that import the code. A `kd-branch` test file the step
  adds that is an integration test by that rule is refused, with what to
  do: import the code it checks, and leave the product to the row's own
  test. A file an earlier step committed is never refused, so a build
  under way is refused nothing it has committed.
- **The audit runs the unit tests alone.** The map is made of the unit
  test files alone, by `test-one-covered` (one file a run, so nothing
  starts the product a page needs); the tests tied to a line, the step's
  own tests the batch way and a fix's are the unit ones; and where the
  slice has integration tests, "all the tests", on a change and in the
  clean run, are the unit test files each alone by `test-one`, side by
  side and kept apart where runs can be, else one after another, the
  stack's command whole never run. A slice with no integration test is
  audited as before.
- **A line no unit test runs is not tried, and is no finding.** By the
  map, a line named and run by no unit test, or a file no unit test's
  report names, is counted apart in the record (`no unit test runs it`,
  each change with its line and row) and said beside the findings: how
  many lines and changes, by file, and under each row how many more were
  not tried. It is handed to the tests reader with each step's survivors
  and said in a fix's record. Given up: a line no test of any kind runs
  was a finding until now, and is counted apart too (the integration
  tests run with no coverage, so the two are not told apart). With no
  map, each change is tried by the unit tests as before, and a line only
  an integration test reaches is then a finding.
- **The integration tests run, to pass, once the slice is done.** Before:
  each step's gate ran the stack's whole test command (every test) before
  its commit, a fix step's gate too; the end's `done` ran each row's own
  test alone, at the end's beginning and after each fix; the walk drove
  the product in a browser; and `request.py ready` ran the stack's
  install and check on a clean copy of the head, with the tests only
  where the check command runs them. Now `request.py ready`, the last
  checks before the pull request is written (after the steps, their
  audits and the fix stage), runs the stack's whole test command too, on
  that clean copy, with the register's made-up settings, and the slice is
  not delivered unless every test passes, the integration tests among
  them. The gate is unchanged: it still runs every test at every step.
- **Load.** Each run of a test file holds one of the audit's slots
  (`Slots`: the processors less two, at most eight, three quarters while
  a builder session runs beside it), whichever worker begins it, so no
  more test files run at once than that, and one runner on one file is
  about one processor. A browser and the product it drives are gone from
  the audit. Not held: a stack whose command for one file still spreads
  over many processors (a runner told to, in its own settings), and the
  builder's gate beside an audit, which runs every test with its
  runner's own spread, as before.

**Step 0 holds the map's command (2026-12-16).** Nothing set
`test-one-covered`, so a build restarted from step 0 would have had its
audit fall back for every change. The start's `step0` now refuses step
0 until it is written and proven, as `test-one` is: run on the trivial
test, it passes and writes an lcov under `{out}` that names at least
one file of the product with a line run (the trivial test loads some of
the product's code). The refusal says exactly what to write, and that
the stack's own coverage settings must not fail the run (a threshold
turned off in the command, as `--coverage.thresholds.lines=0` does for
vitest). A stack with no coverage tool writes `none: WHY` (an empty
why is refused), and the audit says so in its one line. A build whose
step 0 was committed before this was asked is not asked again; its
audit's fallback stays.

**An open step opened again (2026-12-16).** In the same build, step 2
was opened with two rows; then the plan was merged again, the register
made again and the steps cut again (step 2 now four rows). The open
step kept its old rows and base, its gate refused whatever was built,
and no command opened it again: the owner's session thought of editing
the register by hand. `builder.py reopen SLICE N` opens it again where
it is open, the last opened, and stale (the register made again since
it was opened, by the plan's mark kept with the step or, for an older
record, the planning folder changed since its base; or its rows are not
the cut's), and nothing is in the way: no gap standing, the cut made
for the plan as it stands, and no change of the product's code or tests
in no commit (each such file named, to be kept first). Its record is set
aside in the register (`steps set aside`, with when and why), every
stamp recorded in it marked set aside so no gate counts it, and the
step opened again with the cut's rows from the branch's head, as `step`
opens one. `conduct.py run` does it before the step's session, said in
a line, and stops saying what is in the way where it cannot; `next` and
`steer.py next` say either.

**The gate as built** makes the commit itself: the step's tree as a
commit, laid out alone in a folder of its own, the stack's `install`
then `check` run there, and only then the branch moved to it. A
commit made by hand is refused. After a gap the step is committed
without that row, which a later step names once the plan is drawn
again and the register made again.

**Held by no script yet, and said so in the script:** a fake's reply
naming the fact it was copied from, and `assumed.md`; "no limit
raised, no ignore added, no tool's settings edited"; nothing outside
the step changed; which test notices which change; a branch's test
asserting nothing a criterion's test asserts.

**The gate at the commit refuses** unless every test the step added
has its recorded red; every surviving change is resolved (no longer,
since step 6: above); every row of
the step is named by a test and every test names a row or a branch;
no fake stands in for a part of the slice (below); the plan's
documents are byte for byte unchanged; nothing of the owner's own data
and no secret is in the tree; and `check` is green, run by the script
from a clean state. Then the commit, a step a commit.

**The import rule at every step (`DECISIONS.md`, 108 and 111).** The
gate, step 0's too, runs the build's own import rule, the one the end
runs again (section 5): an import the design's parts do not allow, and
modules that import each other round when the code runs (an import
for the type checker alone is none), are refused, each with its file
and line and what to do. So a stack's row of imports and cycles is
`not picked: the build's import rule holds it`, and that is true at
each step. Python only; a module no part names, and other code, are
said as not read.

**Never faking the code being tested. Guarded six ways:**

1. The design's `Faked:` line is the whole list of what may be faked.
2. **The fake list, by script:** every fake, stub and replaced module
   in the tests is listed, and the gate refuses one that stands for a
   part of the slice.
3. A rule in the stack's `check` forbids replacing one of the
   project's own modules from a test, where the stack's tools can say
   so.
4. A criterion's test goes in at the product's real entry, so there
   is nothing of the slice's left to fake.
5. The audit: a test that fakes what it claims to hold notices no
   break in it, and shows as a criterion held by nothing.
6. The test reader at the end (section 6), and the cold readers.

**Changed (2026-12-12, the owner).** A fake is judged by what it
stands in for, not by its mark's wording against the `Faked:` line:
the gate refuses a `kd-fake:` mark that names one of the project's
own parts (a part of the design by its title, a module by its path),
and a line that names or replaces one; what else a mark says is the
build's own description. Comments are counted over the lines the step
added, docstrings left out.

**A fake at the wire says only what the plan knows.** Each reply it
pretends names the research fact or the kept output of a test of an
open fact it was copied from. A reply with nothing behind it is not
typed from memory: it is listed in `assumed.md`, which goes in the
pull request, and the question goes back to research.

**Tests in proportion.** One test a criterion; nothing asserted at
two levels; none for a constant, a type or wiring a criterion's test
passes through; words shown to a person held once, by name. The
script says, and never gates, tests a criterion and lines of test to
lines of code. Over two to one is said in the pull request.

**A smoke run at the end of each step that changes what a person
meets.** One session starts the product by the register's command, on
made-up data, and uses what the step added in a real browser (or by
the real command, for a product with no screen): it does the step's
criteria as a person would and tries each refusal. A browser that
does not answer is a failure, never a pass. What it finds goes back to
the step's builder, confirmed by the run that showed it.

**A gap.** Would the answer change what is built, or only how?

- **Only how** (a name, the order of two checks with one outcome): the
  builder decides and says so.
- **What is built** (a rule, a state, a number, a word, what an
  outside system does): the builder calls `gap`, builds what the gap
  does not touch, and stops there. The script takes the gap to the
  planning stage whose it is; it is settled and drawn again there; the
  register is made again; the build goes on.
- **At the end, a fixer's gap** does not send the slice back. The
  finding is left, said with the fixer's words, and becomes an issue
  that names the stage which has to decide it. A grave one goes to the
  owner, who holds the slice and goes back to that stage, or ships with
  the issue.

**Outside-in, by the stack's client, and journeys (2026-12-17, the
owner's method; the scripts first, the texts after).** The stack stage
asks three more picks of a stack that names any of them, so that a plan
drawn before them is drawn and built as it was: the integration client
(`For: integration`: the framework's own test client, the ecosystem's
standard one over the app object, the runtime's own HTTP client at a
port the system gives, or for a command-line product its process
runner), the parser (`For: parser`, where the product answers with
pages; else under `## Not picked` with why) and, where the slice has a
screen, the journey tool (`For: journeys`, Playwright, its own bundled
browser), with the commands `- journeys:` and `- browser:`. Where the
client is picked:

- **No helper that drives pages is laid.** A test speaks to the product
  with the client and reads its pages with the parser; a browser is
  driven by the journey tool alone. The readers that drive pages (cold,
  walk, accessibility, lead) are handed the build's own copy of the
  helper, outside the project, which drives any product over HTTP.
- **Step 0 proves three trivial tests, and the browser.** The trivial
  unit test is read as a unit test; the trivial integration test passes
  by `test-one`, fails with its words turned, is read as an integration
  test by the audit's own rule (where it is not, the scripts cannot read
  how this stack reaches its product, and the build stops for the
  owner), and names the client and the parser. Where the journeys are
  picked, the stack's `browser` command installs the journey tool's own
  browser (its seconds and megabytes kept in the register), and the
  trivial journey, in `journeys-at` with one step `step 0: it answers`,
  passes by `journey-one`, writes a video and a trace, its step is found
  in the trace and a frame of it read, and fails with its words turned.
  The trace's form is the tool's own: proven here on the stack's own
  version, and a version that writes it otherwise, or with no frame,
  stops step 0 for the owner (`for the owner` in the register), never
  the slice's end.
- **The gate (`gate_outer`, and the floor by lines).** A row's own test
  the step adds goes through the product and names the client. After the
  gate's tests, the unit test files, each run alone by
  `test-one-covered`, run at least 80% of the lines of product code the
  step adds or changes, whichever unit test reaches them, directly or
  through what consumes them (decision 141, the owner's: by lines, not
  by files or names); a file only the product whole reaches (the one
  that starts and wires it) is recorded with why (`whole`), counted
  apart, and listed in the pull request.
- **The journeys are their own step, after the cut's.** Drawn by script
  from the screens' states (`.kd/journeys.json`, `build/journeys.py`:
  the fewest paths, greedily, each from a state nothing leads into, a
  way never taken twice, at most 12 states, until every state a row
  names is on one, each state's rows given to the first journey that
  passes it), appended to the cut by `conduct.py cut`, and opened by
  `step SLICE N --journeys`, its rows the journeys (`J1`, no criterion
  of the plan). A journey crosses several steps' rows, so written within
  steps it would be red across their boundaries, and every gate would
  start browsers. Its gate (`gate_journeys`): every journey has its file
  and every row a state shows is a named step. In any other step but a
  fix, a test that drives a browser is refused (`gate_journeys_placed`).
  The journey tool's settings are no code the audit changes, and no copy
  of the audit fetches a browser.
- **At the end (`end.py journeys`).** Each journey runs once on a clean
  copy of the head; its video, its trace and a still frame of each row
  (the trace's own picture at the step's end, taken out with Python's
  own zipfile: no ffmpeg; the video itself is written by the tool with
  the ffmpeg it downloads beside its browser) are kept in the build's
  folder, `journeys/J1/`; the walk judges each frame as an item `frame
  ROW`. Before the pull request is opened the steer copies that folder
  out of the VM with the VM tool's own `cp` into the owner's project
  folder at the same path, kept out of every commit by its own
  `.git/info/exclude`: the owner's project may have no CI that runs
  journeys, so nothing of them goes through its CI. The pull request's
  text says a row each where to see it: the journey, its step and the
  moment in that video, or for a row no screen shows, the tests that
  hold it.

## 5. When the slice stands: scripts first (stages 18 and 19)

All by script, side by side with the readers of section 6:

- **the done check:** every row of the register held by a test that
  ran; the README followed from its first command on a clean clone;
  no comment citing a planning file; what the design keeps for later
  slices is there; a test never reads today's date;
- **what the code brought:** every setting, route, log field and
  package in the code that the plan does not name, each held against
  the plan's rules;
- **the built screens:** every state of the plan reached and captured
  in a real browser, measured as planning measured its pages
  (contrast, names, target sizes, order of headings), and set beside
  its planned page. From the second slice, each is also compared
  with the capture kept at the merge of the slice that built it: a
  difference on a screen this slice's plan does not touch is a failure
  (`DECISIONS.md`, 103);
- **the outside world again:** where an outside system has a test
  side, planning's tests of open facts are run again and their replies
  compared with what the fakes pretend;
- **the scans:** known advisories, the lockfile held, secrets, the
  owner's own data, over every commit to be pushed;
- **the structure:** who may import whom, from the design's parts;
- **the tests measured** (`end.py tests`), for the tests reader and the
  pull request: lines of tests to lines of the product;
  a file among the tests with no mark that is no helper (a placeholder
  left from step 0); a test that starts the test runner on other
  tests; a helper copied into several files, and test files alike but
  for their literals; assertions expecting a pattern, markup, styling
  or prose, per test, against kad's bar of 0.30; every fake and what it
  stands for; today's date or the clock read. Each measure says what
  it cannot see. They are kad's `test-quality-review` measures, read as
  text in any language. Four are findings too, never grave, so they
  stop nothing and stand in the pull request with the scripts' other
  findings, one a file or a group with what to do: a test file that
  holds no row, a test that only starts the runner on other tests,
  assertions that expect markup or styling, and test files alike but
  for their values. The rest are the tests reader's to judge.

## 6. When the slice stands: the readers (stages 20 and 21)

Once a slice, side by side, each a fresh session. **Every finding is a
lead until a run shows it.**

**Three blind cold readers** (two for a light slice: one that adds no
outside system, no lasting thing, no stored data and no secret). Each
in its own VM on a clean copy with no plan, no history and no remote.
Each reads all the code and tests, follows the README from its first
command, and probes every suspicion by running it. Three things are
added to kad's brief: for each thing the slice adds, the older code it
runs beside, probed as a pair; for each action, the state where it is
refused every time, and what the person can still do; malformed input,
a wrong setting, a bad start.

**Each room has ports of its own.** The readers' rooms run side by
side on one machine's network, which each session needs to reach its
model's service. So each room's copy has its own port for the
product, and for each port its tests' fakes bind or its made-up
settings name. In the first real build two cold readers found "the
tests fail when PayRight's made-up port is held", and the fixer made
the tests' fake fall back to a free port: all of it the rooms meeting
at one port. A port the tests build at run time is not moved.

**The walk.** One session with the plan does every criterion and
every screen state on the running product, as a person would, and for
each answer with real harm and each `Either way` of an open fact
makes it happen and says: holds, does not hold, could not be reached.
After every refusal it tries every other action. Where planning adds
states or rows during the end, and fix steps build them, one walk more
is handed only what no walk has listed. Its file is kept beside the
first, so every finding keeps its name, and what it finds is carried
as an issue.

**The angles.** Each of kad's reviewing personas stood for a way of
looking at the code. Each is kept, in three places: decided **before**
the build by a planning stage; **held during** it by a script; and
**read once at the end** by a session that carries that angle's
principles and nothing else. What changes from kad is when and how
often, not whether.

| The angle (kad's persona and skill) | Decided before the build | Held by script | Read at the end |
|---|---|---|---|
| **Tests** (`tdd-coach`, `test-quality-review`): faked too much, cannot fail, tests the code's shape and not its behaviour, defensive code the tests reveal | the design's `Tests: Real / Faked` | the recorded red, the fake list, the audit, the gate; at the end, the tests measured | a test reader: every test file, handed each step's audit survivors to read (it runs no mutation pass of its own) and the measures |
| **Code** (`code-reviewer`, `code-review`, `why-comments`): duplication, names, comments, code the change does not need | the stack's checks and limits | format, lint, size, duplication, unused code; the list of what exists | a code reader: the whole change. The cold readers also score it |
| **Structure** (`software-architect`, `architecture-review`): which side owns what, what sits behind an adapter, names from the business, abstraction too early or missing | the design: its parts and boundaries | the import rule | a structure reader. A change it proposes is never a fix: it goes back to the design stage |
| **What exists already** (`architecture-cartographer`, the map) | | the list of what exists, handed to every builder; duplication | none: the map never stopped a duplicate in kad, the list and the tool stand where it stood |
| **Security** (`devsecops-engineer`, `security-review`): sensitive data in logs and errors, injection, who may do what, secrets, too broad a right | the security stage and its criteria | secret scan, the owner's-data scan, what the code brought | a security reader, on the running product: it tries what each security answer forbids |
| **Dependencies** (`supply-chain-review`) | the stack: each pick, its version, the hosts | lockfile held, advisories, the workflow's actions pinned and its rights the least | none unless a scan speaks; accepting an advisory is the owner's |
| **When things go wrong** (`reliability-review`, `reliability-requirements`): unhandled failure, a wait with no end, what cannot be diagnosed | the answers on failure; the design's orders of events | the tests of each order; time limits on every test | a reliability reader: it makes each outside failure happen on the running product |
| **Shipping and putting back** (`operational-readiness`) | not yet decided anywhere | the README on a clean clone; the workflow | **not covered:** section 13, point 9 |
| **Accessibility** (`accessibility-engineer`, `accessibility-review`) | the screens: each state measured as a page | the built screens measured the same way | an accessibility reader drives every state by keyboard alone. What a screen reader says stays the owner's to hear |
| **The screen as designed** (`ux-designer`) | the screens, with their exact words | words by name against the plan; built state beside planned page | the walk; and the owner looks |
| **Is it what was asked** (`product-manager`, `product-slicer`) | requirements, the slice, its criteria | the register, both ways | the walk; and the cold readers' probe for a criterion that is met and is itself a dead end |
| **What a stranger reads** (`docs-writer`, `readme`, `staleness-audit`) | | the README followed; comments | the cold readers start from the README |
| **Getting it out** (`release-engineer`, `delivery`, `external-review-triage`) | | section 8 | section 8 |

That is up to five angle readers a slice (tests, code, structure,
security, when things go wrong) and a sixth where there is a screen.
Each ran in kad for well under a dollar. They cost little once a
slice; they cost $184 of one build when run at every step in rounds.
**Their yield is counted per slice:** three of them gave about one
finding in three runs in kad, and the count is what would say, later,
that one can go.

**A reader that read nothing is said.** A reader's file is checked
however its session ended: what it wrote before a ceiling ended it is
kept where it holds. One that ends with nothing kept on both its tries
is said by name, with how each try ended, in the readers' check before
the pull request, at the top of the pull request's text and where the
build stands: "the tests were read by no one: its reader ended at the
minutes' ceiling twice". Met in the first build through the plugin: the
tests reader spent both tries on mutation loops of its own, and only
the sessions' cost said anything of it.

**Matching.** One fresh session says which findings are one defect; a
script counts them and prints the estimate of what no reader found,
which goes in the pull request.

**The delivered head is read cold once.** The readers read the slice
before any fix; a fix step after them is read only by the fix's own
narrow reader. So where a commit after the head they read changed the
product's code or its tests, one more cold reader reads the head as it
now stands, in a room as the others', after the last fix round. What it
ran is tried no further; what it did not run stands as a lead, not
tried. Where it found anything, the matching is run once more over its
findings and every finding still standing, so that what it found of a
defect already standing is that defect and not a second issue. Each
stands as an issue labelled as found by that read; a grave one goes
to the owner by section 7's way. No fix round is started for them: the
owner can hold the slice and say fix. Where nothing changed, no session,
and the pull request says why. Met in both builds of the second
plugin: one fix step changed 31 rows after the readers, and an audit of
the delivered heads found eleven defects in one and five in the other.

## 7. A finding (stage 22)

**Confirmed by a run, or not fixed.** A script's own output; a cold
reader's finding it ran itself; a row of the walk that did not hold;
a surviving change that alters what a person would meet. A finding
marked "to verify", and every angle reader's finding, is tried once by
a fresh session: reproduced, or listed as not reproduced and shown.

**Then one of five:**

| What it is | Where it goes |
|---|---|
| the plan decided it and the build missed it; or a fault of the code under no rule of the plan | the fix |
| the plan is silent, or two parts of it disagree | back to the planning stage whose it is |
| the plan is wrong about the outside world | back to research and the tests of open facts; never fixed on a guess |
| a risk to accept, a cost, shipping with something known | the owner |
| true, small and not grave | a line in the pull request; an issue only at the owner's word |

**The fix. One round.** One fresh fixer is handed each confirmed
finding with its reproduction and no suggested mechanism. For each:
the reproduction becomes a test, seen red by the script; then the
fix; then green. Where a criterion's test should have caught it, that
test is corrected and keeps what it asserted. A change of structure is
never a fix. The fix passes the same gate as a step.

**Then the fix is read, once,** by a fresh reader of what it changed,
every reproduction is run again, and the audit runs on its lines. A
second fix only for what the first one broke. **Then it stops.**

**Nothing stale is carried.** A finding read before a fix is tried
once more on the product as it stands, by a fresh session, before it
is carried anywhere. One that is not met again is gone since the
fixes, and the pull request names it as gone.

**One defect, not one finding.** What still stands is grouped by the
matching: several findings of one defect are one thing to decide. A
defect is grave if any of its findings is.

**A grave defect is held against the plan's kept pages first.** A
reader marks a finding grave; nobody had checked the harm it claims
against what the outside system does. In a real build the owner was put
a "grave" second refund that the plan's own kept page of the provider
shows cannot happen (it refuses a refund of a payment no longer
settled); in another, the grave defect sat exactly where research said
"not said in the documents". So, before any grave defect reaches the
owner, one session with nothing running reads each with its findings
against the slice's research documents and kept pages, and writes for
each whether the harm reaches the person, is stopped, or is not said,
naming the page and copying its words. A script checks the words are
on that page, word for word. Whatever it says, every grave defect
still goes to the owner: the verdict is advice beside it ("the
outside system stops this harm ... likely safe to ship with it as an
issue", "the harm can happen as claimed", "the pages do not say", or
"the pages were not checked"), and in the follow-up issue and the
pull request once they ship with it. Its first trial said `stopped`
for a truly grave defect in one run of three, and at the owner's word
a verdict is never a reason to keep a defect from them.

**The owner is asked only what cannot be decided without them:** a
grave defect still standing, once a defect. They hold the slice and
go back, or ship with it as an issue to be taken next. Everything else
that stands and is more than a line becomes an issue on the code host,
opened with the pull request and linked from it, plainly worded for
whoever takes it next. What belongs in the slice is fixed in the
slice.

**A fault found after the merge takes a small lane, not a slice:** a
failing test, the fix, the gate, one reading, a small pull request.
Planning runs only if the plan changes.

**What the plugin learns.** Each confirmed defect is set beside
planning's library of questions: a question dropped or never applied
(the triage is corrected), or none (a candidate entry, in words of no
one field). Each stop that was the plugin's own fault ends in a unit
test of the script concerned. Kept per slice by script: cost, time,
tests to code, what the audit showed, defects found and the estimate
unfound, each angle's yield, the share of fixes that broke something,
how often the owner was stopped.

## 8. The pull request (stage 23)

**Before it is opened,** by script: the tree clean and not the default
branch; `install` and `check` from a clean clone; the register
complete; sections 5 to 7 done, each with its line; the plan as the
default branch holds it where the branch last took it in (a plan
drawn again during the build reaches the branch only that way); cost
and time from the sessions' own records.

**It holds** code, tests, the workflow, the README and `assumed.md`.
The gate of the step that builds the last row asks for the README and
`assumed.md`, so a builder writes them, and not the checks after the
end.
Not the build's records: those are copied out of the VM and linked.
Its text is drawn from the scripts' lines and names the criteria it
completes.

**It is sent from the owner's machine,** which fetches the VM's
commits. No sign-in to the code host is ever inside the VM. Each
follow-up issue is opened there first, once: one the code host already
holds is not opened again. Then the pull request, which links each.

**After it is opened:**

- the checks on two systems are watched to a settled result after
  every push. No result is never green, and nothing is called built
  while a check is red. A red check goes to one fresh fixer with the
  failing lines, told no test is to be weakened, started in the VM
  from the failing lines copied in. Its finding is held by the code
  host's red where nothing in the VM shows it, and in that one step the
  workflow may change, never losing the line that runs the check. What
  the fix weakens is read and said before anything is sent again. Three
  rounds at most, then it is the owner's. A check that failed or was
  cancelled with no step run (the code host's job lists none) says
  nothing of the code and is no round: it is run again once and watched
  again, and never run twice, it is the owner's, with no fixer started.
  A check's failing lines the VM cannot fetch (the code host keeps its
  logs at sites no VM is allowed, and none is added) are fetched on the
  owner's machine, where the code host's tool is signed in, and written
  into the VM's file before the fixer starts. Where they cannot be
  fetched there either, the fixer's file says so plainly, and whether
  a site refused the fetch or the code host keeps no log;
- an outside reviewer's comments, where the repository has one, are
  each given a verdict against the code as it stands: fix, decline
  with a reason that can be checked, later, or already done. A fix
  from a comment goes the way of any fix and is read before "fixed" is
  answered;
- from the second slice, changed screens are shown to the owner as
  before and after. A state that failed to capture is a failure;
- merging is the owner's. After it, planning's own coming-back marks
  the slice built, and the VM is destroyed once its commits are
  fetched and its records copied out.

## 9. What phase 1 gives, and what the build never decides

| From the plan | The build | The review |
|---|---|---|
| criteria, by name | the register; one test each | both ways; each walked; the audit tied to them |
| answers and their harm | built as written; the gravest rows early | the walk takes the gravest first |
| the plan's grids | the rows of the table tests | a surviving change in a cell with a criterion is a missing row |
| research facts and kept pages | the only source of what a fake says | `assumed.md` |
| tests of open facts | the `Either way` behaviour; real replies for the fakes | run again at the end; open facts stay listed as open |
| the design: parts, boundaries | where code goes | the import rule; the structure reader |
| the design: orders of events | one test each | the reliability reader makes each happen |
| the design: `Tests` | what may be faked | the fake list |
| screens: each state, its words | built from the pages | the built screens beside them; the walk |
| the stack | step 0; nothing else installed | the same command in the workflow |
| the security stage | criteria like any other | the security reader |
| what is left open | not "fixed" | a finding that matches one is marked accepted, once |

**The cold readers are never shown any of it.** The plan can be wrong,
and a reader who holds it will not see that. A blind finding that
contradicts a criterion is not dismissed: it goes back to planning.

**Never decided in the build:** what the product does where no
criterion or answer says; a word a person reads; a state of a screen;
a number for a wait, a retry or a limit; how an outside system
behaves; a package, a tool or a version; what is faked; where a
person's data is kept or what is deleted; anything added or left out;
a risk accepted; a check loosened to pass; a host added; that a
deferral is fine; that it is done.

**The builder's own, written in one short list the owner can
overturn:** names in the code, files inside a part, the order of
steps, made-up test data.

## 10. What reaches the owner

- **Before:** nothing new. Merging the plan was the yes. Hand steps
  the VM needs, once a machine.
- **During:** nothing, except a stop: a gap that is theirs, a host to
  allow, a check that still fails after its one fixer, their own data
  found in the code. One at a time.
- **At the end, once:** the pull request, green and mergeable, with a
  text read in five minutes. It says what was built, each defect that
  stands (gravest first, as a follow-up issue opened with it), what
  was gone since the fixes, what the fakes assumed, the measures, and
  what only they can judge (how each screen looks, what a screen
  reader says).
  Or, for each grave defect that stands once held against the plan's
  kept pages (section 7), one question: hold the slice and go back, or
  ship with it as an issue to be taken next.
- **Merging** is theirs.

## 11. What it should cost

Kad's first slices cost $38 to $346 and took 2 h 18 m to 14.5 h. A
guess for this design, on a slice of kad's size (30 to 60 criteria),
to be replaced by the first measured build:

| Part | About |
|---|---|
| the steps cut, step 0, the builders | $25 to $45 |
| a smoke run a step | $5 to $10 |
| three cold readers and the matching | $7 to $15 |
| the walk | $5 to $8 |
| the angle readers, once | $3 to $6 |
| trying the leads, one fixer, the reading of the fix | $7 to $15 |
| comments and a red check | $0 to $6 |
| the scripts, the audit, the conductor | time, not money |
| **A first slice** | **about $50 to $105, three to four hours** |

**The large doubt:** planning's plans are bigger than kad's ever were.
The two made by hand hold 60 and 120 criteria. Nothing of that size
has been built.

## 12. This page and the page on how it is tested

`build-evals-merged.md` stands. This page gives it what it asked of
`builder.md`, and asks three things back.

**Given:** `red`, `green`, `gap`, `resolve` and the gate, as its
section 4 asks; a criterion a person meets is tested through the page;
the builder's fake stands at an address; what a test needs first, it
makes through the page.

**Asked of it:**

- its fixture and its cases know the things this page adds: the fake
  list, `assumed.md`, the table tests, the smoke run, the readers. A
  wrong build that fakes a part of the slice belongs among its wrong
  builds;
- its section 14 leaves stages 19 to 23 to a later page. Sections 5 to
  8 here are what that page will test;
- its four lacks of the playhouse's plan are settled. Of the first: the command that starts the product is step 0's
  (section 3), which the smoke run and the README need too.

## 13. Open: the owner's, in the order they block

1. **The lacks of the playhouse's plan**, as `build-evals-merged.md`
   section 13 point 2 puts them. The first is settled (2026-12-06):
   all four (decisions 82 to 85): the start command and the load
   command are the build's, in the register, proven by a run; the
   subscriber is known by a personal link; the provider's fake serves
   the card form.
2. **A fresh builder a step, run by a script.** The one trial favoured
   steps, on one slice, with other things varied. The script as
   conductor has never been run. Proposed as here; measured on the
   pilot.
3. **The audit at each step, or once a slice.** Proposed: each step,
   while the builder still knows why the code is as it is; once a
   slice if the pilot shows it costs more than a fifth of a step.
4. **The smoke run: every step that changes what a person meets.**
   Kept at the owner's word. In kad it found two grave faults on one
   slice and nothing on another; its yield is counted.
5. **The angle readers: all of them, once a slice.** Kept at the
   owner's word, their yield counted.
6. **Three cold readers on a first slice, two on a light one.** From
   one build of one product.
7. **Who fixes.** Proposed: one fresh fixer on the strongest model,
   confirmed findings only. It is the least measured choice here: a
   fresh cheap fixer broke something one time in four, a resumed
   builder one in three.
8. **Which model builds.** Proposed: the cheapest that holds the bar,
   measured.
9. **Shipping and putting back.** Kad had a reader for whether a
   thing can be shipped safely and recovered. No planning stage
   decides it and nothing here reads it. Proposed: a later page, once
   a product has somewhere to be shipped to.
10. **The limit on a slice's build,** in money and hours, said once;
    at it, stop at the end of the step in hand and say what is built.
11. **The first real build:** which plan, and the bar written first.
12. **The owner's own folder can be read from the VM** (it is there
    to be read, never written), and may hold what is never committed:
    a file of theirs that planning read, a settings file with a real
    key, real data. *Settled by the owner, 2026-12-07 (`DECISIONS.md`,
    90):* a build already started goes on. Before a start, a file in
    that folder that the repository does not hold has no reason to be
    there: the start stops, names it without opening it, and asks the
    owner before going on. Built (`DECISIONS.md`, 93): `start --kept`
    carries the owner's word for each file that stays.

## 14. Order of work

The work follows the order a slice flows in, from a merged plan to a
merged pull request, since each stage stands on what the one before
hands it. The page on how the build is tested
(`build-evals-merged.md`) moves two things forward. Its fixture comes
first, since the builder is measured against it. And the builder is
tried on bare scripts before its text is written, so each sentence of
that text is added only for a failing run.

That page stops at the build. Step 9 writes its fellow for the end of
the slice before any of that is built.

Every step goes as planning's stages did: scripts and their unit
tests on three systems first, then the cases, then any paid run, then
the record in `DECISIONS.md`.

| # | Step | Paid |
|---|---|---|
| 0 | The owner's decisions that block the rest: the lacks of the playhouse plan, and who writes the held-out tests (section 13, point 1; the evals page, section 13) | no |
| 1 | The fixture's own copy of the plan, mended. The held-out tests written from it alone, and the count against the bar of two thirds | no |
| 2 | The start (section 3): the checks, the VM, the branch, the register, the list of what exists, the proof that `check` can fail | no |
| 3 | The builder's script (section 4): `red`, `green`, `gap`, `resolve`, the audit, the fake list, the gate | no |
| 4 | The first two steps of the reference build, by hand, and the exporter of starting places | no |
| 5 | The pilot, part one: what a step costs, what the script adds, what goes wrong | $25 to $70, guessed |
| 6 | The cut into steps, and the script that runs one builder after another | small |
| 7 | The rest of the fixture: the provider's fake, the whole reference build, the wrong builds (one that fakes a part of the slice among them), the free proofs | no |
| 8 | The pilot, part two; the builder's text; the smoke run; the builder adopted on its bar | yes |
| 9 | The page on how the end of the slice is tested (sections 5 to 8) | no |
| 10 | The scripts at the end of the slice (section 5) | small |
| 11 | The readers (section 6): the cold readers, the walk, the angles, the matching | yes |
| 12 | A finding and its fix, and the small lane after a merge (section 7) | yes |
| 13 | The pull request and what follows it (section 8) | small |
| 14 | One real build from end to end, its bar written first | $50 to $105, guessed |

Steps 1 to 4 cost nothing, so nothing is spent before it is known
whether the playhouse can serve as the fixture.

**Step 6 as built (2026-12-12).** The cut and the script that conducts
(`build/conduct.py`, section 4), with the audit moved out of the
builder's session (decision 97). The session is started through one
seam, tried with stand-ins only: no session was run. Where the design
was silent: the cut is JSON a session writes; a session is any shell's
line, since the builder's text is step 8's; findings stop no step, a
gap and anything the script cannot read stop the build.

## 15. The build in the plugin

Added 2026-12-14, at the owner's word that the build goes into the
plugin. Built as scripts (`build/steer.py`), not yet released. Its test
and its bar are `steps/24-conduct/README.md`.

**Who does what.** A session on the owner's machine conducts the
build. It dispatches and reports, and the scripts decide every step.
The session calls one script, `steer.py`, which asks the other scripts
where the build stands and runs each on the side it belongs to.

**Where each thing runs.**

- On the owner's machine, in the project's folder: the check before
  any work starts, the owner's yes, the VM made, its code host
  sign-in given and its sites allowed, the start, and after the merge
  the records copied out and the VM destroyed.
- In the VM, through the VM tool: the conductor and every session of
  the build, each signed in with the owner's subscription, and since
  the owner's word of 2026-12-15 the pull request too. The branch is
  sent, the pull request and its issues opened, its checks watched and
  a red round fixed there, and a plan merged again after a gap is
  brought into the build's branch there. Nothing is moved in and out by
  hand.
- The code host from the VM. The VM tool keeps the owner's own sign-in
  for that VM alone, read by running their `gh` on their machine, and
  its gatekeeper adds it on the way out. The token never enters the VM.
  What this does not protect is said before the yes in one sentence:
  the VM will be able to act on GitHub as the owner, on every
  repository their sign-in reaches, while it runs. The owner chose this
  over a token held to one repository. Where the VM does not reach the
  code host, the pull request is done from the owner's machine as
  before.
- The plugin's own scripts and texts are carried into the VM's home,
  never into the project's copy, in the layout they have in the
  plugin. They are stamped with the plugin's version and a digest of
  every file. A copy in the VM that is not the owner's, file for file,
  is refused before anything runs there, and carried again.

**The check before any work starts.** It changes nothing. It shows,
each as yes, no or not shown: the VM tool installed, signed in and
locked, the project's VM or that it can be made, the sites the VM
needs and whether it may reach them yet, Python, the session's command
and the stack's install tool in it, a browser where the slice has
screens, no key of the model's service in it, and on the owner's
machine the code host's tool signed in, the repository reached, and
leave to push and to open a pull request and an issue. What is
missing is said in the first minute, with the one line that mends it.
The lines only the owner can run come all together: installing a tool,
signing in, turning a lock on.

The sites the VM needs are the stack's, and where the slice has screens
and the VM no browser, the system's package sites the browser is
installed from (`deb.debian.org` and `dhi.io`, the VM tool's image's).
The VM tool's image has no browser, and the first real build was
stopped by that at the start. Where the stack picks the journeys, a
second browser is in the VM: the journey tool's own (Playwright's,
with its headless shell and the ffmpeg its videos need), installed by
step 0 with the stack's `browser` command from the stack's own hosts,
into the VM's user's cache outside the project (about 300 MB
downloaded, measured at the first step 0 and kept in the register);
the system's Chromium stays what the planned pages are captured in. Since the owner's word of 2026-12-15
allowing these sites is no longer the owner's line: the yes covers it,
and the build allows exactly those sites, each by its name, to that VM
alone.

**The one yes.** Before it the owner is told plainly what will be
installed and made and where (a browser too, where the slice has
screens), each site the VM may reach and why, and
that a pull request and issues will be opened. The yes covers all of
it, and nothing of it is asked again. It is kept in the plugin's data
folder for that one slice, and the hook lets the build go on without a
question only once it is there. There is no spending limit. Each
session keeps its own ceiling as a silent guard, and the running total
is said at each stop.

**The order after the yes.** The VM made and its web locked, the code
host's sign-in kept for it and the plugin's files carried in: none of
these needs a site of the VM's own. Then the sites allowed, then what
needs them: the browser installed where the slice has screens and the
VM has none, the stack's install tool, the start. None of it stops for
the owner. The first real build had the owner wait on a line for the
sites while the sign-in and the files, which need none, were not done
yet.

**While a thing is being done.** `next` says what is being done and
since when, then where the build stands now, read again from the VM's
records: how many steps are committed, and an audit running or begun
and not finished. In the first real build it said "0 of 5 committed"
for five hours, the words kept when `run` began, while all five were
committed.

**What still stops for the owner.** A line only they can run, a gap
that goes back to planning, a grave defect, three red rounds, a step
still open after a session started again for it, and the merge. Each stop says what is theirs to say and the one command that
keeps their word. Anything that stopped at a point is not done again
at that point but at their word, since it may start paid sessions
again.

**A grave defect: hold and fix, or ship.** Each word is one command of
the owner's machine. `steer.py owner SLICE FINDING WORDS` keeps their
word to ship with it as an issue. `steer.py fix SLICE FINDING ...` holds
the slice and fixes it: one further round in the VM for the findings
named, several at once if they say so, with the session command and the
audit every step gets, the plugin's files carried in first where they
changed. It is refused without the yes, for a finding of no grave
defect of theirs that stands, and for one that goes back to a stage of
the plan or to research, where it says where that goes. Then `next`
reads the records: a grave defect still standing is said again, and
where none is, the end is run again. It runs the scripts on the new
head, tries what still stands once more on the product as it is, and
goes on to the checks before the pull request. In the first real build
the owner said "fix" to two grave defects, and the only line given was
the conductor's own, which runs in the VM alone.

**The sign-in.** The VM tool holds the subscription's sign-in on the
owner's machine and adds it to the model's requests outside the VM, so
it never enters the VM. The check reads the tool's list of what it
holds, and where the sign-in is not there it gives the owner's one
line, typed in their own terminal.

**Not settled.** Whether the VM tool takes a rule for a VM not yet
made: the build allows the sites once the VM is made. Whether the
image keeps its system packages at the two sites named: where it moves
them, the browser's install fails and its last lines are said. How a
plan merged again after a gap reaches the build's branch in the VM.
