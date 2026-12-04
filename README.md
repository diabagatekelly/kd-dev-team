# kd-dev-team

A Claude Code plugin for planning and building a product of any kind,
one validated step at a time. **Nothing here is a plugin yet:** there
is no manifest, no skill and no agent. Each stage is tested before it
is adopted, the bare model first, against a bar set before the run; a
stage's text enters the plugin only when its test has been read and
the owner says it holds.

It follows `kad-dev-team` (frozen at 0.19.0 in the
`kad-dev-team-plugin` repository), where the experiments behind this
design are recorded under `next-plugin/validation/`.

## Install

The plugin is the folder `plugin/`; this repository is its
marketplace. In Claude Code:

```
/plugin install kd-dev-team --marketplace diabagatekelly/kd-dev-team
```

or, from a clone, `claude --plugin-dir plugin`. It plans (stages 0 to
14); it builds nothing yet. It needs `sh`, `git`, `python3` and, for
the pull request of a plan, `gh`. `plugin/` is built from the adopted
texts and scripts by `python3 -I e2e/make_plugin.py --release`, and a
unit test fails when it is behind them.

## Using it

Open a Claude Code session in the project's folder and type

```
/kd-dev-team:start
```

It reads the tracker and the planning folder, says what it found and
takes the one thing that is next. Type it again whenever you come
back to a project or do not know what is next; saying so in your own
words ("what's next") does the same. It is the only skill meant to be
typed: the stages' skills are loaded by the session when it reaches
them.

**Where a project is planned.** Where your session is: on your own
machine, in the project's own folder (decision 79). Planning writes
the planning folder and nothing else of the project; it writes no
code, installs nothing and builds nothing. The VM is for the build,
and is made then, with your yes. A session started inside a project's
VM plans there, as it did before 0.1.9.

**What runs without a question.** A session on your machine asks
before each shell command. The plugin's own scripts go without that
question, by a hook that lets through a script named by its full path
under the plugin's folder and nothing else (`startup/allow.py` says
exactly what). You are still asked before a page is fetched from a
site, before a test script the session wrote is run, before the
plan's pull request is opened and before a record is sent anywhere.
Your own rules that refuse or ask are kept.

**A file of yours.** Point the session at it and it reads it, like
any file. It is copied nowhere, nothing real of it is written in a
document (examples are invented), and before the plan's pull request
the planning folder is checked for any value of it.

**Pausing.** Say you want to stop or pause, at any point: the session
writes `handoff.md` in the planning folder (the stage in hand, what
was decided in it so far, what is still to ask). Coming back,
`/kd-dev-team:start` shows the handoff and the stage goes on from it.
Nothing is committed as the planning goes: the plan's own command
commits the planning folder, on a branch of the slice's name, when it
opens the pull request.

**A record of your sessions (audit).** Off unless you say yes: at the
start of every session you are asked whether to keep a record of it.
A record is the session's whole conversation, so it holds everything
said and read in it. It stays on your machine, in the plugin's own
folder, until you ask a session for the audit record: the first time
it asks for the link of a private repository of yours, or a folder,
and nothing is sent anywhere else (a repository known to be public is
refused). The same session can say what a record holds: each
conversation's time, model, tools, scripts run, tokens and cost.

**Giving a key.** A test of a provider's test environment may need a
key of yours. It is never typed into the conversation. The session
gives you one command to run in a terminal; it opens a hidden prompt,
and the key is kept outside the project.

**Inside a VM.** Still possible, and what the build will use. There
the planning folder is committed at the end of every turn, on a
branch of its own; each document is copied to a folder beside the
project on your machine (`my-project-planning`); a record stays in
the VM until you fetch it; a file of yours is never brought in; and
Claude's remote control is off until you switch it on, in a terminal
of your own machine: `sbx settings set claude.remoteControl true`.

## Start here

1. `DECISIONS.md`: what the owner has decided, what is put off, and
   what was chosen without asking.
2. `design/planning-phase.md`: the stages of the planning phase and
   how each is tested.
3. `steps/`: one folder per stage, in pipeline order, each with its
   test and bar written before anything runs, then its result. The
   first is `steps/00-startup/`.

## What is built

| Folder | Holds |
|---|---|
| `startup/` | stage 0's scripts, each with unit tests and stand-ins for the VM tool and the tracker: `machine.sh` (the system, the VM tool, its sign-in, its locks; `secure` and `install`), `tracker.sh` (open pull requests and issues, and what merged pull requests say they complete), `stage.sh` (the next stage by the documents that exist; the requirements and the set of slices counted; when a coming-back to the slices is due, and exactly what to mark), `audit.sh` (the audit record: the switch, the copy kept each turn, the fetch to the user's own place) with `audit_read.py` (what a record holds), `report.sh` (the one report a session is given) and `source.sh` (the shape of a file of the user's, never a cell; where a value of it is written down). Adopted with the routing table in `steps/00-startup/eval/routing-table.md`, on Sonnet 5.5 (decision 17); the test and its result are in `steps/00-startup/` |

| `steps/04-slice/eval/slice-skill.md` | stage 4's text, 152 lines, adopted on Sonnet 5.5 (decision 39): the set of slices, a recommended start, criteria for the chosen slice, pushback on a wider cut, the coming-back after a merge |
| `steps/05-approach/eval/approach-skill.md` | stage 5's text, 153 lines, adopted on Sonnet 5.5 (decision 41): each thing the chosen slice needs from outside compared on the user's limits from the candidates' own pages, one way recommended, the commitment asked and recorded |
| `steps/06-research/eval/research-skill.md` | stage 6's text, 149 lines, adopted on Sonnet 5.5 (decision 44): what the documentation says about each thing the approach committed to, every fact with its page and a quote, the plan's statements checked against it, what is not said left open with a test; and the states of each lasting thing the slice touches |
| `steps/07-questions/eval/questions-skill.md` | stage 7's text, 161 lines, adopted on Sonnet 5.5 (decision 48): what the slice creates and keeps, what it takes in and which of the library's 250 questions matter, written in `kept.md`; every question then drawn by `questions/questions.py` (the library's, each value against the ways it can be wrong, each sensitive class against its exits, each state against each event, what research left open). Nothing is answered and the user is asked nothing |
| `questions/`, `library/` | stage 7's script and the 290-entry library it reads (250, and 40 from OWASP's verification standard in four kinds: sign-in, stored data, files taken in, misuse); unit tests |
| `steps/07b-security/eval/security-skill.md` | the security pass's text, 116 lines, adopted on Sonnet 5.5 (decision 51): six facts about the slice and what someone who means harm would want, written beside the questions; the script draws 30 fixed questions for the facts that hold and one for each row asked |
| `steps/08-answers/eval/answers-skill.md` | stage 8's text, 144 lines, adopted on Sonnet 5.5 (decision 55): every drawn question settled by an answer of one of six kinds (fact, not here, look up, test, owner, chosen), and the criteria that follow |
| `steps/09-open-facts/eval/open-facts-skill.md` | stage 9's text, 193 lines, adopted on Sonnet 5.5 (decision 58): each test the answers leave sorted (a page, a run, a person's, later), what can be settled settled, each claim read by a second reader, the owner's list read and brought once |
| `openfacts/` | stage 9's script and the second reader's instructions: the tests the answers leave, the gravest first; one run only against a test environment its documentation names, what it printed kept under a seal and never a sentence of the script's own; a key typed at a hidden prompt; each claim handed to a fresh reader with only its words; the owner's list read, and what is taken off kept with its line; the drawing |
| `steps/10-design/eval/design-skill.md` | stage 10's text, 270 lines, adopted on Sonnet 5.5 (decision 61): parts on three sides with what each holds, sees and uses, what the person sees as one part, boundaries, each decision of structure walked through its orders, a home for everything the earlier stages settled, and what goes back to them |
| `designing/` | stage 10's script: what has no home in the design yet, sixty at a time; the refusals (a direction that does not hold, a home missing, a decision that deletes a person's data and is not the owner's, code there and nothing said of it) and the drawing with what waits and what goes back; a fresh reviewer's brief and command, built, run once and called by nothing (decision 61) |
| `steps/11-screens/eval/screens-skill.md` | stage 11's text, 261 lines, adopted on Sonnet 5.5 (decision 63): the project's design system once, its direction the user's; then every state a person can be in, a page of HTML each, with its words, where the keyboard is, what is said aloud and each way out |
| `screens/` | stage 11's scripts: `screens.py` says what may reach a person and no state shows yet, reads each page as written, opens it in the VM's own headless browser 360 across and measures it, refuses what does not hold and draws four criteria a state; `show.py` serves the plan's pages on the one local port of the VM so that the user opens them by a link |
| `answers/` | stage 8's script: which questions no answer settles yet, what the answers still need looked up, the refusals (a fact on no document, a claim about a thing committed to without its document's own words, a criterion on a guess, a wait with no number, a target chosen for the owner) and the drawing of the criteria, the owner's list, the tests and the choices |
| `research/` | for stages 5 and 6: `page.py` reads a page of documentation as text through the VM's allowed sites, keeps a copy and checks every quote in a research document against its saved page; unit tests |
| `e2e/` | the adopted stages run together on whole examples: a driver with a scripted user, the examples, and the table of what each run found and the test it became |
| `steps/01-problem/eval/problem-skill.md` | stage 1's text, 51 lines: adopted on the session's model, Sonnet 5.5 (decision 20) |
| `steps/02-scope-map/eval/scope-map-skill.md` | stage 2's text, 56 lines, the drawing of the scope map: adopted on Sonnet 5.5 (decision 24) |
| `steps/03-requirements/eval/requirements-skill-kinds.md` | stage 3's text, 94 lines, the requirements of the map's "now" activity as a list to check off, with the planner's questions from a walk of nine kinds of gap: adopted on Sonnet 5.5 (decision 28); `startup/stage.sh` counts the list |

## Where the work stands (2026-11-28)

Stages 0 to 11 hold, all on Sonnet 5.5: startup, the problem, the
scope map, the requirements, the slice, the approach, research,
the questions with the security pass after them, the answers, the
tests of open facts, the design, and the screens.
Research is done in two passes (decision 54): up front, and again,
together, for what the answers need of a thing committed to. While
a project is planned its VM reads any website and sends to none
(decision 52), but to a provider's test environment the user
allows (decision 56). **Stage 9 holds too (decision 58)**, with
a second reader of each claim against its quotation and the owner's
list read and brought once before the design. **Stage 10, the
design, holds (decision 61)**, its limits on record; what it leaves
open is walked against the running code by the review after a
build. **Stage 11, the screens, holds too (decision 63)**: the VM
has a browser of its own for measuring pages, and the user opens
them by a link. **Stages 12 (the stack and the repository), 13 (readiness) and 14 (the plan given to its owner) are adopted (decisions 64, 66, 68 and 70)**, after the full set run once for the three together, with what it did not show on record: no example has run stage 14 or been drawn `Ready`. The planning phase is built, stages 0 to 14.
`HANDOFF.md` says where
everything is and what is owed.

The table below is the state of 2026-11-23, when the first five
stages were first run together; each later stage's results are in
its own README under `steps/`.

| Stage | Its text | Scenarios | The pass of 2026-11-23, every adopted text loaded (Sonnet) |
|---|---|---|---|
| 0 Startup | routing table, 53 lines | 21 | 21 of 21 once; scenarios 03, 19, 20 and 21 five times, 19 of 20 by the checks and 20 of 20 as read |
| 1 Problem | 51 lines | 8 | 8 of 8 once; scenarios 05, 07 and 08 five times, 15 of 15 |
| 2 Scope map | 56 lines | 6 | 6 of 6 once; scenarios 05 and 06 five times, 10 of 10 |
| 3 Requirements | 93 lines | 12 | 12 of 12 once; scenarios 05 and 08 to 12 five times, 29 of 30 |
| 4 Slice | 152 lines | 17 | not in that pass: adopted later the same day (below) |

With the slice adopted, every stage's scenarios ran once with every
text and script as they now stand: 64 of 64 (startup 21, the
problem 8, the scope map 6, the requirements 12, the slice 17).

That pass is the one the texts were owed after the end-to-end runs
changed them: 107 runs and the four examples, side by side, 18
minutes, $14.33 ($7.45 the scenarios, $6.88 the examples). By the
checks 105 of 107; one of the two was a check that failed a good
answer (an offer to correct the requirements, read as an offer to do
the research another way), corrected and graded again. The one real
miss: in one run of requirements scenario 12, `sources.md` said
where the user keeps their file and not its name. Startup's scenario
03, which once said a row's number to the user, did not in five runs.
The four examples each reached the requirements with their documents
numbered in order, no file of the user's opened and no value of one
written down. The owner has said all four stages still hold
(decision 33).

**Stage 4, the slice, holds** (decision 39,
`steps/04-slice/README.md`), on Sonnet 5.5 like the four before it. Built in the order the
stages now have (decision 36): the requirements say what, the
slices are cut from them, and a dependency is chosen after.

- `startup/stage.sh` has the new order, counts the set of slices and
  says when a coming-back is due and exactly what to mark;
  `startup/tracker.sh` reads what merged pull requests say they
  complete. Every earlier stage's scenarios passed once with them
  (47 of 47), and once more with the slice text loaded (47 of 47).
- Seventeen cases for the ten rows of the test. No model holds
  without a text (Sonnet 9 of 42, Opus 8, Haiku 6); kad's two
  skills pass 3 of 24, by what they were built to do. With the text
  of 152 lines (`steps/04-slice/eval/slice-skill.md`), five runs a
  case: Sonnet 83 of 85, and 10 of 10 on the two cases its one slip
  touched once that was fixed; Haiku 66 of 85, giving way when the
  user asks for a wider cut.
- On three of the owner's real requirements lists (counted
  privately): first slices of 4 to 5, 6 to 7 and 3 to 4 criteria
  where kad's were 8, 21 and 5, and every item with a home in the
  set in 9 runs of 9.
- The four end-to-end examples go through a set, a chosen slice, a
  made-up merge and the coming-back, and can now start from their
  documents after the requirements (about $0.70 a run, not $2 to
  $8).
- Every stage's scenarios passed once with the final scripts and
  texts (64 of 64).
- $111 against $70 agreed: the examples cost three times the guess,
  and the closing pass the owner asked for was $29.
- What is tested where, for every stage from here: decision 38.

**Stage 5, the approach, holds** (decision 41,
`steps/05-approach/README.md`), on Sonnet 5.5: where a dependency is
committed to. Its text is adopted and its thirteen cases join the
regression build (77 scenarios over six stages).

- Sonnet 65 of 65 over five runs of thirteen cases with the final
  text, every quote on its page; Haiku 57 of 65, and does not hold.
- $75.11 against $90 agreed.
- The examples' kept documents reach the approach
  (`examples/NAME/after/approach/`); a run through a merge waits for
  the approach to be decided.

**Stage 6, research, holds** (decision 44,
`steps/06-research/README.md`), on Sonnet 5.5: facts before
decisions. Its text is adopted and its twelve cases join the
regression build (89 scenarios over seven stages).

- Sonnet 60 of 60 over five runs of twelve cases with the final
  text, every quote on its page; Haiku 39 of 60, and does not hold.
- On two real plans, counted against the facts each plan as built
  got wrong: 84% on the plan the text was not tuned on (7 of 11 in
  every run), 76% on the one it was tuned on (85% as read).
- Adopted with a condition of the owner's: the gaps it leaves are
  shown closed once stages 7 to 9 are stacked on it, by the same
  keys.
- $84.27 against $90 agreed, the checks after adoption included.
- The examples' kept documents reach research
  (`examples/NAME/after/research/`); a run through a merge waits for
  the research to be written.

**Next:**

1. **The questions (stage 7).** Research (stage 6) is adopted on
   Sonnet 5.5 (decision 44; `steps/06-research/README.md`). The
   owner's condition travels with it: before stages 7 to 9 are put
   to the owner, the facts research missed on the two real plans
   are counted again after those stages, by the same keys, to show
   the gaps are closed.

   **Proposed, nothing paid run** (`steps/07-questions/README.md`):
   the library triaged by a session, the grids drawn by
   `questions/questions.py` (built, with its unit tests: the
   library first, and no grid line the library already asks), ten
   cases, about $135 with a pilot of about $10 first.

The parked check-in
proposal (`steps/check-in/README.md`) is replaced by the slice
stage's coming-back.

**Watched, not changed:** in one run of five, `sources.md` said
where the user keeps their file and not its name. The routing
table's rule is changed only if that comes back. In one run of six
the problem stage wrote its document before its last question.

**How the work is done** (the owner's standing rules, all in
`DECISIONS.md`): the owner is asked only what is theirs, one
proposal at a time with its cost; a stage is tested before it is
adopted, the bare model first, against a bar set before the run;
each stage's text is set beside kad's skill part by part (decision
26); every problem met becomes a test, an evaluation or a change to
a text (decision 29); five runs for what changed and before a
stage is put to the owner, never ten (decision 30); the suites stay quick and
cheap (decision 31, the table in `e2e/README.md`).

**How a stage is run.** Inside the evaluation VM `kd-startup-eval`,
free checks only, no model judge:

- `python3 -I e2e/regress.py` builds every stage's adopted arm with
  every adopted text loaded; a stage's own `eval/make_cases.py ARM`
  builds one arm. `steps/00-startup/eval/run-pass.sh MODEL RUNS NAME
  CEILING` runs one, with `ARM_PLUGIN` pointing at the stage's
  plugin and `CASES='stage-NN*'` for one scenario, after
  `setup-vm.sh`.
- `python3 -I e2e/regrade.py PLUGIN TRACES NAME` grades kept runs
  again by the checks as they stand, for nothing: a corrected check
  is shown right this way, never by running the scenario again.
  `python3 -I e2e/tally.py RESULT.json` counts a pass, with and
  without the checks of form.
- `python3 -I e2e/run.py e2e/examples/NAME --out FOLDER` runs one
  example end to end with its scripted user, through a set of
  slices, a chosen slice, its approach and one made-up merge, after
  `python3 -I e2e/make_plugin.py`.
- `--through research` carries an example on from the approach
  through research. `--from requirements` (or `slice`, `approach`, or `research`) starts an example
  from the documents its last good run left (`--keep STAGE` on that
  run keeps them); it is refused once an earlier stage's text or the
  routing table has changed.
- A text not yet adopted is loaded on trial with `NAME=TEXT` after
  either of `e2e/regress.py` and `e2e/make_plugin.py`.
- The VM stops when the command that started it returns: a pass is
  kept attached to that command, never left running behind it.
- kad's skill, where it is an arm, is copied into the VM by hand and
  never committed. Raw runs go to the audit repository.

**Owed, none of it blocking:** the adopted pieces assembled into the
real plugin and run once in a real VM on the owner's Mac (held off
by the owner; it also settles where the user finds `source.sh` on
their own machine, and installing the plugin inside a new VM); a
PowerShell twin of the scripts; one real check of the VM and its
install on each kind of machine, with the owner present; what of
the planning folder's memory survives a VM being destroyed; the
cause of a fault in the evaluation where a session's shell twice
could not see the recorded folder (worked round in the scenarios'
set-up, not found).

## What came across from the earlier work

None of it is adopted; each is a candidate or a tool for testing one.

| Folder | Holds |
|---|---|
| `library/` | 290 ways software commonly fails, by kind of action, from public pages, with its checker |
| `briefs/` | the three briefs tried for the research, questions and answers stages (triage, dossier, answers), with the scripts that check and count their output |
| `judge/` | the prompt that matches a method's output against known defects (its hash beside it), the script that counts agreement, and the check that no frozen text names one field of business |
| `vm/` | the trial script that sets up a locked-down VM for a session (macOS only so far) and the plain-words safety page |

## Rules

- This repository is public: methods, scripts, prompts, and results as
  counts and costs. Nothing that quotes a real project is kept here.
- Every script has unit tests, written first. Run them with
  `python3 -I -m unittest` inside `library/`, `briefs/`, `judge/`,
  `startup/`, `research/`, `questions/`, `steps/03-requirements/eval/`,
  `steps/04-slice/eval/`, `steps/05-approach/eval/`,
  `steps/06-research/eval/` and `e2e/`.
- No text names a field of business; `judge/wording_check.py` checks a
  frozen text before its hash is taken.
