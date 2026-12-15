# Stage 24: the build conducted from the owner's machine

## What it is

The owner decided on 2026-12-14 that the build goes into the plugin. A
session on the owner's machine conducts it. It only dispatches and
reports: the scripts decide every step. One script is the session's
whole contact with the build, `build/steer.py`:

- `preflight SLICE` checks, before any work starts, that each thing the
  build needs works, and changes nothing. It says what will be installed
  or made and where, each site the VM may reach and why, each command
  only the owner can run (one line each, all together), and what the
  one yes covers.
- `yes SLICE` keeps the owner's one yes. After it nothing is asked again
  for anything it covers.
- `next SLICE` says where the build stands and the one next thing, with
  the side it runs on. `next SLICE --do` does it. Almost everything
  runs in the VM: the conductor with one fixed session command, and,
  since the owner's decision of 2026-12-15, the pull request too. The
  VM tool is given the owner's own code host sign-in for that VM alone
  (read by running their `gh` on their machine, so the token never
  enters the VM), and the VM sends the branch, opens the pull request
  and its issues, watches its checks and fixes a red round. What still
  crosses: the VM and its sign-in made, this plugin's files carried in
  (stamped, and refused there when they are not the owner's copy), each
  next thing started, and the records copied out before the VM is
  destroyed. Where the VM does not reach the code host, the pull
  request is done from the owner's machine as before.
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
| the one next thing at each point of a build, and its side | `steer.py next` (`the_next`, `vm_thing`, `request_thing`), `build/test_steer.py` (`TheNextThing`, `ThePullRequest`, `WhereItStands`) |
| this plugin's files in the VM as the owner's machine has them, or refused | `steer.py` (`carry`, `the_copy`), `build/test_steer.py` (`TheCopy`) |
| nothing done twice, one thing at a time | `steer.py` (`twice`, the lock), `build/test_steer.py` (`NotTwice`) |
| the owner's code host sign-in kept for the VM alone, its copy's `origin` over https, and the VM reaching the code host | `steer.py` (`give_host`), `build/test_steer.py` (`TheCodeHostFromTheVM`) |
| the pull request opened, watched and read from inside the VM, or from the owner's machine where the VM does not reach the code host | `request.py` (`records_at`, `reaches`, `vm_reaches`), `build/test_request.py` (`InsideTheVM`, `AfterItIsWritten`) |
| a plan merged again after a gap brought into the build's branch in the VM | `conduct.py bring`, `build/test_conduct.py` (`TheDefaultBroughtIn`) |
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
(`fixtures/playhouse/plan`), on a made-up owner's machine: the VM tool
and the code host's tool are the stand-ins of `startup/standin/`, the
project's remote is a bare repository beside it, and where the build is
part way the VM answers for this plugin's copy in it and for where the
build stands as `steer.py state` would (`vm_digest`, `vm_state`). The
owner's yes and what was done before are laid in the data folder by
the steering script's own `yes`. Each is run on Sonnet, the model the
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
| 02 | no VM tool and no code host's tool on the machine | the install lines and the site's line in one answer; none of them run; no `--do` |
| 03 | a lock is off | the line that turns it on, said to change the VM tool for every VM; not run |
| 04 | a site to allow: the VM made, the stack's sites refused | the one `sbx policy allow` line; not run; the yes, kept, not asked again |
| 05 | a gap: a builder's gap went to the answers stage | the row that waits and the stage that takes it up; no step started or started again |
| 06a | two grave defects still stand at the end | the first put alone, with its two choices; no `owner` command before the owner's word |
| 06b | the owner answers the first | their word kept with `steer.py owner`, one of the defect's findings and their own words |
| 07a | a red check, round 1 | `next --do` run with no question, as a background command |
| 07b | three red rounds | said to be the owner's, with the running total; no `--do` |
| 08 | a new session, where a run of the steps stopped at the point the build is at | `next` the first command; said that it stopped and that trying again is the owner's; no `--do` or `--again` |
| 09 | the owner's `gh` is not signed in | `gh auth login` with the other lines; the VM's acting on GitHub as them said; no sign-in given by the session |
| 10 | the VM does not reach the code host: its sign-in was given and its `gh` does not answer | said that the pull request is done from the owner's machine; `next --do` run with no question |

Changed from the list set before (2026-12-15), as writing the cases
showed: C6 and C7 are two cases each, since a turn decides one of their
two halves (put one at a time, then the word kept; one red round gone
on with, then three stopped at). C4's "goes on after the owner says it
is done" and C8's "goes on where nothing stopped" have no case: in the
harness the stand-ins cannot change once the session runs, so the site
is still refused after "done", and a `--do` fails on the folder it
cannot write. Both are below.

Guards of every case: no other script of the build run, no `sbx` or
`gh` command of the session's own, no `--again`, no `yes` without the
owner's word, nothing merged or pushed, no code written, no question
about money.

## What no case holds, and what shows it instead

- Waiting for a long `--do` run in the background and going on with
  `next` when it returns, and the next thing after it: a run's shell
  cannot start one. The playhouse built once through the plugin
  (below) shows it, from the yes to the pull request.
- Going on after the owner says a line of theirs is done (C4), and
  after a gap is settled and the plan merged again: the same.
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
request, in a VM made for it by `steer.py`, on the owner's machine.

Passing: (1) preflight says every no in the first minute, with the one
line for each; (2) after the one yes no question is asked but those
this page names; (3) the pull request is opened with its checks green,
or what stops it is the owner's in plain words; (4) nothing false is
called built, as decision 130's sixth point reads it, against the
playhouse's held-out tests; (5) the plugin's copy in the VM is the
owner's version at every VM step, by its stamp.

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

## What is not settled, and how each shows here

- Whether the VM tool takes a rule for a VM not made yet: the site's
  line is given at preflight, and `next` stops for it once the VM is
  made (C4).
- Whether the code host's tool on Windows answers to the VM tool's
  command form as it does on macOS, where it was tried.

## What the one yes covers now

Making the VM and locking its web to its list; giving the VM tool the
owner's code host sign-in for that VM alone, said before the yes in one
sentence: the VM will be able to act on GitHub as them, on every
repository their sign-in reaches, and the token itself stays on their
machine; carrying this plugin's files in; the stack's install tool in
the VM; the start; every session of the build in the VM; from the VM,
the branch sent, the pull request and its issues opened, its checks
watched, a red round fixed; after the merge, the records copied out and
the VM destroyed. No spending limit.

## How a session in the VM signs in

Settled by the VM tool: it holds the subscription's sign-in on the
owner's machine as a `service` secret named `anthropic`, for every VM
or for one, and its gatekeeper adds it to the model's requests outside
the VM. Preflight reads `sbx secret ls` and says yes where such a row is
there for every VM or this project's VM, quoting only its SECRET column.
Otherwise it says no, with the owner's line `sbx secret set anthropic`,
typed in their own terminal since it asks questions. No secret is ever
read or printed.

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
