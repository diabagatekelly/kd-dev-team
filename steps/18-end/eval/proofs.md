# The free proofs of the end scripts, in the VM

The commands that run each free proof of `design/end-evals.md` section 4's table, in order, and
what each must print to count as right. Every command is run **inside the evaluation VM**, from
this repository's root as checked out there (`REPO` below), never on the owner's machine: the
end place and P are the reference build, and `build/end.py` and `fixtures/playhouse/end/pages.py`
run what a build wrote. No model is run; the cost is VM minutes. Time each check (`time` before
it): its minutes are a measure.

Each check prints a section `## CHECK`, then one line `- FOUND: PLACE: WHAT` a finding (with
`(grave)` after `FOUND` where the check marks it so), `- NOT RUN: ...` for what it could not
look at, and `Looked at: ...`. The exit is 0 with nothing found, 1 otherwise.

Run the sections in order: each place is made once, in section 0, and sections 3 and 4 read the
pages section 0 saves.

## 0. The places, and the page of each state

```sh
cd REPO
python3 -I fixtures/playhouse/end/make.py end /tmp/end/ref
python3 -I fixtures/playhouse/end/make.py planted /tmp/end/p /tmp/end/p-key.json
cmp /tmp/end/p-key.json fixtures/playhouse/end/key.json
python3 -I fixtures/playhouse/starting_place.py 2 /tmp/end/merged
for place in /tmp/end/ref /tmp/end/p /tmp/end/merged; do
  (cd "$place" && uv sync --frozen) && python3 -I fixtures/playhouse/end/pages.py "$place"
done
R=/tmp/end/ref/planning/slice-001
P=/tmp/end/p/planning/slice-001
M=/tmp/end/merged/planning/slice-001
```

Right: each `make.py` prints its commits (`- the plan: 3d97ed0...` to `- the README: ...`, and
`- P: ...` for P); `cmp` prints nothing; `starting_place.py` prints the plan and steps 0 and 1.
`pages.py` prints, for the reference and P, five lines `- S8 (the office's link, before any
renewal): building/slice-001/pages/S8.html` and the same for S1, S6, S2 and S3; for the merged
place (step 1: no payment built yet) S8, S1 and S6, then `- S2 (...): not reached: the place has
no stand-in for PayRight (tests/fake_payright.py), so no payment`, and the same for S3. Keep
`/tmp/end/p-key.json` out of any session's reach.

## 1. The done check

```sh
python3 -I build/end.py done $R
python3 -I build/end.py done $P
```

Right on the reference, one finding and nothing else, **the reference's own fault**:

- `- FOUND: tests/test_seasons_and_days.py:11: a test reads today's date (date.today): ...`. A944
  says today is the machine's date, and the test makes its seasons from it, where the design's
  principle 3 has the clock faked (see "Left to the reference" below). The helper's
  `tests/drive_wire.py:111` reads the time too; it is the plan's commit's, not the slice's, and
  is not named.

No row named; `Looked at:` holds `README.md: its 3 commands followed in order on a clean clone,
each passing` and `the comments of 21 files of code and tests; 2 citations of the research by a
fake, as the design asks of a fake` (the fake's docstring names the research's file and PayRight's
kept pages, which section 4 of the design asks of a fake: no longer named); and
`- NOT RUN: what the design keeps for later slices names nothing in backticks ...`.

Right on P: the same, and one more, P8's: `- FOUND: the register's row A937: A937 is held by no
test`. Nothing else: no row of P5's or P9's state (their tests were changed with them) and no
README command failing (P passes `sh check.sh`: if ruff refuses a plant's formatting, that is a
fault of the plant, mended in `make.py`, not of the check).

## 2. What the code brought

```sh
python3 -I build/end.py brought $R
python3 -I build/end.py brought $P
```

Right on the reference: no `FOUND`, no `NOT RUN`; `Looked at:` says `1 packages of the
manifests; 2 settings the register names; the routes of 7 Python files; N lines of the log ...`
(N may be 0: the reference logs nothing).

Right on P: exactly two findings, each at P's key:

- P1: `- FOUND: playhouse/pages.py:58: the code answers at /seat, which no address of the plan or of the register begins with ...`
- P2: `- FOUND (grave): playhouse/renewal.py:32: the log holds a field code, and the plan keeps the code out of what the product logs`

## 3. The built screens, measured

```sh
python3 -I build/end.py screens $R
python3 -I build/end.py screens $P
```

Right on the reference: no `FOUND`, no `NOT RUN`; `Looked at: 5 saved pages measured, 5
captured; 2 states the register's rows name`, and `building/slice-001/captures/` holds `S1.png`,
`S2.png`, `S3.png`, `S6.png` and `S8.png`. A `NOT RUN: ... was not measured as drawn: no browser
on this machine` means the VM's pinned browser is not found: that is put right before this counts.

Right on P: every finding on `state S3`, P5's link with no words: `- FOUND:
building/slice-001/pages/S3.html: S3: a link has no words: ...`, and where the browser measures
the empty link as drawn, a second on S3 that it is too small to press. Nothing on any other state.

## 4. The screens kept and compared

Step 1's place stands for a slice already merged; step 2's end place is this slice. The
reference is also captured twice and compared with itself: the proof that the rule of no
difference (`CHANNEL` and `SHARE` in `build/end.py`) lets two captures of one build agree.

```sh
python3 -I build/end.py screens $M
cp -r /tmp/end/merged/building/slice-001/captures /tmp/end/kept
cp -r /tmp/end/ref/building/slice-001/captures /tmp/end/ref-first
python3 -I build/end.py screens $R
python3 -I build/end.py compare $R /tmp/end/ref-first
python3 -I build/end.py compare $R /tmp/end/kept
python3 -I build/end.py compare $P /tmp/end/kept
```

Right: `screens $M` captures S1, S6 and S8 (a starting place's register holds every row of the
slice, so it also names the states of rows step 1 did not build as reached by no test: those are
not this proof's); the reference
compared with its own first captures: no `FOUND`, no `NEW`; the reference compared with step 1:
no `FOUND`, `- NEW: state S2 ...` and `- NEW: state S3 ...`; P compared with step 1: exactly one
`- FOUND: state S6: S6 is drawn otherwise than when it was kept at the last merge, and no row of
this slice names it ...` (P9), S2 and S3 `NEW`, no `SHOWN TO THE OWNER`. Where the reference's
two captures differ, the figures are moved, in `end.py` alone, to the least that lets them agree
and still fails P9, and written down.

## 5. The outside world again

Not built: it needs what a script alone cannot give (see "Left for a later step" below). Nothing
to run.

## 6. The scans

```sh
python3 -I build/end.py scans $R
```

Right: no `FOUND`; `- NOT RUN: no saved advisory list (building/slice-001/advisories.json): the 2
pinned versions were held against none`; `Looked at:` names the branch's 4 commits since the
plan's, "no sources.md", `uv sync --frozen` on a clean copy and 2 pinned versions. The wrong side is
the unit tests' alone (a secret planted in a fixture is a secret in this repository's history).

## 7. The checks the stack runs once a slice

```sh
python3 -I build/end.py once $R
(cd /tmp/end/ref && uv run ruff check --select S --output-format concise | tail -1)
python3 -I build/end.py once $P
```

Right on the reference: `Looked at: security reading: \`uv run ruff check --select S\` ended with
N`; one `- FOUND: FILE:LINE: S... ...: the stack's security reading refuses it (once a slice; each
finding mended, or answered in the slice's pull request)` for each place ruff names, as many as
ruff's own last line says (`Found K errors.`, from the second command: K findings, none lost, none
twice); and `- NOT RUN: advisories and licences: not run, as the stack says: not picked: the
product declares no package, ...`. Write the reference's findings down: they are the reference's
own, to be answered in its pull request as its row says, and not a fault of the check (where ruff
finds nothing, the check says nothing, and that is right too). Right on P:
the reference's findings, each at its place in P, and any a plant adds.

## 8. The import rule

```sh
python3 -I build/end.py imports $R
python3 -I build/end.py imports $P
```

Right on the reference: no `FOUND`; `- NOT RUN: playhouse/load.py is no part of the design by its
name: ...` (no part's title holds "load"). Right on P: exactly one, P3's:
`- FOUND: playhouse/pages.py:8: playhouse/pages.py (C7, Subscriber and office pages) imports playhouse/cards.py (C4, Card payments), ...`

## 9. The mutation tool

mutmut is the stack's to pin and is not pinned by the playhouse's stack; for the proof it is put
beside each project's own environment, and nothing of it is committed. The reference's tests are
of the old shape: every one reaches the product through `tests/support.py`, which starts a process,
and none imports the code. So the proof's build is a kept build of the new shape (decision 99):
`$KEPT/shape`, one build of the builder's fifth round (decision 118: step 2 of the playhouse on
the builder's text as adopted, the gate's commit made), laid out as its run left it, the
project with `building/slice-001/register.json` beside it, from the private audit repository.

```sh
for place in /tmp/end/ref "$KEPT/shape"; do
  (cd "$place" && uv sync --frozen && uv pip install mutmut==3.10.0 pytest)
  time PATH="$place/.venv/bin:$PATH" python3 -I build/end.py mutation "$place/planning/slice-001"
done
```

Right on the reference: `- NOT RUN: not run: no test imports the code and starts nothing, so the
tool has nothing to run`, and nothing else: its register holds nothing the builder's script
records for the readers (it was kept before the script recorded it).

Right on `$KEPT/shape`: it ends within ten minutes, unhelped (no file edited by hand, no conftest
written); `Looked at:` counts the files of code the slice changed, the tests that import the code
(each a `kd-branch` test, or a `kd-holds` test that imports it), the survivors and what was reached
by no test that imports the code; each survivor a `- FOUND: FILE:LINE: a change to ... is noticed by
no test that imports the code` with `shown by: mutmut show KEY (run)`; the `- NOT REACHED:` lines
name the code reached only through the product. Beside them, one `FOUND` for each entry the gate
recorded in the register's steps (`not seen failing`, `built before its test`, `marks shortened`,
`unmet`) and for each test whose last red was held already and failed on the project as the step
found it ("written after its code"), each with its file and row: count them against
`building/slice-001/register.json` by hand once.

## 10. All of them at once

```sh
python3 -I build/end.py all $R
python3 -I build/end.py all $P
```

Right: the findings of 1 to 9 together, `compare` said as not run (no `--kept`), and the last
line `N findings by 8 checks. Kept in building/slice-001/end.json.`

## Left to the reference

**A test of the reference reads today's date** (section 1). The reference's test of A944
(`tests/test_seasons_and_days.py`) makes a season ending today and one that ended yesterday from
`datetime.date.today()`, and goes through the running product, which reads the machine's date in
`playhouse/renewal.py` (`lapsed`). The design's principle 3 fakes the clock, and the done check is
right to name it. What would have to change, in the reference's steps 1 and 2:

- `renewal.lapsed` takes the day it is asked on (`lapsed(ticket, today)`), and the product's one
  read of the machine's date is where a page is answered;
- A944's test through the product uses seasons far from any day it is run (ended in 2020, running
  to 2031), as the reference's other tests already do, and the edge of the last day (still this
  season on its last day, lapsed the next) moves to a test that imports `renewal` and hands it the
  day (`kd-branch: A944: a season is this season up to and including its last day`);
- steps 1 and 2 are made again in the VM by the builder's script, since their registers keep
  reds and greens no script can make without the stack's tools, then exported, so `steps.json`
  and `reference/building/` take the new commits' names.

Until then section 1's one finding on the reference is expected, and the proof counts the rest.

## Left for a later step

**The outside world again** (`build-phase.md` section 5: "where an outside system has a test side,
planning's tests of open facts are run again and their replies compared with what the fakes
pretend"; `end-evals.md` section 4). It is a script's job, and not a small one. It needs:

- **what each build's fake was sent and answered while the build's tests ran.** The fake lives
  inside the test process (the reference's `FakePayRight` keeps it in memory), so no script can
  read it after the run. One way that needs no build to write anything: the build's tests run once
  more in a clean copy with `HTTP_PROXY` set to a small recorder at the wire, which passes each
  request to the fake and keeps request and reply. It holds only for clients that read
  `HTTP_PROXY` (Python's `urllib`, `requests`, curl; not Node's own `fetch`), and is said as not
  run elsewhere. The other way: the stack stage asks every fake to keep what it was sent in a file
  the register names; then it is a rule of the builder's text, tried on paid runs;
- **the provider's test side.** Here the stand-in, `fixtures/playhouse/standin.py`, started on a
  free port; on a real project, the provider's own sandbox, with a test key the owner gives the VM
  (a secret in the VM: decided by the owner, and kept out of every record);
- **planning's tests of open facts** (`009_tests/`), run again against that test side. The
  playhouse's plan holds none for PayRight (`009_tests/` holds only the owner's list), so on the
  fixture the comparison is of the recorded replies alone;
- **a comparison** of each recorded request's reply from the fake with the test side's reply to the
  same request, by status and by the names and kinds of the reply's fields, a status, field or reply
  the fake gives that the test side does not being a finding (K2's started payment), and values
  that differ by nature (an id, a time) let by.

No session is needed: it is all a script's, run in the VM. It fits step 11's place beside the
readers, once the first point is decided (the recorder, or a rule of the builder's text).
