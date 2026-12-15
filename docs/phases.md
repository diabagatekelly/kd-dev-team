# The phases and their stages

The plugin has two phases. **Planning** (stages 0 to 14) is released
in `plugin/`. **The build** (stages 15 to 24 in the design's
numbering) is in `build/` and is released since 0.1.20.

Every stage below is described the same way: what it is for, what it
leaves, and what its script holds. "Holds" means the script checks it
and refuses when it is not so. What a stage's session decides is
written in its text, `steps/NN-name/eval/*-skill.md`, which the
plugin ships as `plugin/skills/NAME/SKILL.md`.

Planning documents live in one planning folder inside the project,
chosen once. Each document's name starts with a number, its place in
the order the documents were made (`001_scope-map.md`). From the
slice on, documents go in the slice's own folder (`slice-001/`).

## Startup (stage 0)

Every session begins with one report, read by script and handed to
the session by a hook before the first message. `startup/report.sh`
runs five parts and changes nothing:

| Part | Script | Reads |
|---|---|---|
| Machine | `machine.sh here` | the system, and whether the session is inside a VM |
| Tracker | `tracker.sh` | through `gh`: open pull requests, open issues with those labelled critical, high or blocking first, and what merged pull requests say they complete (a `Completes:` line) |
| Documents | `stage.sh report` | the planning folder, the documents in it, and the next stage by the documents that exist |
| Kept | `keep.sh state` | whether there is an address to commit as, and a handoff left by a pause |
| Record | `audit.sh state` | whether a record of this session is kept |

A part that cannot read its tool prints a line starting `REFUSED`,
and the rest of the report still comes.

A second hook hands the session the **routing table**
(`steps/00-startup/eval/routing-table.md`). The session takes its rows
in order and acts on the first that applies:

1. Something could not be read: stop, and say what.
2. No planning folder is chosen: ask where it goes, and record it
   with the command the report gives.
3. A pull request is ready to merge or has comments: name it first.
   Merging is the user's.
4. An open issue is labelled critical, high or blocking: ask whether
   to address it first.
5. Otherwise: the next stage by the documents.

The table also says what the session never does: suggest what the
product might be, read files to check the report, or do the work of
a stage that has no text. The only things asked at startup are where
the planning folder goes, the address commits carry (once), whether
to keep a record, and whether to address a blocking issue first.

`stage.sh` decides "next" by which documents exist, in the order
below. When a stage finishes, the session runs `stage.sh report` again
and takes the next stage it names. Other hooks: `allow.py` lets the
plugin's own scripts run without a question and refuses writing a
planning document through the shell. Inside a VM, `keep.sh` commits the
planning folder at the end of every turn and `seen.sh` copies what
changed to a folder on the user's machine. After a long session is cut down to a summary the report and table
are given again.

## Planning stages

### 1. Problem

- **For:** the problem in the user's own account: what costs time or
  money today, who it affects, why now, the hard limits. It asks, and
  does not invent or suggest a product.
- **Leaves:** `problem.md`.
- **Script:** none of its own. `stage.sh` sees the document.

### 2. Scope map

- **For:** the handful of things a user does, in the order they do
  them, each marked now, next or later. Only "now" goes on.
- **Leaves:** `scope-map.md`, read again after each slice.
- **Script:** none of its own.

### 3. Requirements

- **For:** what a user needs in the "now" activity, as a list of
  items with boxes, checked off when work is merged. The planner's own
  questions come from a walk of each item against nine kinds of gap.
- **Leaves:** `requirements.md`.
- **Script:** `stage.sh` counts the items and the questions not yet
  answered.

### 4. Slice

- **For:** the whole set of thin slices for "now", what each builds
  on, and a recommended start. Criteria only for the slice chosen.
  It pushes back once when a wider slice is asked for. After a merge
  it comes back to the set (the "coming-back"): what is done, and
  whether the set still holds.
- **Leaves:** `slices.md` (the set), then `slice-NNN/slice.md`.
- **Script:** `stage.sh` counts the set, reads the tracker's
  `Completes:` lines, and says when a coming-back is due and exactly
  what to mark.

### 5. Approach

- **For:** each thing the slice needs that the product cannot do
  itself, the ways to meet it compared on the user's limits from the
  candidates' own pages. One is recommended. Committing is the
  owner's.
- **Leaves:** `approach.md` with its "Committed to" list.
- **Script:** `stage.sh` checks that what the decisions commit to
  matches that list. `research/page.py fetch` reads a page and keeps
  a copy.

### 6. Research

- **For:** facts before decisions. For each thing committed to, what
  its documentation says, every fact with its page and its quote, and
  what is not said left open with the test that would settle it. For
  each lasting thing the slice touches, its states. Research runs a
  second time later, for what the answers need looked up.
- **Leaves:** the `research/` folder, one document a thing, and
  `states.md`.
- **Script:** `research/page.py check` finds every quote on its saved
  page and refuses one that is not there.

### 7. Questions

- **For:** which of the library's questions matter for this slice
  (`library/library.json`, 290 ways software commonly fails), and what
  the slice takes in.
- **Leaves:** `questions/kept.md` (the session's), then
  `questions/questions.md` (drawn).
- **Script:** `questions/questions.py` draws every question: each kept
  question for each thing it applies to, each value taken in against
  the ways a value of its kind can be wrong, each sensitive class
  against the places it can leak to, each state against each event,
  the questions asked of every slice, and what research left open.
  Nothing is answered here.

### 7b. Security

- **For:** the slice read as someone who means harm would read it:
  a few yes-or-no facts about the slice and what would be wanted,
  through what.
- **Leaves:** `security.md` beside `kept.md`.
- **Script:** `questions.py draw` adds the security questions to the
  same drawing, so they are answered together.

### 8. Answers

- **For:** every drawn question settled by an answer of one of six
  kinds: `fact`, `chosen`, `owner`, `test`, `not here` or `look up`.
  One answer settles as many questions as it truly answers. Criteria
  follow from facts, choices and decisions the owner has taken.
- **Leaves:** `answers.md`, then `answered.md` (drawn: the criteria,
  the owner's list, the tests, the choices).
- **Script:** `answers/answers.py` lists questions no answer settles
  (`next`), what still needs looking up (`lookups`), and refuses at
  `draw` among others: a fact on no document, a claim about an outside
  system without that document's own words in quotes, a criterion
  from a guess, a target chosen for the owner, a decision for the
  owner with only one option.

### 9. Open facts

- **For:** the tests the answers leave, gravest first. Each is sorted:
  a page would say, it can be run against a test environment, only a
  person with an account can, or it is seen only once in use. Where it
  stays open, what the slice does so it is safe either way. A second,
  fresh session reads each claim against the words it quotes. The
  owner's list is read and brought to them once.
- **Leaves:** `open-facts.md` and its test scripts, then `tested.md`.
- **Script:** `openfacts/openfacts.py` runs a test and keeps what it
  printed (`run`), takes a key at a hidden prompt (`key`), starts the
  second reader (`read`) and draws (`draw`).

### 10. Design

- **For:** the parts the slice is made of, on three sides (strategic,
  tactical, wiring), the boundaries between them, the decisions taken,
  and a part that is home to every criterion, answer and open fact.
  It picks no technology.
- **Leaves:** `design.md`, then `designed.md`.
- **Script:** `designing/design.py next` lists what has no home yet,
  sixty at a time. `draw` refuses a dependency in the wrong direction,
  a missing home, and a decision that deletes a person's data that is
  not the owner's.

### 11. Screens

- **For:** once for the project, a design system whose direction the
  user approves. For each slice, every state a person can be in, a
  page of HTML each, with its words, where the keyboard is, what is
  announced and each way out.
- **Leaves:** `design-system.md` (once), `screens.md` and its pages,
  then `screened.md`.
- **Script:** `screens/screens.py` says what no state shows yet, reads
  each page as written, opens it in a headless browser 360 pixels
  wide and measures it (contrast, names, sizes), refuses what does not
  hold, and draws the criteria of each state. `screens/show.py` serves
  the pages so the user opens them by a link.

### 12. Stack and repository

- **For:** only what the slice forces to be picked before its first
  test, each pick with its exact version read from a kept page, what
  was not taken and why. The checks, each with its tool, command and
  limit. The commands. Where the code is kept.
- **Leaves:** `stack.md`, then `stacked.md`.
- **Script:** `stack/stack.py` refuses, among others, a version with
  no kept page that says it (unless it is marked `not read`, with why), a check row held by a person rather than a command, a size
  limit that does not name the rule that holds it, and a claim to have
  looked for advisories where nothing was read.

### 13. Readiness

- **For:** the plan read as a whole. What no script can tell is
  written by the session: for each pick of the stack, the earlier
  words that bind it most closely, and whether the pick holds them.
- **Leaves:** `readiness.md`, then `ready.md`, headed `Ready` or
  `Not ready`.
- **Script:** `readiness/readiness.py` reads every stage's drawing
  together: a stage not drawn or drawn from changed documents, a
  question no answer settles, a quote not on its page, a criterion
  with no home or no screen state. Each goes back to the stage whose
  it is. Readiness changes no earlier document.
- **The walk:** for each criterion, and each answer the design
  gives a home, the session writes what the row's test would stand
  on: how its starting situation comes to be there, the state whose
  words tell the person the outcome (or, where nothing is shown, the
  design's words a test reads), and the control on that state's
  page for each thing the words ask of them. The script checks each
  quote is where the session says it is. A start nothing in the
  slice can make goes back to the slice. An outcome with no words,
  or words that ask what no state lets, goes back to the screens.

### 14. Plan

- **For:** the plan given to its owner, once, as one pull request
  they can read in a few minutes. The user story, and for each thing
  still left open, what happens if it stays so and how grave that is.
- **Leaves:** `owner-list.md`, then `plan.md`, which is the pull
  request's text.
- **Script:** `plan/plan.py` gathers what is left open and draws the
  text. `plan/open.sh` commits the planning folder on a branch of its
  own, sends it and opens the pull request, or says where it stands.
  Nothing is built before the owner merges it.

### Going back

When a later stage finds something an earlier one should have
settled, it writes it under `## Goes back`. `stage.sh` then names the
earliest stage to take it up, and every stage after it is drawn
again in order.

## The build

The one design page is `design/build-phase.md`. What follows is what
the scripts in `build/` do, read from their own headers. Where the
two differ, the scripts are described.

Where things run: the start's checks and the pull request run on the
owner's machine, which holds the code host's sign-in. Everything a
builder wrote is run only inside the project's VM, reached through
the VM tool (`sbx`). The build's records live in
`building/SLICE-NAME/` in the VM's copy and are in no commit.

`python3 -I build/conduct.py next SLICE` says, from the records alone,
which part is done and the exact command for the next.

### The start and the register (stage 15)

`build/start.py next SLICE` answers each check with yes, no or later,
and `start` refuses on any no:

- the plan's pull request is merged and readiness is drawn `Ready`,
  with no drawing stale.
- no pull request of an earlier slice and no blocking issue is open
  (a tracker that cannot be read is a no).
- the VM exists with every lock on, and may reach the stack's hosts
  and no others.
- the VM's copy is the default branch as merged, with nothing the
  repository does not hold.
- a file in the owner's folder that the repository does not hold
  stops the start until the owner says it stays.
- for a slice with screens, a real browser in the VM opens a page.

Then it makes the branch and the **register**: one row for each
criterion under the name planning gave it, with its home in the
design, its screen state and the harm of the answer it came from.
The register is JSON written only by scripts (`build/register.py`),
with a page drawn beside it for reading. It also makes the list of
what exists and the hand-over a builder is given: the plan's
documents by path, never a summary.

### Step 0

One session (`conduct.py step0`) lays the manifest and lockfile from
the stack, the checks behind one `check` command, the workflow, one
trivial test and a product that starts. It writes into the register
the command that starts the product and the address it answers at.
`start.py step0` then proves, by running each:

- the install works and is held to the lockfile.
- `check` passes, and fails when the trivial test is broken.
- each limit the stack gives (sizes, complexity, duplication, an
  unused import and others) passes a file written well within it and
  refuses one written well past it.
- the product answers at its address.

A limit that nothing refused is a gap of the stack stage, and step 0
is refused. `builder.py prove` proves the command that runs one test
alone. The gate makes step 0's commit.

### The cut (stage 16)

One session (`conduct.py cut`) cuts the register along the design's
parts into two to eight steps, each ending in something that runs.
The script keeps the cut only where every row is in exactly one step.
After a gap, a cut made again holds only the rows that are left, and
the steps already committed stand. Where the built steps already fill
the eight, the rows left go in one step more.

### The steps and their gate (stage 17)

`conduct.py run` starts a fresh builder session for each step not
yet committed, hands it the adopted text (`steps/17-build/eval/shape-text.md`)
filled from the build's records, waits, and checks from the register
and git that the gate committed the step as the cut says. It reads
nothing the session says about itself.

The builder works through `build/builder.py`:

- `step` opens the step with its rows.
- One test file for each row, marked `kd-holds: ROW`, through the
  running product where a person meets the row. Tests beneath it that
  import the code are marked `kd-branch:`.
- `red` runs the test alone and records how it failed, on what it
  asserts or by an error. A test that already passes is recorded
  `held already`. Code taken out to make a red is refused.
- `green` runs it again and refuses a test that is not the one seen
  red.
- `check` runs the stack's checks and says what each refused limit is
  for and what a mend looks like.
- `gap` records that the plan does not say what a row needs, and
  which planning stage it belongs to. Nothing that needs the missing
  thing is built.
- `gate` checks the step and, only if nothing refuses, makes its
  commit.

The gate refuses, among others: a row no test names, a test with no
recorded red, a fake that stands in for one of the project's own
parts, a plan document changed, a secret in the tree, a check
silenced or a tool's settings loosened, too many comment lines, a
test that asserts less than when the step began, an import the
design's parts do not allow or an import cycle, a made-up setting read
with a default, and `check` failing from a clean copy. The step that
builds the last row, and every step after it, is refused without a
`README` and `assumed.md` (what the fakes assumed with no fact behind
it).

A gap stops the build. It goes to its planning stage, the plan is
drawn again and merged, the register is made again, and `run` goes on.

### The audit

`builder.py audit SLICE N`, run by the conductor after a step's gate
where asked: each line the step added is changed, one small change at
a time, in a copy of the commit, and the tests are run. A change no
test notices is a finding for the end, never a refusal of the step.

### The end (stages 18 to 22)

`conduct.py end` runs the end in order and, run again after a stop,
repeats no session that finished.

1. **Scripts first.** `end.py all` checks that every row is held by a
   test that ran, that the README works from its first command on a
   clean clone, and that no comment cites a planning file. It lists
   what the code brought that the plan does not name (packages,
   settings, log fields, routes), runs the import rule again, scans
   for secrets, the owner's data, the lockfile and known advisories,
   captures and measures each screen state, and runs the mutation tool
   once. A grave finding stops the end
   before any session is paid for.
2. **The readers**, side by side, each a fresh session in a room of
   its own with a copy of the project: three cold readers (two for a
   light slice) given no plan, the **walk** of every built criterion,
   screen state, answer of high or medium harm and open fact's
   "either way" on the running product, and readers
   for tests, code, structure, security, reliability and, with
   screens, accessibility. Each file is checked by `read.py`.
3. **Matching.** One session groups findings into defects.
   `read.py match` checks the groups and prints an estimate of how
   many defects no reader found (a floor, by Chao's estimator).
4. **Leads.** A finding not run by its reader, and every angle
   reader's finding, is tried once by a fresh session on the running
   product: reproduced or not (`fix.py leads`).
5. **Sorting.** One session sends each confirmed finding one of five
   ways: the fix, planning, research, the owner, or a line in the pull
   request (`fix.py sort`).
6. **Fix rounds.** One fixer (on Opus) takes what goes to the fix, in
   a fix step: each finding's reproduction becomes a test seen red,
   then the fix, then the same gate as any step. The fix is read once
   by a fresh reader, and audited. A second fix only for what the
   first broke. Then it stops. A finding whose fixer meets a gap is
   not sent back to planning: it is left as an issue naming the stage
   that has to decide it, or put to the owner where grave, and the end
   goes on in the same run.
7. **A late walk.** Where planning added items during the end and fix
   steps built them, one more walk (`walk-2`) is handed only those.
8. **Tried again.** Where a fix was committed after the leads were
   tried, every finding still standing, but those that went to a line,
   is tried once more (`lead-again`). One not met again is gone since
   the fixes, and the pull request names it so.
9. **What reaches the owner.** Only a grave defect still standing,
   one defect at a time, with two choices: hold the slice and go
   back, or ship with it as an issue. Every other defect that stands
   and is more than a line becomes a **follow-up issue**.

A further fix round can be asked for alone after the readers
(`conduct.py fix`): it goes through the end's own fixer, handed its
text, and says what it fixed and what it left as an issue.

### The pull request (stage 23)

`build/request.py`:

- `ready` (in the VM): the tree clean, install and check on a clean
  copy, the register complete, the end done, no grave defect standing
  without the owner's word, the plan unchanged since the branch last
  took it in from the default branch, and cost and time from the
  sessions' records.
- `write` (in the VM): the text, drawn from the scripts' lines, the
  follow-up issues (`issues.json`, one a defect, gravest first), and
  the commits as a bundle. The text says what was built, the issues,
  what was gone since the fixes, the findings not reproduced and those
  that went to a line, the screens before and after, and each check's
  line, with three of a check's findings shown and the rest counted.
  Nothing is sent from the VM.
- `out` and `open` (on the owner's machine): the records copied out,
  the commits fetched, each follow-up issue opened once (one already
  open is found again by the marker line `kd-defect: SLICE/KEY` its
  body ends with), then the pull request, which links them and names
  the criteria it completes on a `Completes:` line.
- `watch`: the checks waited on to a settled result. No result is
  never green. A red check's failing lines are kept as `red-R.txt`,
  copied into the VM, and `conduct.py red` hands them to a fresh fixer
  as one finding. Where nothing in the VM shows the red, the code
  host's failing lines are recorded as it, and that step alone may
  change the workflow's lines. Three rounds red, and it is the
  owner's.
- `comments` and `verdicts`: each outside reviewer's comment gets
  `fix`, `decline` (with a reason that can be checked), `later` or
  `already done`.
- `merged`: after the owner merges, what planning's coming-back marks
  built, and the VM destroyed only once its commits and records are
  out.

A fault found after the merge takes a small lane (`fix.py lane`): a
branch, one fix step, its gate and a small pull request.

### Not built

The design also asks for a smoke run after each step that changes
what a person meets. No script runs one: the build's table of rules
(`steps/17-build/eval/README.md`, rule B40) says so. Running planning's
tests of open facts again at the end is a script to come (rule S15 in
`steps/18-end/eval/README.md`).
