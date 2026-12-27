# Stage 25: one builder builds the slice

## What it is

Since 0.2.0 (decisions 149 to 152) a slice whose plan is merged is built by one
builder: the owner's own session, holding the whole plan, at work in a
git worktree beside the project. Its text is the `build` skill
(`eval/build-skill.md`). Three pages hold the rules that apply wherever
code is written or changed, each written once and repeated in no skill
(`shared/`): how we write code, how we write tests, how a question is
handled.

One script records and checks, and never builds or decides,
`build/build.py`:

- `begin SLICE` checks the machine and the plan, says what the owner's
  one yes covers, and with the yes kept (`--yes`) makes the worktree
  and says what to read. `--as NAME` builds a slice a second time
  beside an earlier build. Every later command is of the worktree it
  is run in; from the project's folder it is of the build begun last,
  or of the one `--as NAME` names.
- `note SLICE KIND "WHAT" "WHY"` keeps the builder's notes as they
  happen, drawn as `notes.md` under eight fixed headings.
- `check SLICE` runs the stack's install and check on a clean copy of
  the head commit with a bare environment. A failure prints the end of
  what was said, keeps the whole in the records, and says what usually
  makes a check pass in the worktree and fail there. It names what may
  have changed a gate since the first commit (a tool's settings, an
  ignore list grown, a command the check no longer runs; never a
  script added or renamed) and every mark that silences a check.
- `gates SLICE` plants one small fault of each kind in a clean copy (a
  type error, a lint error, an unused name, a block written twice, a
  failing test, a function no test runs where coverage has a limit;
  TypeScript, JavaScript or Python) and sees the check fail on each:
  by each script of the check run by itself where it runs a
  `package.json`'s scripts, else by the whole check once a fault. A
  gate that cannot fail is named with what to do.
- `holds SLICE` lists every criterion and part of the design with the
  test that names it and the code that builds it. It cannot see
  whether a test would fail, and says so.
- `mutation SLICE` runs the project's own mutation command (the
  stack's tool, or where the stack names none the established one for
  the language, which is the builder's to add; set up in the foundation,
  its line and its report's path written in the records' `mutation`
  file) on a clean copy, and reads the tool's report: the breaks no
  test noticed by file, the tests that notice nothing another does
  not, the files the run did not break with their lines, the share
  caught outright apart from the share caught only by running out of
  time, and the test files that noticed the breaks. With no command it
  is not measured; this script breaks no line itself.
- `screens SLICE` makes one picture for each state of a screen, its
  approved page on the left and the saved state on the right, 360
  across, and a second with both at twice the size (the page drawn 180
  across), by the project's own Playwright where it has one. It counts
  nothing: the builder looks at each picture.
- `ready SLICE` runs them for the head commit and says yes or no. A
  break no test noticed does not hold it; a mutation command that gave
  no report of the commit does, and so does a gate that cannot fail
  with no `chose` note (`gate KIND: ...`) saying why. The gates are
  proved again only where a file that may hold one changed.
- `read SLICE` starts the one reader, in a clean copy without the plan.
- `deliver SLICE` sends the branch, files the saved questions, opens
  the pull request with the builder's text and its notes (cut to what
  the code host takes, the weightiest kinds first) and watches its
  checks.

The script with no command, and `begin`, say of each command what it
does, what it changes, how long it may take and what makes it say no.

Two commands refuse: `begin`, and `deliver` without a ready that said
yes of the head commit. Every other reports and says what to do next.

`startup/allow.py` lets `begin` look without a question; `begin --yes`
is always asked; every other command goes without a question once the
yes for that slice is kept, from the project's folder or from the
build's worktree.

## What is not here yet

The stepped build (stage 24) and the stack's proof before a plan's
pull request were taken out on 2026-12-26 (`DECISIONS.md`, 161). A
worktree an earlier proof left is never built over: `begin` says so and
builds beside it under a name of its own.

No evaluation is written for this stage. Its unit tests are
`build/test_build.py`.
