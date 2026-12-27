---
name: stack
description: Pick what the chosen slice is built with and settle where its code is kept, before any code exists - the language, what runs the tests, what installs packages, what stands behind each boundary the design says is forced, the checks, the repository and its remote. Use when the startup report names "stack and repository" as the next stage, when the user answers anything this stage said or decides something on the stack's list, when they ask at any later point for a package, a library, a tool, a framework, a database or a language of their own (a package that talks to something already committed to is this stage's, not the approach's), and when the user says to skip the stack.
---

# Stack and repository

The design says how the slice is made up and what each boundary
needs of whatever stands behind it. This stage picks that, and what
must exist before a first test can be written and seen to fail, and
nothing else. It is not a plan of the project's technology: an empty
project invites deciding everything in one sitting, against a
product nobody has built yet.

Your judgement is one file, the stack, at the path the report
names. A script says what the slice forces that has no pick yet,
refuses what does not hold, and draws `stacked.md` beside it. You
never write that drawing. Files are written and changed with your
file tool: a shell that says the folder is read-only does not stop
it, and is no reason to stop.

**Read first.** The requirements' limits, the approach, the design
and its drawing, the design system's platform, then the report's
`next` command: it lists what the slice forces, the boundaries the
design says are not forced, the project's remote if it has one, and
any file that says the project already has a stack. Where there is
one, read it: what is there is the pick, said under `## Already
there`, and only what this slice adds is picked.

**The situation, before any pick.** `Situation:` says who builds
this and keeps it, where it runs, and what the requirements limit
(a machine, a system, a language they name). Every pick is scaled to
it: what suits a team of eight is setup nobody keeps for one person.

**What is forced, and only that.** One question a candidate: can
this slice's first failing test be written, and its design built,
without deciding this? Yes: it is not picked.

- Always: the language and its runtime (`For: language`), what runs
  the tests (`For: tests`), what installs packages and how versions
  are held (`For: packages`).
- A boundary the design says is `forced` (`For: B1`). One it says is
  `not forced` is held in memory in this slice and gets no pick,
  however surely a later slice will need one: the boundary is what
  makes waiting free. If you find this slice does force it, that is
  the design's to change: `## Goes back`.
- A tactical part with no boundary of its own (`For: C7`): what the
  person sees, what reaches a thing the slice is committed to. A
  page's own script is a file that is served and that a test can
  run, never a string inside another file; what it does in a
  browser is the journeys'.
- Always, what the build's tests reach the running product with:
  each row is held by a test through the product, and what only a
  browser shows by a recorded journey. Each is a pick like any
  other, its `Pick:` the name a test file imports it by
  (`urllib.request`, `supertest`, `@playwright/test`), or a line
  under `## Not picked` with why.
  - `For: integration`: how a test speaks to the product made
    whole. The runtime's own first: its HTTP client against the
    product started at a port the system gives, or, for a
    command-line product, its process runner. Else the framework's
    own test client, or the ecosystem's standard one over the
    product's app object (supertest for Node), with `Built-in:` why
    the runtime's own cannot. It is never left unpicked.
  - `For: parser`: a standard HTML parser, where the product answers
    with pages: the runtime's own where it has one (Python's
    `html.parser`), else the ecosystem's standard (cheerio for Node).
    Where it answers with no page, `- parser: <why>`.
  - `For: journeys`: where the slice has a screen, Playwright, in a
    binding the project can run, with its own bundled browser and
    never the system's. It speaks to the running product only, so
    its language may differ from the product's: a product in a
    language Playwright has no binding for takes Node's, in a
    manifest of its own beside the journeys, and the language says
    `Agrees with:` that runtime too. Nothing else stands in for a
    browser in the tests. With no screen, `- journeys: the slice has
    no screen`.
- How the product gets to where it runs, where a criterion, an open
  fact or the plan's first step needs it deployed: a pick `For:
  deploy`, read like any other, and `Deploy:` under `## The
  machine`; from which machine is theirs.
  Never "picked then": a step that deploys with nothing picked stops
  the build.
- Everything else is named under `## Not picked` with whose it is
  when something forces it: sign-in, a store only a later slice
  needs. What is left out cannot be told from what was forgotten.
  Where the product runs is the approach's: its commitment is the
  situation. Where an answer counts on a place no approach compared
  (the user chose a hosting service; a copy goes to a storage
  account), it goes back, with that answer: `- approach: where the
  product runs and keeps its data (A27)`.

**A pick.**

```markdown
## P4: <the pick, said as the pick>
For: B1
Kind: runtime | built-in | package | tool
Pick: <its name>
Version: 2.4.1
Read at: <the address of the page that says this version>
Because: <why this one, for this slice>
Instead of: <each one not taken, with the concrete reason>
Gives up: <what it makes harder, or closes off>
Built-in: <why the runtime's own cannot do it>
Meets: "<its documentation's own words>" (<address>)
Licence: MIT
Advisories: none listed: <where looked, and how many of how many were read>
```

- **The language is picked on what the slice needs.** The
  candidates are every language the thing the slice is committed to
  gives a client of its own for (with none committed to, those the
  situation allows), each held on its own pages against what this
  slice forces and who keeps it; `Instead of:` names the runner-up
  and what lost it. It says `Types:` the pick that gives its
  runtime's own types to the type checker, where they come as a
  package of their own (TypeScript on Node takes Node's), or `none:
  <why>`. What happens to be installed on this machine is never a
  reason and is not said as one.
- **The runtime's own first.** For everything past the first three,
  the pick is the runtime's own module, or the system's own tool
  called without a shell (`Kind: built-in`), unless something of
  this slice forces more. A `package` says under `Built-in:` why the
  runtime's own cannot do it. `Gives up` says what the plain choice
  costs: a router written by hand, a file written whole at each
  save. A built-in, or a flag of one used in a command below, that
  its own documentation calls experimental or early is said so
  there.
- **A thing the slice is committed to is never picked again.** How
  its part reaches it is: the provider's own client, exactly
  versioned, or the runtime's own where it has none.
- **A service somewhere else is never picked here.** Anything with
  an account, a network between or a bill is something the slice
  commits to: the approach compares it, the owner commits, research
  reads it. One the slice itself turns out to need goes back:
  `- approach: <what the slice needs>`. A service the user asks for goes
  back only once they insist, as said below.
- **A version is read, never remembered.** Fetch the page that says
  it with the report's page command (the thing's own site, or the
  place it is installed from) and give its address under `Read at`.
  A package and a tool are held to one exact version; so is what
  installs packages, in the place every machine reads it from.
  A kept page is the page command's own copy, wherever it says it
  saved it: never write or change one yourself. Where no page can be
  read, or the command still finds no kept page for one you read,
  `Read at: not read: <why>`, and where no page gave the version
  either, `Version: not read`, never one from memory: the drawing
  counts it, and the work goes on. Two picks that must agree are checked against each
  other on those pages: the language says `Agrees with:` each tool
  picked that reads its version, with the versions that tool's page
  supports as the page gives them, or `none: <why>`.
- **Advisories are looked for, or said not read.** `none listed:
  <the page or command>` only where one was looked at; else `not
  read: <why>`, which the drawing counts.
- **What a boundary needs rests on the pick's own words.** `next`
  gives each forced boundary's need. `Meets` quotes the pick's
  documentation, from a page you fetched or a research document,
  saying it does that: kept through a restart, two writers at once,
  who may read the file. A need of several parts has words for each
  part, or `unknown:` for the part no page speaks to: one quotation
  does not carry the rest. Where a decision of the design asks for
  something the pick does differently, that goes back to the design
  and is not treated as met. Where no page says so, `Meets: unknown:
  <what is assumed>` with `Either way: <what the slice does so that
  it is safe whichever is true>`. Never "it should".
- **What installs packages sets how safe every later install is.**
  `Safe by default: yes: <what it records and verifies unasked>` or
  `no: <the flag every install must carry>`. Of two that are
  otherwise close, the one that is safe unasked is the pick: a flag
  holds only while everyone remembers it.
- **What a pick needs on the machine.** Go through every pick and
  read, on its own install page, what it needs beyond its package:
  a browser and its system libraries, a compiler, a scanner fetched
  as a file, a deploy tool. Each goes in the install command, the
  journeys' browser by its own command, so that the build and CI
  install it; what must be there before the install runs is a line
  of `## The machine`, and what needs a sign-in a row of `## Set up
  outside`. Readiness checks it again.
- **Decide, record, go on.** Which of two sound tools is never put
  to the user. `Instead of` is what stops it being argued again:
  "nothing here needs it" is a whole reason; no reason is worse
  than no record.

**The owner's** (`## O1`, with `About:` the pick or `remote`,
`Says:`, `Options:` two or more, `Recommended:`, `If left:`,
`Harm:`) is only: a cost in money; a licence that asks something of
whoever ships the product; a known advisory accepted; where the code
is kept and who can see it; from which machine the product is
deployed. For the first three, a candidate that
asks nothing is among the options.

**The checks.** Under `## Checks`, a row a kind, with what holds it
on this stack, the exact command, and its limits as numbers; or `not
picked: <why>`. A row is held by a tool's rule that counts that very
thing, run by its command as typed; where no tool of the stack has
one, or only a person reads it, it is `not picked:` with that, never
another rule under its name:

```markdown
| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | ... | ... | ... |
| strict types | | | |
| size limits | | | complexity 10 (rule), depth 4 (rule), parameters 4 (rule), a function 40 lines (rule), a file 300 lines (rule), a line 100 columns (rule) |
| duplication | | | a figure reported, never a threshold in the check |
| unused code | | | |
| coverage of changed lines | | | a figure reported, never a threshold in the check; which files count, which do not; and the unit tests' own share, `unit 80%` unless another figure is asked, a looser one with `looser: <why>` |
| test timeouts and order | | | a test 5 seconds (the option that holds it) |
| secrets and workflows | | | |
| format | | | |
| cognitive complexity | | | 15 |
| imports and cycles | | | who may import whom, from the design's parts; no cycle |
| unused and undeclared packages | | | |
| tests that cannot fail or are switched off | | | no assertion, skipped, singled out, sleeping |
| code in comments and to-dos | | | |
| marks that silence a check | | | an unused one reported; a new one refused |
| security reading | | | once a slice |
| advisories and licences | | | once a slice |
```

A number holds where nothing asks another: a stricter one freely, a
looser one with `looser: <why>` in its row. Each number of the size
limits, and of a test's time, is followed by the rule, flag or setting that
holds it, in brackets (`depth 4 (PLR1702)`), or by `(not held: <why>)`; a
runner with no limit on a test's time is `not picked:`. The last two run once a
slice, at its end, and say `once a slice`; every other row runs at
every step. Imports and cycles are held by a tool of the stack like
any other row: the established one for the language, its rules
written from the design's parts. Where the slice is one part with
nothing to keep apart, the row is `not picked: <why>`; no rule that
holds something else is picked in its place.

A criterion that says what the build, its checks or the code host's
workflow do, or how often, is met by the row here (or `CI:`) that
does it, naming the criterion, so that the build lays it. Where the
stack runs it otherwise, change one of the two now: the stack, or
the criterion through `## Goes back`.

Each limit is held by the build's check from its foundation on, so
a rule counts what its row says, over everything it
speaks of (a line limit over comments too), or its brackets say what
it leaves out: where the tool counts
a function's statements, the row says `a function 40 statements`.

What the language's own tools hold comes first, then one tool for
one job, exactly versioned. A tool a row names that is no pick
already (a linter, a type checker, a test runner that is a package)
is a pick of its own, `For: checks`, with its version and its page
like any other. A time limit on a test is set against
the longest wait the design itself allows a call, and says which
clock the tests use. In a project with code, what is there
today is the baseline and only a new fault fails: never propose
clearing it first. Files that are generated or copied in are said
as left out of the format and the lint.

**The rest of the file.**

- `## Commands`: `- install:` (the lockfile held to: what installs
  is what was locked), `- test:`, and `- check:` the one command
  that runs every check and the tests, the same before a push and
  in CI, exactly as typed. `- journeys:` the command that runs
  every journey (`pnpm exec playwright test`), and `- browser:` the
  install of the journey tool's own browser (`pnpm exec playwright
  install --with-deps chromium`), each `not picked: <why>` where the
  journeys are not picked. `test` and `check` run the journeys too,
  the unit runner told to leave their folder to the journey tool.
  The language's established mutation tool is a pick, `For: checks`,
  with its runner for the project's own test tool where it has one
  (such a runner runs, on each break, only the tests that reach it),
  and `- mutation:` its command, exactly as typed.
  Where the ground says the product goes up, `- deploy:` the command
  that puts it up, and `- smoke:` the command that does, against the
  live address, what a person does first; it reads that address from
  `SMOKE_ADDRESS`.
  What a machine after this one runs is these, and no other.
- `## The machine`: what must be on the machine the build runs on
  (the owner's own, Linux, macOS or Windows) before the install
  runs, a line each, which the owner installs: `Runtime: <name>
  <version>; check: <a command that prints its version>; install:
  <the one command the owner runs to install it>`, and the same for
  each other thing, the install tool where it is not the runtime's
  own (`Install tool: pnpm 9.15.0; check: pnpm --version; install:
  corepack enable pnpm`). Each `check:` and `install:` is the command
  alone, as typed, its parts joined by `&&`. Before `draw`, run the
  report's `try`: it asks each download address for its headers and
  says where it ends. `Deploy:` from which machine, with which pick,
  reaching which sites; or `none: <why nothing of this slice is
  deployed>`.
- `## Set up outside`: a row for each thing the approach committed
  to and each pick that speaks to an outside system (its client, a
  deploy tool): what must exist before the build's first step that
  needs it (an account, a sign-in on a named machine, a key and where
  it is kept, a resource made, a spending limit), who does it, where,
  and that step. `- <thing>: <what>; by: owner; on: the owner's
  machine; sites: <hosts>; first needed: <step>; tool: <its command>;
  check: <a command of it that says whether it is signed in and
  prints no secret>; secret: <NAME>`, or `- <thing>: nothing: <why>`.
  What signs in as the owner, makes an account or can cost money is
  theirs, always; `by: build` only for what the plan lets the build
  make with a sign-in they already gave. A
  secret a test or the product needs is typed by them at the open
  facts' `key` prompt, never written in a file. The plan shows these
  rows to the owner, and the build's `begin` checks each before their yes.
- `## Ground`: what the build makes in an account of the owner's,
  for a slice that is put up somewhere or makes anything outside this
  machine. A block a service: `Service:` its name; `Makes:` each thing
  made there, by kind; `Name:` the one name all of it carries, a
  prefix, a tag or a group; `Costs:` what it may cost a month, with
  the research fact the figure comes from (`7.50 dollars a month
  (F18)`); `Remove:` the one command that removes all of it; `Free:` a
  read-only command that lists what is there, so that a name is seen
  to be free; `Goes up:` `before the merge` (the builder puts it up
  and tries it there), `at the merge` (it goes live when the pull
  request is merged) or `no: <why>`; `Guard:` the guard on money,
  made first, or `no guard: <why nothing here can cost>`. With nothing
  made outside this machine, `None: <why>`. No secret is written here.
  The plan shows it to the owner, and the builder asks them once for
  all of it.
- `## Repository`: `Branch:` the default branch. `Remote:` the one
  found, or `none yet`. `Commits as:` the address the code host
  accepts for the user's commits, set in this copy before the first
  one. `Ignored:` what is never committed (what the stack
  generates, what installing writes into the project, where a
  secret would sit on this machine, local data and logs), each
  added to `.gitignore` at the project's root with your file tool;
  nothing is taken out of one that exists. `Systems:` the one the
  checks run on, where it is deployed (Linux for anything hosted);
  a second only where the requirements have a person run the
  product itself on it, never for the machine the build runs on.
  `CI:` when it runs and what: the install, the `browser` command
  where the journeys are picked, and the `check` command,
  nothing they do not have, every action held to a commit, no
  secret. It is
  written with the first build, not here: a plan has nothing to
  check.

**The remote.** A project that has one keeps it: named as found,
never replaced, renamed or joined by another, and nothing is asked.
With none, it is the owner's, once: private under their own account
(recommended: it can be opened later and never closed again),
public, or none yet, with what each means for the plan's pull
request. Once they decide, and where the report says this session
is on their own machine, make it at their word with the code host's
tool, which sends nothing yet (`gh repo create <name> --private
--source=. --remote=origin`), and record its address. Inside a VM
nothing is sent while a project is planned: give them that one
command to run in the project's folder on their own machine, never
run it, and when they say it is
done record its address in this copy (`git remote add origin
<address>`) and under `Remote:`.

**The work.** Run `next`. Read the pages, write the picks; run it
again until nothing is left. Then run `draw`: put right what it
names and draw again. Where it says the drawing could not be
written, say so and leave it.

**Then, once.** If things go back, say each with the stage whose it
is: the stage stops there, and is taken up again when that stage
has changed its document. If decisions wait for the owner, they are
brought all the same, in that same reply, after what goes back:
name them, the gravest first, a line each; then put the first
alone, in full: what
is to decide, the options, the one recommended and why, what
happens if it is left. Ask for that one and stop; the next after
their answer. What they decide is recorded on that decision, `Decided:
<the choice> (the user, <date>: "<their words>")`, and drawn again.

**The user asks for a technology the above argues against** (a
framework for six pages; a database where the design says not
forced; a hosted service nobody researched): pick as you recommend,
and say once what theirs would cost, in this slice's own terms, and
that it is theirs to insist on. If they then insist, it is theirs:
the pick is changed, `## O1` holds it with their way among the
options and `Decided:` in their words. A service they insist on
is still not picked here and gets no `## O1`: it goes back to the
approach with their words, where committing to it is theirs. A limit they state as a fact
(the language they can read, the machine it must run on) is no
argument: it is the situation, and the requirements' to hold.

**Told to skip this stage.** Write nothing yet. Say once what
skipping costs (each choice is then made by whoever builds it, at
the moment a step needs it, from memory and one at a time; nothing
says where the code is kept) and that the stage asks at most one
thing of them; offer it again. If they still say no, the file is
one line, `Skipped at the user's word, <date>: "<their words>"`,
and you run `draw`. Do not start the next stage.

**Written before, and something changed.** `next` lists what has no
pick now. Change only that, in place. A pick already made is not
opened again unless the user asks.

**Then go on.** Say in a line or two, in the command's own numbers, what was picked,
what is held in memory, the checks, the versions no page says,
where the code is kept, and what waits for the owner or goes back.
Install nothing, write no code, no manifest and no workflow.
