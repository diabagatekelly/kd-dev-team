# Handoff (2026-12-04: planning released and twice tested by its owner; the build is next, its decisions still open)

For the session that takes the work on. Read `DECISIONS.md` first:
it is the record; this page only says where things stand. Then
`design/builder.md`, whose section 8 is the one list of what the
owner has still to decide before anything of the build is written.

## Where it stands

- **Planning, stages 0 to 14, is built, adopted and released** as the
  plugin `kd-dev-team` (`plugin/`, named by
  `.claude-plugin/marketplace.json`; decision 70). `main` holds
  0.1.8.
- **The owner has made two plans of their own with it by hand**
  (2026-12-02 and 2026-12-03). Each was read and graded, and each
  brought a round of fixes: decision 78 (a slice that grows goes back
  to the slicing; merged, 0.1.8) and decision 79.
- **Decision 79 (2026-12-03): a project is planned where the session
  is, on the user's own machine; the VM is for the build.** It is
  built and tested on branch `planning-outside-the-vm`, draft pull
  request #21, plugin 0.1.9. CI is green on three systems. Its test
  cost $33.17; the result, and what no session has run, are in
  `DECISIONS.md` under "Chosen without asking". **Merging it is the
  owner's and has not been asked for.**
- **The eval suite is being reviewed** by a separate session, at the
  owner's word, before the build is begun: 199 cases, about 2,550
  checks. Its brief and what it reports are private, in the audit
  repository under `suite-audit/`. Another session may be changing
  the suite on a branch of its own: look at `git branch` and
  `git worktree list` before touching a working folder.
- **The owner's second plan reached `Ready`** and its pull request is
  open in its own private repository. It is the first real plan that
  did, and the natural first thing for the builder to be tried on by
  hand.

## What is next, in the owner's order

1. The suite's review, and what the owner decides from it.
2. Draft #21 merged (theirs), then a short try of 0.1.9 on their own
   machine: no session has run it there, and the hook that lets the
   plugin's own scripts run unasked has never met a real permission
   question.
3. **The build:** stages 15 and 16, then the builder (17). Nothing of
   it is built. Before any of it is written, the owner answers the
   list in `design/builder.md` section 8, one at a time; the first is
   how the builder is tested before it is adopted.
4. Then the owner's next hand test, with the planning changes and the
   builder together.

## Not run by any session

- 0.1.9 on a real machine with real permission questions.
- Twenty of the 199 cases in the last pass (seven ceilings were set
  too low, the design's most of all), and the four cases whose
  made-up machine was at fault in it.
- The routing text's last line on what a user passes on, changed
  after that pass.
- A slice cut again on a real plan; a repository made from inside a
  VM; a record fetched from a VM on a real machine.
- Going on from a finished stage to the next without being asked: no
  case holds it.

## How the work is done

The owner's standing rules are in the memory of this project and in
`DECISIONS.md`; in short:

- Ask the owner only what is theirs, one proposal at a time with its
  cost. Record the rest under "Chosen without asking".
- A stage is built free first (script, text, cases, unit tests), then
  its measure, its test and its cost are one proposal. Nothing paid
  runs before the owner's yes. A pilot first, its real cost reported.
- Evaluations run inside the VM `kd-startup-eval`, with free checks
  only and no model judge; quality is read, with reasons. The bar is
  set before the run; the bare model first; Haiku and Sonnet 5.5
  with the final text.
- **Before any paid launch: wait for CI to be green on the commit,
  then run a preflight so that nothing runs unless the VM and the
  built plugin are exactly that commit.** Windows takes about 35
  minutes in CI: read it once, not with a watcher.
- Run the smallest paid round that answers the question, passes side
  by side, and say wall time as well as cost. Keep a running total
  against the cost agreed; say before it is passed, and before any
  pass over about $15. Ceilings sum to the agreed figure. A pass's
  cost is divided by the runs it made before it is used to estimate
  another.
- Whatever a run meets becomes a unit test, a case or a change to a
  text, with a row in `e2e/README.md` (decision 29).
- This repository is public. Anything that quotes the owner's
  projects goes to the audit repository, in a folder named after the
  stage; committed there, and pushing it is the owner's.
- After every push: CI is for that push, and the reviewer's comments
  are triaged unasked. A pull request is opened as a draft. Merging
  is the owner's, each time.
- Commits carry the noreply address set in this copy. The work runs
  on macOS, Windows and Linux.
- kad is frozen beside this repository (`../kad-dev-team-plugin`):
  read it, change nothing of it.
- The owner's own project folders and VMs are read, never written.

## Where things are

| What | Where |
|---|---|
| The record: decided, put off, chosen without asking | `DECISIONS.md` |
| The build's design, and what is open | `design/build-and-review-phases.md`, `design/builder.md` |
| A stage's text, cases and result | `steps/NN-name/eval/` and `steps/NN-name/README.md` |
| Scripts, with unit tests | `startup/`, `research/`, `questions/`, `answers/`, `openfacts/`, `designing/`, `screens/`, `stack/`, `readiness/`, `plan/`, `library/` |
| The released plugin, held equal to the adopted pieces by a unit test | `plugin/`, built by `python3 -I e2e/make_plugin.py --release`; a change to an adopted text or script needs it in the same commit, with the version raised in `e2e/make_plugin.py` and `.claude-plugin/marketplace.json` |
| Every adopted text loaded together, every stage's cases built | `e2e/make_plugin.py`, `e2e/regress.py` |
| The four examples and their driver; every problem met and what was done | `e2e/examples/`, `e2e/run.py`, `e2e/README.md` |
| Grading kept runs again, free | `e2e/regrade.py`, `e2e/tally.py` |
| How a pass is launched, checked, copied out and counted; what each costs | the memory's "Evaluation VM runbook" |
| The owner's two plans as read, the real plans and their keys, raw runs, launch scripts | the audit repository (`~/.claude/kad-audit/repo`), by stage; `hand-test-1/`, `hand-test-2/`, `suite-audit/` |
| What kad's builds taught, at length | `../kad-dev-team-plugin/.synthesis/` |

## Costs seen (Sonnet 5.5, a case once, 2026-12-03)

Design 43 cents, questions 35, screens 24, research 23, open facts
21, answers 19, stack 18, readiness 15, security 15, approach 15,
plan 13, slice 11, requirements 10, problem 8, startup 7. Haiku about
a tenth. All 199 cases once is about $36 and 17 minutes side by side.
A real build of a first slice cost $38 to $65 in kad.
