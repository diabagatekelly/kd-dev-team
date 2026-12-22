# Scripts and sessions: who does what

The plugin is built on one split. A **session** is a model reading a
stage's text and working in the project: it does what needs
judgement. A **script** is plain Python or shell, standard library
only, run as `python3 -I` (or `sh`) the same way on Linux, macOS and
Windows: it does everything that has a definition.

| A session | A script |
|---|---|
| asks the user, reads pages, weighs choices | checks what the session wrote against every other document |
| writes one small document in a fixed form | draws the result from it, never written by hand |
| says when it cannot do its job, in a form the script reads | decides what is next and says the exact command |
| | refuses with one line saying what to do |

No script calls a model to judge anything. The scripts' own headers
say so: "No model, no cost." Where a script starts a session (the second
reader of open facts, the build's conductor), it reads only the file
that session leaves, never what the session says about itself.

## Why

The design pages give the reasons, from the earlier plugin this one
follows (`design/planning-phase.md` section 1, `design/build-phase.md`
section 1):

- A model kept as the record was expensive, and what a session says
  it did is not evidence. One build committed on a failing run and
  reported green.
- Lists, grids and cross-checks are where a model drops rows. A script
  does not.
- A session given a long list of what it must not do finds the next
  gap. A script that refuses, and says why and what the honest way on
  is, changes behaviour more reliably (see "Honest exit" below).

## Planning: stage texts and stage scripts

Each planning stage has a text (`steps/NN-name/eval/*-skill.md`,
shipped as a skill) and, from the questions on, a script with the
same commands:

| Command | Does |
|---|---|
| `next SLICE` | what is still to do, in order, a page at a time (sixty items for answers and design) |
| `draw SLICE` | refuses what does not hold, each with its line and what to do, else writes the drawn document beside the session's |
| `state SLICE` | one word for where it stands: `none`, `written N of M`, `drawn`, `stale` |

`stale` means a document the drawing was made from has changed since.
A drawing carries a mark of what it was drawn from, so the scripts
after it can tell.

Some scripts add commands of their own: `questions.py things` and
`library`, `answers.py lookups`, `openfacts.py run`, `key` and `read`,
`screens/show.py start`. The stage text says when to run each. The
startup report prints each command in full, with its path, so the
session runs it exactly as given.

## Startup: one report, one table

Startup is the clearest case of the split. `startup/report.sh` reads
the machine, the tracker, the documents, what is kept and the record,
and prints one report. It changes nothing. The routing table
(`steps/00-startup/eval/routing-table.md`, five rows) tells the
session what to do with it: act on the first row that applies. Where more
than one of an open pull request, the open issues and the next stage
by the documents has something waiting, the session lists them,
recommends one and asks which to take.

The session never reads the project's files or calls the tracker
again to check the report. "What is next" is the script's answer
(`stage.sh report`), and the session's job is to say it plainly and
take it. When a stage ends, the session runs `stage.sh report` again.

## The build: a conductor that starts sessions with one job each

`build/conduct.py` is a script, not a model. It starts each session
through one seam: a shell command line, run in a known folder, with
its text on its standard input and what it needs in its environment
(`KD_SLICE`, `KD_STEP`, `KD_ROWS`, `KD_MODEL`, `KD_MAX_MINUTES`
and others). Each kind of session has one job:

| Session | Its one job | Model | Checked by |
|---|---|---|---|
| step 0 | lay the stack and one check | Sonnet | `start.py step0`, the gate |
| cut | cut the register into steps | Sonnet | `conduct.py cut SLICE FILE` |
| builder | build one step, test first | Sonnet | the gate, then git and the register |
| cold reader (three) | read and run the product with no plan | Sonnet | `read.py findings` |
| walk | do every built criterion and state on the running product, and a late walk only what was built after it | Sonnet | `read.py walk` |
| angle readers | tests, code, structure, reliability, accessibility | Sonnet | `read.py findings` |
| security reader | try what each security answer forbids | Opus | `read.py findings` |
| matching | group findings into defects | Sonnet | `read.py match` |
| lead | try each lead once on the running product, and after the fixes what still stands | Sonnet | `fix.py leads` |
| sorting | send each confirmed finding one of five ways | Sonnet | `fix.py sort` |
| fixer | fix the confirmed findings in one fix step, or a red check of the pull request | Opus | the gate |
| fix reader | read the fix once | Sonnet | `read.py findings` |

The models come from one table, `MODELS` in `build/sessions.py`.

**Ceilings.** No session is handed a money ceiling: what each cost is
read from its record and kept. Every kind of session has the same
minutes' guard, 240, whose only purpose is to end a session that has
hung; a session past it is ended and said so. A reader's shell gives
one command five minutes. A builder's and a fixer's give one five
minutes by default and thirty at most, since the gate can run for
many minutes. A planner, which runs inside a builder's own command,
has ten.

**Rooms.** At the end, each reader runs in a room of its own: a copy
of the project, a port of its own, the product started emptied and
stopped after. Where the machine allows it, the room is a process
namespace of its own. Where it cannot (macOS, Windows), the record
says the session was not kept apart, and why.

**Cost.** Each session's cost is read from the tool's own result line
in its record, never from what the session said.

## Gates and what they hold

A gate is a script that decides whether something may go on, and
does the step itself when it may. The builder never commits: the
gate makes the commit, in a fresh copy, after running the stack's
install and check there.

What the build's gates hold, in short:

- **Step 0:** the install held to its lockfile, the check able to fail,
  each stated limit able to refuse, the product answering.
- **Each step:** every row named by a test with a recorded red, no fake
  for a part of the slice, the plan unchanged, no secret, no check
  silenced, no import the design forbids, a clean `check`.
- **The cut:** two to eight steps (one more where gaps leave rows after
  the eighth), every row in exactly one.
- **The end:** each reader's file in its form, every item of the walk
  listed once, every finding in one group, every lead tried.
- **The pull request:** `request.py ready`, a yes or a no per check.

Planning's gate is readiness: every drawing read together, and the
plan's pull request refused by `open.sh` unless the plan is drawn
from readiness and the owner's list as they stand.

## Honest exit, not a list of prohibitions

When a session cannot do its job, it says so in a form a script reads,
and the script treats that as a result, not a failure to hide. This
is a rule of the repository (`DECISIONS.md`, decision 114): a check
that refuses says why it is there and leaves one earned way out, and
the way out is never cheaper than a mend.

Where a session can say "I cannot", and how:

| Where | The honest exit |
|---|---|
| startup | a part prints `REFUSED`, and the session stops and says what could not be read |
| reading a page | `page.py` prints `- NOT OPENED` rather than a guess |
| research | an open point with the test that would settle it |
| answers | an answer of kind `look up` or `test`, never a guess presented as a fact |
| design and stack | `unknown:` with an `Either way:` line, or `not read: why`, or `not picked: why` |
| step 0 | the text says: where the stack does not give what is needed, say exactly what is missing and stop, with nothing committed |
| a builder | `gap SLICE ROW STAGE WORDS`: the row goes back to its planning stage, and nothing that needs it is built |
| a fixer at the end | the same `gap`: the finding is left as a follow-up issue naming the stage that has to decide it |
| a limit of shape | `unmet`, only after `check` refused twice with the code changed between, with a reason, at most two a step |
| a test that passes at once | recorded `held already`, and listed at the end, rather than code taken out to make it fail |
| the walk | `could not be reached` for an item |
| a reader | a finding with `ran: false` where nothing was run |
| a lead | `not reproduced`, with the command run and what it gave |
| every end check | says what it looked at and what it could not, and why ("not run") |

The builder's bar was met (decision 118) after each way code was made
worse was traced to a refusal of the build's own script that left no
honest way on, and that refusal was mended. No sentence of what a
builder must not do was added for it.

## What no script holds, said so

Each script's header lists what it does not hold, rather than leaving
it unsaid. Examples:

- `build/builder.py`: that each reply of a fake names the research
  fact it was copied from, that nothing outside the step changed, and
  which test notices which change.
- `build/conduct.py`: that the cut follows the design's parts and each
  step ends in something that runs, and that the money ceiling is kept.
- `build/end.py`: settings and routes in languages it has no reader
  for are "not read".
- The build's tables of rules (`steps/17-build/eval/README.md`,
  `steps/18-end/eval/README.md`) mark each rule `gate`, `script`,
  `measure`, `case to come` or `nothing`.

## Where the owner is asked, and only there

**Planning:**

- the problem, its scope and its limits
- a rule of their own field
- a matter of taste, as real alternatives (the design system's
  direction, a screen's options)
- a risk, a cost or an obligation
- committing to an outside system
- a key, typed at a hidden prompt

Decisions for the owner are gathered on one list and brought once,
after the tests of open facts. Merging the plan is theirs.

**Startup:** where the planning folder goes, the commit address once,
whether to keep a record, whether to address a blocking issue first.

**The build:** before, nothing new: merging the plan was the yes. A
file in their folder the repository does not hold stops the start
until they say it stays. At the end, only a grave defect still
standing, one defect at a time: hold and go back, or ship with it as
an issue. A check still red after three fix rounds. Merging.

Never asked: what a page, the library or a test can answer, good
practice, or the solution to a technical problem already identified.
The planner chooses, writes down the choice and its reason, and goes
on.

## Worked trace: the answers stage

| Who | Does |
|---|---|
| script | `stage.sh report` names the next stage, "answers", its document's path, and the commands below |
| session | loads the answers text |
| script | `answers.py next planning/slice-001` lists the first sixty questions no answer settles |
| session | writes answer blocks in `NNN_answers.md` with the file tool (a write through the shell is refused by the hook) |
| script | `answers.py lookups` lists the answers of kind `look up` and what each needs to know |
| session | looks them up in the research, together, and turns each into a fact, a choice or a test |
| script | `answers.py draw` refuses, a line each, for example: `A12 (line 40): it speaks of the provider and rests on no fact of provider.md (provider F1): name the fact, or make it a look up` |
| session | mends A12, runs `draw` again |
| script | writes `NNN_answered.md`: the criteria, the owner's list, the tests, the choices |
| script | `stage.sh report` names the next stage: the tests of open facts |

The user was asked nothing in this stage. A decision that is theirs
went on the owner's list, which reaches them once, after the next
stage.

## Worked trace: one build step

| Who | Does |
|---|---|
| script | `conduct.py run SLICE --command COMMAND` fills the builder's text for step 2 from the records and starts a session on Sonnet, with no money's ceiling and the 240 minutes' guard against a hang |
| builder | `builder.py step SLICE 2 ROW...` opens the step |
| builder | writes one test file marked `kd-holds: ROW`, through the running product |
| script | `builder.py red SLICE TEST` runs it alone and records that it failed on what it asserts |
| builder | writes the code |
| script | `builder.py green SLICE TEST` runs it again, records the pass and what changed |
| script | `builder.py check SLICE` refuses one function over its size limit, and says what the limit is for |
| builder | splits the function, tests still green |
| builder | finds the plan does not say what the provider sends back on one path: `builder.py gap SLICE ROW research "..."`, and builds the rest |
| script | `builder.py gate SLICE "Message"` checks the step and makes its commit without the row that waits |
| script | after the session ends, `conduct.py` checks from the register and git that step 2 was committed as the cut says, then stops for the gap |
| planning | the research stage settles it, the plan is drawn again and merged, the register is made again |
| script | `conduct.py run` goes on, with a cut made again for the rows left |

The trace is a plausible path through the commands, written to show
the split. The commands and what each records are the scripts' own.
