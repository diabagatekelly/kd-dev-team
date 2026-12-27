# Handoff (2026-12-19: 0.1.27, a slice built the principles way)

For whoever takes the work on. `DECISIONS.md` is the record, and its
last entries (140 to 142) are the ones to read first. This page only
says where things stand. `README.md` and `docs/` say what the plugin
does, `design/build-phase.md` is the one design page of the build, and
`e2e/README.md` holds the table of every problem met and whether a
test holds it.

## Where it stands

- **Planning, stages 0 to 14, is released** as the plugin
  `kd-dev-team`, version 0.2.0 (`plugin/, named by
  `.claude-plugin/marketplace.json`; a test holds the two versions
  equal). Since 0.1.18 readiness walks each criterion as its test
  would be written (decision 134). Since 0.1.19 startup offers a
  choice of where to resume, where more than one of the documents,
  an open pull request and the open issues has something waiting
  (decision 136).
- **Since 0.2.0 one builder builds a slice** (decision 149): the
  owner's own session, holding the whole plan, with the `build` skill,
  the three pages of `shared/` and `build/build.py`, which records
  and checks and never builds. The stepped build below is still in
  the plugin (the stack's proof is steered by it) and is taken out
  once the new way has held on a real build.
- **The build is released in the plugin since 0.1.20** (decision
  137). The session that planned a slice conducts its build with
  `build/steer.py`: preflight, the owner's one yes, then `next` and
  `next --do` until the pull request, in a git worktree of the project
  on the owner's machine (since 0.1.37, decision 148: no VM).
  It was tried on the made-up playhouse from first message to pull
  request, in a throwaway private repository of the owner's. The
  owner builds the first real project through it themselves. Since
  0.1.26 the build is outside-in: the audit at each step mutates unit
  tests only, the gate refuses a branch's test that goes through the
  product, and every test, the integration tests among them, runs on a
  clean copy before the slice is delivered (decision 140, the owner's).
- **Since 0.1.27 a slice is built the principles way** (decision
  142): the owner's short text, held to outcomes by
  `build/principles.py` at each step's commit, no audit of each step,
  a lean end (two cold readers, the structure reader, the walk, the
  security reader where asked) with one mutation of the slice and
  fixers a defect at a time, and every gap answered in the plan at
  once by its planner (`build/planner.py`). The protocol's way is
  still reachable (`conduct.py run --way protocol`) and goes in a
  later release. The four arms' runner (`e2e/arms.py`) is the
  trial's alone: nothing of the build leans on it.
- **One real slice has been taken from its first message to its pull
  request** (decisions 130 to 135): the second end-to-end example,
  planned by the released plugin and built in the evaluation VM. Its
  pull request is open in a private repository of the owner's with
  ten follow-up issues, and merging it is the owner's. The page of
  that run, its records and every paid run's files are in the
  private audit repository, never here.
- **How a slice's end closes changed on the way** (decision 133):
  nothing stale is carried, findings are counted a defect at a time,
  the owner is asked only of a grave defect, and everything else that
  stands is a follow-up issue opened with the pull request.

## What is open

- **The owner's:** whether to merge the real build's pull request,
  and whether to overturn anything under "Chosen without asking" in
  `DECISIONS.md`. Of this run: the gate loosened for a builder's
  gap, the cut's limit of steps, a fixer's gap at the end becoming an
  issue instead of a round of planning.
- **The four examples have not been run since 0.1.17.** Their kept
  documents were made with texts that have changed, so each is run
  from its first message, about $40 for three. Owed at the next full
  pass (decision 134).
- **What of the build has run only under unit tests,** each in
  decision 137: the build allowing its sites and installing the
  browser, the audit beside a builder's session, a check that never
  ran run again, a failed check's lines fetched on the owner's
  machine, the rooms' own ports, and the fixer's sentence for a
  defect only a browser shows.
- **The code host's macOS runners** failed to take about one job in
  five on 2026-12-14 and 15 (the code host's own note: capacity).
  A job cancelled with no step run is run again; it is not the code.
- **Texts a model reads that are now behind the scripts,** left
  untouched because a changed text is tested before it is adopted:
  `steps/22-fix/eval/lead-text.md` says a lead is tried before
  anyone fixes it, and it is now also used after the fixes. The
  pages `steps/18-end/eval/README.md` (rows F12 and C9) and
  `steps/23-request/eval/README.md` describe the end before
  decision 133.
- **Not held by any test,** each said in its row of `e2e/README.md`:
  that the pull request's whole text stays under the code host's
  limit, and the rows marked "not held" from 2026-12-13 and
  2026-12-14.

## How the work is done

- The owner is asked only what is theirs, one thing at a time, in
  plain words, with a recommendation. Everything else is decided,
  and written under "Chosen without asking".
- A text a model reads is tested before it is adopted: the bar is
  written in the stage's `README.md` before any paid run, and the
  result is written there after. Scripts are held by unit tests with
  no model, run as `python3 -I`, the same on Linux, macOS and
  Windows.
- Paid runs happen only in the evaluation VM. What they cost is told
  afterwards. Code a model wrote runs only inside that VM.
- Every problem met becomes a test, or a row in `e2e/README.md` that
  says it is not held.
- This repository is public. Nothing of a real project, and nothing
  private, is written here.
