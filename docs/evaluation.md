# How the plugin is tested

Nothing enters the plugin untested. A stage's text, its script and
the model it runs on are each chosen by measurement, against a bar
written down before any paid run. This page says how, and what the
first real build of a slice taught.

The record of every decision below is `DECISIONS.md`. Each stage's
test, bar and results are in `steps/NN-name/README.md`.

## Scripts: unit tests, no model

Every planning and build script has unit tests, with stand-ins for
the outside tools (the VM tool, the tracker, a browser, the code
host). They run on every pull request and every push to the main
branch, on Linux, macOS and Windows (`.github/workflows/tests.yml`). A change only to
`DECISIONS.md` or `design/` runs nothing.

A unit test also holds the released plugin to its pieces:
`test_the_released_plugin_is_what_the_adopted_pieces_build` fails when
`plugin/` is not exactly what `python3 -I e2e/make_plugin.py --release`
builds from the adopted texts and scripts.

## Sessions: cases with scripted checks

A session's behaviour is tested with small cases, run inside an
evaluation VM, with Claude Code's built-in plugin evaluation or, where
its checks cannot see what matters, headless runs (`e2e/headless.py`).

- **No model judge.** Every check is a script: a pattern on what the
  session said or did, a file it wrote, a drawing that exists.
  Quality is read by a person, with reasons, with the earlier
  plugin's output as the mark (decision 18).
- **Unhappy paths are cases** (decision 38): a change of mind, a wider
  slice asked for, a page that does not open, a user who insists.
- **One rule a case** (decision 81). A case passes or fails by the one
  to three checks that hold its rule, its *subject*. Every other check
  is a *guard*: run and listed when it fails, but not part of whether
  the case passes. The stage's README has the table of rules, what
  holds each, and what no case holds.
- **Wording has room.** A check is on what the session did and
  conveyed, not its exact words (decision 16).
- **Graded again for free.** `e2e/regrade.py` grades kept runs by the
  checks as they now stand, so a corrected check is shown right
  without running anything again. Checked against the evaluation tool
  itself, it agreed on 1,305 checks of 1,305.
- **Evidence.** A case keeps its place only while a real kept run
  still fails it for the rule's own reason (`e2e/evidence.py`). The
  runs are private, so that test is skipped in CI.

## The bar, the bare model and the ladder

For every stage (decisions 1, 4, 15, 30):

1. **The bar is written before any paid run**, with a cost ceiling and
   a small pilot whose real cost is reported first.
2. **The bare model first:** the task and its inputs, no text. A text
   is carried only for what it adds over that.
3. **A ladder of models:** Haiku 5.5, Sonnet 5.5, Opus 5.5. The
   cheapest that holds the bar is taken.
4. **Five runs** for a case that is new or whose text changed, and
   five again before the owner is asked whether a stage holds. The
   rest of the stage runs once, to see nothing else moved.
5. **Each stage's text set beside the earlier plugin's skill**, part
   by part, so nothing it did is lost by accident.

Examples of what the bare model showed: at startup no model held on
the report alone, and with the routing table Sonnet passed 140 of 140
and Haiku 136 of 140 (decision 17). At the slice stage no model held
without the text (decision 39).

**Models in use.** Every planning stage is adopted on Sonnet 5.5.
Haiku 5.5 is tried with every final text. It held the problem stage,
which stays on Sonnet because it talks with the user most
(decision 20), and fell short on later ones (the approach: Sonnet 65
of 65, Haiku 57 of 65). In the
build, sessions run on Sonnet 5.5 except the security reader and the
fixer, which run on Opus 5.5 (decisions 124 and 127).

## End to end: four examples

Each stage's own cases start from documents written by hand. The
happy path is tested end to end instead, on the same four made-up
examples (`e2e/examples/`):

- `01-a-one-line-idea`
- `02-an-outside-system`
- `03-an-existing-codebase`
- `04-similar-verses`

`e2e/run.py` runs one from its first message through every adopted
stage, each stage reading what the one before actually wrote. The
user is a script that says only the words of the example's brief. A
model is used for one thing only: to say which of the brief's topics
a question asks about, and its pick is kept beside each turn so a
wrong pick can be seen. Nothing judges a run: it is read afterwards.
`e2e/test_handover.py` gives each stage's script the folders real runs
left, with no model.

## Real plans, read by hand against a key

Some stages were also run on real plans and counted against a private
key of what those plans got wrong. The plans stay private, and only
counts appear here. For example, research was counted on two real
plans against the facts each plan, as built, got wrong (decision 44),
and readiness was measured on seeded faults and on a key of known faults in six
real plans (decision 66).

## Every problem met becomes a test

Whatever a run meets ends in a unit test, a case, or a change to a
text that is then tested again (decision 29). Each one is a row of
the table "What the runs found, and the test each became" in
`e2e/README.md`: what was found, by which run, and what it became.
Where nothing holds it yet, the row says "not held" and why.

## How much is run, and when

From `e2e/README.md` (decision 31: the suites stay quick and cheap):

| When | What runs | About |
|---|---|---|
| every commit | every script's unit tests, on three systems | free |
| a check changes | kept runs graded again | free, seconds |
| a case is new | one run on Haiku | under a cent |
| a text changes | changed cases five times, the rest of the stage once, on Sonnet | $1 to $3, 10 minutes |
| the routing table changes | every stage's cases once | $4, 15 minutes |
| before a stage is put to the owner | every case five times on Sonnet and on Haiku, every earlier stage once, the four examples from their first message | about $28 to $40, half of it the examples |

A pass that would go past $12 is said, with its reason, before it
runs. **A change is released only after its pass:** the stage's
touched cases are run, the version is raised, and `plugin/` is built
again. For instance, 0.1.16 was released on a pass of $4.47
(decision 131).

## Testing the build

The build is tested on a fixture, `fixtures/playhouse/`: a small
made-up product with one slice planned, and a provider of card
payments stood in for by a local script.

- **Held-out tests.** Two writers, working apart, wrote 126 tests
  from the plan's documents and nothing else. A builder never sees them. A build is measured
  by how many pass.
- **A reference build** of the first steps, made through the build's
  own scripts.
- **The builder** was tried bare (no script at all), with a minimal
  text, and in a batch way, before its text was adopted on Sonnet 5.5
  after fourteen runs costing $11.32 (decision 106). Its bar was met on
  the fifth round since: the gate committed in three runs of three,
  and the held-out tests passed 35, 35 and 36 of 36. A builder session
  costs about $0.80 and takes five to six minutes (decision 118).
- **The readers** were measured on a build with planted faults and a
  key, scored by `e2e/score.py`. The bar was met for $13.50
  (decision 124).
- **A finding and its fix** met its bar for $3.34 and **the pull
  request** for $0.87, on one run each by script (decisions 126 and
  128).

The build's rules are tables, one row a rule, each saying what holds
it: `gate`, `script`, `measure`, `case to come` or `nothing`
(`steps/17-build/eval/README.md`, `steps/18-end/eval/README.md`).
Rules that guard a person's data, money, what is sent outside, or
what cannot be undone are marked grave, and a grave rule is never dropped.

## The first real build of a slice

**What it was** (decision 130). One run, chosen by the owner: example
2, "an outside system", made up so nothing private is in it, planned
from its first message by the released plugin with the scripted user,
then built by the build's scripts in a VM. The bar was written first,
in six points. The last one says: nothing false is called built. A
person walks every criterion on the pull request's head, and each one
that fails must already be named by a finding, a gap or the pull
request's text.

It is one run, with no held-out tests and no planted faults. It is no
rate. What it can show is whether the stages hold together on a plan
none of them was written against, and what a slice costs.

**What it showed** (decision 135). The slice was taken from its first
message to its pull request. Ten steps of the cut and six fix steps
were committed by their gates, 53 rows of the register, each held by
a test seen failing first. The cut was written by hand once, when its
session could not hold the eight-step limit. At the end ten readers
gave 80 confirmed findings: 51 were fixed in the slice, and 29 were
left standing as 10 defects, each a follow-up issue. Two of the ten
are grave, and the owner chose to ship with them as issues. The pull
request was opened with its ten issues linked. Its first checks were
red on a step of the workflow that nothing in the VM can show, and no
route to that fixer existed, so one was built (`conduct.py red`). On
the fixed commit three of four runs passed, and the fourth was a job
the code host cancelled before it started, run again. Only the
central criteria were walked by hand on the built product, not all
53 rows. Merging is the owner's. The build's sessions cost $28.23 of
the $105 limit, in 161 minutes of sessions, and the rounds in which
the build sent a gap back to planning cost $8.02 more.

**Planning it** (decision 132). Planning one slice from the first
message to the plan costs about $50 on Sonnet (38 criteria, 33 screen
states on 4 screens). The whole plan cost $102.83 against $10 to $20
guessed. Four tries were wasted ($44.10), mostly through the
example's driver and a brief older than the stages it met. A fifth ran
so long it was cut down to a summary, lost where the plugin's scripts
were, and stalled one stage short ($51.10). The plan was
held to Python at the owner's choice, so nothing is learned here of
another language.

**What the build taught**, from the rows dated 2026-12-13 and
2026-12-14 in `e2e/README.md`:

- **Honest stops work.** Step 0 stopped at once, and said why, when
  the example's made-up web gave no version for any pick ($0.13). Step
  0's proof of the limits caught a tool picked at a setting that never
  reports what its row says. Both cost a round back to the stack stage
  and nothing built on a guess.
- **Gaps are expensive.** Every gap a builder meets stops the whole
  build, including steps that do not lean on the row that waits. The
  steps went back to planning four times, each round a planning
  session, a merged pull request of the plan, and the register and the
  cut made again. That is as designed. Many of those gaps a reader of
  the plan could have named before any code, so readiness now walks
  each row as its test would be written (decision 134). The walk
  names some of them, not all.
- **The end went back to planning too**, with fewer findings each
  round (31, then 6, then 1). Now a fixer's gap at the end is left as
  a follow-up issue naming the stage that has to decide it, and the
  end goes on in the same run (decision 133).
- **Findings are not defects.** The end first put 24 findings to the
  owner one at a time. Read together they were 9 defects, and only
  one was grave. Now the end works a defect at a time by the
  matching's groups, stops for the owner only on a grave defect, and
  makes every other standing defect a follow-up issue.
- **Nothing stale is carried.** A finding read before a fix round was
  carried to the owner after a later fix had mended it. Now every
  finding still standing after a fix is tried again on the product as
  it stands.
- **What is built late is walked.** States planning added during the
  end were built by fix steps and walked by no one. Now one more walk
  is handed only what no walk has listed.
- **What is asked at the end should be asked earlier.** No text a
  session is handed named `assumed.md`, and the README was missing
  until the cold readers said so. Now the gate of the step that builds
  the last row asks for both.
- **Smaller faults of the scripts**, each now a unit test: a planning
  folder under `docs/planning` was taken for the project, a cut made
  again dealt every row afresh, a later row could not correct an
  earlier step's test, rooms were left behind on Windows, and the plan
  was compared with where the branch started rather than where it last
  took in the default branch, the pull request's text listed every
  finding of the scripts and was too long for the code host (now three
  a check are shown and the rest counted), and a further fix round
  asked for alone was handed no text.

**Not held yet**, as the same rows say:

- The start's check of the VM was stood in for: the build ran in the
  evaluation VM, not one made for the project.
- Nothing checks, before the first push, that the branch sent is the
  one the stack names.
- The helper that drives pages fails a stack stricter than the
  fixture's, and was worked round rather than mended.
- A plan merged again after a step is committed.
- A gap recorded where the plan already answers can only be cleared
  by changing the plan.
- Whether a session cut down to a summary now finds its scripts: a
  hook gives it the report again, but no run has been cut since.
- A job of the pull request's check that the code host cancelled
  before any step ran is called red and sent to a fixer. It was run
  again by hand.
- That the pull request's whole text stays under the code host's
  limit.
