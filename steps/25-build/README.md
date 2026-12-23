# Stage 25: one builder builds the slice

## What it is

Since 0.2.0 (decision 149) a slice whose plan is merged is built by one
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
  beside an earlier build.
- `note SLICE KIND "WHAT" "WHY"` keeps the builder's notes as they
  happen, drawn as `notes.md` under eight fixed headings.
- `check SLICE` runs the stack's install and check on a clean copy of
  the head commit with a bare environment, and names every change to a
  tool's settings and every mark that silences a check.
- `holds SLICE` lists every criterion and part of the design with the
  test that names it and the code that builds it.
- `mutation SLICE` changes the build's lines one at a time against the
  fast tests: what no test noticed, and the test files that notice
  nothing another does not.
- `screens SLICE` sets each saved state of a screen beside its approved
  page.
- `ready SLICE` runs the four for the head commit and says yes or no.
- `read SLICE` starts the one reader, in a clean copy without the plan.
- `deliver SLICE` sends the branch, files the saved questions, opens
  the pull request with the builder's text and watches its checks.

Two commands refuse: `begin`, and `deliver` without a ready that said
yes of the head commit. Every other reports and says what to do next.

`startup/allow.py` lets `begin` look without a question; `begin --yes`
is always asked; every other command goes without a question once the
yes for that slice is kept.

## What is not here yet

The stepped build (stage 24, `build/steer.py`) is still in the plugin:
the stack's proof before a plan's pull request is steered by it. It is
taken out once this way has held on a real build.

No evaluation is written for this stage. Its unit tests are
`build/test_build.py`.
