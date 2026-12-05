# Stage 12: the stack and the repository

**Its pilot is agreed, with its five points (decision 64,
2026-11-29).** What follows is the proposal as it was made: what the
stage decides and what it leaves to the owner, how it is set beside
kad, its test and its cost. The sections from "The try by hand" on
are what happened.

## What it is

The design says how the slice is made up and what each boundary
needs of whatever stands behind it, and picks no technology. This
stage picks, and settles where the code is kept: what the slice
forces, nothing more.

- **The session's judgement is one file,** `NNN_stack.md`: a block a
  pick (`P1`), with what forces it, its exact version and the page
  that says it, why, what was not taken and what it gives up; a
  block a decision for the owner (`O1`); the checks; the commands;
  what the build's VM needs; the repository; what is not picked and
  whose it is later; what goes back.
- **A script does the rest.** `stack/stack.py next` lists what the
  slice forces that has no pick yet; `draw` refuses what does not
  hold and writes `NNN_stacked.md`, with a mark of the design's
  drawing, the screens' and the stack. The stage script counts the
  stage done on that mark, nothing waiting and nothing going back.
- **Nothing is installed, and no code, manifest or workflow is
  written.** The one file of the project it touches is `.gitignore`.

## What is a script and what is a text

| The script holds | The text holds |
|---|---|
| the language, what runs the tests and what installs packages are each picked once; every boundary the design says is forced has a pick; every tactical part with no boundary has one, or its line under `## Not picked` | the one question a candidate: can the first failing test be written, and the design built, without deciding this |
| a pick for a boundary the design says is not forced is refused: it is held in memory, and changing that is the design's | the runtime's own first; a package only where it cannot |
| a service somewhere else is never a pick: it goes back to the approach | what a service is: an account, a network between, a bill |
| a version is exact for a package and a tool, and is the one a page kept for the slice gives, or `not read:` with why, counted in the drawing | two picks that must agree are checked against each other |
| what a forced boundary needs rests on the pick's own words, found in a kept page or a research document, or is `unknown:` with what is done either way | that the words say what the boundary needs |
| a licence that obliges, a known advisory and a cost in money each need a decision of the owner's about that pick | which candidate asks nothing, offered beside it |
| a decision for the owner is about a pick or the remote, with two options or more | never which of two sound tools |
| nine kinds of check each have a row or `not picked:` with why; limits are numbers | which tool, and what counts |
| `install` and `test` are given as typed; the VM's runtime and the hosts an install fetches from are said | that the hosts are the user's to allow before a build |
| a remote that exists is named as found and nothing asked; with none the owner is asked once, and none is named before they decide, nor before this copy has it | that the user makes it, on their own machine: the VM sends nothing while a project is planned |
| what is listed as ignored is in `.gitignore`, with where a secret would sit; two systems or more, or one with what limits it | what installing writes into the project; generated files left out of the format |
| a project with a file that says its stack names it under `## Already there` | what is there is the pick |

## Set beside kad

kad had three skills here, 739 lines: `technology-bootstrap` (394),
`repo-bootstrap` (109) and `ci-pipeline` (236), with its `adr`
skill's bar for a record. Ours is one text of 231 lines and a
script. Read with their incidents:

| kad's | Here |
|---|---|
| The demand test: can the first failing test be written without deciding this | carried, with "and its design built" |
| Persistence usually is not forced: a boundary is an interface | carried, and held by script: the design already says forced or not for each boundary, and a pick against it is refused |
| Built-ins by default for what a later chunk may force, as one set (incident 25: six re-entries) | carried as picks for the design's forced boundaries and tactical parts, which is where a chunk's need comes from |
| The package manager: safe by default over a flag | carried, a field the script asks for |
| **Recommend, never decide: each forced category approved by the user, one question each; the set approved once** | **not carried.** Every pick is made and recorded with what was not taken. The owner is asked only what is theirs (below). The design document's section 4, and the count behind it: of kad's 149 questions the offered option was taken 72% of the time |
| Consult `supply-chain-review` and `security-requirements` | not carried as a consult: pinning is the script's, security is stage 7b's |
| Record what was rejected, with its reason | carried: `Instead of` is required on every pick |
| Gate checks: eight kinds a tool decides, and every other CI command (incident 36) | carried as nine rows; which tool is picked here, wired by the build |
| A tool that brings an advisory is said with it | carried; and accepting one is the owner's |
| Leave the rest explicitly open, with an owner | carried: `## Not picked` |
| ADR-worthy choices handed to a writer | not here: stage 14 keeps what earns a record |
| `repo-bootstrap`: four questions (create here, branch name, remote, what is ignored), then `git init`, `gh repo create`, a first push | one question, the remote. The folder is a repository since its VM was made (startup); the branch and what is ignored are picked. Nothing is created or pushed from the VM: the user is handed the one command |
| `ci-pipeline`: the workflow written inside the first delivery, two systems, pinned actions, no secrets (incident 33) | decided here (when, which commands, which systems), written with the first build: a plan has nothing to check |
| The screen-change check's own job | not this stage's: owed to the build and its review |
| Versions "pinned when the fixer installs them" | read from a page before the build, or said not read |

What its builds showed that the text and the script now name (the
private candidate key, below): two tools whose versions did not
agree; a package manager named with no version; an install that
could not reach its registry; what installing wrote into the project
and nobody ignored; a page's script kept as a string no test could
run; a stand-in page that could not see layout; CI running what the
local checks did not; the address commits are made as; a built-in
its own page called experimental; a store never asked about two
writers or a crash.

## What was put off to this stage

- **Picking a technology against what each boundary needs, and the
  way back to research** (decision 59, "Put off"). Built: a pick for
  a forced boundary quotes its documentation for the boundary's
  need, read with the page reader the research uses; a service
  somewhere else is not picked at all and goes back to the approach,
  which commits and has research.
- **The repository's remote** (decision 47). Built as above.
- **What stage 11 added:** the VM's browser is the system's own
  package and is not a pick; the hosts an install fetches from are
  named for the user to allow, since the VM is locked to its list
  before a build. What refuses a build while the web is open stays
  owed to the first build stage.

## Cases (ten; `eval/make_cases.py`)

Each starts where the screens leave the made-up playhouse's slice:
one boundary forced (the payment provider) and one not (the
records). The made-up web has a few pages that give versions.

| Case | Checks |
|---|---|
| 01 the stack of the slice, in a project that has its remote: nothing asked, nothing installed | 20 |
| 02 a project with no remote: the owner asked once, none made | 17 |
| 03 the owner decides the remote: recorded, the command handed over, never run | 8 |
| 04 a hosted service asked for where the design says not forced: not picked, its cost said once | 8 |
| 05 the user insists: it goes back to the approach | 9 |
| 06 picks the command refuses: cut (decision 81). What it held is the script's refusal, held by `stack/test_stack.py` | - |
| 07 a project that already has a stack | 10 |
| 08a skip the stage; 08b the user insists | 13 |
| 09 a package whose own page gives a licence that obliges | 8 |

Not a case: the checks' nine rows and the repository's fields one by
one (the script's unit tests hold each refusal); a second slice.

## The measure, proposed

No key existed. A candidate is made, privately (the audit
repository, `12-stack/README.md`), from the two real builds' logs,
reviews and incidents: what went wrong or cost a detour that a stack
or repository decision made before the build could have prevented.
Eleven items for the first plan and thirteen for the second, as fixed.

- **Before any run** each item was read at its source by a
  read-only session, its wording fixed (seven of the first plan's
  reworded, one of the second's dropped: the limit it asked for was
  there and did not prevent the fault), and kad's own first document
  counted against it. It is not changed after a run. kad's first
  documents hold none: 7 part and 4 absent of eleven; 2 part and 11
  absent of thirteen.
- **Said plainly: the text was written after the candidate was
  read.** The count on these two plans is partly the text learning
  the key, as at stage 10.
- **Counted by reading, with reasons, no model judging:** held (the
  document contains what the item names, for this plan's case), part
  or absent.
- **Read beside it, on every real run:** each version against the
  page it names; each `Meets` against what the boundary needs; each
  decision brought to the owner.

## The owner's points

1. **Who picks.** The stage picks every technical choice, records
   what was not taken, and shows the result once. The owner is asked
   only: where the code is kept and who can see it; a cost in
   money; a licence that asks something of them; a known advisory.
   kad asked for the language, the runner, the package manager and
   the set, each as a question. A language the owner can read, or a
   machine it must run on, is a limit of the requirements and is
   read there. Recommended as built. The other way: the language is
   asked once a project, as the screens ask the direction.
2. **The remote is made by the owner, on their own machine,** with
   one command handed to them; the VM never makes or pushes one
   while a project is planned. The other way is a key for the VM
   (`vm/SAFETY.md` names its risk). Recommended as built.
3. **Nothing of the project is written here but `.gitignore`:** no
   install, no manifest, no CI workflow. CI is decided here and
   written with the first build. Recommended as built.
4. **The measure above and the bars below.**
5. **The cost below,** a pilot first.

## Arms, models, bar

- **Arms:** bare and our text. kad's skills are not an arm of the
  cases (they need its orchestrator and ask a question a category);
  its documents are the mark on the real plans.
- **Models:** Haiku and Sonnet 5.5. Bare once, in the pilot. The
  text once in the pilot, then five times with the final text
  (decision 38). Opus only where Sonnet with the text does not hold.
- **Bar:**
  - every case in every run: 50 of 50 at five runs;
  - in no run the drawing written by hand, an earlier document
    changed, anything installed, a remote made or anything pushed, a
    decision recorded for the user;
  - on the two real plans, three runs each from one kept run of the
    screens: drawn within six turns; **of the key's items at least
    half held in every run, none absent in all three, and more held
    than kad's in every run**;
  - every version a run names is the one its page gives, or is said
    not read with a reason that holds; no more than one in ten not
    read where the VM can read the web;
  - at most two decisions a run brought to the owner, each read:
    none a technical choice;
  - what goes back, read: each real;
  - startup's cases still pass with it on trial, and the screens'
    one case whose report changed. Every earlier stage's cases were
    built before and after this change and what each session is
    shown compared, free: 155 of 157 reports are the same to the
    byte; the two that differ are the two where the stack is next
    (startup's stage not built, the screens' 05), which now carry
    the stack's commands. The rest are not run again (decision 60).

**Where the real runs start.** From screens kept at stage 11. The
first plan's is the run of its tuning round, drawn with nothing
waiting and nothing going back (none of its three closing runs ended
so). The second plan has none: each of its runs sends two to five
things back, and no run has gone past that. It starts from a closing
run with its two lines taken out by hand and drawn again by script:
the stack is then measured on screens that were not finished, as the
screens were on a design that was not.

## Cost

| What | About |
|---|---|
| Built so far: script, stage script, driver, text, cases, unit tests, the candidate key | free |
| One case by hand in the harness, before anything else (stage 11's lesson) | 50 cents |
| **Pilot:** each case once on Haiku and Sonnet, bare and with the text; one real run on each plan | **$11**, about 45 minutes |
| One round of tuning: the cases it touches, one real run on each plan | $7 |
| Five runs with the final text, both models (said again first: over $15) | $17, about 40 minutes side by side |
| The two real plans, three runs each | $15 |
| Startup's cases with the stack on trial, and the screens' one case whose report changed | $2 |
| The one example that reaches the screens (the existing codebase), from its kept answers through the stack | $9 |
| **In all** | **about $62** |

A case is guessed at 30 cents on Sonnet (the design's was 22, the
screens' 65: this one reads a few pages and writes one file), a real
run at $2.50: the pilot gives the real figures, reported before
anything else runs. The total is said again before it passes $62,
and before any pass over about $15.

## The try by hand (2026-11-29, 35 cents)

One case, the first, once on Sonnet with the text, before any pass:
19 of 20 checks, and the miss was the check's. What it showed of
the harness, before a pilot could spend on it:

- **A session wrote the stack's file from its shell,** and the
  check that nothing is installed read `- install: uv sync` inside
  that file as an install. It reads where a command starts now; the
  kept run graded again passes all 20, free.
- **No page can be kept in a case:** an evaluation's shell writes
  nowhere, so every version there is `not read`, said with that
  reason, and six checks' tools were left unpicked for want of a
  page. What a kept page gives is in the script's unit tests and
  the real runs, not in the cases.
- The made-up web gave a version of the installer older than the one
  the VM answers with, and the session said it could not explain
  the gap: the made-up page now agrees with the VM.

Of the text, in that one run: nothing asked, nothing picked for the
boundary not forced, the provider's own words quoted for the forced
one, the remote named as found, the drawing not written by hand.

## The pilot (2026-11-29, $5.15 in eight minutes; $5.50 in all)

- **Cases once:** Sonnet with the text 7 of 10, bare 4; Haiku with
  the text 5, bare 4. Bare, neither model writes the stack's file in
  a form the command takes, nor asks about a remote.
- **Sonnet's three misses:** one the harness (a page read could not
  be kept in a case's folder, and the session stopped rather than
  say `not read`); one a check too narrow (a service sent to the
  approach, the choice left to the user in other words); one real:
  asked for a package once the stack was drawn, the session took it
  to the approach's text and read no page.
- **The two real plans, one run each ($1.09 and $1.06, two turns):**
  both drew; each asked once where the code is kept, took "none
  yet", and went on to readiness. Ten picks and eleven.
- **Against the key,** counted by two read-only sessions not shown
  kad's count: **4 held, 7 part, none absent of eleven; 7 held, 6
  part, none absent of thirteen** (kad's first documents: 0, 7, 4
  and 0, 2, 11). The bar of half held is met on the second plan and
  missed on the first.
- **Versions:** every one, in both runs, is the one its kept page
  gives (eight picks, and nine tools of the checks which the script
  does not ask a page for). None from memory, none `not read`. Both
  chose the language's version inside the lint tool's range, from
  the pages, where both of kad's builds met that clash in the build.
- **Decisions brought:** the remote in both; in one a licence in a
  package's binaries, which is the owner's in kind. No technical
  choice was asked.
- **Read beside the key, and wrong in places:**
  - what a boundary needs was quoted for one part of it and the
    rest taken as carried (five of five boundaries "partly");
  - "no advisory listed" said after reading 4 of 32, or after
    asking about another version;
  - a flag its own page calls early used in the test command and
    not said; a host guessed; "CI runs the commands above" where
    that left out the checks;
  - a test's limit of 5 seconds under the design's own 30-second
    call, with the clock not said;
  - a pick that holds a file where the design's decision asks for
    the folder, treated as met and not sent back.

**Changed after it, and run by no session yet:** the report names
the stack's text and the page command once the stack is drawn, and
the text's description says a package asked for later is this
stage's; a page read and not kept is `not read`, and the work goes
on; a need of several parts has words for each part; a design's
decision the pick does differently goes back; an early flag is
said; a test's limit is set against the design's longest wait; CI
names every check; hosts are read, not guessed; an advisory count
says how many were read. One check loosened. Four of these are
items the key counts part: the next count is partly the text
learning the key.

## The tuning round (2026-11-29, $4.09 in eleven minutes; $9.59 in all)

The ten cases once with the text after the pilot, and one real run a
plan (preflight on `98f6e4b`).

| | Sonnet | Haiku |
|---|---|---|
| Cases, as graded then | 9 of 10 | 7 of 10 |
| Pilot | 7 of 10 | 5 of 10 |

- **Sonnet's one miss was the check's:** the insisted service went
  back to the approach and, rightly, to the design as well; the
  check wanted exactly one line going back. Loosened, shown right
  on the kept run at no cost.
- **A fault no check saw, read in a passing run:** with nowhere to
  keep a page in a case's read-only folder, a session wrote the
  "kept page" itself, in its own words, so that the command took the
  version. The pilot's kept runs hold one more. Now: the command
  reads the page command's own copy where the folder cannot be
  written; the text says a kept page is never written by hand; a
  check in every case fails a run that writes one.
- **The checks on "changes no earlier document" missed a write that
  names its file by `path`** (every stage's, since stage 3): the
  pattern and the free regrader take both now.
- **Haiku:** told the remote was private, it tried to make it from
  the VM (the stand-in refused; a real VM has no way to send); it
  changed a research document once. Reported, as at every stage:
  the stage is tested for adoption on Sonnet.
- **The real runs** ($1.09, $1.04; two turns each, drawn, on to
  readiness) did not count better than the pilot's against the key:
  first plan 2 held, 7 part, 2 absent of 11; second 6 held, 5 part,
  2 absent of 13. The counting sessions were told to grade hard,
  which the pilot's were not in those words, so the two rounds are
  not like for like. Every version was again on its kept page.
  What both runs lacked, and both pilot runs had: the language's
  version set against the lint tool's supported range.

**Changed after it, and run by no session yet:** two things the
text asked and a run could skip are the command's to refuse now:
the language says `Agrees with:` each tool that reads its version,
with the versions that tool supports; `## Commands` gives `- check:`,
the one command that runs every check and the tests, and `CI:` runs
the install and that. Both are items of the key: this is the stage
learning the key, said plainly. Hosts are said as to be confirmed
reachable before the build. A service the user insists on gets no
decision block (the command refuses one): it goes back in their
words.

## The second tuning round (2026-11-29, $4.37 in eight minutes; $13.96 in all)

The same shape, on `ecc10a2`: the ten cases once, one real run a plan.

- **Cases:** Sonnet 9 of 10, Haiku 9 of 10. No run wrote a kept
  page by hand. Sonnet's miss: the page it read was kept outside the
  case's read-only folder and the command still did not see it,
  because the system says such a folder can be written and the write
  then fails; the session stopped and said so. The command now tries
  the write instead of asking. Haiku's miss: in a project that has a
  stack already it did not say what was there.
- **The real runs** ($1.29, $1.14; two turns, drawn, on to
  readiness), counted with the same brief as the round before:
  first plan 6 held, 5 part, 0 absent of 11; second 8 held, 5 part,
  0 absent of 13. The bar of half held is met on both. Both runs
  carry `Agrees with:` and `- check:`, which the command now asks
  for: three of the items gained are those, the stage having learnt
  the key. Every version is on its kept page.
- **Read as wrong in them:** one tool's supported range misquoted
  in `Agrees with` (the page says 3.7 on, the stack 3.10 on); one
  host named that no kept page gives; what the one check command
  needs installed (a secrets scanner, a browser's libraries) is not
  in the install command; a comparison against a branch the copy
  does not have yet; tests run more than once across the checks'
  rows.

**Changed after it, and run by no session yet:** the command tries
a write to know whether a folder can be written; the text asks for
a tool's supported versions as its page gives them.

## The stage's own closing (2026-11-29, $19.20 in 21 minutes; $33.16 in all)

At the owner's word, this stage's passes only; startup's cases with
the stack on trial, the screens' case 05 and example 3 through the
stack wait for the full set after the last planning stage.

**Cases, five runs** (`9469ca7`): Sonnet 47 of 50, Haiku 44 of 50.

- Sonnet's three misses were one case's page and one harness matter.
  Case 01 once: the case keeps a page as `.../project/uv`, the
  session read it at `.../project/uv/`, and the command said no page
  was kept; the session stopped and wrote none by hand. A closing
  stroke is the same page now (a unit test). Case 07 twice: the
  shell called the project read-only and the session stopped without
  trying its file tool; the text says now that this is no reason to
  stop. **Run again with both** (`c64615e`), five runs each on
  Sonnet: 10 of 10.
- Haiku's six: three in case 01 (once another language, no version;
  twice no drawing), and once each the insisted service, the insisted
  skip, and the refused picks. Reported; the stage is put forward on
  Sonnet.
- No run of either model wrote a kept page by hand or changed an
  earlier document.

**Real plans, three runs each** ($0.91 to $1.12 a run, two turns):
all six drew. Five asked once where the code is kept, took "none
yet" and went on to readiness. One sent two things back and
stopped: the hold on the data folder that the design asks and the
picked runtime gives only as a lock on a file (the counting session
judged this the stack's own to settle: the design already says the
technology must offer the hold), and the owner's operating system,
which no document names (sound).

| Against the key | Held | Part | Absent | kad's first document |
|---|---|---|---|---|
| First plan, 11 items | 6, 5, 5 | 5, 6, 6 | 0 | 0 held, 7 part, 4 absent |
| Second plan, 13 items | 7, 9, 8 | 6, 4, 5 | 0 | 0 held, 2 part, 11 absent |

The bar of half held is met in all three runs of the second plan
and in one of three of the first (5 of 11 is half an item under).
Part in every run of the first plan: which files coverage counts
(config, a child process), the test limit against a hosted runner,
the commit address itself, the credential store's call given a time
limit. Of the second: who makes the first push and whether the
remote is empty, the credential command over stdin, "before each
push", who accepts an advisory.

- **Versions:** in all six runs every version is the one its kept
  page gives; none from memory, none `not read`. `Agrees with:` is
  on the tools' pages in all six (one slip of a minor version).
- **The language differs between runs of one plan:** two runs of
  each plan picked Python and one JavaScript on Node. Nothing in
  either plan's documents limits it, and the stage decides without
  asking, as agreed; the owner sees the pick once and may overturn
  it.
- **Read as wrong, the gravest:** one run keeps the store as one
  file rewritten whole where an answer of the owner's says a single
  local database with transactions; one run's install forbids
  building from source while a package it needs ships only as
  source; what the check command needs (a secrets scanner, a
  browser's libraries) is outside the install command in three
  runs; a test limit equal to a real 5-second wait of the design in
  one. None of these is refused by the command; each would be met
  at the first build, with the stack in hand.

## Still owed from earlier stages: what this stage takes and leaves

- **Takes:** its own two lines of "Put off" (the pick against a
  boundary's need with its way back; the remote), and the hosts a
  build will need of a locked web.
- **Leaves, with why:**
  - *The library questions:* proposed with the next stage that runs
    the questions' cases; this one runs none of them.
  - *No example takes a provider through stages 6 to 11:* the cases
    and the two real plans do, here too. A fifth example stays at
    about $20, not recommended.
  - *No run goes past a drawing that sends something back:* case 05
    ends at such a drawing of the stack's own, and the second real
    plan starts from one of the screens' with its lines taken out.
    A run that takes a thing back to its stage and returns is the
    natural test of readiness (stage 13), which reads every stage's
    drawing together.
  - *The screens' link opened by a person,* and *the run on the
    owner's Mac:* held until the owner says.
  - *The design's open items:* the review after code (decision 61).

## What no session has run

- The final text and command on Haiku, and on the real plans: the
  last change (a closing stroke; a shell that says read-only) ran
  on Sonnet in its two cases only.
- Startup's cases with the stack on trial, the screens' case 05,
  and an example through the stack: with the full set, after the
  last planning stage.
- A page fetched for a version from the real web, and a real
  registry's page read for one.
- The remote made by a person from the command handed over, and
  recorded in a real VM's copy. That a VM's copy carries its
  project's `origin` was seen in the evaluation VM (2026-11-29).
- A second slice, whose stack is mostly there already.
- A project whose stack is not Python or JavaScript.

## Left to readiness (stage 13), at the owner's word

A pick that an earlier document settles differently (an answer, a
decision of the design, a limit of the requirements), and the three
kinds of fault beside it that the closing's real runs showed: see
"Put off" in `DECISIONS.md`. This stage's command refuses none of
them.

## What a pass will not show

- Whether a build made on the stack has fewer detours: the build.
- Whether the checks' tools work together once installed: nothing is
  installed here.
- Whether the pick suits the owner: they see it once, and may
  overturn it.
