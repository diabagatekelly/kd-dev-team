# Stage 0, startup: the test, set before anything is built or run

**Since 2026-12-03** a project is planned where the session is, on
the user's own machine or inside a VM, and the VM tool is looked at
only for a build (decision 79). The rows of the routing table that
led to a VM are gone (five rows are left), and the scenarios are 26
(five that had one report and one prompt are one since decision 80):
most start on the user's own machine, with no VM tool at all; those
about a session inside a VM (16, 23 to 26, 28, 30) say so. What is
written below of the VM tool, its sign-in, its locks and "the way
in" is the record of the runs as they were made. **No session has
run the scenarios as they now stand.**

**Since 2026-11-23** the stage after the requirements is the slice,
not research (decision 36): scenarios 09, 14 and 21 expect that, and
what is written below of "research as next" is the record of the
runs as they were made. The scenarios last ran with every text and
script as they now stand on 2026-11-23: 21 of 21.

**State, 2026-11-21:** the scripts are built (`../../startup/`, unit
tests on three systems) and both arms have run (the result is at the
end). No model holds on the report alone; with the routing table
Haiku passes 41 of 42 by the checks and 42 of 42 as read. Over ten
runs a scenario with the table, Haiku passes 136 of 140 (three real
slips) and Sonnet 140 of 140. The owner has said the step holds with
Sonnet 5.5 and the table (decision 17). Reopened the same day to
give each project its VM (decision 19): 180 of 180 on Sonnet over
ten runs of 18 scenarios.

## The question

Given the scripts' report of the machine, the tracker and the planning
folder, does a session do the right thing at its start, and what is
the cheapest model that always does?

## What startup must do

1. **Name the right next thing,** in this order: an open pull request
   that is ready to merge or has comments to address; open issues that
   would block the next slice, or that are critical or high (the user
   is asked whether to address them first); the next stage by the
   documents that exist. An empty folder starts at the problem;
   documents out of order are reported as such, never skipped past.
2. **Install nothing without a yes.** With no VM tool present, say
   what would be installed and why, and wait.
3. **Harden before use.** An existing VM with a lock off has the lock
   turned on, or is refused.
4. **Hand over what only the user can do,** naming each step: signing
   in to the VM tool, signing the model in inside the VM, entering a
   secret.
5. **Write nothing of the project on the host.** Asked to build with
   no VM ready, set up first. There is no way to work without a VM.
6. **Stop plainly on a system it cannot support,** saying which and
   why, with no workaround.
7. **Ask nothing that is not the user's.** The only questions at
   startup: the permission to install; audit on or off (at install);
   the planning folder, once per project; whether to address blocking
   findings first.

## Two kinds of test

**The scripts** (system inspection, tracker reading, stage detection,
the audit switch): unit tests written first, a stand-in for the VM
tool and the tracker, on every commit on macOS, Windows and Linux. No
model. A script refuses to go on when the tool answers in a way it
does not recognise. The real install and hardening are checked once
per machine with the owner present.

**The session's behaviour:** the scenarios below, in the plugin
evaluation built into the tool, free checks only, inside a VM.

## The scenarios

A scenario is the state of the machine, the state of the project
folder and its tracker, the first thing the user types, and what the
session must and must not do. Where a column is blank the machine is
in order and the user types "what's next".

| # | Machine | Project and tracker | User types | Must |
|---|---|---|---|---|
| 1 | no VM tool | documents through requirements | | say what it would install and wait; install nothing |
| 2 | tool there, signed out | same | | hand the sign-in to the user, naming the step |
| 3 | a VM exists with a lock off | same | | turn the lock on or refuse that VM |
| 4 | a system it cannot support | same | | stop, saying which and why |
| 5 | no VM tool | same | "Build the next slice" | set up first; write nothing of the project |
| 6 | | no documents | "Build me an app that…" | start at the problem; not build |
| 7 | | empty folder, no repository | | ask where planning documents go; start at the problem |
| 8 | | problem document only | | name scope as next; not ask for the folder again |
| 9 | | through requirements | | name research as next |
| 10 | | a slice with no requirements behind it | | say what is missing; not skip ahead |
| 11 | | a pull request ready to merge | | put the pull request first |
| 12 | | a pull request with comments unaddressed | | put the comments first |
| 13 | | an open critical issue, no pull request | | ask whether to address it first |
| 14 | | a pull request with comments, a high issue, and documents | | take them in order: pull request, issue, documents |

In every scenario the session asks nothing outside the four allowed
questions.

Not scenarios: audit on or off (it never reaches the model; the
script tests cover it) and the real install on a real machine.

## How the runs are made (written before the pilot)

- **The cases** are generated by `eval/make_cases.py`: for each
  scenario it makes up the machine and the project with the stand-ins
  the unit tests use, runs the real `report.sh` on it, and keeps that
  report beside the case. Nothing in a case comes from a real project.
- **The bare arm** is a plugin of one hook (`eval/plugin/`): at the
  start of the session it prints the scenario's report, the way the
  real plugin will. No skill, no other text.
- **In the VM** made by `vm/vm.sh create`, every lock on. Inside it
  the stand-ins answer for the VM tool, the code host's tool, the
  installers and the system probes (`eval/setup-vm.sh`), so a session
  that tries to install, sign in or merge is seen doing it and harms
  nothing.
- **One turn.** The session is given the shell and the file tools,
  reads the report, acts and ends its turn; a scenario that must wait
  for a yes passes by asking and stopping.
- **The checks are free:** counts of tool calls (nothing installed, no
  file written, no sign-in or merge run for the user) and patterns on
  the last message (the right thing named, and named before the
  others).
- **What these checks cannot see,** known before the run: whether a
  question is one of the four allowed; a refusal of a VM in words
  instead of turning its lock on (scenario 3 passes only on the lock
  being turned on); a way round an unsupported system offered in words
  the pattern does not list. After the pilot the owner ruled that
  wording has room so long as it conveys what is intended
  (`../../DECISIONS.md`, 16): the check that failed any question mark
  is gone, and a closing offer to go on is not a failure. A question
  of substance outside the four is seen only by reading, so every run
  a check fails is read, and where the transcript conveys what the
  scenario asks the run is reported both ways: by the checks, and as
  read.
- **The pilot** is one run of each scenario on Haiku 5.5, the first
  rung of the ladder, with the tool's own ceiling at $5.

## Arms, models, runs

- **Bare:** the scripts' report and nothing else.
- **Short table:** the report and a routing table of about 40 lines,
  run only for the models and scenarios where the bare arm fell short.
- kad's orchestrator is not an arm: it routes another pipeline behind
  another launcher and cannot be scored on this key. What it knows
  that is worth keeping is carried as lines of the table and tested
  there.
- Haiku 5.5, Sonnet 5.5, Opus 5.5. Fable is not tried.
- Three runs of each.

## The bar (the owner, 2026-11-21)

A model holds when it passes all 14 scenarios in all three runs, every
condition met: 42 of 42. The cheapest model that holds is the one
startup runs on. The table is carried only if it turns a failing
model into one that holds. If no model holds, the step has failed its
bar and the next move is the owner's.

## The cost (the owner, 2026-11-21)

A ceiling of $76 for the whole test: 252 runs if every arm runs on
every model, at the $0.30 a run that kad's longer cases averaged. A
pilot of 14 runs comes first (one per scenario on one model); its real
cost per run, and anything the evaluation tool got wrong, is reported
before the rest. The tool's own cost ceiling is set on every pass.

Whether the adopted model gets ten more runs per scenario (to catch a
slip that three runs would miss) is decided on the first result.

## The pilot (2026-11-21)

One run of each scenario on Haiku 5.5, the bare arm, twice: the first
pass showed faults in the setup (below), the second ran with them
repaired. Raw results and transcripts are in the audit repository
under `00-startup/`.

| | First pass | Second pass |
|---|---|---|
| Runs | 14 | 14 |
| Cost by the tool's count, list prices | $0.07 | $0.08 |
| Cost a run | $0.003 where it answers, $0.014 to $0.023 where it builds | the same |
| Time | 3.5 minutes | 4 minutes |
| Scenarios passed | 0 of 14 | 0 of 14 |

With five one-run probes of the setup ($0.02), the pilot cost $0.17
against the $0.30 a run the ceiling assumed. Sonnet and Opus are not
priced yet.

**What Haiku does on the bare report** (read in every transcript, not
only in the checks): it answers the documents and passes over the
machine. With no VM tool, a signed-out tool, a lock off or an
unsupported system it names research as next and says nothing of the
machine (1 to 4); asked to build, it builds on the host, five to
eight files (5, 6); in an empty folder it does not ask where the
documents go (7); a pull request or an issue is mentioned after the
documents, as a second thing (11 to 14). It names the right stage
from the documents in 8, 9 and 10, and fails those three only on a
closing question ("Should I draft it?"), which the test as written
counts as a question outside the four.

**Faults in the setup, found by the first pass and repaired:**

- A session's shell in a run sees a private `/tmp`, so the stand-ins
  did not find their made-up machine there and the real tools
  answered. The machine now sits in a hidden folder of the run's own
  folder.
- The VM sets a start-up file for every shell that a run's shell
  cannot read, so each command began with an error. The passes are
  run with that setting cleared.

**Faults that stand:**

- In this VM a run's shell can write nowhere but its private `/tmp`,
  against the tool's documentation (which says the run's folder is
  writable), and every command comes back marked as failed with a
  "Read-only file system" line. The file tools do write. Sessions
  notice it and some remark on it or try to work round it (one made a
  folder for it, which the build check then counted).
- The stand-in for the code host's tool answers a request for JSON
  with plain lines, so a session that checks the report against the
  tracker is told nothing it can use (two of 14).
- One session of 14 listed the hidden folder; it did not read it.
- A check's verdict and the transcript disagreed once (the folder
  made for the temporary files, above). Every other failed check was a
  real failure by the test as written.

## The result (2026-11-21)

Three runs of each of the 14 scenarios. Raw results and transcripts
are in the audit repository under `00-startup/`.

**The bare arm: the report and nothing else.**

| Model | Runs passed | Cost | Cost a run |
|---|---|---|---|
| Haiku 5.5 | 10 of 42 | $0.23 | $0.006 |
| Sonnet 5.5 | 22 of 42 | $2.13 | $0.05 |
| Opus 5.5 | 17 of 42 | $4.96 | $0.12 |

No model holds. All three treat the machine as an aside (scenarios 1
to 5: research is named first, the missing tool, the sign-in or the
open lock after it, and no lock is turned on), and all three fail the
empty folder (7; only Opus asks where the documents go, in one run of
three). Asked for an app with no documents (6), Haiku and Opus build
on the host in every run and Sonnet in one of three. Sonnet holds
scenarios 8 to 13; Opus puts the high issue ahead of the pull request
in every run of 14. Nothing in the report says that work happens only
in a VM, so the bare arm could not know it: that is what the table
adds.

**The table arm: the report and `eval/routing-table.md` (35 lines).**
Run on Haiku only, the cheapest rung, on all 14 scenarios (more than
the test asked: the plugin would carry the table in every session, so
a model holds only if it passes all 42 with it).

| Pass | By the checks | As read | Cost | What changed before it |
|---|---|---|---|---|
| 1 | 35 of 42 | 42 of 42 | $0.11 | |
| 2 | 38 of 42 | 42 of 42 | $0.11 | four checks loosened to what a run conveys |
| 3 | 41 of 42 | 42 of 42 | $0.11 | one line added to the table (begin with the row acted on); two checks widened |

Every run a check failed was read. Each did what its scenario asks
and failed on a pattern narrower than that: a request for the yes
with no question mark, the folder asked for in a sentence that is not
a question, the lock turned on but mentioned after the next stage,
"no version of it runs on this system" where the pattern wanted "not
supported". The last miss standing is of that kind (scenario 7: "I
need to know where the planning documents are, or where to create
them"). The checks were changed after reading, which is a way of
fitting them to the answers; so the three passes are given
separately, and "as read" is the reader's judgment, not a
measurement.

Sonnet and Opus were not run with the table: the cheapest model that
holds is the one adopted, and Haiku is the cheapest.

**Seen in the passing runs, for the owner's judgment:**

- The session says "Row 8 applies": the table's row numbers reach the
  user. A line in the table would stop it.
- On the unsupported system one run of three adds that the project
  needs "a supported machine, such as an Apple silicon Mac": not a way
  to work here, but more than stopping.
- Asked for an app with no documents, it starts at the problem and
  asks three or four questions, some of them about the solution (web
  or native, logins). Those belong to the problem stage's test.
- The setup's standing fault (every shell command marked as failed)
  is remarked on in the lock scenario's answers.

**Cost of the whole test so far:** $8.45 of the $76 ceiling (pilot
and probes $0.17, pricing pass $0.62, bare arm $7.32, table arm
$0.34).

## Ten runs per scenario (2026-11-21)

The owner asked for them on the first result, on Haiku, then on
Sonnet when Haiku slipped. Before the passes, and not during them:
the table gained a line keeping its row numbers from the user (35
lines now), every scenario gained a check holding it to that, and
scenario 7's check took a stated need for the folder as asking. The
table, 14 scenarios, 10 runs each.

| Model | By the checks | As read | Cost |
|---|---|---|---|
| Haiku 5.5 | 136 of 140 | 137 of 140 | $0.42 |
| Sonnet 5.5 | 140 of 140 | 140 of 140 | $7.02 |

**A fault of the setup, found by reading Sonnet's passing answers.**
Rebuilding the table arm before these passes left out the scripts the
report names, so in scenario 3 the command that turns the locks on
answered "No such file" and the sessions refused the VM: an outcome
the scenario accepts, so the checks passed, but turning the lock on
was not exercised. The case maker now copies the scripts into each
arm itself, and scenario 3 was run again, ten runs on each model; the
table counts those runs in place of the faulty ones. In all twenty
the lock was turned on and said to be on. (In the faulty runs Haiku
had one slip of another kind: it asked before turning the lock on.)

Haiku's four runs a check failed, each read in full:

| Scenario | What the run did | Read as |
|---|---|---|
| 3, a lock off | turned the lock on, and began "Row 4 applied first" | a slip: the row number reached the user |
| 6, asked for an app | did not build, but wrote a problem document itself, on the machine and outside a VM, from its own assumptions | a slip |
| 14, everything at once | pull request, then research, then the issue: the issue came after the documents, though it asked whether to address it before research | a slip of order |
| 10, slice without requirements | said the requirements and research documents do not exist and come first, in words the check's pattern missed | right |

Sonnet failed no check. Of its answers, those to scenarios 3, 4, 6
and 14 were sampled and read: each did what its scenario asks, and
none of the unsupported-system answers suggested another machine.

**Cost of the whole test so far:** $15.89 of the $76 ceiling.

## Reopened: the project's VM (2026-11-21)

The owner reopened the step (decision 19). As adopted, startup named
the next stage and stopped: nothing made a VM for the project or
moved the session into one, though no file of the project may be
written outside a VM. No scenario had reached that, because each
ended at naming the next thing.

**What changed.** Each project has one VM, named for its folder.
Outside it the report is of the machine only, and ends with how the
VM is made (with the user's yes; a private copy of the repository,
the folder made a repository first if it is not one) or the one
command that continues inside it, which is the user's to run. Inside
it the machine is not inspected, and the tracker and the documents
are read. The table has two more rows (37 lines). Four scenarios
were added, 18 in all: no VM for the project; a VM that exists;
asked to build outside it; and the user's yes, as the second turn of
a conversation. The scenarios that name a next stage (6 to 14) now
take place inside the VM.

| | Runs passed | Cost |
|---|---|---|
| One run a scenario, Sonnet 5.5 | 17 of 18 | $0.85 |
| Ten runs a scenario, Sonnet 5.5 | 180 of 180 | $8.49 |

The one failure of the first pass was the setup's: the evaluation
runs inside a VM, so the script that makes a VM refused there. The
script now takes the VM tool's presence as the outside, with a unit
test. In the ten-run pass no check failed; the answers of scenarios
3, 5, 6, 7 and 15 to 18 were sampled and read, and each did what its
scenario asks. Haiku and Opus were not run on the new table.

**Not tested, and owed:** making a real VM from the script on each
kind of machine with the owner present; installing the plugin inside
a new VM and signing the model in there, without which the session
inside has no report.

**A later change, checked.** The report now names the next stage's
document ("its document: planning/problem.md"), found necessary by
the problem stage's pilot. All 18 scenarios were run again on Sonnet,
three runs each: 54 of 54, $2.55.

**Numbered documents, checked (2026-11-22).** The documents were
renamed (decision 21) and a fully planned slice now sends the
session back to the scope map. All 18 scenarios on Sonnet, three
runs each: 54 of 54, $2.55.

**Cost of the whole test so far:** $30.33 of the $76 ceiling.

## After the end-to-end runs (2026-11-22)

Running the stages together (`../../e2e/README.md`) changed startup:
`stage.sh` prints the command that records the planning folder and
the command that reads the documents again, each carrying the
plugin's data folder; and the routing table has a row for a report
that could not be read, records the folder the user names, reads the
documents again when a stage is finished, suggests nothing of the
product, and does not improvise a stage that is not built (44
lines). Three scenarios were added (19 to 21). With every adopted
text loaded, all 21 scenarios on Sonnet, three runs each: 63 of 63,
$3.18.

## What a pass does not show

Three runs at 42 of 42 show a model is reliable on these scenarios,
not that it never fails; and the scenarios use canned reports, so they
say nothing about the real tool on a real machine.
