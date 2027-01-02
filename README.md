# kd-dev-team

A Claude Code plugin that takes a person from an idea to a planned
slice of software, and then builds that slice, test first, in a git
worktree of the project on the owner's machine, to a pull request.

It is for someone who wants a small product built well and wants to
decide only what is theirs to decide: the problem, the rules of their
own field, matters of taste, and the risks they accept. Everything
else is found, read, tested or chosen, and the choice is written down
where they can overturn it.

The plugin works one **slice** at a time. A slice is a thin piece of
the product that a person can use from end to end, with its own
acceptance criteria.

## How it works, in one paragraph

The work is split in two. A **model session** does what needs
judgement and writes one small document in a fixed form. A **script**
(plain Python or shell, standard library only, run the same way on
Linux, macOS and Windows) checks that document against the others,
draws the result, says what is next, and refuses with what to do when
something does not hold. Sessions never draw a result by hand, and
scripts never make a judgement call.
[docs/scripts-and-sessions.md](docs/scripts-and-sessions.md) explains
this with examples.

## What it does today

### Planning, in the released plugin

At the start of every session a script reads the machine, the
tracker's open pull requests and issues, and the planning documents,
and a short routing table says what comes next. Then the stages, in
order:

| # | Stage | What it settles |
|---|---|---|
| 0 | Startup | where things stand and the one thing that is next |
| 1 | Problem | the problem in the user's own words, why now, the hard limits |
| 2 | Scope map | the handful of things a user does, marked now, next or later |
| 3 | Requirements | the "now" activity as a list to check off, with the planner's questions |
| 4 | Slice | the whole set of slices, a recommended start, criteria for the chosen one |
| 5 | Approach | each thing the slice needs from outside, compared, and the commitment |
| 6 | Research | what the documentation says, every fact with its page and a quote |
| 7 | Questions | which of a library of known failures matter, then the questions drawn by script |
| 7b | Security | the slice read as someone who means harm would read it |
| 8 | Answers | every drawn question settled by an answer of one of six kinds, and the criteria |
| 9 | Open facts | the tests the answers leave, run where they can be, and the owner's list read once |
| 10 | Design | the parts, their boundaries, and a home for everything settled so far |
| 11 | Screens | a design system once, then every state of every screen as a page |
| 12 | Stack | what the slice forces to be picked, with exact versions, and the repository |
| 13 | Readiness | every drawing read together, each criterion walked as its test would be written, and what does not hold sent back |
| 13b | The stack proven | the build's step 0 run in the build's worktree before the plan's pull request: install, checks, tests and journey proven, a fault of the stack mended at its stage |
| 14 | Plan | the plan drawn as the text of one pull request, which the owner merges |

[docs/phases.md](docs/phases.md) says what each stage is for, what it
leaves and what its script holds.

### The build

Once the plan's pull request is merged, the session that planned the
slice conducts its build with one script, `build/steer.py`: it says
before anything starts what will be made and installed, and that every
session runs on the owner's machine as them, asks one yes, and then
takes the slice through these steps. The product's code is written and
run in a git worktree of the project beside it (`<project>-builds/
slice-NNN`), and the pull request is opened with the owner's own
sign-in to the code host. No session is handed that sign-in; what the
scripts do to keep sessions to the worktree is guards, not a lock
(decision 148).

1. **The start.** Checks before any code (the plan merged and ready,
   nothing blocking open, the runtime at the stack's version), then the
   worktree, its branch and the **register**: one row for each
   criterion of the plan.
2. **Step 0.** One session lays the manifest, the lockfile, one check
   command and a trivial test. The script proves the check passes,
   fails when the test is broken, and that each limit the stack names
   really refuses code written to break it.
3. **The cut.** One session cuts the register into two to eight steps.
   The script refuses a cut that leaves a row in no step or in two.
4. **The steps.** A fresh builder session for each step, test first,
   through the builder's script. The script runs every test itself,
   records what it saw, and makes each step's commit at a **gate**.
5. **The end.** Checks by script, then fresh readers side by side
   (three cold readers with no plan, a walk of every criterion, and
   readers for tests, code, structure, security, reliability and
   accessibility). Their findings are matched into defects, tried
   once, sorted, and fixed in one round. What still stands is tried
   again, and only a grave defect is put to the owner.
6. **The pull request.** Opened with follow-up issues for what still
   stands. Its checks are watched, an outside reviewer's comments each
   get a verdict, and merging is the owner's. After the merge the
   records are kept in the project folder and the worktree removed.

[docs/phases.md](docs/phases.md) covers each of these in detail.

## Released and not released

| What | Where | Released |
|---|---|---|
| Planning, stages 0 to 14: the stage texts as skills, the startup hooks and every planning script | `plugin/`, version 0.2.10 in `plugin/.claude-plugin/plugin.json` | yes |
| The build: the skill that conducts it, its scripts, and the texts its sessions read | `plugin/skills/conduct/`, `plugin/build/` and `plugin/steps/`, from `build/` and the texts under `steps/17-build/`, `steps/20-readers/`, `steps/22-fix/`, `steps/23-request/`, `steps/24-conduct/` | yes, since 0.1.20 |
| The build by one builder, since 0.2.0: the skill the builder reads, the three pages every session that writes or changes code is given, and the one script that records and checks | `plugin/skills/build/`, `plugin/shared/` and `plugin/build/build.py`, from `steps/25-build/eval/build-skill.md`, `shared/` and `build/build.py` | yes |

`plugin/` is assembled from the adopted texts and scripts by
`python3 -I e2e/make_plugin.py --release`. A unit test fails when
`plugin/` is not what that command builds. Do not edit `plugin/` by
hand.

Since 0.1.20 the released plugin builds what it planned (decision
137). A build needs git, the stack's runtime installed by the owner,
the owner's sign-in to their model and to their code host, and their
one yes.
Two slices of made-up examples have been taken from a first message
to a pull request, the second through the plugin itself, each opened
with follow-up issues for what still stood. No real project has been
built through the released plugin yet, and what has run only under
unit tests is listed in decision 137 (see also
[docs/evaluation.md](docs/evaluation.md)).

## Install and start

The plugin needs `sh`, `git` and `python3`, and `gh` (signed in) to
read the tracker and to open the plan's pull request. This repository
is its own marketplace. In Claude Code:

```
/plugin marketplace add diabagatekelly/kd-dev-team
/plugin install kd-dev-team@kd-dev-team-marketplace
```

Or, from a clone: `claude --plugin-dir plugin`.

Then, in the project's folder:

```
/kd-dev-team:start
```

It reads the machine, the tracker and the planning folder, says what
it found and takes the one thing that is next. Type it again whenever
you come back. Saying "what's next" in your own words does the same.
It is the only skill meant to be typed. The stages' skills are loaded
by the session when it reaches them.

What to expect while planning:

- **Where it runs.** On your own machine, in the project's folder.
  Planning writes the planning folder and nothing else of the
  project. It writes no code and installs nothing.
- **Questions you are asked.** Before each shell command, as Claude
  Code always asks, except for the plugin's own scripts named by
  their full path, which a hook lets through (`startup/allow.py` says
  exactly what). You are still asked before a page is fetched, before
  a test script the session wrote is run, before the plan's pull
  request is opened and before a record is sent anywhere.
- **A file of yours** (a sheet, an export) is read where it is,
  copied nowhere, and listed in `sources.md`. Examples in documents
  are invented. Before the plan's pull request, the planning folder
  is scanned for any value of the file.
- **Pausing.** Say you want to stop. The session writes `handoff.md`
  in the planning folder, and `/kd-dev-team:start` picks it up next
  time.
- **A record of your sessions** is off unless you say yes at the
  start of a session. It stays on your machine until you ask for it
  to be sent to a private repository or folder of yours.
- **A key** for a provider's test environment is typed at a hidden
  prompt in your own terminal, never into the conversation.

## Where things are

| Folder or file | Holds |
|---|---|
| `plugin/` | the released plugin, built by script |
| `.claude-plugin/marketplace.json` | the marketplace entry that names `plugin/` |
| `startup/` | stage 0's scripts: the machine, the tracker, the next stage, the report, the hooks |
| `research/`, `questions/`, `library/`, `answers/`, `openfacts/`, `designing/`, `screens/`, `stack/`, `readiness/`, `plan/` | the planning stages' scripts, each with its unit tests |
| `build/` | the build's scripts and their unit tests (the scripts are released, the tests are not) |
| `steps/` | one folder per stage: `README.md` holds its test, the bar set before any run, and the results. `eval/` holds its text, its case builder and its tests |
| `e2e/` | the plugin assembled, the four end-to-end examples, the tools that run and grade passes, and the table of every problem met |
| `fixtures/playhouse/` | the made-up product the build is tested on, with held-out tests and a reference build |
| `design/` | design pages. `design/build-phase.md` is the one page for the build. `design/planning-phase.md` is the first design of planning |
| `DECISIONS.md` | the record of what the owner decided, what was put off, and what was chosen without asking |
| `briefs/`, `judge/`, `vm/` | earlier work kept as tools: the first briefs and their checkers, a wording check every frozen text passes, and a trial VM script with its plain-words safety page |

## Documentation

- [docs/README.md](docs/README.md): the index.
- [docs/phases.md](docs/phases.md): every phase and stage, in order.
- [docs/scripts-and-sessions.md](docs/scripts-and-sessions.md): how
  model sessions and scripts share the work.
- [docs/evaluation.md](docs/evaluation.md): how the plugin itself is
  tested, and what the first real build taught.
- [docs/glossary.md](docs/glossary.md): the repository's own words.

## Rules of the repository

- This repository is public: methods, scripts, prompts, and results
  as counts and costs. Nothing that quotes a real project is kept
  here.
- Every script is tested by unit tests with no model. CI runs them on
  Linux, macOS and Windows on every pull request and every push to
  the main branch. To run one folder's tests:
  `python3 -I -m unittest` inside it (`.github/workflows/tests.yml`
  lists the folders).
- No stage text names a field of business. `judge/wording_check.py`
  checks a frozen text.
- A change to an adopted text or script is run on its cases before
  it is released, and each release raises the version.
