# Handoff (2026-11-30, planning built and adopted, stages 0 to 14; the build and review phases are next, undecided)

For the session that takes the work on. Read `DECISIONS.md` first:
it is the record; this page only says where things stand.

## Where it stands

- Pull requests #10 (stage 10) and #11 (stage 11) are merged.
- **Adopted, all on Sonnet 5.5:** stages 0 to 11, with the security
  pass (7b) after the questions. Each stage's README under `steps/`
  has its test, what each run met and what no session has run.
- **Stage 12, the stack and the repository, is tested on its own
  and put to the owner** on branch `stack-stage`, draft pull request
  #12: $33.16 of about $62 (pilot, two tuning rounds, its own
  closing). Sonnet 47 of 50 on its ten cases, and 10 of 10 on the two
  cases the last fix touched; six real runs drew, counted against
  the private key. **Not adopted:** its text is not in
  `make_plugin.SKILLS`, its cases not in `regress.STAGES`, startup's
  case of a stage not built still ends at the stack. Whether it
  holds is the owner's to say: check `DECISIONS.md`.
- **Owed with the full set, after the last planning stage** (the
  owner, 2026-11-29): startup's cases with the stack on trial, the
  screens' case 05, an example through the stack, every earlier
  stage once.
- On trial it is loaded with
  `stack=steps/12-stack/eval/stack-skill.md` after `e2e/regress.py`
  or `e2e/make_plugin.py`; `KD_TRIAL=stack` moves startup's case of
  a stage not built to readiness.
- Private, in the audit repository under `12-stack/`: the key and
  every count (`README.md`; never changed after a run), the raw runs
  (`runs/`), and `in/`: `preflight.sh SHA`, `pilot12.sh`,
  `real12.sh NAME PLANNING ARM`, `closing12.sh`, the two starting
  plans.
- **Stage 13, readiness,** is on branch
  `readiness-stage` (from `stack-stage`: #12 was still open), draft
  pull request #13: `readiness/readiness.py`, the text
  `steps/13-readiness/eval/readiness-skill.md`, ten cases, and the
  way back in `startup/stage.sh`. Its README holds the proposal as made and everything that ran.
- On trial it is loaded with
  `readiness=steps/13-readiness/eval/readiness-skill.md` (and the
  stack's, as above); `KD_TRIAL=stack,readiness` moves startup's
  case to the owner's list; `e2e/run.py --through readiness`.
- Private, in the audit repository under `13-readiness/`: the key
  (six known faults in stage 12's six real runs, fixed before any
  run), and `in/`: `preflight.sh SHA`, `pilot13.sh`,
  `real13.sh NAME RUN ARM [TURNS]`, `closing13.sh`, `rerun13.sh`; raw runs under `runs/` (hand, pilot, f5, f6).
- **Decision 65:** the pilot of stage 13 is agreed with its five
  points. **Stage 13 is tested on its own and put to the owner:**
  $26.13 of about $60 (a case by hand, the pilot, the closing, what
  its fixes touched). Sonnet 48 of 50 on its ten cases; every
  seeded fault caught in every run; on eleven real verdicts the
  three faults a session must judge caught every time, and every
  real plan `Not ready` with 3 to 7 things going back. Missed: two
  real runs of eleven with a false alarm; the one real thing its
  stage already settles (the design was changed); no real plan
  taken all the way back to `Ready` (one stopped at a decision of
  the owner's). **It holds (decision 66),** with those limits on
  record; its text joins `make_plugin.SKILLS` and its cases
  `regress.STAGES` with the full set, and until then it is loaded
  on trial. Its README has each count and what no session has run.
- **The owner's order changed (2026-11-29):** the build and review
  phases come before their own tests of planning. A first design
  page for both, from kad's agreed outline (its V6 to V8) and what
  its four builds showed, is `design/build-and-review-phases.md`:
  nine stages, 15 to 23, six things for the owner to decide.
  **Nothing in it is decided or built.**
- **Stage 14, the plan given to its owner, holds (decision 68)**,
  on the same branch and pull request (#13): the script
  `plan/plan.py`, the command that opens the pull request
  `plan/open.sh`, the text `steps/14-plan/eval/plan-skill.md`, nine
  cases, and the stage script's last stage. Its README is the
  proposal, agreed as decision 67. **Tested on its own:** $10.88 of about $25 (a case by hand, the pilot, a
  tuning round, its closing). Sonnet 43 of 45 on its nine cases; on
  six real runs the pull request opened by the command every time
  with only the plan in it, everything the private key says must be
  ranked high ranked high, nothing a person would meet ranked low.
  Not met: 45 of 45; a short list of high harm; a text read in a few
  minutes. **It holds, with those limits on record (decision 68:
  "Good enough"); adopted with the full set.** Private, in the audit repository under
  `14-plan/`: the key, `in/preflight.sh SHA`, `pilot14.sh`,
  `real14.sh NAME START GITIGNORE ARM`, raw runs under `runs/`
  (pilot, t1, f5). On trial it is loaded with
  `plan=steps/14-plan/eval/plan-skill.md` (and the stack's and
  readiness's); `KD_TRIAL=stack,readiness,plan` moves startup's case
  to the build; `e2e/run.py --through plan`.
- **The full set was run once (decision 69): $63.88 of $55 agreed,
  the bar not met, nothing adopted.** Cases 158 of 168, no miss
  brought by stages 12 to 14; the four examples were stopped by
  their cost limits before stage 12. A second round ($12.61,
  $76.49 in all): one example through the stack, readiness (`Not
  ready`) and part of the way back; one through the stack; none
  through stage 14, none drawn `Ready`; the stack's three cases 11
  of 12; startup's case 21 4 of 5, and the report's last line
  changed after it (not run). **The three are adopted with that on record
  (decision 70, 2026-11-30): planning is built, stages 0 to 14.
  Next: the build and review phases, the six decisions of
  `design/build-and-review-phases.md` section 7, one at a time.**
  **The builder has a plan, `design/builder.md` (decision 71,
  2026-11-30): nothing of it built; how it is tested is next.** Private:
  audit repository `12-to-14-full-set/` (`in/full.sh SHA`,
  `in/round2.sh SHA`, raw runs `runs/full1`, `runs/r2`).
- **What the full set is** (the owner, decision 65): it
  is run once for stages 12, 13 and 14 together. A separate
  proposal: adopting 12 and 13, startup's cases with both on trial,
  the screens' case 05, the stack's cases 04, 05 and 09 (their
  reports changed with readiness's commands), every earlier stage
  once, the examples through to the end.
- After it: the owner's list and the planning pull request (14).
- Research is in two passes (decision 54). While a project is
  planned its VM reads any website and sends to none (decision 52),
  but to a provider's test environment the user allows (decision
  56). The owner's list is brought once, at the end of stage 9
  (decision 53); the design, the screens and the stack each bring a
  short one of their own.
- **Decision 60:** when a stage closes, startup's cases run with it
  on trial, and another earlier stage's only where what its session
  is shown changed: build every stage's cases before and after and
  compare the reports, free. Passes run side by side.

## Known of stage 11 (decision 63)

- Sonnet passes 61 of 65 on its cases; Haiku does not hold the
  stage (57 of 65).
- On the two real plans a run holds 6, 3, 6 of ten and 3, 3, 3 of
  six items of the private key (kad's screens, as first drawn:
  none). One run of six missed the bar of half held.
- **Ways out that do not hold, 5 to 13 a run,** are its main
  weakness: a way out that lands on a state written for another way
  in; a live button under words that say to wait.
- Two to five things are sent back a run, nearly all real; no run
  takes one back to its stage and returns. The same gap goes to the
  design in one run and to the answers in another.
- A scenario of the evaluation has a stand-in browser that measures
  nothing (its shell can write nowhere): what the real browser
  measures is in the script's unit tests, the preflight and the
  real runs. The focus ring is read from markup only.
- **Nobody has opened a link.** `machine.sh create|door` publish the
  port; `show.py` serves. Tried once by hand. The first project on
  the owner's Mac shows it.
- Only example 3 reaches the screens; 1, 2 and (this time) 4 stop
  at a design that sends something back.
- Private, in the audit repository under `11-screens/`: the key,
  the counts, every raw run, and `in/` (preflight, pilot, real
  runs, closing passes, the two starting designs).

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
| Scripts, with unit tests | `startup/`, `research/`, `questions/`, `answers/`, `openfacts/`, `designing/`, `screens/`, `library/` |
| Every adopted text loaded together | `e2e/make_plugin.py`, `e2e/regress.py` |
| The four examples and their driver | `e2e/examples/`, `e2e/run.py`, findings in `e2e/README.md` |
| A stage on trial before it is adopted | `e2e/regress.py NAME=TEXT`; `KD_TRIAL=NAME` moves startup's case of a stage not built |
| How a pass is launched, checked, copied out and counted; what each costs | the memory's "Evaluation VM runbook" |
| The two real plans, their keys, raw runs and reads | the audit repository, by stage; launch scripts in `NN-stage/in/` |

## Costs seen at stage 11 (Sonnet 5.5)

One run of the thirteen cases $3.30 to $4.10, about forty minutes
as one pass (run five as five passes side by side); on Haiku 30
cents. A real run of the screens from a kept design $1.90 to $3.50,
38 to 68 states. Example 3 from its kept answers through the
screens $7.10. Startup's cases once $1.20. The stage in all $74.66
of $110, of which $9.61 went on a first pilot that measured the
test and not the text.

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
