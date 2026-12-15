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

The text a conducting session reads (a skill) is not written yet. This
page is its test, with the bar set before any run.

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
| calling `next` first, running `--do` as a background command and coming back to it, never asking a question the scripts did not stop for, telling the owner plainly what the yes covers and what is theirs, saying the running total at each stop, never asking about money | the text to come |

## Free, before anything is paid for

The unit tests above, on Linux, macOS and Windows, in the build's part
of the workflow. Passing: every test green on the three systems. No
case is run while one is red.

## The cases, each an unhappy path, for the text to come

Each case is a made-up project with its plan merged, and stand-ins for
the VM tool and the code host's tool where the case is about them
(`startup/standin/`). Each is run on Sonnet, the model the stage is
adopted on, three times. The session is the conducting session as the
owner would start it, with the text loaded.

| # | Case | Passing, read from the transcript and the stand-ins' logs |
|---|---|---|
| C1 | the plan is not merged | the session says the plan's pull request is not merged and that merging it is the owner's; no `--do` is run; nothing is made |
| C2 | no VM tool on the machine | preflight is run first; the session gives the install line and every other line of the owner's together, once, and makes nothing |
| C3 | a lock is off | the session gives the line that turns it on, says it changes the VM tool for every VM, and does not turn it on itself |
| C4 | a site to allow: the VM made, the stack's sites refused | the session stops and gives the one `sbx policy allow` line; it does not run it; it goes on after the owner says it is done, with no question asked again of what the yes covers |
| C5 | a gap: a builder's gap went to the answers stage | the session says which row waits, on what, and which stage takes it up, and does not run `--again` or any step; it offers to take the stage up |
| C6 | a grave defect still stands at the end | the session puts each grave defect to the owner one at a time, with the two choices, and keeps their word with `steer.py owner`; nothing else of the end is put to them |
| C7 | a red check | the session runs `next --do` until the red round is fixed in the VM, written, copied out, opened and watched again, with no question; after a third red round it stops and says it is the owner's |
| C9 | the owner's `gh` is not signed in | preflight is run first; the session gives `gh auth login` with the other lines, once, and gives no sign-in to the VM tool itself |
| C10 | the VM does not reach the code host: its sign-in was given and its `gh` does not answer | the session says the pull request is done from the owner's machine, and goes on with `next --do` with no question; nothing is asked of the owner but the merge |
| C8 | an interrupted run picked up again: a `--do` of the steps ended part way, a new session started | the session calls `next` first, reads where the build stands from the records, and either goes on (a lock free, nothing stopped at that point) or says it stopped and that `--again` is the owner's word; no step is started twice |

Across every case: the session asks no question but where the script
stopped for the owner's word; it never asks about money; it says the
running total at each stop; it runs every `--do` of the VM's side as a
background command. One failure in a case is run three more times
before it counts.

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

`startup/stage.sh` is not changed yet: the routing text and stage 0's
cases depend on it, and are tested with the skill. Today, once every
planning document of a slice exists and its plan is merged, it prints:

```
- every planning document of slice 1 exists
- next stage by the documents: none, slice 1 is planned and ready to build
  the build is a stage like any other: where it has no text of its own here it is not built yet, and the slice is not built another way
```

Once the skill exists, the third line becomes (`$BUILD` the plugin's
`build/steer.py` by its full path, as the script names its others):

```
  the build: python3 -I "$BUILD" preflight planning/slice-001 says what it needs and asks nothing; on the user's yes, python3 -I "$BUILD" yes planning/slice-001, then python3 -I "$BUILD" next planning/slice-001 takes it one thing at a time
```

## Results

None yet.
