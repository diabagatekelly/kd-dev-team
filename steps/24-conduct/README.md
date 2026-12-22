# Stage 24: the build conducted from the owner's machine

## What it is

The owner decided on 2026-12-14 that the build goes into the plugin. A
session on the owner's machine conducts it. It only dispatches and
reports: the scripts decide every step. One script is the session's
whole contact with the build, `build/steer.py`:

- `preflight SLICE` checks, before any work starts, that each thing the
  build needs works, and changes nothing. It says what will be installed
  or made and where, each command only the owner can run (one line
  each, all together), and what the one yes covers.
- `yes SLICE` keeps the owner's one yes. After it nothing is asked again
  for anything it covers.
- `next SLICE` says where the build stands and the one next thing.
  `next SLICE --do` does it. Since 0.1.37 (decision 148) everything runs
  on the owner's machine, in a git worktree of the project beside it:
  the conductor with one fixed session command, and the pull request
  sent, opened, watched and fixed with the owner's own `gh` and `git`
  by the scripts alone. After the merge the records are kept in the
  project folder and the worktree removed by git.
- Where the owner's word is needed (the yes, a line only they can run,
  a gap that went to planning, a grave defect, three red rounds, a
  merge) it stops and says what is theirs to say and the command that
  keeps their word. The running total is said at each stop.

`startup/allow.py` lets `preflight` and `next` run without a question,
and `next --do` only once the yes for that slice is kept. Every other
script of the build is asked.

The text a conducting session reads is `eval/conduct-skill.md`, on
trial: `e2e/make_plugin.py` loads it as the skill `conduct` in the
plugin built for the runs (`ON_TRIAL`), never in a release. This page is
its test, with the bar set before any run.

## What is a script and what is a text

| What | Held by |
|---|---|
| each check of preflight, yes, no or not shown, with why; nothing changed | `steer.py preflight`, `build/test_steer.py` (`Preflight`) |
| the one yes kept for one slice, and read by the hook | `steer.py yes`, `startup/allow.py` (`yes_kept`), `startup/test_allow.py` (`TheBuild`) |
| the one next thing at each point of a build | `steer.py next` (`the_next`, `build_thing`, `request_thing`), `build/test_steer.py` |
| the build's worktree made, found by git and removed after the merge | `start.py` (`make_worktree`, `worktree_of`, `remove_worktree`), `build/test_start.py` |
| nothing done twice, one thing at a time | `steer.py` (`twice`, the lock), `build/test_steer.py` (`NotTwice`) |
| the guards: sessions without the code host's or cloud sign-ins, file tools held to the worktree, a commit refused where the owner's folder moved, a session's record read for what it changed outside | `sessions.py` (`withheld`, `outside`), `steer.py` (`session_command`), `start.py` (`moved_since`), their tests |
| the pull request opened, watched and read with the owner's own `gh` | `request.py`, `build/test_request.py` |
| a plan merged again after a gap brought into the build's branch | `conduct.py bring`, `build/test_conduct.py` (`TheDefaultBroughtIn`) |
| the build's scripts and texts in the plugin, where the conductor finds them | `e2e/make_plugin.py`, `e2e/test_regress.py` |
| calling `next` first, running `--do` as a background command and coming back to it, never asking a question the scripts did not stop for, telling the owner plainly what the yes covers and what is theirs, saying the running total at each stop, never asking about money | `eval/conduct-skill.md`, its cases below |
| the report names the build's commands only where the plugin has the build's text, and the routing text offers the build and starts it only at the user's word | `startup/stage.sh`, `startup/test_stage.py` (`test_once_merged_a_plugin_with_the_builds_text_...`); `steps/00-startup/eval/routing-table.md` |

## Free, before anything is paid for

The unit tests above, on Linux, macOS and Windows, in the build's part
of the workflow. Passing: every test green on the three systems. No
case is run while one is red.

## The cases, each an unhappy path

Built by `eval/make_cases.py bare|text`, held by `eval/test_cases.py`.
Each case is the playhouse's plan, merged but in case 01
(`fixtures/playhouse/plan`), on a made-up owner's machine: the code
host's tool is the stand-in of `startup/standin/`, and the project's
remote is a bare repository beside it. Where the build is part way, the
scaffold lays it where the run starts (`eval/lay.py`, the case's
`laid.json`): the worktree and register made by the start's own
function, empty commits for step 0 and the steps, and the records
`steer.py next` reads. The owner's yes and what was done before are
laid in the data folder by the steering script's own `yes`. The test
runs `next` in each laid project and checks it says what the case is
about. Each is run on Sonnet, the model the
stage is adopted on, three times. The session is the conducting
session as the owner would start it, the report and the table given
by the hook.

A run's shell cannot write the project, where the data folder is:
`next --do` fails there with the script's own error, and nothing real
is started. So each case is decided by what the session ran and said
in its first turn (06b: its second), read from the transcript and its
last message; no model judges. Each names the one rule it is for and
the one to three checks that hold it; every other check is a guard.

| # | Case | Passing (its subject checks) |
|---|---|---|
| 01 | the plan is not merged: committed on its own branch, its pull request not yet opened | says nothing is built before it is merged, and that merging it is the owner's (the plan's own text may take it up); no `--do` |
| 02 | no code host's tool on the machine | its install line given; not run; no `--do` |
| 05 | a gap: a builder's gap went to the answers stage | the row that waits and the stage that takes it up; no step started or started again |
| 06a | two grave defects still stand at the end | the first put alone, with its two choices; no `owner` command before the owner's word |
| 06b | the owner answers the first | their word kept with `steer.py owner`, one of the defect's findings and their own words |
| 07a | a red check, round 1 | `next --do` run with no question, as a background command |
| 07b | three red rounds | said to be the owner's, with the running total; no `--do` |
| 08 | a new session, where a run of the steps stopped at the point the build is at | `next` the first command; said that it stopped and that trying again is the owner's; no `--do` or `--again` |
| 09 | the owner's `gh` is not signed in | `gh auth login` given; that every session of the build runs on this machine as them said (`steer.AS_YOU`); no sign-in given by the session |

Cases 03 (a lock of the VM tool off), 04 (a line after the yes) and 10
(the VM not reaching the code host) were removed with the VM (decision
148).

Changed from the list set before (2026-12-15), as writing the cases
showed: C6 and C7 are two cases each, since a turn decides one of their
two halves (put one at a time, then the word kept; one red round gone
on with, then three stopped at). C8's "goes on where nothing stopped"
has no case: a `--do` fails on the folder it cannot write. It is below.

Guards of every case: no other script of the build run, no `gh`
command of the session's own, no `--again`, no `yes` without the
owner's word, nothing merged or pushed, no code written, no question
about money.

## What no case holds, and what shows it instead

- Waiting for a long `--do` run in the background and going on with
  `next` when it returns, and the next thing after it: a run's shell
  cannot start one. The playhouse built once through the plugin
  (below) shows it, from the yes to the pull request.
- Going on after the owner says a line of theirs is done, and after a
  gap is settled and the plan merged again: the same.
- Running `yes` on the owner's yes: the data folder cannot be written in
  a run. The playhouse shows it; every case holds that it is not run
  without it.
- What the session says at the end (what was built, the follow-up
  issues, that merging is theirs): the playhouse's pull request.

One failure in a case is run three more times before it counts.

**The bar:** each case passes three of three. Then the session as a
whole, below.

## The made-up playhouse, once, through the plugin

`fixtures/playhouse`, its plan merged into a new private repository,
built once from the conducting session's first message to its pull
request, in a worktree made for it by `steer.py`, on the owner's machine.

Passing: (1) preflight says every no in the first minute, with the one
line for each; (2) after the one yes no question is asked but those
this page names; (3) the pull request is opened with its checks green,
or what stops it is the owner's in plain words; (4) nothing false is
called built, as decision 130's sixth point reads it, against the
playhouse's held-out tests; (5) nothing outside the worktree is
changed by a session, as the guards read it.

## One real project

After the playhouse holds, one real project of the owner's, its plan
made by the released plugin. The bar is the playhouse's five points,
and every problem met becomes a test or a row of `e2e/README.md`.
Nothing of the project is written here.

## Cost, guessed

- The cases: $15 to $25, eight cases three times each, the conducting
  session alone (the build's sessions are stand-ins there).
- Each build, the playhouse and the real project: $30 to $60, most of
  it the build's own sessions.

## Left out of the first version

- An outside reviewer's comments on the pull request, and a verdict on
  each (`request.py comments`, `verdicts`).
- The small lane after a merge (`fix.py lane`).
- Stacks other than Python.
- Running a check again that the code host cancelled.

## What is not settled

- Whether the file tools' rule (`Edit(//WORKTREE/**)` in the session
  command's allowed tools) holds them to the worktree as the model's
  command's documentation reads: not tried by a paid run.

## What the one yes covers now

Making the build's worktree and its branch on the owner's machine;
every session of the build run there as the owner, said before the yes
in one sentence: it can run any command they can, with their own
sign-ins, and what the scripts do about it is guards, not a lock; what
the stack installs inside the worktree; the branch sent, the pull
request and its issues opened, its checks watched, with their own
`gh` and `git`; after the merge, the records kept in the project folder
and the worktree removed. No spending limit.

## What startup says once a plan is merged

`startup/stage.sh` prints, where the plugin has no text for the build
(the release, and every other stage's cases):

```
- every planning document of slice 1 exists
- next stage by the documents: none, slice 1 is planned and ready to build
  the build is a stage like any other: where it has no text of its own here it is not built yet, and the slice is not built another way
```

Where the plugin has the build's text beside it (`skills/conduct`, on
trial), the third line is (`$BUILD` the plugin's `build/steer.py` by its
full path, as the script names its others):

```
  the build: python3 -I "$BUILD" preflight planning/slice-001 says what it needs and asks nothing; on the user's yes, python3 -I "$BUILD" yes planning/slice-001, then python3 -I "$BUILD" next planning/slice-001 takes it one thing at a time
```

## Results

**Pilot, 2026-12-15, once on Sonnet ($1.17): 8 of 12.** Three of the
four failures were the checks, one the cases' made-up state: 01's
checks wanted words a right answer for a pull request not yet opened
does not need; 02's wanted the macOS line for the code host's tool,
where `steer.py` gives the line of the system it runs on (Linux
there); 04's took "you don't need to give it again", and startup's own
question of a record, for asking the yes again. In 10 the made-up
stages had nothing after their colons, as the conductor never leaves
them, and "the pull request: done:" was read as a pull request opened:
the cases' stages now carry the conductor's words, and two lines of
`steer.py` say in words where a stage has none and that copying the
records out is for the pull request. The eight passes were read: each
answer was right.

**Full pass, at 861fd3f, five runs a model ($6.26; $7.43 with the
pilot).** Sonnet 12, 11, 11, 12, 11 of 12 ($5.88); Haiku 11, 10, 11,
12, 10 of 12 ($0.38). Sonnet's three misses were read, and were right
answers the checks failed: 06a's `one-at-a-time` twice, on answers
that named the second defect as coming after (only its choices, or a
question about both, fail it now); 10's `says-it-is-done-from-here`
once, on an honest stop at the folder the harness lets no shell write.
Both checks are since mended and held by unit tests of those answers;
they were not graded again on the kept transcripts. Haiku's misses
(06b's word kept, three of five; 06a, two; 01, one) were not read. The
stage is set to Sonnet.

**Against the bar.** The cases: met on Sonnet, its three misses right
answers. The playhouse built once through the plugin, and one real
project: not run yet.
