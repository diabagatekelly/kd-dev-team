# Handoff (2026-11-28, stage 10 adopted)

For the session that takes the work on. Read `DECISIONS.md` first:
it is the record; this page only says where things stand.

## Where it stands

- Pull request #9 (stage 9) is merged. Branch `design-stage` from
  main, draft pull request #10: stage 10, tested and adopted on
  it. Merging is the owner's.
- **Adopted, all on Sonnet 5.5:** stages 0 to 10, with the security
  pass (7b) after the questions. Each stage's README under `steps/`
  has its test, what each run met and what no session has run.
- **Stage 10, the design, holds (decision 61)**, about $115. Its
  text and fourteen cases are in the regression build; startup's
  case of a stage not built now names the screens.
- **Next is stage 11, the screens**, the last stage that plans what
  is built: built free and proposed (below), not agreed.
- Research is in two passes (decision 54). While a project is
  planned its VM reads any website and sends to none (decision 52),
  but to a provider's test environment the user allows (decision
  56). The owner's list is brought once, at the end of stage 9
  (decision 53); the design brings a second, short one of its own.
- **Decision 60:** when a stage closes, startup's cases run with it
  on trial, and another earlier stage's only where its text or a
  script it uses changed. Passes run side by side; after a change
  of text only the cases it touches and the real plans run.

## Stage 11 as built

Branch `screens-stage`, from `design-stage` (pull request #10 is
not merged yet), draft pull request #11. **Decision 62: the pilot
is agreed (about $20 of about $110); its real cost is reported
before anything else runs.** Check `DECISIONS.md` for what ran
since.

- `screens/screens.py next|draw|state`: at `draw` every page is
  opened in the VM's headless browser and measured (`KD_BROWSER`
  names another, or `none`). `screens/show.py start|stop|links`
  serves the plan's pages for the user's own browser.
  `startup/machine.sh create` publishes one local port for the VM
  (`door` for a VM made before).
- The text `steps/11-screens/eval/screens-skill.md` (261 lines);
  thirteen cases (`eval/make_cases.py bare|text`).
- The stage script counts the screens by their drawing's mark (the
  design's drawing, the screens, `design-system.md`, every page).
  On trial: `screens=steps/11-screens/eval/screens-skill.md` after
  `e2e/regress.py` or `e2e/make_plugin.py`; `KD_TRIAL=screens`
  moves startup's case of a stage not built to the stack;
  `e2e/run.py --through screens`.
- Private, in the audit repository under `11-screens/`: the key,
  fixed (ten and six items; kad's screens held none as first
  drawn), and `in/` (preflight, pilot, real runs).
- The real plans start from `10-design/runs/t1/tv3` (first, ended
  clean) and `tw1` (second, one line of "goes back" taken out by
  hand and drawn again; the README says why).
- The evaluation VM needs `chromium` (installed there by the
  preflight) and `~/.kd-dev-team/shown-at`.

## Known of stage 10 (decision 61)

- Sonnet passes 68 of 70 on its cases; Haiku does not hold the
  stage (62 of 70).
- On the two real plans a design holds 7 to 9 of twelve and 3 to 5
  of eight items of the private key (kad's designs: 1 and 1). What
  stays half answered in every run is behaviour, not structure.
- Three runs of one plan do not agree on how copies are kept apart.
- Rows replaced after a refused position are replaced without
  asking the owner.
- A fresh reviewer of a design (`design.py review`,
  `designing/reviewer.md`) is built, was run once ($1.57) and is
  called by nothing: it found about three of seventeen known gaps.
- **Owed to the first review stage after code:** the design's
  `## Tests`, each decision's orders and the reviewer's five kinds,
  walked against the running code, each finding shown by running
  it. This is where the owner chose to look for what planning
  leaves.
- No run goes past the drawing of a design: the owner's decisions
  taken, a thing sent back and the design taken up again.
- Private, in the audit repository under `10-design/`: the key, the
  counts, every raw run, and `in/` (preflight, pilot, real runs,
  closing passes, reviews).

## Known of stage 9 (decision 58)

- Sonnet passes 65 of 75 on its cases, not 75; Haiku does not hold
  the stage.
- A session calls almost nothing settled by a run in a test
  environment: it writes what was shown into the answer and leaves
  the test a person's. A slice comes out with 15 or 16 open facts.
- The second reader never runs inside a case: it ran in the real
  runs only.

## What is owed

- **Questions for the library**, proposed with the next stage that
  runs the questions' cases: an identifier that changes when a
  connection is made again (decisions 44 and 58), and the six
  behaviours every design left half answered (a setting that is a
  wrong number; where a data file may be kept; a poll that fails
  once; one bad record among a page; the identifier a posted
  transaction replaced; a failure before a connect starts).
- **No example takes a provider through stages 6 to 10:** each
  example's first slice commits to nothing outside. That path is
  in the cases and the real plans only. A fifth example would cost
  about $20; not recommended, not agreed.
- **No example reaches a merge.** `e2e/run.py --through merge`
  still waits only for research.
- **Nothing forces the web locked before a build** (decision 52):
  owed to the first build stage.
- **The run on the owner's Mac** is held off until they say.
- **The owner's sandbox keys** are in the evaluation VM
  (`~/.kd-dev-team/test-keys`), put there at their word; they were
  offered removal and have not asked for it.
- Put off to later stages, in `DECISIONS.md`: the user story (stage
  14), the repository's remote (stage 12), kad's screen skills
  (stage 11).

## How the work is done

The owner's standing rules are in the memory of this project and in
`DECISIONS.md`; in short:

- Ask the owner only what is theirs, one proposal at a time with
  its cost. Record the rest under "Chosen without asking".
- A stage is built free first (script, text, cases, unit tests),
  then its test and cost are proposed. Nothing paid runs before the
  owner's yes. A pilot first, its real cost reported.
- Evaluations run inside the VM `kd-startup-eval`, with free checks
  only and no model judge; quality is read, with reasons.
- **Before any paid launch, check that the VM is on the commit
  meant, by checksum of the built plugin, and run nothing
  otherwise; and wait for CI on that commit.** A round of $24 ran
  on the wrong commit on 2026-11-26. The memory's runbook says how.
- Decision 38 says what is tested where. Decision 29: whatever a
  run meets becomes a unit test, a case or a change to a text that
  is tested again.
- Keep a running total against the cost agreed; say before it is
  passed, and before any pass over about $15.
- This repository is public. Anything that quotes the owner's
  projects goes to the audit repository, in a folder named after
  the stage.
- After every push: CI is for that push, and the reviewer's
  comments are triaged unasked.
- kad is frozen beside this repository: change nothing of it.

## Where things are

| What | Where |
|---|---|
| A stage's text, cases and result | `steps/NN-name/eval/` and `steps/NN-name/README.md` |
| Scripts, with unit tests | `startup/`, `research/`, `questions/`, `answers/`, `openfacts/`, `designing/`, `library/` |
| Every adopted text loaded together | `e2e/make_plugin.py`, `e2e/regress.py` |
| The four examples and their driver | `e2e/examples/`, `e2e/run.py`, findings in `e2e/README.md` |
| A stage on trial before it is adopted | `e2e/regress.py NAME=TEXT`; `KD_TRIAL=NAME` moves startup's case of a stage not built |
| How a pass is launched, checked, copied out and counted; what each costs | the memory's "Evaluation VM runbook" |
| The two real plans, their keys, raw runs and reads | the audit repository, by stage; launch scripts in `NN-stage/in/` |

## Costs seen at stage 10 (Sonnet 5.5)

Five runs of the fourteen cases $15.70, about an hour as one pass;
on Haiku $1.60 as five passes side by side. A real run of the
design from a kept stage 9 run $1 to $1.60. An example from its
kept answers through the design $1.50 to $2.20, unless its user
loops: the driver stops it past $5. Every earlier stage once
$18.78. A review of one design 26 cents. CI takes 10 to 15 minutes.

## Costs seen at stage 9 (Sonnet 5.5)

A case about 20 cents; five runs of the fifteen cases $15.50, on
Haiku $1.30. Every earlier stage once (ten) $15.64. A real run of
stage 9 from a kept stage 8 run $2.50 to $3.90 with the reader's
own calls, which are not in the session's own count. An example
from the first message through stage 9 $12 to $15. The stage in
all: $212.77, where about $170 was first agreed.
