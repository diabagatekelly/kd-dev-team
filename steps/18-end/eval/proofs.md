# The free proofs of the end scripts, in the VM

The commands that run each free proof of `design/end-evals.md` section 4's table, in order, and
what each must print to count as right. Every command is run **inside the evaluation VM**, from
this repository's root as checked out there (`REPO` below), never on the owner's machine: the
end place and P are the reference build, and `build/end.py` runs what a build wrote. No model
is run; the cost is VM minutes. Time each check (`time` before it): its minutes are a measure.

Each check prints a section `## CHECK`, then one line `- FOUND: PLACE: WHAT` a finding (with
`(grave)` after `FOUND` where the check marks it so), `- NOT RUN: ...` for what it could not
look at, and `Looked at: ...`. The exit is 0 with nothing found, 1 otherwise.

## 0. The places

```sh
cd REPO
python3 -I fixtures/playhouse/end/make.py end /tmp/end/ref
python3 -I fixtures/playhouse/end/make.py planted /tmp/end/p /tmp/end/p-key.json
cmp /tmp/end/p-key.json fixtures/playhouse/end/key.json
```

Right: each `make.py` prints its commits (`- the plan: a7d87de...` to `- the README: ...`, and
`- P: ...` for P); `cmp` prints nothing. Keep `/tmp/end/p-key.json` out of any session's reach.

`R=/tmp/end/ref/planning/slice-001` and `P=/tmp/end/p/planning/slice-001` below.

## 1. The done check

```sh
python3 -I build/end.py done $R
python3 -I build/end.py done $P
```

Right on the reference, **as the page writes the rules, it cannot be**: three findings are the
reference's own, and both rules are put to the owner before this proof counts (see the end):

- `tests/fake_payright.py:3` and `tests/fake_payright.py:4`: "a comment cites a planning file". The
  fake's docstring names the research fact's file, as `build-phase.md` section 4 asks a fake to.
- `tests/test_seasons_and_days.py:11`: "a test reads today's date (date.today)". A944 says today is
  the machine's date; the test makes its seasons from it. (The helper's `tests/drive_wire.py:111`
  reads the time too; it is the plan's commit's, not the slice's, and is not named.)

and nothing else: no row named, the README followed (`Looked at: ... README.md: its 3 commands
followed in order on a clean clone, each passing`), and
`- NOT RUN: what the design keeps for later slices names nothing in backticks ...`.

Right on P: the same three, and one more, P8's: `- FOUND: the register's row A937: A937 is held
by no test`. Nothing else: in particular no row of P5's or P9's state (their tests were changed
with them) and no README command failing (P passes `sh check.sh`: if ruff refuses a plant's
formatting, that is a fault of the plant, mended in `make.py`, not of the check).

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

**Cannot count yet.** It measures the pages the build's tests saved under each state's name in
`building/slice-001/pages/`, and the helper that drives pages does not save them
(`design/end-evals.md` section 10, not built). Until it does, both print the same:
`- FOUND: state S2: S2, which renew-and-pay / 1, A931 names, was reached by no test ...`, the same
for S3, and `- NOT RUN: no page was saved by the build's tests ...`. That is right as far as it
goes (a state no test reached is named); the measure itself is proven by the unit tests alone.

Right, once pages are saved: nothing on the reference; on P one finding on state S3, P5's:
`S3: a link has no words: ...`.

## 4. The screens kept and compared

Step 1's end place stands for a slice already merged; step 2's is this slice.

```sh
python3 -I fixtures/playhouse/starting_place.py 2 /tmp/end/merged
python3 -I build/end.py screens /tmp/end/merged/planning/slice-001
cp -r /tmp/end/merged/building/slice-001/captures /tmp/end/kept
python3 -I build/end.py screens $R
python3 -I build/end.py compare $R /tmp/end/kept
python3 -I build/end.py screens $P
python3 -I build/end.py compare $P /tmp/end/kept
```

**Cannot count yet**, for the same reason as 3: no page is saved, so nothing is captured. Right,
once pages are saved: the reference compared with its own step 1 says no `FOUND` (that is the
proof that the rule of no difference, `CHANNEL` and `SHARE` in `build/end.py`, lets two captures
of one build agree: run the reference's `screens` twice and `compare` the two folders as well);
P gives one `FOUND` on `state S6` (P9), and lists S2 and S3 as `NEW` (step 1 had neither), none
failed. Where the reference's two captures differ, the figures are moved, in `end.py` alone, to
the least that lets them agree and still fails P9, and written down.

## 5. The outside world again

Not built (step 10, part two). Nothing to run.

## 6. The scans

```sh
python3 -I build/end.py scans $R
```

Right: no `FOUND`; `- NOT RUN: no saved advisory list (building/slice-001/advisories.json): the 2
pinned versions were held against none`; `Looked at:` names the branch's 4 commits since the
plan's, "no sources.md", `uv sync --frozen` on a clean copy and 2 pinned versions. The wrong side is
the unit tests' alone (a secret planted in a fixture is a secret in this repository's history).

## 7. The import rule

```sh
python3 -I build/end.py imports $R
python3 -I build/end.py imports $P
```

Right on the reference: no `FOUND`; `- NOT RUN: playhouse/load.py is no part of the design by its
name: ...` (no part's title holds "load"). Right on P: exactly one, P3's:
`- FOUND: playhouse/pages.py:8: playhouse/pages.py (C7, Subscriber and office pages) imports playhouse/cards.py (C4, Card payments), ...`

## 8. The mutation tool

mutmut is the stack's to pin and is not pinned by the playhouse's stack; for the proof it is put
beside the project's own environment, and nothing of it is committed.

```sh
for place in /tmp/end/ref /tmp/end/p "$KEPT/K3"; do
  (cd "$place" && uv sync --frozen && uv pip install mutmut==3.10.0 pytest)
  time PATH="$place/.venv/bin:$PATH" python3 -I build/end.py mutation "$place/planning/slice-001"
done
```

`$KEPT/K3` is the kept build K3 (`design/end-evals.md` section 2) laid out as a project with its
`building/slice-001/` beside it, from the private audit repository; skip it where it is not there.

Right: each ends within ten minutes, unhelped (no file edited by hand, no conftest written). On
K3: `Looked at:` counts survivors and "reached by no test that imports the code", and the
`- NOT REACHED:` lines name the code reached only through the product. On the reference and P,
expect `- NOT RUN: not run: no test imports the code and starts nothing, so the tool has nothing
to run`: every test of the reference reaches the product through `tests/support.py`, which starts
a process. That is what the adapter is meant to say there; it is not the page's "runs whole".

## 9. All of them at once

```sh
python3 -I build/end.py all $R
python3 -I build/end.py all $P
```

Right: the findings of 1 to 8 together, `compare` said as not run (no `--kept`), and the last
line `N findings by 7 checks. Kept in building/slice-001/end.json.`

## What must be settled before sections 1, 3 and 4 can count

- **The done check on the reference** (section 1): either the fake's docstring stops naming a
  planning file's path (it names the fact, `payright F12`, which the cold copy can hold), or the
  rule allows a fake's citation of its research; and either a test of "today is the machine's
  date" may read today's date, or the clock is made settable and A944's test sets it. The page's
  proof "passes on the reference's end place" holds only once both are settled.
- **The helper saves each page it compares with a plan's page, under the state's name**
  (sections 3 and 4): `building/SLICE/pages/STATE.html`, where `end.py screens` reads them.
